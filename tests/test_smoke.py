"""Fast smoke tests for the eight omega_stability_tests*.py scripts.

Two kinds of check, both quick:

1. Import each script and evaluate a few of its functions on the named
   examples the repository uses (299792458, 122121212, 233732252, 111111111).
   The expected values are the ones the scripts print and that
   outputs/*/summary.txt records.
2. Run each script end to end with reduced parameters into a temporary
   directory and confirm it exits with code 0 and writes summary.txt.

Nothing under outputs/ is written. Run with:  python -m pytest tests -q
"""
from __future__ import annotations

import importlib
import math
import os
import subprocess
import sys
from pathlib import Path

import pytest

# The repository tracks some __pycache__ files; keep imports from rewriting them.
sys.dont_write_bytecode = True
os.environ.setdefault("MPLBACKEND", "Agg")

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

LIGHT_SPEED = "299792458"
BALANCED_12 = "122121212"
MIXED_2357 = "233732252"
REPUNIT = "111111111"


def load(name: str):
    return importlib.import_module(name)


# --- 1. function-level checks -------------------------------------------------

def test_test1_tower_and_residue():
    t1 = load("omega_stability_tests")
    assert t1.phi(1.0) == 2.0
    assert t1.tower3(2.0, 1.0) == 16.0  # 2^(2^(2^1))
    stable = t1.residue(1.5, 1.0)
    direct = t1.residue_direct(1.5, 1.0)
    assert math.isfinite(stable) and stable > 0.0
    assert abs(stable - direct) < 1e-9


def test_test2_placeholder_operator_and_digits():
    t2 = load("omega_stability_tests2")
    digits = t2.int_to_digits(int(LIGHT_SPEED), 10)
    assert t2.digits_to_str(digits) == LIGHT_SPEED
    assert t2.digits_to_int(digits, 10) == int(LIGHT_SPEED)
    # Value printed by the script for the placeholder rule (cyclic adjacent sum mod base).
    assert t2.digits_to_str(t2.T(digits, 10)) == "186616930"
    assert t2.prime_factorization(int(LIGHT_SPEED)) == [(2, 1), (7, 1), (73, 1), (293339, 1)]
    assert t2.p_adic_valuation(int(MIXED_2357), 2) == 2


def test_test3_blind_spot_and_recaman():
    t3 = load("omega_stability_tests3")
    assert t3.depth_residual(2.0, 8.0, 3.0) == 0.0
    assert t3.depth_residual(math.sqrt(2.0), 8.0, 3.0) == pytest.approx(3.0)
    assert t3.depth_residual(math.e, 8.0, 3.0) == pytest.approx(-0.9205585, abs=1e-6)
    sequence = t3.recaman_sequence(64)
    assert sequence[:10] == [0, 1, 3, 6, 2, 7, 13, 20, 12, 21]
    assert t3.first_hit_index(sequence, 8) == 16


def test_test4_entropy_scores():
    t4 = load("omega_stability_tests4")
    score = lambda text: t4.residue_robustness_score(t4.parse_digit_string(text, 10))
    assert score(REPUNIT) == 0.0
    assert score(BALANCED_12) == pytest.approx(0.991076, abs=1e-6)
    assert score(MIXED_2357) == pytest.approx(0.876358, abs=1e-6)


def test_test5_features():
    t5 = load("omega_stability_tests5")
    assert t5.first_digit_benford_probability(2) == pytest.approx(0.17609125905568124)
    assert t5.positional_value(t5.parse_digits(LIGHT_SPEED), 10) == int(LIGHT_SPEED)
    assert t5.digit_entropy(t5.parse_digits(REPUNIT)) == pytest.approx(0.0)


@pytest.mark.parametrize("module_name", ["omega_stability_tests6", "omega_stability_tests7"])
def test_test6_test7_legal_digits(module_name):
    module = load(module_name)
    # "legal digits" lines printed by Tests 6 and 7 for the light-speed seed.
    assert module.canonicalize_coefficients(LIGHT_SPEED, 10) == LIGHT_SPEED
    assert module.canonicalize_coefficients(LIGHT_SPEED, 5) == "410343013"
    assert module.canonicalize_coefficients(LIGHT_SPEED, 2) == "101001100010"
    assert module.recaman_sequence(8) == [0, 1, 3, 6, 2, 7, 13, 20]


def test_test7_extra_bases():
    t7 = load("omega_stability_tests7")
    assert t7.canonicalize_coefficients(LIGHT_SPEED, 7) == "333122461"
    assert t7.canonicalize_coefficients(LIGHT_SPEED, 3) == "2010111012"


def test_test8_reversal_identities():
    t8 = load("omega_stability_tests8")
    assert t8.normalize_coefficients(LIGHT_SPEED, 2)[0] == "101001100010"
    assert t8.invalid_positions(LIGHT_SPEED, 10) == []
    assert len(t8.invalid_positions(LIGHT_SPEED, 2)) == 9
    for base in (10, 11, 12):
        value = t8.coefficient_value(LIGHT_SPEED, base)
        reverse = t8.coefficient_value(LIGHT_SPEED[::-1], base)
        # Reversal preserves the residue mod b-1; mod b+1 it carries the sign (-1)^(m-1).
        assert (reverse - value) % (base - 1) == 0
        sign = (-1) ** (len(LIGHT_SPEED) - 1)
        assert (reverse - sign * value) % (base + 1) == 0
    assert t8.coefficient_value(LIGHT_SPEED[::-1], 10) - t8.coefficient_value(LIGHT_SPEED, 10) == 554505534


# --- 2. end-to-end runs with reduced parameters -------------------------------

QUICK_RUNS = [
    ("omega_stability_tests.py", ["--z-points", "50", "--c-points", "50", "--delta-points", "21"]),
    ("omega_stability_tests2.py", ["--random-samples", "50"]),
    ("omega_stability_tests3.py", ["--x-points", "60", "--base-sweep-points", "80", "--random-trials", "200"]),
    ("omega_stability_tests4.py", []),
    ("omega_stability_tests5.py", ["--sample-count", "60", "--mp-dps", "60"]),
    ("omega_stability_tests6.py", ["--sample-count", "40", "--mp-dps", "60", "--recaman-terms", "32"]),
    ("omega_stability_tests7.py", ["--sample-count", "40", "--mp-dps", "60", "--recaman-terms", "32"]),
    ("omega_stability_tests8.py", ["--shuffle-samples", "100", "--nearby-window", "500", "--out-of-sample-samples", "50"]),
]


@pytest.mark.parametrize("script,extra", QUICK_RUNS, ids=[name for name, _ in QUICK_RUNS])
def test_script_runs_end_to_end(script, extra, tmp_path):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", MPLBACKEND="Agg")
    completed = subprocess.run(
        [sys.executable, str(ROOT / script), "--output-dir", str(tmp_path), *extra],
        cwd=ROOT, env=env, capture_output=True, text=True, timeout=120,
    )
    assert completed.returncode == 0, completed.stderr[-2000:]
    summary = tmp_path / "summary.txt"
    assert summary.exists() and summary.stat().st_size > 0


def test_run_all_lists_the_eight_scripts():
    run_all = load("run_all")
    paths = [script.path for script in run_all.SCRIPTS]
    assert paths == [name for name, _ in QUICK_RUNS]
    assert all((ROOT / path).exists() for path in paths)
