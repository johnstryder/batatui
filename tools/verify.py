"""Reproduce the widget, layout, terminal and external package checks."""
from pathlib import Path
import random
import subprocess
import sys

from reference import ORACLE, ROOT, EXAMPLES, build


def run(*command):
    subprocess.run(command, cwd=ROOT, check=True)


def python(script, *args):
    run(sys.executable, ROOT / "tools" / script, *args)


def verify():
    if len(sys.argv) > 1 or not ORACLE.exists() or not EXAMPLES.exists():
        build(Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.home() / "ratatui")
    run("blood", "check")
    run("blood", "test", "--engine", "native")
    run("blood", "build")
    run("sh", "tools/consumer_test.sh")
    python("terminal_test.py")
    python("layout_cases.py")
    sizes = [
        "1x1", "10x5", "12x12", "16x10", "20x7", "22x12", "25x8", "29x9",
        "32x8", "40x12", "47x19", "51x18", "64x20", "71x21", "79x23", "80x24",
        "81x25", "98x28", "100x30", "120x40", "121x39", "132x42", "160x50",
    ]
    rng = random.Random(42)
    sizes.extend(f"{rng.randint(5,180)}x{rng.randint(5,60)}" for _ in range(50))
    python("compare.py", *(arg for size in sizes for arg in ("--size", size)))
    dynamic = ["list", "table", "tabs", "scrollbar", "collapsed-borders", "line-gauge", "logo", "sparkline"]
    states = ["1,2", "2,1", "3,2", "4,1", "9,2", "23,2"]
    for state in states:
        python("compare.py", *dynamic, "--state", state, "--size", "80x24",
               "--size", "42x8", "--size", "57x15")
    count = len(sizes)*17 + len(dynamic)*len(states)*3
    print(f"All {count} widget frames matched Ratatui v0.30.2")


if __name__ == "__main__":
    verify()
