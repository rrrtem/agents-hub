#!/usr/bin/env python3
"""
System Audit Script — full macOS system health report.

Collects: RAM, swap, CPU load, disk usage, top processes, network I/O,
thermal state, uptime, and battery (if laptop).

Usage:
    python3 system_audit.py              # full audit
    python3 system_audit.py --section memory   # only memory
    python3 system_audit.py --section cpu
    python3 system_audit.py --section disk
    python3 system_audit.py --section processes
    python3 system_audit.py --section network
    python3 system_audit.py --section all      # same as no flag
    python3 system_audit.py --json             # machine-readable JSON output
"""

import subprocess
import sys
import json
import re
import argparse
import platform
from datetime import datetime


# ── Helpers ──────────────────────────────────────────────────────────────────

def run(cmd, timeout=10):
    """Run a shell command and return stdout, or empty string on failure."""
    try:
        r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=timeout)
        return r.stdout.strip()
    except Exception:
        return ""


def human_bytes(n):
    """Convert bytes to human-readable string."""
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if abs(n) < 1024:
            return f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} PB"


def bar(fraction, width=30):
    """ASCII progress bar."""
    filled = int(fraction * width)
    return f"[{'█' * filled}{'░' * (width - filled)}] {fraction * 100:.1f}%"


def header(title):
    print(f"\n{'═' * 60}")
    print(f"  {title}")
    print(f"{'═' * 60}")


# ── System Info ──────────────────────────────────────────────────────────────

