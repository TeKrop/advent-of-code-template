"""Benchmark days with hyperfine and write the timings in the README.

Usage: python bench.py [DAY]   (all existing days when DAY is omitted)
"""

import importlib
import json
import platform
import re
import shlex
import shutil
import statistics
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).parent
README = ROOT / "README.md"
WARMUP = 3
NOTE = re.compile(r"(<!-- bench-note -->).*?(<!-- /bench-note -->)", re.DOTALL)


def solve(day: int) -> None:
    from scripts.utils import DataType

    module = importlib.import_module(f"days.day{day:02d}.main")
    module.PuzzleSolver(day=day, data_type=DataType.INPUT).solve()


def cpu_model() -> str:
    cpuinfo = Path("/proc/cpuinfo")
    if cpuinfo.exists():
        for line in cpuinfo.read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    return platform.processor() or platform.machine()


def format_time(result: dict[str, Any]) -> str:
    # hyperfine 2.x exports raw measurements, 1.x exports a "times" list
    if "measurements" in result:
        times = [m["time_wall_clock"]["value"] for m in result["measurements"]]
    else:
        times = result["times"]
    mean, stddev = statistics.mean(times), statistics.stdev(times)
    if mean >= 1:
        return f"{mean:.2f} s ± {stddev:.2f}"
    return f"{mean * 1000:.1f} ms ± {stddev * 1000:.1f}"


def update_readme(timings: dict[int, str]) -> None:
    lines = README.read_text().splitlines()
    for i, line in enumerate(lines):
        # Progress rows look like "| Day 3  | ⭐ | ⭐ | <time> |"
        if (match := re.match(r"\| Day (\d+)\s*\|", line)) and (
            day := int(match[1])
        ) in timings:
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            cells[3:] = [timings[day]]
            lines[i] = "| " + " | ".join(cells) + " |"
    text = "\n".join(lines) + "\n"
    note = (
        f"Benchmarked on {cpu_model()}, Python {platform.python_version()}, "
        f"`hyperfine --warmup {WARMUP}` on `input.txt`. "
        "Times include interpreter startup."
    )
    README.write_text(NOTE.sub(lambda m: f"{m[1]}\n{note}\n{m[2]}", text))


def main() -> None:
    args = sys.argv[1:]
    if args[:1] == ["--solve"]:
        solve(int(args[1]))
        return
    if shutil.which("hyperfine") is None:
        sys.exit(
            "hyperfine not found, install it: https://github.com/sharkdp/hyperfine"
        )

    if args:
        days = [int(args[0])]
    else:
        days = sorted(int(p.name[3:]) for p in (ROOT / "days").glob("day*/"))
    if not days:
        sys.exit("No day to benchmark.")

    with tempfile.TemporaryDirectory() as tmp:
        export = Path(tmp) / "hyperfine.json"
        command = ["hyperfine", "--warmup", str(WARMUP), "--export-json", str(export)]
        for day in days:
            solver = f"{shlex.quote(sys.executable)} {ROOT / 'bench.py'} --solve {day}"
            command += ["--command-name", f"day{day:02d}", solver]
        subprocess.run(command, check=True)
        results = json.loads(export.read_text())["results"]

    update_readme(
        {day: format_time(result) for day, result in zip(days, results, strict=True)}
    )


if __name__ == "__main__":
    main()
