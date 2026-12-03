"""Run pytest and preserve the terminal, JUnit and pytest-html results."""

import argparse
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
BASE = Path(os.getenv("ARTIFACTS_DIR", ROOT / "artifacts")).resolve()


def run(targets, folder, workers=0, html_name="report"):
    folder.mkdir(parents=True, exist_ok=True)
    command = [
        sys.executable, "-m", "pytest", "-v", "--color=no",
        f"--html={folder / (html_name + '.html')}", "--self-contained-html",
        f"--junitxml={folder / 'pytest.xml'}", "-o", "junit_logging=all",
        *targets,
    ]
    if workers:
        command.extend(["-n", str(workers)])
    print(f"{folder.name}: {' '.join(targets)}", flush=True)
    environment = dict(os.environ, ARTIFACTS_DIR=str(folder))
    with (folder / "pytest.log").open("w", encoding="utf-8") as log:
        result = subprocess.run(
            command, cwd=ROOT, env=environment, stdout=log,
            stderr=subprocess.STDOUT, check=False,
        )
    print(f"{folder.name}: exit {result.returncode}", flush=True)
    return result.returncode


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=0)
    parser.add_argument("--experiments", action="store_true")
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--start", type=int)
    args = parser.parse_args()
    if args.experiments:
        statuses = [
            run(["experiments/test_lab02_delays.py"], BASE / "lab02-delays"),
            run(["experiments/test_lab09_screenshot.py"],
                BASE / "lab09-failure"),
        ]
        return 0 if statuses == [1, 1] else 1
    previous = [
        int(path.name[4:]) for path in BASE.glob("run-*")
        if path.is_dir() and path.name[4:].isdigit()
    ]
    start = args.start
    if start is None:
        start = max(previous, default=0) + 1
    result = 0
    for index in range(start, start + args.runs):
        status = run(["tests"], BASE / f"run-{index:02}", args.workers)
        if status:
            result = status
    return result


if __name__ == "__main__":
    raise SystemExit(main())
