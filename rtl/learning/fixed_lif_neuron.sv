// Teaching artifact: fixed-width Q8.8-compatible signed LIF neuron with shift leak
// (alpha = 1 - 1/8 = 0.875) and symmetric 16-bit signed saturation.
// Reset is synchronous and active-low.
// Still a teaching precursor aligned with Lessons 2-3; not formal MOD-003.
module fixed_lif_neuron (
    input  logic               clk,
    input  logic               rst_n,
    input  logic signed [15:0] input_current,
    input  logic signed [15:0] threshold,
    input  logic signed [15:0] reset_value,
    output logic signed [15:0] membrane_v,
    output logic               spike
);
    logic signed [15:0] leak_term;
    logic signed [16:0] v_ext;
    logic signed [16:0] leak_ext;
    logic signed [16:0] in_ext;
    logic signed [16:0] sum_wide;
    logic signed [15:0] sum_low16;
    logic signed [15:0] candidate_sat;
    logic signed [15:0] next_v;
    logic               spike_next;

    // Sign-extend via continuous assignments outside always_comb so bit-selects
    // stay free of always_*-block constant-select warnings across simulators.
    assign leak_term = membrane_v >>> 3;
    assign v_ext     = $signed({membrane_v[15], membrane_v});
    assign leak_ext  = $signed({leak_term[15], leak_term});
    assign in_ext    = $signed({input_current[15], input_current});
    assign sum_low16 = $signed(sum_wide[15:0]);

    always_comb begin
        sum_wide = v_ext - leak_ext + in_ext;

        if (sum_wide > 17'sd32767) begin
            candidate_sat = 16'sd32767;
        end else if (sum_wide < -17'sd32768) begin
            candidate_sat = -16'sd32768;
        end else begin
            candidate_sat = sum_low16;
        end

        spike_next = (candidate_sat >= threshold);
        next_v     = spike_next ? reset_value : candidate_sat;
    end

    always_ff @(posedge clk) begin
        if (!rst_n) begin
            membrane_v <= reset_value;
            spike      <= 1'b0;
        end else begin
            membrane_v <= next_v;
            spike      <= spike_next;
        end
    end
endmodule
