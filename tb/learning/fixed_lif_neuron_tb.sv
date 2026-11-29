`timescale 1ns/1ps
module fixed_lif_neuron_tb;
    logic clk = 1'b0;
    logic rst_n = 1'b0;
    logic signed [15:0] input_current = 16'sd0;
    logic signed [15:0] threshold = 16'sd1000;
    logic signed [15:0] reset_value = 16'sd0;
    logic signed [15:0] membrane_v;
    logic spike;

    fixed_lif_neuron dut (
        .clk(clk),
        .rst_n(rst_n),
        .input_current(input_current),
        .threshold(threshold),
        .reset_value(reset_value),
        .membrane_v(membrane_v),
        .spike(spike)
    );

    task automatic step_and_check(
        input logic signed [15:0] current,
        input logic signed [15:0] expected_v,
        input logic expected_spike
    );
        begin
            input_current = current;
            #4 clk = 1'b1;
            #1;
            if (membrane_v !== expected_v)
                $fatal(1, "membrane_v got=%0d expected=%0d", membrane_v, expected_v);
            if (spike !== expected_spike)
                $fatal(1, "spike got=%0d expected=%0d", spike, expected_spike);
            #5 clk = 1'b0;
        end
    endtask

    initial begin
        // Reset to 0
        #4 clk = 1'b1;
        #1;
        if (membrane_v !== 16'sd0 || spike !== 1'b0)
            $fatal(1, "initial reset failed");
        #5 clk = 1'b0;
        rst_n = 1'b1;

        // Subthreshold leak + integration: 0 -> 600 -> 600-(600>>>3)+600 = 1125 >= 1000 -> spike & reset
        step_and_check(16'sd600, 16'sd600, 1'b0);
        step_and_check(16'sd600, 16'sd0,   1'b1);

        // Negative saturation prevents wraparound false-positive spike
        rst_n = 1'b0;
        reset_value = -16'sd32768;
        threshold = 16'sd1000;
        step_and_check(16'sd0, -16'sd32768, 1'b0);
        rst_n = 1'b1;
        reset_value = 16'sd0;
        // -32768 - (-4096) + (-5000) = -33672 -> clamp to -32768 (no wraparound)
        step_and_check(-16'sd5000, -16'sd32768, 1'b0);
        // -32768 - (-4096) + (-32768) = -61440 -> clamp to -32768 (not +4096!)
        step_and_check(-16'sd32768, -16'sd32768, 1'b0);

        // Positive saturation prevents wraparound false-negative miss
        rst_n = 1'b0;
        reset_value = 16'sd0;
        threshold = 16'sd32767;
        step_and_check(16'sd0, 16'sd0, 1'b0);
        rst_n = 1'b1;
        step_and_check(16'sd24000, 16'sd24000, 1'b0);
        // 24000 - 3000 + 20000 = 41000 -> clamp to +32767 >= 32767 -> spike & reset 0
        step_and_check(16'sd20000, 16'sd0, 1'b1);

        $display("PASS fixed_lif_neuron");
        $finish;
    end

    initial begin
        #1000;
        $fatal(1, "watchdog timeout");
    end
endmodule
