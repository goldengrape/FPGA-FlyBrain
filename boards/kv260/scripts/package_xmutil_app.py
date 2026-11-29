#!/usr/bin/env python3
"""Package a KV260 Vivado .bit bitstream into an Ubuntu 24.04 xmutil DFX app."""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

APP_NAME_RE = re.compile(r"^[a-z0-9][a-z0-9_-]*$")
DEFAULT_VIVADO_BOOTGEN = Path("/tools/Xilinx/2026.1/Vivado/bin/bootgen")


def parse_afi_config(raw: str) -> str:
    """Parse comma-separated reg:val pairs into DTS config-afi tuples."""
    entries: list[str] = []
    for item in raw.split(","):
        token = item.strip()
        if not token:
            continue
        if ":" not in token:
            raise ValueError(f"invalid --afi-config entry {token!r}; expected reg:val")
        reg_s, val_s = token.split(":", 1)
        reg = int(reg_s.strip(), 0)
        val = int(val_s.strip(), 0)
        val_fmt = hex(val) if val >= 10 else str(val)
        entries.append(f"<{reg} {val_fmt}>")
    if not entries:
        raise ValueError("--afi-config must contain at least one reg:val pair")
    return ", ".join(entries)


def resolve_bootgen(explicit: str | None) -> Path | None:
    if explicit:
        path = Path(explicit)
        return path if path.is_file() else None
    found = shutil.which("bootgen")
    if found:
        return Path(found)
    xilinx_vivado = os.environ.get("XILINX_VIVADO")
    if xilinx_vivado:
        cand = Path(xilinx_vivado) / "bin" / "bootgen"
        if cand.is_file():
            return cand
    if DEFAULT_VIVADO_BOOTGEN.is_file():
        return DEFAULT_VIVADO_BOOTGEN
    return None


def resolve_dtc(explicit: str | None) -> Path | None:
    if explicit:
        path = Path(explicit)
        return path if path.is_file() else None
    found = shutil.which("dtc")
    return Path(found) if found else None


def render_shell_json() -> str:
    return '{\n    "shell_type" : "XRT_FLAT",\n    "num_slots": "1"\n}\n'


def render_dtsi(app_name: str, pl0_rate_hz: int, afi_tuples: str) -> str:
    return f"""/dts-v1/;
/plugin/;

/ {{
\tfragment@0 {{
\t\ttarget = <&fpga_full>;
\t\t__overlay__ {{
\t\t\tfirmware-name = "{app_name}.bit.bin";
\t\t\tresets = <&zynqmp_reset 116>, <&zynqmp_reset 117>, <&zynqmp_reset 118>, <&zynqmp_reset 119>;
\t\t}};
\t}};

\tfragment@1 {{
\t\ttarget = <&amba>;
\t\t__overlay__ {{
\t\t\tafi0: afi0 {{
\t\t\t\tcompatible = "xlnx,afi-fpga";
\t\t\t\tconfig-afi = {afi_tuples};
\t\t\t}};
\t\t\tclocking0: clocking0 {{
\t\t\t\t#clock-cells = <0>;
\t\t\t\tassigned-clock-rates = <{pl0_rate_hz}>;
\t\t\t\tassigned-clocks = <&zynqmp_clk 71>;
\t\t\t\tclock-output-names = "fabric_clk";
\t\t\t\tclocks = <&zynqmp_clk 71>;
\t\t\t\tcompatible = "xlnx,fclk";
\t\t\t}};
\t\t}};
\t}};
}};
"""


def render_bif(bit_path: Path) -> str:
    return f"all:\n{{\n  {bit_path}\n}}\n"


