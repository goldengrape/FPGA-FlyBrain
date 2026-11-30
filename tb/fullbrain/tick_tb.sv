module tick_tb #(parameter int WORDS = 1048576);
    logic clk;
    always #5 clk = !clk;
    logic rst_n, start_valid, start_ready, done, fault;
    logic [31:0] neuron_count, edge_count, spike_id;
    logic [63:0] state_base, index_base, edge_base;
    logic signed [15:0] threshold;
    logic [7:0] refractory_ticks;
    logic spike_valid, spike_ready;
    logic mem_valid, mem_ready, mem_write, rsp_valid, rsp_error;
    logic [63:0] mem_addr, mem_wdata, rsp_data;
    logic [63:0] m_axi_araddr, m_axi_awaddr, m_axi_rdata, m_axi_wdata;
    logic [7:0] m_axi_arlen, m_axi_awlen, m_axi_wstrb;
    logic [2:0] m_axi_arsize, m_axi_awsize;
    logic [1:0] m_axi_arburst, m_axi_awburst, m_axi_rresp, m_axi_bresp;
    logic m_axi_arvalid, m_axi_arready, m_axi_rvalid, m_axi_rlast, m_axi_rready;
    logic m_axi_awvalid, m_axi_awready, m_axi_wvalid, m_axi_wlast, m_axi_wready;
    logic m_axi_bvalid, m_axi_bready;
    localparam int ADDR_BITS = $clog2(WORDS);
    logic [ADDR_BITS-1:0] memory_write_word;
    logic [63:0] memory [0:WORDS-1];
    logic [63:0] data;
    logic have_address, have_data;
    int unsigned cycle;
    int ticks, output_file, error_on_read;
    string input_path, output_path;

    flybrain_tick engine (.*);
    flybrain_axi_memory bridge (.*);

    assign spike_ready = cycle % 7 >= 4;
    assign m_axi_arready = !m_axi_rvalid && cycle % 3 == 1;
    assign m_axi_awready = !have_address && !m_axi_bvalid && cycle % 5 == 2;
    assign m_axi_wready = !have_data && !m_axi_bvalid && cycle % 7 == 3;
    assign m_axi_bresp = 0;

    always @(posedge clk) begin
        cycle <= cycle + 1;
        if (cycle == 30_000_000) $fatal(1, "timeout");
        if (spike_valid && spike_ready) $fdisplay(output_file, "S %0d", spike_id);
        if (m_axi_rvalid && m_axi_rready) m_axi_rvalid <= 0;
        if (m_axi_arvalid && m_axi_arready) begin
            if (m_axi_arlen != 0 || m_axi_arsize != 3 || m_axi_arburst != 1 ||
                m_axi_araddr[2:0] != 0 || (m_axi_araddr >> 3) >= 64'(WORDS))
                $fatal(1, "invalid AXI read");
            m_axi_rdata <= memory[m_axi_araddr[ADDR_BITS+2:3]];
            m_axi_rresp <= (m_axi_araddr >> 3) == 64'(error_on_read) ? 2 : 0;
            m_axi_rvalid <= 1;
        end
        if (m_axi_awvalid && m_axi_awready) begin
            if (m_axi_awlen != 0 || m_axi_awsize != 3 || m_axi_awburst != 1 ||
                m_axi_awaddr[2:0] != 0 || (m_axi_awaddr >> 3) >= 64'(WORDS))
                $fatal(1, "invalid AXI write address");
            memory_write_word <= m_axi_awaddr[ADDR_BITS+2:3];
            have_address <= 1;
        end
        if (m_axi_wvalid && m_axi_wready) begin
            if (!m_axi_wlast || m_axi_wstrb != '1) $fatal(1, "invalid AXI write data");
            data <= m_axi_wdata;
            have_data <= 1;
        end
        if (m_axi_bvalid && m_axi_bready) m_axi_bvalid <= 0;
        if (have_address && have_data) begin
            memory[memory_write_word] <= data;
            have_address <= 0;
            have_data <= 0;
            m_axi_bvalid <= 1;
        end
    end

    initial begin
        clk = 0;
        rst_n = 0;
        start_valid = 0;
        threshold = 256;
        refractory_ticks = 2;
        m_axi_rvalid = 0;
        m_axi_rlast = 1;
        m_axi_bvalid = 0;
        have_address = 0;
        have_data = 0;
        cycle = 0;
        error_on_read = -1;
        if (!$value$plusargs("neurons=%d", neuron_count) ||
            !$value$plusargs("edges=%d", edge_count) ||
            !$value$plusargs("ticks=%d", ticks) ||
            !$value$plusargs("input=%s", input_path) ||
            !$value$plusargs("output=%s", output_path))
            $fatal(1, "missing fixture arguments");
        if ($value$plusargs("error_on_read=%d", error_on_read)) begin end
        state_base = 0;
        index_base = 64'(neuron_count) * 8;
        edge_base = index_base * 2;
        $readmemh(input_path, memory);
        output_file = $fopen(output_path, "w");
        if (output_file == 0) $fatal(1, "could not open output");
        repeat (2) @(negedge clk);
        rst_n = 1;
        repeat (ticks) begin
            if (!start_ready) $fatal(1, "engine is busy");
            start_valid = 1;
            @(negedge clk);
            start_valid = 0;
            while (!done) @(negedge clk);
            $fdisplay(output_file, "D %0d", fault);
            if (!fault)
                for (int id = 0; id < neuron_count; id++)
                    $fdisplay(output_file, "%016h", memory[id]);
            @(negedge clk);
        end
        $fclose(output_file);
        $finish;
    end
endmodule
