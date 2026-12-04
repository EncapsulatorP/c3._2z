# Handoff — pilot-steward

Branch `agents/pilot-steward`, base `main` at `7e8fb57` (same commit as `dev` and `qa` when the work started), target `dev`. Add-only: one section appended to `README.md`; every other change is a new file.

## Delivered

| File | What it is |
| --- | --- |
| `MAP.md` | module map: every script, output folder, write-up, page and asset; question, inputs, outputs, what it backs, status in the repository's wording; mermaid diagram |
| `checks/run_report.md` | recorded full run of the eight tests and three applications with numbers next to `results.md` |
| `run_all.py` | one command for the eight scripts (`--applications`, `--quick`, `--only`, `--report`); writes to `checks/_run/` only |
| `tests/test_smoke.py` | 18 pytest checks, about 12 s |
| `requirements.txt` | numpy 2.4.6, matplotlib 3.11.2, mpmath 1.4.1, pytest 9.2.0 (Python 3.11) |
| `.gitignore` | new `__pycache__`, `.pytest_cache`, `checks/_run/` |
| `.github/workflows/ci.yml` | smoke tests on push and pull request to `dev`, `qa`, `main`; Python 3.11; 5-minute limit |
| `README.md` | appended section "Where things are" |
| `docs/handoffs/claims/pilot-steward-claude.md` | the claim |

## State of the code, in one paragraph

All eleven scripts run with default parameters in about 25 s. Tests 1, 3, 4 and Applications 1–3 reproduce `results.md`. Tests 2 and 5 reproduce it except for one null-model value (Test 2, base 8: 0.995 there, 1.0000 in the run) and three AUC values in the 4th decimal (Test 5). For Tests 6 and 7 the run reproduces the committed `outputs/*/summary.txt`, and those summaries carry different numbers from the Test 6 and Test 7 sections of `results.md`. Test 8 runs and has a committed output folder; `results.md`, `README.md` and `RESEARCH_ARCHIVE.md` describe seven tests.

## Owner decisions

1. **Tests 6 and 7: which text is the reference?** `results.md` and `outputs/omega_stability6|7/summary.txt` give different numbers, including the `light_speed` rows (Test 6: disagreement / late-prime 1 / 1 in `results.md`, 0 / 0 in the summary and in a fresh run; Test 7: first-break score 0.991 in `results.md`, 0.381867 in the summary and in a fresh run). The same `light_speed` value 0.991 is repeated in the "Overall Cross-Test Summary" table of `results.md`. Options: (a) keep `results.md` as the record of an earlier run and add a dated note pointing to the current summaries; (b) update the two sections from the current summaries; (c) recover the script version that produced the `results.md` numbers. Nothing was edited.
2. **Test 8 in the write-ups.** Add a "Test 8" section to `results.md` and a line to the structure list in `RESEARCH_ARCHIVE.md`, or keep it as an output folder only.
3. **Test 2 target value.** `omega_stability_tests2.py` uses `233732252` for both `DEFAULT_EXPECTED_NEXT` and `DEFAULT_VARIANT_VALUE`; `RESEARCH_ARCHIVE.md`, `outputs/omega_stability2/conclusions.md` and Test 8 use `133732252` as the expected next value. With the current defaults the "expected vs variant" comparison in the valuation section compares a number with itself.
4. **Tracked `__pycache__/`.** Fifteen `.pyc` files are tracked (`__pycache__/` and `applications/__pycache__/`). They were left in place. The new `.gitignore` keeps further ones out; removing the tracked ones from the index (`git rm --cached`) is the owner's call. `run_all.py` and the smoke tests set `PYTHONDONTWRITEBYTECODE` so that running them leaves these files unmodified.
5. **Status labels.** In `MAP.md`, labels marked † are read from descriptions that do not use one of the five words (Exact / Proved / Numerical / Conjectural / Open). "Proved" appears nowhere in the repository. The owner can confirm or replace each †.
6. **Output file names.** A fresh Test 5 run writes `diagnostics.png` while the committed folder has `tests_results.png`; `outputs/omega_stability7/` has two `*_tests.png` files that the current script does not write.
7. **Line endings of CSV outputs.** Committed CSVs use LF, fresh ones CRLF. A `.gitattributes` rule or `lineterminator="\n"` in the writers would make reruns diff cleanly.

## Proposals for making modularity visible (proposals only; nothing below was done)

### P1 — A shared library next to the scripts

The eight scripts stay where they are, with their names. A package holds the code they currently each carry, and the scripts import from it. Sketch:

```
omega/
  __init__.py
  constants.py     # LIGHT_SPEED, EXPECTED_NEXT, MIXED_2357, BALANCED_12, REPUNIT, DIGIT_ALPHABET
  towers.py        # phi, tower3, residue, residue_direct, omega3 / depth_residual, L2 helpers
  digits.py        # int_to_digits, digits_to_int, digit_entropy, canonicalize_coefficients,
                   # positional value, first_digit_benford_probability, leading_trailing_asymmetry
  sequences.py     # recaman_sequence, matched_random_walk, first_hit_index, collatz
  obstruction.py   # iterated_logs, anchor classification, layer_obstruction, signatures
  stats.py         # auc_score, best_threshold_accuracy, pearson_corr, percentile helpers
  io.py            # save_rows, CSV/summary writers, matplotlib (Agg + MPLCONFIGDIR) setup
omega_stability_tests.py ... omega_stability_tests8.py   # unchanged names; become thin: parameters + summary text
applications/                                            # import omega.towers / omega.sequences
```