def collect_system_info():
    info = {}
    info["hostname"] = run("hostname")
    info["os"] = f"macOS {platform.mac_ver()[0]}"
    info["kernel"] = run("uname -r")
    info["arch"] = platform.machine()
    info["uptime"] = run("uptime | sed 's/.*up //' | sed 's/,.*//'").strip()
    info["datetime"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cpu_brand = run("sysctl -n machdep.cpu.brand_string")
    cores_phys = run("sysctl -n hw.physicalcpu")
    cores_log = run("sysctl -n hw.logicalcpu")
    info["cpu_model"] = cpu_brand
    info["cores_physical"] = cores_phys
    info["cores_logical"] = cores_log
    return info


def print_system_info(info):
    header("SYSTEM INFO")
    print(f"  Host:     {info['hostname']}")
    print(f"  OS:       {info['os']}  kernel {info['kernel']}  ({info['arch']})")
    print(f"  CPU:      {info['cpu_model']}")
    print(f"  Cores:    {info['cores_physical']} physical / {info['cores_logical']} logical")
    print(f"  Uptime:   {info['uptime']}")
    print(f"  Date:     {info['datetime']}")


# ── Memory ───────────────────────────────────────────────────────────────────

def collect_memory():
    data = {}
    # Total physical RAM
    total_bytes = int(run("sysctl -n hw.memsize") or "0")
    data["total_bytes"] = total_bytes

    # vm_stat gives page counts
    vm = run("vm_stat")
    page_size = 16384  # default on Apple Silicon
    m = re.search(r"page size of (\d+) bytes", vm)
    if m:
        page_size = int(m.group(1))

    def pages(label):
        m = re.search(rf'{label}\s*:\s*(\d+)', vm)
        return int(m.group(1)) * page_size if m else 0

    free = pages("Pages free")
    active = pages("Pages active")
    inactive = pages("Pages inactive")
    speculative = pages("Pages speculative")
    wired = pages("Pages wired down")
    compressed = pages("Pages occupied by compressor")
    purgeable = pages("Pages purgeable")

    used = active + wired + compressed
    cached = inactive + purgeable + speculative
    available = free + cached

    data["used_bytes"] = used
    data["free_bytes"] = free
    data["cached_bytes"] = cached
    data["available_bytes"] = available
    data["wired_bytes"] = wired
    data["compressed_bytes"] = compressed
    data["active_bytes"] = active
    data["inactive_bytes"] = inactive
    data["app_memory_bytes"] = active + compressed  # approximate "App Memory"

    # Swap
    swap_out = run("sysctl -n vm.swapusage")
    swap_total = swap_used = swap_free = 0
    if swap_out:
        mt = re.search(r"total\s*=\s*([\d.]+)M", swap_out)
        mu = re.search(r"used\s*=\s*([\d.]+)M", swap_out)
        mf = re.search(r"free\s*=\s*([\d.]+)M", swap_out)
        if mt: swap_total = float(mt.group(1)) * 1024 * 1024
        if mu: swap_used = float(mu.group(1)) * 1024 * 1024
        if mf: swap_free = float(mf.group(1)) * 1024 * 1024
    data["swap_total"] = swap_total
    data["swap_used"] = swap_used
    data["swap_free"] = swap_free

    # Memory pressure
    pressure = run("sysctl -n kern.memorystatus_vm_pressure_level")
    levels = {"1": "NORMAL", "2": "WARNING", "4": "CRITICAL"}
    data["pressure"] = levels.get(pressure, f"level={pressure}" if pressure else "unknown")

    return data


def print_memory(data):
    header("MEMORY (RAM)")
    total = data["total_bytes"]
    used = data["used_bytes"]
    frac = used / total if total else 0

    print(f"  Total:        {human_bytes(total)}")
    print(f"  Used:         {human_bytes(used)}  {bar(frac)}")
    print(f"  Available:    {human_bytes(data['available_bytes'])}")
    print(f"  ──────────────────────────────────────")
    print(f"  Active:       {human_bytes(data['active_bytes'])}")
    print(f"  Wired:        {human_bytes(data['wired_bytes'])}")
    print(f"  Compressed:   {human_bytes(data['compressed_bytes'])}")
    print(f"  Cached:       {human_bytes(data['cached_bytes'])}")
    print(f"  Free:         {human_bytes(data['free_bytes'])}")
    print(f"  App Memory:   {human_bytes(data['app_memory_bytes'])}")
    print(f"  Pressure:     {data['pressure']}")

    swap_total = data["swap_total"]
    swap_used = data["swap_used"]
    if swap_total > 0:
        sfrac = swap_used / swap_total if swap_total else 0
        print(f"\n  Swap total:   {human_bytes(swap_total)}")
        print(f"  Swap used:    {human_bytes(swap_used)}  {bar(sfrac)}")
    else:
        print(f"\n  Swap:         not in use")


# ── CPU ──────────────────────────────────────────────────────────────────────

def collect_cpu():
    data = {}
    # Load averages
    load_raw = run("sysctl -n vm.loadavg")
    m = re.findall(r"[\d.]+", load_raw)
    if len(m) >= 3:
        data["load_1m"] = float(m[0])
        data["load_5m"] = float(m[1])
        data["load_15m"] = float(m[2])

    cores = int(run("sysctl -n hw.logicalcpu") or "1")
    data["logical_cores"] = cores

    # CPU usage from top (snapshot)
    top_out = run("top -l 1 -n 0 -s 0")
    cpu_match = re.search(r"CPU usage:\s*([\d.]+)% user,\s*([\d.]+)% sys,\s*([\d.]+)% idle", top_out)
    if cpu_match:
        data["user_pct"] = float(cpu_match.group(1))
        data["sys_pct"] = float(cpu_match.group(2))
        data["idle_pct"] = float(cpu_match.group(3))
        data["total_pct"] = data["user_pct"] + data["sys_pct"]
    return data


def print_cpu(data):
    header("CPU LOAD")
    cores = data.get("logical_cores", 1)
    if "total_pct" in data:
        total = data["total_pct"]
        frac = min(total / 100, 1.0)
        print(f"  Usage:       {total:.1f}%  {bar(frac)}")
        print(f"    User:      {data['user_pct']:.1f}%")
        print(f"    System:    {data['sys_pct']:.1f}%")
        print(f"    Idle:      {data['idle_pct']:.1f}%")

    if "load_1m" in data:
        l1 = data["load_1m"]
        l5 = data["load_5m"]
        l15 = data["load_15m"]
        load_frac = min(l1 / cores, 1.0)
        print(f"\n  Load avg:    {l1:.2f} / {l5:.2f} / {l15:.2f}  (1m / 5m / 15m)")
        print(f"  Load/core:   {l1/cores:.2f}  {bar(load_frac)}")
        if l1 > cores:
            print(f"  ⚠  Load exceeds core count — system may feel sluggish")


# ── Disk ─────────────────────────────────────────────────────────────────────

def collect_disk():
    disks = []
    # macOS df -H format: Filesystem Size Used Avail Capacity iused ifree %iused Mounted on
    df_out = run("df -Hl 2>/dev/null")
    for line in df_out.splitlines()[1:]:
        if not line.strip():
            continue
        parts = line.split()
        if len(parts) < 9 or not parts[0].startswith("/dev/"):
            continue
        device = parts[0]
        size_str = parts[1]
        used_str = parts[2]
        avail_str = parts[3]
        cap_str = parts[4].rstrip("%")
        # Mount point is everything after the 8th column (index 8+)
        mount = " ".join(parts[8:])
        try:
            pct = int(cap_str)
        except ValueError:
            pct = 0
        disks.append({
            "device": device,
            "size": size_str,
            "used": used_str,
            "available": avail_str,
            "use_pct": pct,
            "mount": mount,
        })
    return disks


def print_disk(disks):
    header("DISK USAGE")
    if not disks:
        print("  No disk information available")
        return
    fmt = "  {:<26} {:>6} {:>6} {:>6}  {}"
    print(fmt.format("MOUNT", "SIZE", "USED", "AVAIL", ""))
    print(f"  {'─' * 56}")
    for d in disks:
        b = bar(d["use_pct"] / 100, 20)
        mount_short = d["mount"] if len(d["mount"]) <= 26 else "..." + d["mount"][-23:]
        print(fmt.format(mount_short, d["size"], d["used"], d["available"], b))
        if d["use_pct"] >= 90:
            print(f"  ⚠  {d['mount']} is {d['use_pct']}% full!")


# ── Processes ────────────────────────────────────────────────────────────────

def collect_top_processes(n=10):
    data = {"by_cpu": [], "by_mem": []}

    # Top by CPU
    ps_cpu = run(f"ps -eo pid,pcpu,pmem,rss,comm -r | head -n {n + 1}")
    for line in ps_cpu.splitlines()[1:]:
        parts = line.split(None, 4)
        if len(parts) >= 5:
            data["by_cpu"].append({
                "pid": parts[0],
                "cpu_pct": parts[1],
                "mem_pct": parts[2],
                "rss_kb": parts[3],
                "command": parts[4].split("/")[-1][:30],
            })

    # Top by memory
    ps_mem = run(f"ps -eo pid,pcpu,pmem,rss,comm -m | head -n {n + 1}")
    for line in ps_mem.splitlines()[1:]:
        parts = line.split(None, 4)
        if len(parts) >= 5:
            rss = int(parts[3]) * 1024  # KB to bytes
            data["by_mem"].append({
                "pid": parts[0],
                "cpu_pct": parts[1],
                "mem_pct": parts[2],
                "rss": human_bytes(rss),
                "command": parts[4].split("/")[-1][:30],
            })
    return data


def print_processes(data):
    header("TOP PROCESSES BY CPU")
    fmt = "  {:<8} {:>6} {:>6}  {}"
    print(fmt.format("PID", "CPU%", "MEM%", "COMMAND"))
    print(f"  {'─' * 50}")
    for p in data["by_cpu"]:
        print(fmt.format(p["pid"], p["cpu_pct"], p["mem_pct"], p["command"]))

    header("TOP PROCESSES BY MEMORY")
    fmt2 = "  {:<8} {:>8} {:>6}  {}"
    print(fmt2.format("PID", "RSS", "MEM%", "COMMAND"))
    print(f"  {'─' * 50}")
    for p in data["by_mem"]:
        print(fmt2.format(p["pid"], p["rss"], p["mem_pct"], p["command"]))


# ── Network ──────────────────────────────────────────────────────────────────

def collect_network():
    data = {"interfaces": []}
    # Active interfaces with traffic
    netstat = run("netstat -ib 2>/dev/null")
    seen = set()
    for line in netstat.splitlines()[1:]:
        parts = line.split()
        if len(parts) >= 7 and parts[0] not in seen:
            name = parts[0]
            # Skip loopback and link-layer duplicates
            if name.startswith("lo") or name.startswith("gif") or name.startswith("stf"):
                continue
            try:
                ibytes = int(parts[6])
                obytes = int(parts[9]) if len(parts) > 9 else 0
            except (ValueError, IndexError):
                continue
            if ibytes > 0 or obytes > 0:
                seen.add(name)
                data["interfaces"].append({
                    "name": name,
                    "in_bytes": ibytes,
                    "out_bytes": obytes,
                })

    # Active connections count
    conns = run("netstat -an 2>/dev/null | grep ESTABLISHED | wc -l").strip()
    data["established_connections"] = int(conns) if conns.isdigit() else 0

    listen = run("netstat -an 2>/dev/null | grep LISTEN | wc -l").strip()
    data["listening_ports"] = int(listen) if listen.isdigit() else 0

    return data


def print_network(data):
    header("NETWORK")
    print(f"  Active connections:  {data['established_connections']}")
    print(f"  Listening ports:     {data['listening_ports']}")

    if data["interfaces"]:
        print(f"\n  {'INTERFACE':<10} {'IN':>12} {'OUT':>12}")
        print(f"  {'─' * 36}")
        for iface in data["interfaces"]:
            print(f"  {iface['name']:<10} {human_bytes(iface['in_bytes']):>12} {human_bytes(iface['out_bytes']):>12}")


# ── Thermal / Battery ────────────────────────────────────────────────────────

def collect_thermal():
    data = {}
    # Thermal pressure (macOS 12+)
    tp = run("sysctl -n kern.thermalpressurelevel 2>/dev/null")
    if tp:
        levels = {"0": "NOMINAL", "1": "MODERATE", "2": "HEAVY", "3": "TRAPPING", "4": "SLEEPING"}
        data["thermal_pressure"] = levels.get(tp, f"level={tp}")

    # Battery (if available)
    pmset = run("pmset -g batt 2>/dev/null")
    if pmset and "InternalBattery" in pmset:
        m = re.search(r"(\d+)%", pmset)
        if m:
            data["battery_pct"] = int(m.group(1))
        if "charging" in pmset.lower():
            data["battery_state"] = "charging"
        elif "discharging" in pmset.lower() or "Battery Power" in pmset:
            data["battery_state"] = "discharging"
        else:
            data["battery_state"] = "AC Power"
    return data


def print_thermal(data):
    header("THERMAL & POWER")
    if "thermal_pressure" in data:
        tp = data["thermal_pressure"]
        warn = "  ⚠  Throttling likely!" if tp not in ("NOMINAL",) else ""
        print(f"  Thermal:     {tp}{warn}")
    else:
        print(f"  Thermal:     data not available")

    if "battery_pct" in data:
        pct = data["battery_pct"]
        print(f"  Battery:     {pct}%  {bar(pct / 100)}  ({data.get('battery_state', '')})")
    else:
        print(f"  Battery:     not present (desktop)")


# ── Main ─────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="macOS System Audit")
    parser.add_argument("--section", default="all",
                        choices=["all", "memory", "cpu", "disk", "processes", "network", "thermal"],
                        help="Section to display")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--top-n", type=int, default=10, help="Number of top processes (default: 10)")
    args = parser.parse_args()

    sections = args.section
    show_all = sections == "all"

    # Collect data
    all_data = {}

    if show_all or sections == "memory":
        all_data["memory"] = collect_memory()
    if show_all or sections == "cpu":
        all_data["cpu"] = collect_cpu()
    if show_all or sections == "disk":
        all_data["disk"] = collect_disk()
    if show_all or sections == "processes":
        all_data["processes"] = collect_top_processes(args.top_n)
    if show_all or sections == "network":
        all_data["network"] = collect_network()
    if show_all:
        all_data["system"] = collect_system_info()
        all_data["thermal"] = collect_thermal()

    # JSON output
    if args.json:
        print(json.dumps(all_data, indent=2, default=str))
        return

    # Pretty-print
    print(f"\n{'╔' + '═' * 58 + '╗'}")
    print(f"{'║'}{'SYSTEM AUDIT REPORT':^58}{'║'}")
    print(f"{'╚' + '═' * 58 + '╝'}")

    if show_all:
        print_system_info(all_data["system"])
    if show_all or sections == "memory":
        print_memory(all_data["memory"])
    if show_all or sections == "cpu":
        print_cpu(all_data["cpu"])
    if show_all or sections == "disk":
        print_disk(all_data["disk"])
    if show_all or sections == "processes":
        print_processes(all_data["processes"])
    if show_all or sections == "network":
        print_network(all_data["network"])
    if show_all:
        print_thermal(all_data["thermal"])

    print(f"\n{'─' * 60}")
    print(f"  Report generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()


if __name__ == "__main__":
    main()
