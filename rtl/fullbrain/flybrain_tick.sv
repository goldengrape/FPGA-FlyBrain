// DDR-backed, one-tick synchronous LIF and CSR scatter engine.
module flybrain_tick (
    input  logic clk, rst_n,
    input  logic start_valid,
    output logic start_ready,
    input  logic [31:0] neuron_count, edge_count,
    input  logic [63:0] state_base, index_base, edge_base,
    input  logic signed [15:0] threshold,
    input  logic [7:0] refractory_ticks,
    output logic done, fault,
    output logic spike_valid,
    input  logic spike_ready,
    output logic [31:0] spike_id,
    output logic mem_valid,
    input  logic mem_ready,
    output logic mem_write,
    output logic [63:0] mem_addr, mem_wdata,
    input  logic rsp_valid, rsp_error,
    input  logic [63:0] rsp_data
);
    typedef enum logic [3:0] {
        IDLE, UPDATE_READ, UPDATE_WRITE, EMIT, SCAN_READ, ROW_READ,
        EDGE_READ, TARGET_READ, TARGET_WRITE, SCAN_NEXT
    } phase_t;
    phase_t phase;
    logic outstanding;
    logic [31:0] neuron, target, edge_word, remaining;
    logic signed [15:0] weight;
    logic [63:0] write_word;
    logic signed [32:0] voltage, current, candidate, accumulated;
    logic signed [15:0] clipped;
    logic [7:0] refractory;
    logic fires;
    logic [63:0] updated_word;

    assign start_ready = phase == IDLE;
    assign spike_valid = phase == EMIT;
    assign spike_id = neuron;
    assign voltage = 33'($signed(rsp_data[15:0]));
    assign current = 33'($signed(rsp_data[63:32]));
    assign refractory = rsp_data[23:16];
    assign candidate = voltage - (voltage >>> 3) + current;
    assign clipped = candidate > 33'sd32767 ? 16'sh7fff :
                     candidate < -33'sd32768 ? 16'sh8000 : candidate[15:0];
    assign fires = refractory == 0 && clipped >= threshold;
    assign accumulated = current + 33'(weight);

    always_comb begin
        updated_word = 0;
        if (refractory != 0)
            updated_word[23:16] = refractory - 1'b1;
        else if (fires) begin
            updated_word[24] = 1;
            updated_word[23:16] = refractory_ticks;
        end else
            updated_word[15:0] = clipped;
    end

    always_comb begin
        mem_valid = !outstanding;
        mem_write = phase == UPDATE_WRITE || phase == TARGET_WRITE;
        mem_wdata = write_word;
        case (phase)
            UPDATE_READ, UPDATE_WRITE, SCAN_READ:
                mem_addr = state_base + {29'b0, neuron, 3'b0};
            ROW_READ: mem_addr = index_base + {29'b0, neuron, 3'b0};
            EDGE_READ: mem_addr = edge_base + {29'b0, edge_word, 3'b0};
            TARGET_READ, TARGET_WRITE:
                mem_addr = state_base + {29'b0, target, 3'b0};
            default: begin
                mem_addr = 0;
                mem_valid = 0;
            end
        endcase
    end

    always_ff @(posedge clk) begin
        if (!rst_n) begin
            phase <= IDLE;
            outstanding <= 0;
            done <= 0;
            fault <= 0;
            neuron <= 0;
            target <= 0;
            edge_word <= 0;
            remaining <= 0;
            weight <= 0;
            write_word <= 0;
        end else begin
            done <= 0;
            if (mem_valid && mem_ready)
                outstanding <= 1;

            if (start_valid && start_ready) begin
                neuron <= 0;
                fault <= neuron_count == 0 ||
                         (state_base[2:0] | index_base[2:0] | edge_base[2:0]) != 0;
                if (neuron_count == 0 ||
                    (state_base[2:0] | index_base[2:0] | edge_base[2:0]) != 0)
                    done <= 1;
                else
                    phase <= UPDATE_READ;
            end

            if ((phase == UPDATE_WRITE && outstanding && rsp_valid &&
                 !rsp_error && !write_word[24]) ||
                (spike_valid && spike_ready)) begin
                if (neuron == neuron_count - 1'b1) begin
                    neuron <= 0;
                    phase <= SCAN_READ;
                end else begin
                    neuron <= neuron + 1'b1;
                    phase <= UPDATE_READ;
                end
            end

            if (phase == SCAN_NEXT) begin
                if (neuron == neuron_count - 1'b1) begin
                    done <= 1;
                    phase <= IDLE;
                end else begin
                    neuron <= neuron + 1'b1;
                    phase <= SCAN_READ;
                end
            end

            if (outstanding && rsp_valid) begin
                outstanding <= 0;
                if (rsp_error ||
                    (phase == ROW_READ &&
                     ({1'b0, rsp_data[31:0]} + {1'b0, rsp_data[63:32]} > {1'b0, edge_count})) ||
                    (phase == EDGE_READ && rsp_data[31:0] >= neuron_count)) begin
                    fault <= 1;
                    done <= 1;
                    phase <= IDLE;
                end else begin
                    case (phase)
                        UPDATE_READ: begin
                            write_word <= updated_word;
                            phase <= UPDATE_WRITE;
                        end
                        UPDATE_WRITE: if (write_word[24]) phase <= EMIT;
                        SCAN_READ: begin
                            if (rsp_data[24]) phase <= ROW_READ;
                            else phase <= SCAN_NEXT;
                        end
                        ROW_READ: begin
                            edge_word <= rsp_data[31:0];
                            remaining <= rsp_data[63:32];
                            if (rsp_data[63:32] == 0) phase <= SCAN_NEXT;
                            else phase <= EDGE_READ;
                        end
                        EDGE_READ: begin
                            target <= rsp_data[31:0];
                            weight <= $signed(rsp_data[47:32]);
                            phase <= TARGET_READ;
                        end
                        TARGET_READ: begin
                            write_word[31:0] <= rsp_data[31:0];
                            if (accumulated > 33'sd2147483647)
                                write_word[63:32] <= 32'h7fffffff;
                            else if (accumulated < -33'sd2147483648)
                                write_word[63:32] <= 32'h80000000;
                            else
                                write_word[63:32] <= accumulated[31:0];
                            phase <= TARGET_WRITE;
                        end
                        TARGET_WRITE: begin
                            edge_word <= edge_word + 1'b1;
                            remaining <= remaining - 1'b1;
                            if (remaining == 1) phase <= SCAN_NEXT;
                            else phase <= EDGE_READ;
                        end
                        default: phase <= IDLE;
                    endcase
                end
            end
        end
    end
endmodule
