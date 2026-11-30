# KV260 synchronous fullbrain baseline. PS control uses AXI BRAM controller
# registers. The non-coherent HP0 data path uses a DMA-safe Linux buffer.
set script_dir [file dirname [file normalize [info script]]]
set board_dir [file dirname $script_dir]
set repo_root [file dirname [file dirname $board_dir]]
set build_dir [file join $repo_root build kv260 fullbrain]
set board_part xilinx.com:kv260_som:part0:1.4

create_project fullbrain $build_dir -part xck26-sfvc784-2LV-c -force
set_property BOARD_PART $board_part [current_project]
add_files -norecurse [list \
    [file join $board_dir rtl kv260_fullbrain_control.sv] \
    [file join $repo_root rtl fullbrain flybrain_tick.sv] \
    [file join $repo_root rtl fullbrain flybrain_axi_memory.sv]]
create_bd_design system
update_compile_order -fileset sources_1

create_bd_cell -type ip -vlnv xilinx.com:ip:zynq_ultra_ps_e ps
apply_bd_automation -rule xilinx.com:bd_rule:zynq_ultra_ps_e -config {apply_board_preset "1"} [get_bd_cells ps]
set_property -dict [list CONFIG.PSU__USE__M_AXI_GP0 1 CONFIG.PSU__USE__M_AXI_GP1 0 \
    CONFIG.PSU__USE__S_AXI_GP2 1 CONFIG.PSU__SAXIGP2__DATA_WIDTH 128] [get_bd_cells ps]

create_bd_cell -type ip -vlnv xilinx.com:ip:axi_bram_ctrl bram
set_property -dict [list CONFIG.ECC_TYPE 0 CONFIG.PROTOCOL AXI4LITE CONFIG.SINGLE_PORT_BRAM 1] [get_bd_cells bram]
foreach name {control_smc data_smc} {
    create_bd_cell -type ip -vlnv xilinx.com:ip:smartconnect $name
    set_property -dict [list CONFIG.NUM_MI 1 CONFIG.NUM_SI 1] [get_bd_cells $name]
}
create_bd_cell -type ip -vlnv xilinx.com:ip:proc_sys_reset reset
create_bd_cell -type ip -vlnv xilinx.com:ip:xlconstant enable
create_bd_cell -type module -reference kv260_fullbrain_control control
create_bd_cell -type module -reference flybrain_tick engine
create_bd_cell -type module -reference flybrain_axi_memory memory

foreach {source sink} {
    ps/M_AXI_HPM0_FPD control_smc/S00_AXI
    control_smc/M00_AXI bram/S_AXI
    bram/BRAM_PORTA control/BRAM_PORTA
    memory/M_AXI data_smc/S00_AXI
    data_smc/M00_AXI ps/S_AXI_HP0_FPD
} {
    connect_bd_intf_net [get_bd_intf_pins $source] [get_bd_intf_pins $sink]
}

connect_bd_net [get_bd_pins ps/pl_clk0] [get_bd_pins {
    ps/maxihpm0_fpd_aclk ps/saxihp0_fpd_aclk control_smc/aclk
    data_smc/aclk bram/s_axi_aclk reset/slowest_sync_clk engine/clk memory/clk
}]
connect_bd_net [get_bd_pins ps/pl_resetn0] [get_bd_pins reset/ext_reset_in]
connect_bd_net [get_bd_pins reset/peripheral_aresetn] [get_bd_pins {
    control_smc/aresetn data_smc/aresetn bram/s_axi_aresetn engine/rst_n memory/rst_n
}]
connect_bd_net [get_bd_pins enable/dout] [get_bd_pins {engine/spike_ready control/spike_ready}]
foreach pin {start_valid start_ready done fault spike_valid neuron_count edge_count
             state_base index_base edge_base threshold refractory_ticks} {
    connect_bd_net [get_bd_pins control/$pin] [get_bd_pins engine/$pin]
}
foreach pin {mem_valid mem_ready mem_write mem_addr mem_wdata rsp_valid rsp_error rsp_data} {
    connect_bd_net [get_bd_pins memory/$pin] [get_bd_pins engine/$pin]
}
assign_bd_address -offset 0xA0030000 -range 0x1000 \
    -target_address_space [get_bd_addr_spaces ps/Data] [get_bd_addr_segs bram/S_AXI/Mem0] -force
assign_bd_address -offset 0 -range 0x80000000 \
    -target_address_space [get_bd_addr_spaces -of_objects [get_bd_intf_pins memory/M_AXI]] \
    [get_bd_addr_segs ps/SAXIGP2/HP0_DDR_LOW] -force

validate_bd_design
save_bd_design
generate_target all [get_files system.bd]
add_files -norecurse [make_wrapper -files [get_files system.bd] -top]
set_property top system_wrapper [current_fileset]
launch_runs impl_1 -to_step route_design -jobs 4
wait_on_run impl_1
if {![string match "*Complete*" [get_property STATUS [get_runs impl_1]]]} {
    error "KV260 fullbrain implementation failed"
}
open_run impl_1
report_drc -file [file join $build_dir drc.rpt]
report_timing_summary -file [file join $build_dir timing_summary.rpt]
report_utilization -file [file join $build_dir utilization.rpt]
foreach check {-setup -hold} {
    set path [get_timing_paths $check -max_paths 1]
    if {[llength $path] != 1 || [get_property SLACK $path] < 0} {
        error "KV260 fullbrain timing check failed: $check"
    }
}
write_bitstream -force [file join $build_dir kv260_fullbrain.bit]
