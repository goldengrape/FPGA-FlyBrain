// PS-visible full-word control registers on the native BRAM controller port.
module kv260_fullbrain_control (
    (* X_INTERFACE_INFO = "xilinx.com:interface:bram:1.0 BRAM_PORTA CLK" *)
    input  logic clk,
    (* X_INTERFACE_INFO = "xilinx.com:interface:bram:1.0 BRAM_PORTA RST" *)
    input  logic reset,
    (* X_INTERFACE_INFO = "xilinx.com:interface:bram:1.0 BRAM_PORTA EN" *)
    (* X_INTERFACE_PARAMETER = "MASTER_TYPE BRAM_CTRL, MEM_SIZE 4096, MEM_WIDTH 32, READ_WRITE_MODE READ_WRITE" *)
    input  logic bram_en,
    (* X_INTERFACE_INFO = "xilinx.com:interface:bram:1.0 BRAM_PORTA WE" *)
    input  logic [3:0] bram_we,
    (* X_INTERFACE_INFO = "xilinx.com:interface:bram:1.0 BRAM_PORTA ADDR" *)
    input  logic [31:0] bram_addr,
    (* X_INTERFACE_INFO = "xilinx.com:interface:bram:1.0 BRAM_PORTA DIN" *)
    input  logic [31:0] bram_wdata,
    (* X_INTERFACE_INFO = "xilinx.com:interface:bram:1.0 BRAM_PORTA DOUT" *)
    output logic [31:0] bram_rdata,

    output logic start_valid,
    input  logic start_ready, done, fault, spike_valid, spike_ready,
    output logic [31:0] neuron_count, edge_count,
    output logic [63:0] state_base, index_base, edge_base,
    output logic signed [15:0] threshold,
    output logic [7:0] refractory_ticks
);
    logic complete, failed;
    logic [31:0] spike_count;
    logic [31:0] model;
    logic busy;

    assign busy = start_valid || !start_ready || (!complete && done);
    assign threshold = model[15:0];
    assign refractory_ticks = model[23:16];

    always_ff @(posedge clk) begin
        if (reset) begin
            bram_rdata <= 0;
            start_valid <= 0;
            complete <= 0;
            failed <= 0;
            spike_count <= 0;
            model <= 0;
            neuron_count <= 0;
            edge_count <= 0;
            state_base <= 0;
            index_base <= 0;
            edge_base <= 0;
        end else begin
            if (start_ready) start_valid <= 0;
            if (spike_valid && spike_ready) spike_count <= spike_count + 1'b1;
            if (done) begin
                complete <= 1;
                failed <= fault;
            end
            if (bram_en && bram_addr[31:6] == 0 && bram_addr[1:0] == 0) begin
                case (bram_addr[5:2])
                    0: bram_rdata <= 32'h46424e31;
                    1: bram_rdata <= {29'b0, failed, complete, busy};
                    2: bram_rdata <= neuron_count;
                    3: bram_rdata <= edge_count;
                    4: bram_rdata <= state_base[31:0];
                    5: bram_rdata <= state_base[63:32];
                    6: bram_rdata <= index_base[31:0];
                    7: bram_rdata <= index_base[63:32];
                    8: bram_rdata <= edge_base[31:0];
                    9: bram_rdata <= edge_base[63:32];
                    10: bram_rdata <= model;
                    11: bram_rdata <= spike_count;
                    default: bram_rdata <= 0;
                endcase
                if (bram_we == 4'hf && !busy) begin
                    case (bram_addr[5:2])
                        1: if (bram_wdata[0]) begin
                            start_valid <= 1;
                            complete <= 0;
                            failed <= 0;
                            spike_count <= 0;
                        end
                        2: neuron_count <= bram_wdata;
                        3: edge_count <= bram_wdata;
                        4: state_base[31:0] <= bram_wdata;
                        5: state_base[63:32] <= bram_wdata;
                        6: index_base[31:0] <= bram_wdata;
                        7: index_base[63:32] <= bram_wdata;
                        8: edge_base[31:0] <= bram_wdata;
                        9: edge_base[63:32] <= bram_wdata;
                        10: model <= bram_wdata;
                        default: ;
                    endcase
                end
            end else if (bram_en)
                bram_rdata <= 0;
        end
    end
endmodule
