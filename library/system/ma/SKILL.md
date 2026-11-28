---
name: ma
description: "Full macOS system health audit: RAM, CPU, disk, swap, top processes, network, thermal state, and battery. Use when user asks to check system load, memory usage, performance, system health, resource consumption, or wants to diagnose slowness, high memory/CPU usage. Triggers: '/ma', 'system audit', 'check memory', 'check CPU', 'system load', 'performance report', 'what is eating my RAM', 'аудит системы', 'проверь нагрузку', 'проверь память', 'что жрёт память', 'нагрузка'."
---

# System Audit (`/ma`)

Run the audit script at `~/.claude/skills/ma/scripts/system_audit.py`.

## Quick Start

```bash
python3 ~/.claude/skills/ma/scripts/system_audit.py
```

## Sections

Use `--section` to audit one area:

| Flag         | What it shows                                      |
| ------------ | -------------------------------------------------- |
| `memory`     | RAM, swap, memory pressure, active/wired/compressed |
| `cpu`        | CPU usage %, load averages, per-core load           |
| `disk`       | Mounted volumes, usage bars, >90% warnings          |
| `processes`  | Top 10 by CPU and top 10 by RSS memory              |
| `network`    | Interface traffic, active connections, listening ports |
| `thermal`    | Thermal throttle level, battery state               |
| `all`        | Everything above + system info (default)            |

```bash
python3 ~/.claude/skills/ma/scripts/system_audit.py --section memory
python3 ~/.claude/skills/ma/scripts/system_audit.py --section cpu
```

## Options

- `--json` — machine-readable JSON output
- `--top-n N` — number of top processes to show (default: 10)

## Interpreting Results

### Memory Pressure

| Level    | Meaning                                                    |
| -------- | ---------------------------------------------------------- |
| NORMAL   | Plenty of RAM available                                    |
| WARNING  | System is compressing memory, may slow down                |
| CRITICAL | Heavy swapping, significant performance impact             |

When pressure is WARNING or CRITICAL, show top memory consumers (`--section processes`) and suggest which processes to close.

### CPU Load/Core

- `Load/core < 0.7` — comfortable
- `Load/core 0.7–1.0` — busy but okay
- `Load/core > 1.0` — overloaded, tasks are queuing

### Disk Warnings

Warns when volume >90% full. DMG mounts (Volumes/*) at 90%+ are normal — focus on `/` and `/System/Volumes/Data`.

## Workflow

1. Run full audit first
2. If memory pressure WARNING/CRITICAL → drill into `--section processes --top-n 20`
3. If CPU load/core > 1.0 → check processes by CPU
4. Summarize findings with actionable recommendations
