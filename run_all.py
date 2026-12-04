"""Run the eight omega_stability_tests*.py scripts in order and print one table.

The scripts themselves are unchanged; this file only calls them.

    python run_all.py                  # default parameters, scratch output dir
    python run_all.py --quick          # reduced parameters (seconds)
    python run_all.py --applications   # also run the three scripts in applications/
    python run_all.py --report out.md  # also write the table as Markdown

By default nothing under outputs/ is written: each script receives
--output-dir checks/_run/<name>, which is git-ignored. The committed files in
outputs/ stay the reference. For each script the table shows the exit code, the
runtime, key numbers read from the fresh summary.txt, and how many lines of
that summary differ from the committed reference summary.

See MAP.md for what each script is about and checks/run_report.md for a
recorded run.
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent


@dataclass(frozen=True)
class Script:
    key: str
    path: str
    title: str
    reference_dir: str
    quick_args: tuple[str, ...] = ()
    # (label, regex with one capture group) evaluated on the fresh summary.txt
    key_numbers: tuple[tuple[str, str], ...] = field(default_factory=tuple)


SCRIPTS: tuple[Script, ...] = (
    Script(
        "test1", "omega_stability_tests.py", "Tower residue sweep", "outputs/omega_stability",
        ("--z-points", "50", "--c-points", "50", "--delta-points", "21"),
        (
            ("c at min |omega|", r"c\* candidate \(min \|omega\|\): c=([0-9.]+)"),
            ("min |omega|", r"c\* candidate \(min \|omega\|\): c=[0-9.]+, omega=([0-9.e+-]+)"),
            ("sign flips", r"sign flips in d\|omega\|/dc: (\d+)"),
            ("max abs error direct vs stable", r"max abs error=([0-9.e+-]+)"),
        ),
    ),
    Script(
        "test2", "omega_stability_tests2.py", "Digit-chain null model", "outputs/omega_stability2",
        ("--random-samples", "50"),
        (
            ("T(299792458) base 10", r"T\(299792458\) produced (\d+)"),
            ("operator match", r"match=(\w+)"),
            ("unique terminal labels", r"unique terminal labels across tested bases: (\d+)"),
            ("base 8 P(same label)", r"base 8: P\(same terminal label\)=([0-9.]+)"),
        ),
    ),
    Script(
        "test3", "omega_stability_tests3.py", "Blind spot at x=8, Recaman vs null walk", "outputs/omega_stability3",
        ("--x-points", "60", "--base-sweep-points", "80", "--random-trials", "200"),
        (
            ("omega3(2, 8)", r"base 2: omega3\(8\)=([0-9.e+-]+)"),
            ("Recaman first hit of 8", r"Recaman first hits 8 at index (\d+)"),
            ("random hit rate", r"random-hit rate within the first \d+ terms: ([0-9.]+)"),
            ("percentile base pi", r"base pi: Recaman mean.*percentile=([0-9.]+)"),
        ),
    ),
    Script(
        "test4", "omega_stability_tests4.py", "Digit-state entropy metrics", "outputs/omega_stability4",
        (),
        (
            ("score balanced_12", r"balanced_12 \(122121212\): score=([0-9.]+)"),
            ("score mixed_2357", r"mixed_2357 \(233732252\): score=([0-9.]+)"),
            ("score repunit", r"repunit \(111111111\): score=([0-9.]+)"),
        ),
    ),
    Script(
        "test5", "omega_stability_tests5.py", "Positional-layer stability, 250 dps", "outputs/omega_stability5",
        ("--sample-count", "60", "--mp-dps", "60"),
        (
            ("median ratio", r"stability threshold \(median .*\): ([0-9.e+-]+)"),
            ("Benford AUC", r"first_digit_benford_prob: best_auc=([0-9.]+)"),
            ("Benford accuracy", r"first_digit_benford_prob: best_auc=[0-9.]+, best_threshold_accuracy=([0-9.]+)"),
        ),
    ),
    Script(
        "test6", "omega_stability_tests6.py", "Obstruction spectrum, bases 10/5/2", "outputs/omega_stability6",
        ("--sample-count", "40", "--mp-dps", "60", "--recaman-terms", "32"),
        (
            ("disagreement rate", r"prime-signature disagreement rate: ([0-9.]+)"),
            ("late-prime rate", r"late-prime-obstruction rate: ([0-9.]+)"),
            ("Recaman signature changes", r"Recaman: disagreement rate [0-9.]+, signature changes (\d+)"),
            ("random-walk signature changes", r"matched random walk: disagreement rate [0-9.]+, signature changes (\d+)"),
        ),
    ),
    Script(
        "test7", "omega_stability_tests7.py", "Obstruction spectrum, bases 10/7/5/3/2", "outputs/omega_stability7",
        ("--sample-count", "40", "--mp-dps", "60", "--recaman-terms", "32"),
        (
            ("peak disagreement rate", r"peak-signature disagreement rate: ([0-9.]+)"),
            ("first-break disagreement rate", r"first-break-signature disagreement rate: ([0-9.]+)"),
            ("light_speed first-break score", r"light_speed \(299792458\):.*first-break score ([0-9.]+)"),
            ("Recaman first-break changes", r"Recaman: analyzed.*first-break changes (\d+)"),
        ),
    ),
    Script(
        "test8", "omega_stability_tests8.py", "Modularity checklist for digit reversal", "outputs/omega_stability8",
        ("--shuffle-samples", "100", "--nearby-window", "500", "--out-of-sample-samples", "50"),
        (
            ("bases checked", r"Bases checked: ([0-9, ]+)\."),
            ("light_speed shuffle percentile b10", r"light_speed@b10: shuffle percentile=([0-9.]+)"),
            ("light_speed nearby percentile b10", r"light_speed@b10: nearby percentile=([0-9.]+)"),
        ),
    ),
)

APPLICATIONS: tuple[Script, ...] = (
    Script(
        "app1", "applications/heavy_tailed_ml_optimization.py", "Gradient descent in L2 vs raw x",
        "applications/outputs/heavy_tailed_ml_optimization", (),
        (
            ("raw final loss", r"Raw gradient descent: \d+ steps, final loss=([0-9.e+-]+)"),
            ("L2 final loss", r"L2-coordinate descent: \d+ steps, final loss=([0-9.e+-]+)"),
        ),
    ),
    Script(
        "app2", "applications/pathological_root_finding.py", "Newton in L2 vs raw x",
        "applications/outputs/pathological_root_finding", (),
        (
            ("raw iterations", r"Raw x-space Newton: (\d+) iterations"),
            ("L2 iterations", r"L2-space Newton: (\d+) iterations"),
            ("L2 final |f|", r"L2-space Newton: \d+ iterations, final \|f\|=([0-9.e+-]+)"),
        ),
    ),
    Script(
        "app3", "applications/shadow_thresholds.py", "Log-level jump score on Recaman and Collatz(27)",
        "applications/outputs/shadow_thresholds", (),
        (
            ("top Recaman index", r"Top Recaman anomalies\n- index=(\d+)"),
            ("top Collatz index", r"Top Collatz anomalies\n- index=(\d+)"),
        ),
    ),
)


@dataclass
class Result:
    script: Script
    command: str
    returncode: int
    seconds: float
    numbers: list[tuple[str, str]]
    reference_diff: str
    output_dir: Path
    stderr_tail: str = ""


def _normalise(text: str, *paths: str) -> list[str]:
    """Drop CR and the output-directory line so two summaries can be compared."""
    lines = []
    for line in text.replace("\r", "").splitlines():
        if line.startswith("Saved outputs to"):
            continue
        for path in paths:
            line = line.replace(path, "<OUT>")
        lines.append(line.rstrip())
    return lines


def compare_with_reference(fresh: Path, reference: Path) -> str:
    if not fresh.exists():
        return "no fresh summary"
    if not reference.exists():
        return "no reference summary"
    new = _normalise(fresh.read_text(encoding="utf-8"), str(fresh.parent), fresh.parent.as_posix())
    old = _normalise(
        reference.read_text(encoding="utf-8"),
        str(reference.parent.relative_to(ROOT)),
        reference.parent.relative_to(ROOT).as_posix(),
        str(reference.parent.relative_to(ROOT)).replace("/", "\\"),
    )
    if len(new) != len(old):
        return f"line count {len(old)} -> {len(new)}"
    differing = sum(1 for a, b in zip(old, new) if a != b)
    return "identical" if differing == 0 else f"{differing} of {len(old)} lines differ"


def _mtime_ns(path: Path) -> int | None:
    try:
        return path.stat().st_mtime_ns
    except OSError:
        return None


def run_script(script: Script, out_root: Path, quick: bool, timeout: float) -> Result:
    # The child runs with cwd=ROOT, so a relative output root has to be made
    # absolute here (relative to the caller's directory) for parent and child
    # to mean the same place.
    out_root = Path(out_root).resolve()
    output_dir = out_root / script.key
    summary_path = output_dir / "summary.txt"
    # A summary left by an earlier run must not be reported as this run's.
    # Nothing is deleted: the file counts as fresh only if this invocation
    # created it or rewrote it.
    mtime_before = _mtime_ns(summary_path)
    wall_started_ns = time.time_ns()
    command = [sys.executable, script.path, "--output-dir", str(output_dir)]
    if quick:
        command += list(script.quick_args)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", MPLBACKEND="Agg")
    started = time.perf_counter()
    try:
        completed = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, text=True, timeout=timeout)
        returncode, stderr = completed.returncode, completed.stderr
    except subprocess.TimeoutExpired:
        returncode, stderr = 124, f"timed out after {timeout:.0f}s"
    seconds = time.perf_counter() - started

    mtime_after = _mtime_ns(summary_path)
    summary_is_fresh = mtime_after is not None and (
        mtime_before is None or mtime_after != mtime_before or mtime_after >= wall_started_ns
    )
    summary = summary_path.read_text(encoding="utf-8") if summary_is_fresh else ""
    numbers = []
    for label, pattern in script.key_numbers:
        match = re.search(pattern, summary)
        numbers.append((label, match.group(1) if match else "n/a"))
    shown = " ".join(command[1:]).replace(str(out_root), out_root.as_posix())
    return Result(
        script=script,
        command="python " + shown,
        returncode=returncode,
        seconds=seconds,
        numbers=numbers,
        reference_diff=(
            compare_with_reference(summary_path, ROOT / script.reference_dir / "summary.txt")
            if summary_is_fresh
            else "no fresh summary"
        ),
        output_dir=output_dir,
        stderr_tail="\n".join(stderr.strip().splitlines()[-5:]),
    )


def markdown_table(results: list[Result], quick: bool) -> str:
    rows = [
        "| Script | Topic | Exit | Seconds | Key numbers | Fresh summary vs committed summary |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for result in results:
        numbers = "; ".join(f"{label} = {value}" for label, value in result.numbers).replace("|", "\\|")
        rows.append(
            f"| `{result.script.path}` | {result.script.title} | {result.returncode} | "
            f"{result.seconds:.1f} | {numbers} | {result.reference_diff} |"
        )
    if quick:
        rows.append("")
        rows.append("Reduced parameters were used, so differences from the committed summaries are expected.")
    return "\n".join(rows)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the omega stability scripts in order and summarise them.")
    parser.add_argument("--quick", action="store_true", help="reduced sample counts and precision")
    parser.add_argument("--applications", action="store_true", help="also run the three scripts in applications/")
    parser.add_argument("--only", nargs="+", default=None, help="keys to run, e.g. test1 test7 app2")
    parser.add_argument("--output-root", type=Path, default=ROOT / "checks" / "_run", help="scratch directory for fresh outputs")
    parser.add_argument("--report", type=Path, default=None, help="also write the table to this Markdown file")
    parser.add_argument("--timeout", type=float, default=600.0, help="seconds allowed per script")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    selected = list(SCRIPTS) + (list(APPLICATIONS) if args.applications else [])
    if args.only:
        known = {script.key: script for script in SCRIPTS + APPLICATIONS}
        unknown = [key for key in args.only if key not in known]
        if unknown:
            raise SystemExit(f"unknown keys: {', '.join(unknown)}; known: {', '.join(known)}")
        selected = [known[key] for key in args.only]

    args.output_root = args.output_root.resolve()
    results = []
    for script in selected:
        print(f"[run_all] {script.path} ...", flush=True)
        result = run_script(script, args.output_root, args.quick, args.timeout)
        print(f"[run_all]   exit {result.returncode} in {result.seconds:.1f}s", flush=True)
        if result.returncode != 0 and result.stderr_tail:
            print(result.stderr_tail, flush=True)
        results.append(result)

    table = markdown_table(results, args.quick)
    print()
    print(table)
    print()
    print(f"Fresh outputs: {args.output_root}")
    if args.report is not None:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(table + "\n", encoding="utf-8")
        print(f"Table written to {args.report}")
    return 0 if all(result.returncode == 0 for result in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
