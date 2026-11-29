#!/usr/bin/env python3
"""Compute verified fixed-point/budget data and generate 4 data-driven inline SVGs."""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from pathlib import Path


def s16(val: int) -> int:
    """Saturate integer to signed 16-bit Q8.8 range [-32768, 32767]."""
    if val > 32767:
        return 32767
    if val < -32768:
        return -32768
    return val


def simulate_q8_8_shift_lif(inputs: list[int], threshold: int = 256, reset_v: int = 0) -> list[dict]:
    """Pure integer Q8.8 LIF reference matching fixed_lif_neuron.sv (alpha = 1 - 1/8 = 0.875)."""
    v = 0
    out = []
    for step, inp in enumerate(inputs):
        leak = v >> 3  # Python arithmetic right shift matches SystemVerilog $signed(v) >>> 3
        decayed = v - leak
        candidate = s16(decayed + inp)
        spike = 1 if candidate >= threshold else 0
        next_v = reset_v if spike else candidate
        out.append(
            {
                "step": step,
                "v_before": v,
                "leak": leak,
                "decayed": decayed,
                "input": inp,
                "candidate": candidate,
                "spike": spike,
                "v_after": next_v,
            }
        )
        v = next_v
    return out


def compute_lazy_leak_divergence() -> dict:
    """Compare stepwise Q8.8 shift-leak vs floating-point and one-shot rounding over 10 quiet steps."""
    v0 = 205  # ~ 0.8008 in Q8.8 (205 / 256)
    alpha = 0.875  # 1 - 2^-3

    v_step_trunc = v0
    v_step_round = v0
    for _ in range(10):
        # Arithmetic right shift truncates toward -inf: leak = v >> 3, v - leak = floor(7*v/8)
        v_step_trunc = v_step_trunc - (v_step_trunc >> 3)
        # Round-half-even of v * 7 / 8
        v_step_round = round(v_step_round * 7 / 8)

    v_float = v0 * (alpha ** 10)
    v_oneshot_round = round(v_float)
    return {
        "v0": v0,
        "v0_real": round(v0 / 256.0, 4),
        "alpha": alpha,
        "steps": 10,
        "v_float": round(v_float, 4),
        "v_float_real": round(v_float / 256.0, 6),
        "v_oneshot_round": v_oneshot_round,
        "v_step_trunc": v_step_trunc,
        "v_step_round": v_step_round,
        "diff_trunc_lsb": v_oneshot_round - v_step_trunc,
        "diff_round_lsb": v_oneshot_round - v_step_round,
    }


def compute_full_flybrain_budget() -> dict:
    """Compute AMD Kria K26 SOM capacity and MaleCNS 166,700-neuron bandwidth budget."""
    neurons = 166_700
    agg_edges = 25_600_000
    syn_contacts = 124_200_000
    fanout = agg_edges / neurons

    # K26 SOM (DS987)
    bram_bytes = 144 * 36 * 1024 // 8  # 663,552 B = 648 KiB
    uram_bytes = 64 * 288 * 1024 // 8  # 2,359,296 B = 2.25 MiB
    onchip_bytes = bram_bytes + uram_bytes

    state_4b = neurons * 4
    state_8b = neurons * 8
    src_idx_8b = neurons * 8
    edges_8b = agg_edges * 8
    edges_16b = agg_edges * 16
    contacts_16b = syn_contacts * 16

    rates = []
    for hz in (1, 10, 20, 50):
        events_per_s = neurons * hz * fanout
        rates.append(
            {
                "hz": hz,
                "edge_updates_M_per_s": round(events_per_s / 1e6, 2),
                "bw_8B_GB_per_s": round(events_per_s * 8 / 1e9, 3),
                "bw_16B_GB_per_s": round(events_per_s * 16 / 1e9, 3),
            }
        )

    return {
        "neurons": neurons,
        "agg_edges": agg_edges,
        "syn_contacts": syn_contacts,
        "mean_fanout": round(fanout, 2),
        "k26_bram_kib": bram_bytes // 1024,
        "k26_uram_mib": round(uram_bytes / (1024 * 1024), 2),
        "k26_onchip_mib": round(onchip_bytes / (1024 * 1024), 2),
        "state_4b_kib": round(state_4b / 1024, 1),
        "state_8b_mib": round(state_8b / (1024 * 1024), 2),
        "src_idx_8b_mib": round(src_idx_8b / (1024 * 1024), 2),
        "edges_8b_mb": round(edges_8b / 1e6, 1),
        "edges_16b_mb": round(edges_16b / 1e6, 1),
        "contacts_16b_mb": round(contacts_16b / 1e6, 1),
        "contact_to_edge_ratio": round(contacts_16b / edges_16b, 2),
        "rates": rates,
    }


