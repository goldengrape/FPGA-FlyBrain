module control_tb;
    logic clk;
    logic reset;
    logic bram_en;
    logic [3:0] bram_we;
    logic [31:0] bram_addr;
    logic [31:0] bram_wdata;
    logic [31:0] bram_rdata;

    logic start_valid;
    logic start_ready;
    logic done;
    logic fault;
    logic spike_valid;
    logic spike_ready;
    logic [31:0] neuron_count;
    logic [31:0] edge_count;
    logic [63:0] state_base;
    logic [63:0] index_base;
    logic [63:0] edge_base;
    logic signed [15:0] threshold;
    logic [7:0] refractory_ticks;

    kv260_fullbrain_control dut (.*);

    always #5 clk = !clk;

    task automatic write_reg(input [31:0] addr, input [31:0] data);
        begin
            @(negedge clk);
            bram_en = 1;
            bram_we = 4'hf;
            bram_addr = addr;
            bram_wdata = data;
            @(posedge clk);
            @(negedge clk);
            bram_en = 0;
            bram_we = 0;
        end
    endtask

    task automatic read_reg(input [31:0] addr, output [31:0] data);
        begin
            @(negedge clk);
            bram_en = 1;
            bram_we = 0;
            bram_addr = addr;
            @(posedge clk);
            #1;
            data = bram_rdata;
            @(negedge clk);
            bram_en = 0;
        end
    endtask

    logic [31:0] val;

    initial begin
        clk = 0;
        reset = 1;
        bram_en = 0;
        bram_we = 0;
        bram_addr = 0;
        bram_wdata = 0;
        start_ready = 1;
        done = 0;
        fault = 0;
        spike_valid = 0;
        spike_ready = 0;

        repeat (2) @(negedge clk);
        reset = 0;

        read_reg(32'h00, val);
        if (val !== 32'h46424e31) $fatal(1, "bad signature: %h", val);

        write_reg(32'h08, 32'd123);
        write_reg(32'h0c, 32'd456);
        write_reg(32'h10, 32'h4580_0000);
        write_reg(32'h14, 32'h0000_0001);
        write_reg(32'h18, 32'h4594_5920);
        write_reg(32'h1c, 32'h0000_0002);
        write_reg(32'h20, 32'h45a8_b240);
        write_reg(32'h24, 32'h0000_0003);
        write_reg(32'h28, 32'h0002_0100);
        if (neuron_count !== 32'd123 || edge_count !== 32'd456 ||
            state_base !== 64'h0000_0001_4580_0000 ||
            index_base !== 64'h0000_0002_4594_5920 ||
            edge_base !== 64'h0000_0003_45a8_b240 ||
            threshold !== 16'sh0100 || refractory_ticks !== 8'd2)
            $fatal(1, "config mismatch");

        // Start a run; engine accepts start_valid and drops start_ready.
        write_reg(32'h04, 32'd1);
        if (!start_valid) $fatal(1, "start_valid not asserted");
        @(negedge clk);
        start_ready = 0;

        // Config writes must be ignored while busy.
        write_reg(32'h08, 32'd999);
        if (neuron_count !== 32'd123) $fatal(1, "wrote neuron_count while busy");

        // Backpressure: spike_valid=1 with spike_ready=0 must not count.
        @(negedge clk);
        spike_valid = 1;
        spike_ready = 0;
        repeat (3) @(posedge clk);

        // Two accepted handshakes must increment spike_count by 2.
        @(negedge clk);
        spike_ready = 1;
        repeat (2) @(posedge clk);
        @(negedge clk);
        spike_valid = 0;
        spike_ready = 0;

        // Finish cleanly.
        @(negedge clk);
        done = 1;
        fault = 0;
        start_ready = 1;
        @(posedge clk);
        @(negedge clk);
        done = 0;

        read_reg(32'h04, val);
        if (val !== 32'h0000_0002) $fatal(1, "expected complete=1, got %h", val);
        read_reg(32'h2c, val);
        if (val !== 32'd2) $fatal(1, "expected spike_count=2, got %0d", val);

        // Second run: resets spike_count/complete and latches fault on done&fault.
        write_reg(32'h04, 32'd1);
        @(negedge clk);
        start_ready = 0;
        done = 1;
        fault = 1;
        @(posedge clk);
        @(negedge clk);
        done = 0;
        fault = 0;
        start_ready = 1;

        read_reg(32'h04, val);
        if (val !== 32'h0000_0006) $fatal(1, "expected failed|complete=6, got %h", val);
        read_reg(32'h2c, val);
        if (val !== 32'd0) $fatal(1, "expected cleared spike_count=0, got %0d", val);

        $display("CONTROL_TB PASS");
        $finish;
    end
endmodule