Functions that exist today in more than one script (counted from the files):

| Function | Defined in | Copies identical? |
| --- | --- | --- |
| `auc_score`, `pearson_corr`, `random_digit_string` | Tests 5, 6, 7 | yes |
| `best_threshold_accuracy` | Tests 5, 6 (Test 7 has `best_threshold_classifier`) | yes for 5 and 6 |
| `canonicalize_coefficients`, `positional_shadow_value`, `iterated_logs`, `_mp_str`, `_level_spectrum_to_str` | Tests 6, 7 | yes |
| `normalize_coefficients` (Test 8) | Test 8 | same carry procedure as `canonicalize_coefficients`, plus a carry count |
| `recaman_sequence` | Tests 3, 6, 7, `applications/shadow_thresholds.py` | Tests 6, 7 and the application are identical; Test 3 differs in form |
| `matched_random_walk` | Tests 3, 6, 7 | Tests 6 and 7 identical; Test 3 differs |
| `digit_entropy` | Tests 2, 4, 5, 6, 7 | four variants (list or string input) |
| `first_digit_benford_probability`, `leading_trailing_asymmetry` | Tests 5, 6, 7 | two to three variants |
| `save_rows` | Tests 4, 5, 6, 7, 8 and two applications | identical in the five tests |
| `layer_obstruction`, `analyze_digit_string`, `analyze_sequence`, `evaluate_binary_target` | Tests 6, 7 | Test 7 extends Test 6 |
| `safe_exp`, `x_from_l2`, `l2_from_x` | two applications | first two identical |
| matplotlib `MPLCONFIGDIR` + `Agg` preamble | ten of the eleven scripts | yes |
| named constants (`299792458`, `233732252`, `122121212`, `111111111`) | Tests 2, 4, 6, 7, 8 | separate copies |

Order of work that keeps risk low: (1) `constants.py` and `stats.py`, since those copies are identical; (2) `sequences.py`; (3) `digits.py`; (4) `obstruction.py`, where Test 7 is an extension of Test 6 and one implementation with the Test 6 behaviour as a parameter set would cover both. The committed `summary.txt` files are the acceptance check at each step: `run_all.py` already prints "identical / N lines differ" against them.

### P2 — Names that say what each test is

Without renaming files: the script table in `MAP.md` and the `title` field in `run_all.py` already give each number a title. If renaming is acceptable later, wrappers such as `experiments/t1_tower_residue.py … t8_reversal_modularity.py` that call the existing files would give readable names while the old paths keep working.

### P3 — One registry instead of three lists

The list of scripts now lives in `RESEARCH_ARCHIVE.md` (seven tests), `results.md` (seven tests) and `run_all.py` (eight tests plus applications). A single `experiments.toml` (key, script, title, output folder, status label, section of `results.md`) could feed `run_all.py`, the smoke tests and the tables in `MAP.md`, so that adding Test 9 is one entry.

### P4 — Connect the Python side and Prime Lab

Today the two parts share topics and no data. Two light options: (a) a "Numerical record" panel or link list in `index.html` that points to `results.md` and `outputs/*/summary.txt` per topic (tower, digits, Recamán); (b) a small `outputs/index.json` written by `run_all.py` (key numbers per test) that a page could read. Either is a change to `index.html` and so belongs to its authors and the owner.

### P5 — Generated results

`results.md` is hand-written from the summaries. A `--report` mode already exists in `run_all.py` for the key-number table; extending it to regenerate a "current numbers" appendix (kept separate from the narrative in `results.md`) would keep numbers and text from drifting apart, which is the situation in Tests 6 and 7 now.

### P6 — Determinism of AUC

`auc_score` gives tied values distinct ranks in sort order. Using average ranks for ties would make the AUC independent of sort order and of the numpy version. This changes printed AUC values slightly, so it is a decision for the owner and not a refactor.

## Not verified

- `index.html` and `pages/*.html`: read for structure, section ids, credits and external links; not opened in a browser, in-page calculations and "Model checks" not executed.
- The cause of the AUC differences between the committed summaries and a fresh run (tie order in `np.argsort`) is a hypothesis.
- Which version of Tests 6 and 7 produced the numbers in `results.md`; the available history is one merge commit.
- PNG outputs were not compared with the committed ones.
- Only Linux / Python 3.11 with the pinned versions was used. `RESEARCH_ARCHIVE.md` states Python 3.9+; not tested there.
- The four branches without an open pull request (`claude/prime-forms-plates`, `codex/conjectural-recaman`, `codex/omega-tower-wave-visual`, `codex/prime-forms-readme`) change `README.md`; the section appended here is at the end of the file and may need a manual merge if one of them lands.