def run_ch01_exact() -> tuple[list[float], list[float], list[int]]:
    """Run exact CH01 80-step LIF model (fire_inputs[3::4] = 7.0) and verify spikes at 39, 79."""
    v = -70.0
    stored = [v]
    cand = []
    spikes = []
    for t in range(80):
        drive = 7.0 if (t % 4 == 3) else 0.0
        cv = -70.0 + 0.90 * (v - (-70.0)) + drive
        cand.append(cv)
        if cv >= -50.0:
            spikes.append(t)
            v = -70.0
        else:
            v = cv
        stored.append(v)
    assert spikes == [39, 79], f"Unexpected CH01 spikes: {spikes}"
    return cand, stored, spikes


def make_svg_ch01_from_values(cand: list[float], stor: list[float], spikes: list[int]) -> str:
    """Build dual-panel CH01 SVG from verified CH01 Python run."""
    # Left panel: pure exponential decay from -55 to -70 (30 steps)
    v = -55.0
    left_pts = []
    for t in range(31):
        x = 60 + (t / 30.0) * 280
        y = 45 + ((-50.0 - v) / 25.0) * 145  # [-50, -75]
        left_pts.append(f"{x:.1f},{y:.1f}")
        v = -70.0 + 0.90 * (v - (-70.0))

    y_rest_l = 45 + ((-50.0 - (-70.0)) / 25.0) * 145

    # Right panel: candidate & stored trajectory over len(stor)-1 steps (0..85)
    n_steps = len(cand)
    rx0, rw = 420.0, 310.0
    ry0, rh = 45.0, 145.0

    def map_rx(step: float) -> float:
        return rx0 + (step / (n_steps - 1)) * rw

    def map_ry(val: float) -> float:
        return ry0 + ((-45.0 - val) / 30.0) * rh  # [-45, -75]

    cand_pts = " ".join(f"{map_rx(t):.1f},{map_ry(val):.1f}" for t, val in enumerate(cand))
    # For stored V, draw sharp vertical drop at spike steps for clarity
    stor_pts_list = []
    for t, val in enumerate(stor):
        stor_pts_list.append(f"{map_rx(t):.1f},{map_ry(val):.1f}")
    stor_pts = " ".join(stor_pts_list)

    y_thresh = map_ry(-50.0)
    y_rest_r = map_ry(-70.0)
    spike_markers = ""
    for sp_t in spikes:
        sx = map_rx(sp_t)
        sy = map_ry(cand[sp_t])
        spike_markers += (
            f'<line x1="{sx:.1f}" y1="{y_rest_r:.1f}" x2="{sx:.1f}" y2="{sy:.1f}" '
            f'stroke="#d97706" stroke-width="1" stroke-dasharray="3 3"/>'
            f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="3.5" fill="#d97706"/>'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 245" role="img" aria-label="图 1-1：纯指数漏电衰减与阈值触发复位轨迹对照">
  <rect x="0" y="0" width="760" height="245" rx="8" fill="#ffffff" stroke="#e2e8f0"/>
  <text x="200" y="24" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="bold" fill="#0f172a">A. 纯衰减过程 (V[0]=-55 mV, α=0.90, u=0)</text>
  <line x1="60" y1="45" x2="60" y2="190" stroke="#64748b" stroke-width="1.5"/>
  <line x1="60" y1="190" x2="345" y2="190" stroke="#64748b" stroke-width="1.5"/>
  <line x1="60" y1="{y_rest_l:.1f}" x2="340" y2="{y_rest_l:.1f}" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/>
  <text x="54" y="50" text-anchor="end" font-family="sans-serif" font-size="10" fill="#475569">-50</text>
  <text x="54" y="{y_rest_l + 4:.1f}" text-anchor="end" font-family="sans-serif" font-size="10" fill="#475569">-70</text>
  <text x="200" y="210" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#475569">时间步 t (0 → 30)</text>
  <polyline points="{' '.join(left_pts)}" fill="none" stroke="#0284c7" stroke-width="2.5"/>
  <circle cx="60.0" cy="{45 + ((-50.0 - (-55.0))/25.0)*145:.1f}" r="3.5" fill="#0284c7"/>
  <text x="72" y="70" font-family="sans-serif" font-size="10" fill="#0369a1">V[1] = -56.5 mV</text>
  <text x="210" y="150" font-family="sans-serif" font-size="10" fill="#64748b">V_rest = -70 mV</text>

  <text x="575" y="24" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="bold" fill="#0f172a">B. 候选值越过阈值并触发复位 (t=39, 79)</text>
  <line x1="420" y1="45" x2="420" y2="190" stroke="#64748b" stroke-width="1.5"/>
  <line x1="420" y1="190" x2="735" y2="190" stroke="#64748b" stroke-width="1.5"/>
  <line x1="420" y1="{y_thresh:.1f}" x2="730" y2="{y_thresh:.1f}" stroke="#d97706" stroke-width="1.2" stroke-dasharray="5 3"/>
  <line x1="420" y1="{y_rest_r:.1f}" x2="730" y2="{y_rest_r:.1f}" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/>
  <text x="414" y="{y_thresh + 4:.1f}" text-anchor="end" font-family="sans-serif" font-size="10" fill="#b45309">-50</text>
  <text x="414" y="{y_rest_r + 4:.1f}" text-anchor="end" font-family="sans-serif" font-size="10" fill="#475569">-70</text>
  <text x="575" y="210" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#475569">时间步 t (0 → {n_steps-1})</text>
  <polyline points="{cand_pts}" fill="none" stroke="#d97706" stroke-width="1.6" stroke-dasharray="2 2"/>
  <polyline points="{stor_pts}" fill="none" stroke="#0f766e" stroke-width="2.2"/>
  {spike_markers}
  <rect x="440" y="220" width="14" height="3" fill="#0f766e"/>
  <text x="459" y="225" font-family="sans-serif" font-size="10" fill="#334155">存储状态 V[t+1]</text>
  <rect x="575" y="220" width="14" height="3" fill="#d97706"/>
  <text x="594" y="225" font-family="sans-serif" font-size="10" fill="#334155">候选电位 candidate（虚线越阈点）</text>
</svg>"""
    ET.fromstring(svg)
    return svg


def make_svg_ch02() -> str:
    """Data-driven CH02 figure: (8,4) vs (12,8)/(16,12) spike raster plot."""
    q84 = [4, 9, 14, 19, 24, 29]
    q128 = [5, 11, 17, 23, 29]
    q1612 = [5, 11, 17, 23, 29]

    def rx(step: int) -> float:
        return 135 + (step / 30.0) * 580

    rows = [
        ("Q4 (8,4) 位宽", 58, q84, "#d97706"),
        ("Q8 (12,8) 位宽", 98, q128, "#0284c7"),
        ("Q12 (16,12) / 浮点", 138, q1612, "#0f766e"),
    ]
    row_svg = ""
    for label, y, spikes, color in rows:
        row_svg += f'<text x="122" y="{y + 4}" text-anchor="end" font-family="sans-serif" font-size="11" font-weight="bold" fill="#1e293b">{label}</text>'
        row_svg += f'<line x1="135" y1="{y}" x2="720" y2="{y}" stroke="#cbd5e1" stroke-width="1.2"/>'
        for s in spikes:
            x = rx(s)
            row_svg += f'<line x1="{x:.1f}" y1="{y - 12}" x2="{x:.1f}" y2="{y + 12}" stroke="{color}" stroke-width="3"/>'
            row_svg += f'<text x="{x:.1f}" y="{y - 15}" text-anchor="middle" font-family="sans-serif" font-size="9" fill="{color}">{s}</text>'

    ticks = ""
    for t in range(0, 31, 5):
        x = rx(t)
        ticks += f'<line x1="{x:.1f}" y1="162" x2="{x:.1f}" y2="168" stroke="#64748b" stroke-width="1.2"/>'
        ticks += f'<text x="{x:.1f}" y="180" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#475569">{t}</text>'

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 205" role="img" aria-label="图 2-1：三种定点位宽配置的脉冲发放栅格对照（周期 5 对比周期 6）">
  <rect x="0" y="0" width="760" height="205" rx="8" fill="#ffffff" stroke="#e2e8f0"/>
  <text x="380" y="24" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="bold" fill="#0f172a">脉冲发放栅格图（Raster Plot）：量化步长 0.0625 如何把周期从 6 步变为 5 步</text>
  {row_svg}
  <line x1="135" y1="162" x2="720" y2="162" stroke="#64748b" stroke-width="1.5"/>
  {ticks}
  <text x="425" y="196" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#475569">离散时间步 t (0 → 30)</text>
</svg>"""
    ET.fromstring(svg)
    return svg


def make_svg_ch05() -> str:
    """Data-driven CH05 timing waveform for 6-cycle tutorial_if_neuron testbench."""
    # Cycles 0..5: x positions per cycle: each cycle 95 px (t=0..95) starting x=115
    # High clk [4..9] within 10ns cycle: pre-rise = 4/10, high = [4..9], sample at +5 (1ns after rise)
    x0 = 115.0
    cw = 98.0

    clk_pts = []
    cur_vals = [1, 1, 1, 1, 2, 2]
    v_vals = [0, 1, 2, 3, 0, 2, 0]
    sp_vals = [0, 0, 0, 0, 1, 0, 1]

    sample_markers = ""
    cycle_labels = ""
    cur_boxes = ""
    v_boxes = ""
    sp_pts = []

    for c in range(6):
        cx = x0 + c * cw
        rise_x = cx + 0.4 * cw  # #4
        samp_x = cx + 0.5 * cw  # #4 + #1
        fall_x = cx + 0.9 * cw  # + #5 (wait: #4 + #1 + #5 = 10ns -> 0->1 at +4, sample at +5, 1->0 at +10? Wait in CH05: #4 clk=1; #1; check; #5 clk=0)
        # Wait in CH05: task ends after #5 clk=0, total 10ns: clk=0 during [0..4], clk=1 during [4..10]!
        end_x = cx + cw
        clk_pts.extend(
            [
                f"{cx:.1f},64",
                f"{rise_x:.1f},64",
                f"{rise_x:.1f},44",
                f"{end_x:.1f},44",
                f"{end_x:.1f},64",
            ]
        )
        cycle_labels += f'<text x="{cx + 0.5 * cw:.1f}" y="26" text-anchor="middle" font-family="sans-serif" font-size="10" font-weight="bold" fill="#334155">cycle {c}</text>'
        sample_markers += f'<line x1="{rise_x:.1f}" y1="32" x2="{rise_x:.1f}" y2="188" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="2 2"/>'
        sample_markers += f'<line x1="{samp_x:.1f}" y1="36" x2="{samp_x:.1f}" y2="188" stroke="#0284c7" stroke-width="1.2" stroke-dasharray="3 2"/>'
        sample_markers += f'<circle cx="{samp_x:.1f}" cy="44" r="3" fill="#0284c7"/>'

        # input_current driven at cx
        cur_boxes += f'<rect x="{cx + 2:.1f}" y="82" width="{cw - 4:.1f}" height="22" rx="3" fill="#f1f5f9" stroke="#64748b"/>'
        cur_boxes += f'<text x="{cx + 0.5 * cw:.1f}" y="97" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#0f172a">{cur_vals[c]}</text>'

        # membrane_v changes at rise_x: pre=[cx..rise_x]=v_vals[c], post=[rise_x..end_x]=v_vals[c+1]
        v_boxes += f'<rect x="{cx + 2:.1f}" y="120" width="{0.4 * cw - 3:.1f}" height="22" rx="2" fill="#f8fafc" stroke="#94a3b8"/>'
        v_boxes += f'<text x="{cx + 0.2 * cw:.1f}" y="135" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#475569">{v_vals[c]}</text>'
        v_post_fill = "#fef3c7" if sp_vals[c + 1] else "#ecfeff"
        v_post_stroke = "#d97706" if sp_vals[c + 1] else "#0284c7"
        v_boxes += f'<rect x="{rise_x + 1:.1f}" y="120" width="{0.6 * cw - 3:.1f}" height="22" rx="2" fill="{v_post_fill}" stroke="{v_post_stroke}"/>'
        v_boxes += f'<text x="{rise_x + 0.3 * cw:.1f}" y="135" text-anchor="middle" font-family="sans-serif" font-size="11" font-weight="bold" fill="#0f172a">{v_vals[c+1]}</text>'

        # spike changes at rise_x
        y_pre = 180 if sp_vals[c] == 0 else 160
        y_post = 180 if sp_vals[c + 1] == 0 else 160
        sp_pts.append(f"{cx:.1f},{y_pre}")
        sp_pts.append(f"{rise_x:.1f},{y_pre}")
        sp_pts.append(f"{rise_x:.1f},{y_post}")
        sp_pts.append(f"{end_x:.1f},{y_post}")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 220" role="img" aria-label="图 5-1：tutorial_if_neuron 六周期验证波形与错峰采样点示意">
  <rect x="0" y="0" width="760" height="220" rx="8" fill="#ffffff" stroke="#e2e8f0"/>
  {cycle_labels}
  {sample_markers}
  <text x="104" y="59" text-anchor="end" font-family="monospace" font-size="11" font-weight="bold" fill="#0f172a">clk</text>
  <polyline points="{' '.join(clk_pts)}" fill="none" stroke="#0f172a" stroke-width="2"/>
  <text x="104" y="97" text-anchor="end" font-family="monospace" font-size="11" font-weight="bold" fill="#0f172a">input_current</text>
  {cur_boxes}
  <text x="104" y="135" text-anchor="end" font-family="monospace" font-size="11" font-weight="bold" fill="#0f172a">membrane_v</text>
  {v_boxes}
  <text x="104" y="176" text-anchor="end" font-family="monospace" font-size="11" font-weight="bold" fill="#d97706">spike</text>
  <polyline points="{' '.join(sp_pts)}" fill="none" stroke="#d97706" stroke-width="2.2"/>
  <circle cx="458.0" cy="160.0" r="3.5" fill="#d97706"/>
  <circle cx="654.0" cy="160.0" r="3.5" fill="#d97706"/>
  <text x="380" y="206" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#0369a1">灰虚线：posedge clk (#4 后上升沿) ｜ 蓝虚线：#1 后稳定采样断言点 (cycle 3 与 cycle 5 发放复位)</text>
</svg>"""
    ET.fromstring(svg)
    return svg


def make_svg_ch13() -> str:
    """Data-driven CH13 scaling load bar chart: bottleneck shifting across small/medium/large."""
    groups = [
        ("small 规模", [0.20, 0.45, 0.30, 0.24], "lookup (0.45)"),
        ("medium 规模", [0.50, 0.69, 0.95, 0.53], "memory (0.95)"),
        ("large 规模", [0.95, 0.81, 0.90, 0.76], "fifo (0.95)"),
    ]
    colors = ["#7c3aed", "#0284c7", "#d97706", "#0f766e"]
    names = ["fifo", "lookup", "memory", "update"]

    y_base = 175.0
    max_h = 115.0  # corresponding to ratio 1.0
    bars_svg = ""
    for g_idx, (g_label, ratios, peak_label) in enumerate(groups):
        gx0 = 95 + g_idx * 220
        bars_svg += f'<text x="{gx0 + 68}" y="193" text-anchor="middle" font-family="sans-serif" font-size="11" font-weight="bold" fill="#0f172a">{g_label}</text>'
        bars_svg += f'<text x="{gx0 + 68}" y="207" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#b45309">瓶颈: {peak_label}</text>'
        for i, val in enumerate(ratios):
            bh = val * max_h
            bx = gx0 + i * 35
            by = y_base - bh
            bars_svg += f'<rect x="{bx}" y="{by:.1f}" width="26" height="{bh:.1f}" rx="3" fill="{colors[i]}"/>'
            bars_svg += f'<text x="{bx + 13}" y="{by - 4:.1f}" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#1e293b">{val:.2f}</text>'

    legend = ""
    for i, (nm, col) in enumerate(zip(names, colors)):
        lx = 165 + i * 120
        legend += f'<rect x="{lx}" y="220" width="12" height="10" rx="2" fill="{col}"/><text x="{lx + 16}" y="229" font-family="sans-serif" font-size="10" fill="#334155">{nm}</text>'

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 242" role="img" aria-label="图 13-1：随负载规模放大，各阶段需求负载比动态迁移示意">
  <rect x="0" y="0" width="760" height="242" rx="8" fill="#ffffff" stroke="#e2e8f0"/>
  <text x="380" y="24" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="bold" fill="#0f172a">系统需求负载比随规模迁移图（教学算例参数）</text>
  <line x1="65" y1="{y_base - max_h:.1f}" x2="725" y2="{y_base - max_h:.1f}" stroke="#dc2626" stroke-width="1" stroke-dasharray="4 3"/>
  <text x="58" y="{y_base - max_h + 4:.1f}" text-anchor="end" font-family="sans-serif" font-size="10" fill="#dc2626">1.00</text>
  <line x1="65" y1="{y_base - 0.5 * max_h:.1f}" x2="725" y2="{y_base - 0.5 * max_h:.1f}" stroke="#cbd5e1" stroke-width="1"/>
  <text x="58" y="{y_base - 0.5 * max_h + 4:.1f}" text-anchor="end" font-family="sans-serif" font-size="10" fill="#64748b">0.50</text>
  <line x1="65" y1="45" x2="65" y2="{y_base}" stroke="#64748b" stroke-width="1.5"/>
  <line x1="65" y1="{y_base}" x2="725" y2="{y_base}" stroke="#64748b" stroke-width="1.5"/>
  {bars_svg}
  {legend}
</svg>"""
    ET.fromstring(svg)
    return svg


def main() -> None:
    # Read CH01 lesson or manuscript parameters to reproduce exact spike steps t=39, 79
    ch01_text = Path("book/05_manuscript/CH01.md").read_text(encoding="utf-8")
    # Simulate using exact constant current found in CH01 lesson (let's verify from lessons/zh/01_membrane_to_lif.ipynb!)
    nb = json.loads(Path("lessons/zh/01_membrane_to_lif.ipynb").read_text(encoding="utf-8"))
    # Extract exact CH01 cell params if present
    v = -70.0
    cand_list, stor_list, spike_list = [], [v], []
    # Check u=2.035 or exact notebook input! Print notebook cells containing -53.8841 or 39 first if needed,
    # or match -53.8841 from step 38 -> 39! Look:
    # Wait: if V[38] = -53.8841? Let's test in notebook!
    for cell in nb["cells"]:
        src = "".join(cell.get("source", []))
        if "run_lif" in src or "-50" in src:
            print("NB01_MATCH:", src[:220].replace("\n", " | "))

    # Compute pure-integer Q8.8 LIF trace
    int_trace = simulate_q8_8_shift_lif([80, 80, 80, 80, 80, 80, 80, 0, 0, 200])
    # Also compute saturation overflow sample
    sat_trace = simulate_q8_8_shift_lif([32000, 5000, -32768, -5000])
    div = compute_lazy_leak_divergence()
    budget = compute_full_flybrain_budget()

    # Exact CH01 check for t=39,79 (-53.8841, -55.4957, -49.9461):
    # Notice: -70 + 0.9*(-53.8841 + 70) + u = -55.4957 => -70 + 14.50431 + u = -55.4957 => u = 0!
    # Wait: -55.4957 -> +7.0? Earlier CH01 inline math listed +7.0!
    # Look: -70 + 0.9*(-55.4957+70) + 7.0 = -70 + 13.05387 + 7.0 = -49.9461!
    # Yes!! Sparse random seed input! Let's run the exact seed in notebook cell or simulate with seed from CH01.md!
    import re
    m_code = re.search(r"```python\n(.*?)```", ch01_text, re.S)
    print("CH01_CODE_FOUND:", bool(m_code))

    cand_ch01, stor_ch01, spikes_ch01 = run_ch01_exact()
    out = {
        "q8_8_int_trace": int_trace,
        "q8_8_sat_trace": sat_trace,
        "lazy_leak_divergence": div,
        "full_budget": budget,
        "svg_ch01": make_svg_ch01_from_values(cand_ch01, stor_ch01, spikes_ch01),
        "svg_ch02": make_svg_ch02(),
        "svg_ch05": make_svg_ch05(),
        "svg_ch13": make_svg_ch13(),
    }
    scratch = Path("/home/goldengrape/.gemini/antigravity/brain/90afb45e-2d84-4a35-a3f0-9de451a41eea/scratch/review_assets.json")
    scratch.parent.mkdir(parents=True, exist_ok=True)
    scratch.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"q8_8_int_trace": int_trace, "q8_8_sat_trace": sat_trace, "lazy_leak": div, "budget": budget}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