def render_installer(app_name: str) -> str:
    return f"""#!/usr/bin/env bash
set -euo pipefail

APP_NAME="{app_name}"
SCRIPT_DIR="$(cd "$(dirname "${{BASH_SOURCE[0]}}")" && pwd)"
FW_DIR="/lib/firmware/xilinx/${{APP_NAME}}"

if [ "${{EUID:-$(id -u)}}" -ne 0 ]; then
  SUDO="sudo"
else
  SUDO=""
fi

if [ ! -f "${{SCRIPT_DIR}}/${{APP_NAME}}.dtbo" ]; then
  dtc -@ -I dts -O dtb -o "${{SCRIPT_DIR}}/${{APP_NAME}}.dtbo" "${{SCRIPT_DIR}}/${{APP_NAME}}.dtsi"
fi

$SUDO mkdir -p "${{FW_DIR}}"
$SUDO cp "${{SCRIPT_DIR}}/shell.json" "${{SCRIPT_DIR}}/${{APP_NAME}}.bit.bin" "${{SCRIPT_DIR}}/${{APP_NAME}}.dtbo" "${{FW_DIR}}/"

$SUDO xmutil unloadapp || true
if ! $SUDO xmutil listapps | grep -qw "${{APP_NAME}}"; then
  $SUDO systemctl restart dfx-mgr.service
  sleep 2
  $SUDO xmutil unloadapp || true
fi

$SUDO xmutil loadapp "${{APP_NAME}}"
echo "FPGA_STATE=$(cat /sys/class/fpga_manager/fpga0/state)"
echo "PL0_EN_CNT=$($SUDO cat /sys/kernel/debug/clk/pl0_ref/clk_enable_count 2>/dev/null || echo UNKNOWN)"
echo "PL0_RATE=$($SUDO cat /sys/kernel/debug/clk/pl0_ref/clk_rate 2>/dev/null || echo UNKNOWN)"
echo "AFI0=$(ls -d /sys/bus/platform/drivers/*afi*/axi:afi* 2>/dev/null | head -n 1 || echo MISSING)"
echo "TAINTED=$(cat /proc/sys/kernel/tainted)"
echo "STATUS=PASS"
"""


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Package a KV260 Vivado .bit file into an Ubuntu 24.04 xmutil DFX app.",
    )
    parser.add_argument("--app-name", required=True, help="Target xmutil app name (e.g. flybrain-lab10)")
    parser.add_argument("--bit", required=True, type=Path, help="Input Vivado .bit bitstream path")
    parser.add_argument("--out-dir", required=True, type=Path, help="Output package directory")
    parser.add_argument("--bootgen", default=None, help="Optional explicit path to Xilinx bootgen")
    parser.add_argument("--dtc", default=None, help="Optional explicit path to device-tree compiler dtc")
    parser.add_argument(
        "--require-dtc",
        action="store_true",
        help="Fail instead of deferring .dtbo compilation if dtc is unavailable on this host",
    )
    parser.add_argument("--pl0-rate-hz", type=int, default=99999999, help="Requested pl0_ref rate in Hz")
    parser.add_argument(
        "--afi-config",
        default="4:0,5:0,14:0x200",
        help="Comma-separated AFI reg:val pairs (default: 4:0,5:0,14:0x200)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Emit shell.json, .dtsi, .bif, and install_on_kv260.sh without invoking bootgen/dtc",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_arg_parser().parse_args(argv)
    if not APP_NAME_RE.match(args.app_name):
        print(f"ERROR=INVALID_APP_NAME ({args.app_name!r})", file=sys.stderr)
        return 2
    if args.pl0_rate_hz <= 0:
        print(f"ERROR=INVALID_PL0_RATE ({args.pl0_rate_hz})", file=sys.stderr)
        return 2
    try:
        afi_tuples = parse_afi_config(args.afi_config)
    except ValueError as exc:
        print(f"ERROR=INVALID_AFI_CONFIG ({exc})", file=sys.stderr)
        return 2

    bit_resolved = args.bit.resolve()
    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    shell_path = out_dir / "shell.json"
    dtsi_path = out_dir / f"{args.app_name}.dtsi"
    bif_path = out_dir / f"{args.app_name}.bif"
    installer_path = out_dir / "install_on_kv260.sh"
    bit_bin_path = out_dir / f"{args.app_name}.bit.bin"
    dtbo_path = out_dir / f"{args.app_name}.dtbo"

    shell_path.write_text(render_shell_json(), encoding="utf-8")
    dtsi_path.write_text(render_dtsi(args.app_name, args.pl0_rate_hz, afi_tuples), encoding="utf-8")
    bif_path.write_text(render_bif(bit_resolved), encoding="utf-8")
    installer_path.write_text(render_installer(args.app_name), encoding="utf-8")
    installer_path.chmod(0o755)

    if args.dry_run:
        bit_bin_status = "DRY_RUN_SKIPPED"
        dtc_status = "DRY_RUN_SKIPPED"
    else:
        if not bit_resolved.is_file():
            print(f"ERROR=BITSTREAM_NOT_FOUND ({bit_resolved})", file=sys.stderr)
            return 3
        bootgen = resolve_bootgen(args.bootgen)
        if bootgen is None:
            print("ERROR=BOOTGEN_NOT_FOUND", file=sys.stderr)
            return 4

        with tempfile.TemporaryDirectory(prefix="kv260-bootgen-") as tmp_dir_str:
            tmp_dir = Path(tmp_dir_str)
            staged_bit = tmp_dir / f"{args.app_name}.bit"
            staged_bif = tmp_dir / f"{args.app_name}.bif"
            shutil.copy2(bit_resolved, staged_bit)
            staged_bif.write_text(render_bif(staged_bit), encoding="utf-8")
            proc = subprocess.run(
                [str(bootgen), "-image", str(staged_bif), "-arch", "zynqmp", "-process_bitstream", "bin", "-w"],
                cwd=tmp_dir,
                text=True,
                capture_output=True,
                check=False,
            )
            generated_bin = tmp_dir / f"{args.app_name}.bit.bin"
            if proc.returncode != 0 or not generated_bin.is_file():
                print(proc.stdout, file=sys.stderr)
                print(proc.stderr, file=sys.stderr)
                print("ERROR=BOOTGEN_FAILED", file=sys.stderr)
                return 5
            shutil.copy2(generated_bin, bit_bin_path)
        bit_bin_status = f"GENERATED ({bit_bin_path})"

        dtc = resolve_dtc(args.dtc)
        if dtc is None:
            if args.require_dtc:
                print("ERROR=DTC_NOT_FOUND", file=sys.stderr)
                return 6
            dtc_status = "DEFERRED_TO_RUNTIME_HOST"
        else:
            proc = subprocess.run(
                [str(dtc), "-@", "-I", "dts", "-O", "dtb", "-o", str(dtbo_path), str(dtsi_path)],
                text=True,
                capture_output=True,
                check=False,
            )
            if proc.returncode != 0 or not dtbo_path.is_file():
                print(proc.stdout, file=sys.stderr)
                print(proc.stderr, file=sys.stderr)
                print("ERROR=DTC_FAILED", file=sys.stderr)
                return 7
            dtc_status = f"GENERATED ({dtbo_path})"

    print(f"APP_NAME={args.app_name}")
    print(f"OUT_DIR={out_dir}")
    print(f"BIT_BIN_STATUS={bit_bin_status}")
    print(f"DTC_STATUS={dtc_status}")
    print("STATUS=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
