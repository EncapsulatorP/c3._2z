# Run report — omega stability scripts

Recorded 2026-12-04 on branch `agents/pilot-steward` (base `main` at `7e8fb57`).

- Environment: Linux, Python 3.11.18, numpy 2.4.6, matplotlib 3.11.2, mpmath 1.4.1 (the versions in `requirements.txt`).
- Every script was run with its default parameters and `--output-dir` pointing to a scratch directory, so nothing under `outputs/` was written.
- Reproduce the whole table with `python run_all.py --applications`.
- Three comparisons are kept apart below: the fresh run against `results.md`, the fresh run against the committed `outputs/*/summary.txt`, and (where relevant) the committed summary against `results.md`.
- `results.md` was not edited.

## What ran

All eight test scripts and all three application scripts exit with code 0. Total runtime for the eleven scripts is about 25 seconds.

| # | Command | Runtime | Exit | Fresh run vs `results.md` | Fresh `summary.txt` vs committed `summary.txt` |
| --- | --- | --- | --- | --- | --- |
| 1 | `python omega_stability_tests.py --output-dir <scratch>` | 1.3 s | 0 | all quoted numbers match | 1 of 22 lines differs (7th significant digit) |
| 2 | `python omega_stability_tests2.py --output-dir <scratch>` | 2.5 s | 0 | match, except one null-model value | identical |
| 3 | `python omega_stability_tests3.py --output-dir <scratch>` | 2.4 s | 0 | all quoted numbers match | identical |
| 4 | `python omega_stability_tests4.py --output-dir <scratch>` | 0.7 s | 0 | all quoted numbers match | identical |
| 5 | `python omega_stability_tests5.py --output-dir <scratch>` | 1.2 s | 0 | match, except AUC values in the 4th decimal | 5 of 24 lines differ (AUC values only) |
| 6 | `python omega_stability_tests6.py --output-dir <scratch>` | 3.9 s | 0 | most quoted numbers differ (table below) | 2 of 39 lines differ (AUC, 3rd decimal) |
| 7 | `python omega_stability_tests7.py --output-dir <scratch>` | 6.1 s | 0 | most quoted numbers differ (table below) | 3 of 56 lines differ (AUC, 3rd decimal) |
| 8 | `python omega_stability_tests8.py --output-dir <scratch>` | 1.8 s | 0 | `results.md` has no Test 8 section | 1 of 38 lines differs (wording of one sentence) |
| A1 | `python applications/heavy_tailed_ml_optimization.py --output-dir <scratch>` | 0.9 s | 0 | all quoted numbers match | identical |
| A2 | `python applications/pathological_root_finding.py --output-dir <scratch>` | 0.8 s | 0 | all quoted numbers match | identical |
| A3 | `python applications/shadow_thresholds.py --output-dir <scratch>` | 0.9 s | 0 | all quoted rows match | identical |

Summary: Tests 1, 3, 4 and Applications 1–3 reproduce `results.md` as written. Tests 2 and 5 reproduce it except for the values listed below. For Tests 6 and 7 the fresh run agrees with the committed `outputs/omega_stability6/summary.txt` and `outputs/omega_stability7/summary.txt`, and those summaries differ from the Test 6 and Test 7 sections of `results.md`.

## Test 1 — `omega_stability_tests.py`

| Quantity | `results.md` | Fresh run |
| --- | --- | --- |
| c = 1.2: min / max residue | 4.18e-5 / 1.06e-4 | 4.178370e-05 / 1.056476e-04 |
| c = 1.5: min / max residue | 1.62e-8 / 4.75e-6 | 1.617335e-08 / 4.749131e-06 |
| c = e: min / max residue | 0 / 8.12e-9 | 0 / 8.120649e-09 |
| c = 2.0: min / max residue | 0 / 2.54e-7 | 0 / 2.535712e-07 |
| Base sweep: location of min \|omega\| | c = 2.5 (sweep boundary) | c = 2.500000, on the sweep boundary |
| Base sweep: min \|omega\| | 4.65e-132 | 4.645790e-132 |
| Sign flips in d\|omega\|/dc | 0 | 0 |
| Zero-crossing intervals | 0 | 0 |
| Symmetric residue | 9.76e-7 | 9.756143e-07 |
| Max adjacent jump | 1.32e-8 | 1.319616e-08 |
| Direct vs stable, 100 points, max abs error | 1.66e-10 | 1.664971e-10 |

Match at the precision `results.md` quotes. The committed summary records `1.664974e-10` for the last row; the fresh run gives `1.664971e-10`.

## Test 2 — `omega_stability_tests2.py`

| Quantity | `results.md` | Fresh run |
| --- | --- | --- |
| Expected `T(299792458)` in base 10 (script default) | 233732252 | 233732252 |
| Placeholder output | 186616930 | 186616930 |
| Operator match | No | no |
| Base 8 terminal / label / steps | 1755717340 / `max_steps` / 60 | 1755717340 / `max_steps` / 60 |
| Base 10 terminal / label / steps | 398729877 / `max_steps` / 60 | 398729877 / `max_steps` / 60 |
| Base 16 terminal / label / steps | 00000000 / `repdigit_fixed_point` / 20 | 00000000 / `repdigit_fixed_point` / 20 |
| Distinct terminal labels / digit strings | 2 / 3 | 2 / 3 |
| Null model, base 8: P(same terminal label) | **0.995** | **1.0000** |
| Null model, base 10: P(same terminal label) | 1.000 | 1.0000 |
| Null model, base 16: P(same terminal label) | 1.000 | 1.0000 |
| Null model: P(repdigit endpoint), bases 8 / 10 / 16 | 0.000 / 0.000 / 1.000 | 0.0000 / 0.0000 / 1.0000 |

One difference: base-8 P(same terminal label) is 0.995 in `results.md` and 1.0000 in the fresh run. The committed `outputs/omega_stability2/summary.txt` also records 1.0000.

Observation on inputs (recorded, not changed): the script's `DEFAULT_EXPECTED_NEXT` and `DEFAULT_VARIANT_VALUE` are both `233732252`, so the valuation section lists `233732252` twice and its `expected_to_variant` shifts are all zero. `RESEARCH_ARCHIVE.md` and `outputs/omega_stability2/conclusions.md` name `133732252` as the target of the chain, and the interpretation lines the script prints refer to `133732252`.

## Test 3 — `omega_stability_tests3.py`

| Quantity | `results.md` | Fresh run |
| --- | --- | --- |
| omega3(2, 8) | 0.000000 | 0.000000e+00 |
| omega3(2.01, 8) | −2.14e-2 | −2.143229e-02 |
| omega3(√2, 8) | +3.000 | 3.000000e+00 |
| omega3(1.5, 8) | +2.129 | 2.128534e+00 |
| omega3(e, 8) | −0.921 | −9.205585e-01 |
| omega3(π, 8) | −1.183 | −1.183465e+00 |
| Base of min \|omega3(c, 8)\| on the sweep | 2.000125 | 2.000125 |
| Recamán first index with value 8 | 16 | 16 |
| Random-walk hit rate within 64 terms | 0.444 | 0.4440 |
| Share of hitting walks that reach 8 by index 16 | 76.24% | 0.7624 |
| Base 2: Recamán / null mean / percentile | 1.446 / 1.174 / 0.779 | 1.446335 / 1.174193 / 0.7793 |
| Base 2.01 | 1.419 / 1.160 / 0.766 | 1.419332 / 1.160138 / 0.7658 |
| Base √2 | 5.893 / 4.663 / 0.802 | 5.892669 / 4.663199 / 0.8024 |
| Base 1.5 | 4.601 / 3.602 / 0.802 | 4.601059 / 3.602108 / 0.8024 |
| Base e | 0.619 / 0.841 / 0.266 | 0.6199085 / 0.8407621 / 0.2658 |
| Base π | 0.565 / 0.915 / 0.143 | 0.5646066 / 0.9150876 / 0.1430 |

Match. (Base e, first column: the fresh value 0.6199 rounds to 0.620; `results.md` writes 0.619.)

## Test 4 — `omega_stability_tests4.py`

| Quantity | `results.md` | Fresh run |
| --- | --- | --- |
| `repunit` score / alphabet / same-alphabet rate / carry-slack std | 0.000 / 1 / 0.000 / 0.000 | 0.000000 / 1 / 0.000000 / 0.000000 |
| `balanced_12` score / alphabet / same-alphabet rate / carry-slack std | 0.991 / 2 / 0.500 / 0.497 | 0.991076 / 2 / 0.500000 / 0.496904 |
| `mixed_2357` score / alphabet / same-alphabet rate / carry-slack std | 0.876 / 4 / 0.611 / 1.618 | 0.876358 / 4 / 0.611111 / 1.617802 |
| Mean score drift, `mixed_2357` vs `balanced_12` | 0.017 vs 0.078 | 0.017143 vs 0.078217 |

Match.

## Test 5 — `omega_stability_tests5.py`

| Quantity | `results.md` | Fresh run | Committed summary |
| --- | --- | --- | --- |
| Samples / precision | 1000 / 250 dps | 1000 / 250 dps | 1000 / 250 dps |
| Median Δ2/Δ1 | 0.05809 | 5.809456989123e-02 | same as fresh |
| Ratio range / std | [0.0560, 0.0645] / 0.00200 | [0.05595, 0.06454] / 0.001996 | same as fresh |
| `first_digit_benford_prob` AUC | 0.9938 | 0.993516 | 0.993784 |
| `first_digit_benford_prob` accuracy / Pearson | 0.962 / 0.942 | 0.962000 / 0.942063 | same as fresh |
| `leading_trailing_asymmetry` AUC | 0.5143 | 0.513272 | 0.514276 |
| `leading_trailing_asymmetry` accuracy / Pearson | 0.516 / 0.048 | 0.516000 / 0.048446 | same as fresh |
| `digit_entropy_bits` AUC | 0.5010 | 0.499312 | 0.500988 |
| `digit_entropy_bits` accuracy / Pearson | 0.508 / −0.005 | 0.508000 / −0.005430 | same as fresh |

`results.md` matches the committed summary. The fresh run differs from both only in the three AUC values (by 0.0003, 0.0010 and 0.0017); thresholds, accuracies, correlations and the ranking of the features are the same.

Possible source of the AUC shift, stated as a hypothesis and not tested here: `auc_score` ranks with `np.argsort` and assigns distinct ranks to tied values, and `first_digit_benford_prob` takes only nine distinct values over 1000 samples, so the result depends on the order in which ties come out of the sort, which can change between numpy versions or platforms.

## Test 6 — `omega_stability_tests6.py`

| Quantity | `results.md` | Fresh run | Committed summary |
| --- | --- | --- | --- |
| Prime-signature disagreement rate | 0.404 | 0.4710 | 0.4710 |
| Late-prime-obstruction rate | 0.401 | 0.4540 | 0.4540 |
| Count of `b10:h1:integer:d3‖b5:h1:integer:d4‖b2:h1:integer:d5` | 596 | 527 | 527 |
| Count of `b10:h1:integer:d3‖b5:h4:integer:d4‖b2:h1:integer:d5` | 401 | 425 | 425 |
| `light_speed` signature | `…‖b5:h4:integer:d4‖b2:h1:integer:d5` | `…‖b5:h1:integer:d4‖b2:h1:integer:d5` | same as fresh |
| `light_speed` disagreement / late-prime | 1 / 1 | 0 / 0 | 0 / 0 |
| `balanced_12` signature | `…‖b5:h1:integer:d4‖b2:h1:integer:d5` | `…‖b5:h1:integer:d4‖b2:h2:integer:d5` | same as fresh |
| `balanced_12` disagreement / late-prime | 0 / 0 | 1 / 1 | 1 / 1 |
| `mixed_2357` signature, disagreement / late-prime | all `h1:integer`, 0 / 0 | all `h1:integer`, 0 / 0 | same as fresh |
| `repunit` | `sym` on every layer, 0 / 0 | `sym` on every layer, 0 / 0 | same as fresh |
| `prime_signature_disagreement`: Benford AUC / accuracy | 0.805 / 0.738 | 0.780245 / 0.767000 | 0.781043 / 0.767000 |
| `late_prime_obstruction`: Benford AUC / accuracy | 0.810 / 0.741 | 0.794178 / 0.778000 | 0.795525 / 0.778000 |
| Recamán (64 terms): disagreement / signature changes / mean peak score | 0.703 / 61 / 5.885 | 0.8594 / 59 / 3.910877 | same as fresh |
| Matched random walk: disagreement / signature changes / mean peak score | 0.719 / 52 / 7.596 | 0.8438 / 61 / 5.376567 | same as fresh |

The fresh run reproduces the committed summary (AUC to the 3rd decimal, everything else exactly). Both differ from the Test 6 section of `results.md` in the rows above. Two rows change direction relative to `results.md`: the `light_speed` disagreement and late-prime flags (1 / 1 there, 0 / 0 here, with `balanced_12` carrying the 1 / 1), and the signature-change counts (Recamán 61 vs walk 52 there; Recamán 59 vs walk 61 here).

Context from the script's own output: the fresh summary states that each decimal coefficient string is first canonicalized into a legal base-b digit string by carrying in base b. The Test 6 section of `results.md` does not mention that step. Whether `results.md` was written from an earlier version of the script is a question for the owner; the git history available here is a single merge commit.

## Test 7 — `omega_stability_tests7.py`

| Quantity | `results.md` | Fresh run | Committed summary |
| --- | --- | --- | --- |
| Peak-signature disagreement rate | 0.799 | 0.7350 | 0.7350 |
| First-break-signature disagreement rate | 1.000 | 1.0000 | 1.0000 |
| Late-prime peak delay rate | 0.525 | 0.5640 | 0.5640 |
| Count of the dominant first-break signature | 932 | 778 | 778 |
| Base 7: peak delay / first-break delay vs base 10 | 0.004 / 0.986 | 0.0130 / 0.9780 | same as fresh |
| Base 5: peak delay / first-break delay vs base 10 | 0.401 / 1.000 | 0.4350 / 0.9980 | same as fresh |
| Base 3: peak delay / first-break delay vs base 10 | 0.120 / 1.000 | 0.1770 / 0.9960 | same as fresh |
| `light_speed` peak cores | `h1:generic‖h1:generic‖h4:integer‖h1:generic‖h1:generic` | `h1:generic` on all five layers | same as fresh |
| `light_speed` first-break score | 0.991 | 0.381867 | 0.381867 |
| `balanced_12` peak cores | `h1:generic‖h1:generic‖h1:generic‖h2:integer‖h1:generic` | `h1:generic‖h1:generic‖h1:generic‖h2:integer‖h2:integer` | same as fresh |
| `balanced_12` first-break score | 0.278 | 0.475291 | 0.475291 |
| `mixed_2357` peak cores / first-break score | `h1:generic` on all five / 0.085 | `h1:generic` on all five / 0.347834 | same as fresh |
| `repunit` peak cores / first-break score | `sym` on all five / 0.000 | `sym` on all five / 0.000000 | same as fresh |
| `peak_signature_disagreement`: Benford AUC / accuracy | 0.677 / 0.799 | 0.749013 / 0.750000 | 0.745660 / 0.750000 |
| `late_prime_obstruction_peak`: Benford AUC / accuracy | 0.716 / 0.697 | 0.722847 / 0.741000 | 0.723750 / 0.741000 |
| Residual error after the Benford threshold | 0.303 | 0.259000 | 0.259000 |
| Strongest remaining feature / residual AUC | `leading_trailing_asymmetry` / 0.571 | `digit_entropy_bits` / 0.530828 | `digit_entropy_bits` / 0.521897 |
| Recamán: terms analysed / first-break disagreement / changes / mean peak score | 163 / 0.896 / 136 / 3.586 | 256 of 256 / 0.9648 / 252 / 6.595030 | same as fresh |
| Matched random walk: terms analysed / first-break disagreement / changes / mean peak score | 202 / 0.871 / 103 / 4.669 | 256 of 256 / 0.9531 / 234 / 6.935820 | same as fresh |

The fresh run reproduces the committed summary (AUC to the 2nd–3rd decimal, everything else exactly). Both differ from the Test 7 section of `results.md` in the rows above. Rows where the reading in `results.md` and the fresh run point the same way: the first-break disagreement rate is 1.000 in both; base 5 has the largest odd-prime peak delay in both; Recamán has more first-break signature changes than the matched walk in both (136 vs 103 there, 252 vs 234 here) and the matched walk has the higher mean peak score in both. Rows where they differ in kind: the `light_speed` first-break score (0.991 there and the highest of the four; 0.381867 here, with `balanced_12` at 0.475291), and the `light_speed` base-5 peak core (`h4:integer` there, `h1:generic` here).

Additional probe: `--sequence-min-width` 2, 3 and 4 (with `--sample-count 20`) gave 254, 250 and 236 analysed Recamán terms, so that flag alone does not bring back the 163 terms quoted in `results.md`.

## Test 8 — `omega_stability_tests8.py`

`results.md` opens with "all seven omega-stability tests" and has no Test 8 section, so there is nothing to compare against there. Key numbers of the fresh run, all equal to the committed `outputs/omega_stability8/summary.txt`:

| Quantity | Fresh run |
| --- | --- |
| Bases checked | 2, 3, 5, 10, 11, 12 |
| Bases where `299792458`, `133732252`, `233732252` are legal digit strings | 10, 11, 12 |
| Reversal congruences and zero-padding law on random 12-digit strings | held on 500 of 500 samples per valid base |
| `light_speed` reverse gap, bases 10 / 11 / 12 | 554505534 / 1198548840 / 2420398266 |
| `light_speed` percentile vs digit-shuffled controls, bases 10 / 11 / 12 | 0.797 / 0.763 / 0.781 |
| `light_speed` percentile vs nearby integers, bases 10 / 11 / 12 | 0.854 / 0.854 / 0.854 |
| `expected_next` percentile vs shuffled controls, bases 10 / 11 / 12 | 0.419 / 0.379 / 0.412 |
| `variant` percentile vs shuffled controls, bases 10 / 11 / 12 | 0.136 / 0.126 / 0.118 |
| Normalized base-2 form of `299792458` | `101001100010` |

One line differs between the fresh and the committed summary, in wording only: the last bullet reads "would be alignment: because checking zeros" in the committed file and "is alignment: because prepending zeros" in the script's current output.

## Applications

| Quantity | `results.md` | Fresh run |
| --- | --- | --- |
| A1 raw gradient descent: steps / final loss / final x / final L2 | 40 / 2.000 / 2.85e64 / 5.000 | 40 / 2.000000e+00 / 2.851124e+64 / 5.000000e+00 |
| A1 L2-coordinate descent: steps / final loss / final x / final L2 | 40 / 9.86e-32 / 5.28e8 / 3.000 | 40 / 9.860761e-32 / 5.284913e+08 / 3.000000e+00 |
| A2 Newton in raw x: iterations / final \|f\| / final L2 | 25 / 7.99e-3 / 4.999 | 25 / 7.999609e-03 / 4.998892e+00 |
| A2 Newton in L2: iterations / final \|f\| / final L2 | 5 / 6.22e-15 / 5.005 | 5 / 6.217249e-15 / 5.005302e+00 |
| A3 Recamán, index 112 / 111 / 65 / 64 / 32: jump score | 1.317 / 1.310 / 1.226 / 1.215 / 1.142 | 1.316866 / 1.310308 / 1.225952 / 1.215023 / 1.142097 |
| A3 Collatz(27), index 77 / 67 / 75: jump score | 1.099 / 1.098 / 1.098 | 1.098504 / 1.098475 / 1.098450 |

Match. In the fresh A3 list, indices 63 (1.178655) and 62 (1.167605) rank between index 64 and index 32; `results.md` lists five of the top rows and does not include those two.

## Other files in `outputs/` compared with a fresh run

- CSV files: 33 CSV files exist both in `outputs/` and in the fresh run. The committed files use LF line endings and the fresh ones CRLF (Python's `csv` default). After normalising line endings, 25 of 33 are identical. The other 8 are the four Test 1 CSVs (floats differ in their last digits, in line with the 7th-digit difference in the Test 1 summary) and the four feature-screening CSVs of Tests 5, 6 and 7 that hold the AUC values discussed above.
- PNG files: not compared.
- File names: a fresh Test 5 run writes `diagnostics.png`; the committed directory holds `tests_results.png`. A fresh Test 7 run does not write `random_obstruction_tests.png` or `sequence_obstruction_tests.png`, which are present in `outputs/omega_stability7/`.
- `outputs/omega_stability/conclusions.md`, `outputs/omega_stability2/conclusions.md`, `outputs/omega_stability3/conclusions.md` are not written by the scripts.

## Smoke tests

`python -m pytest tests -q` → 18 passed in about 12 s on the same environment. The smoke tests use reduced parameters and check that each script runs and that a few function values on the named examples are as the scripts print them; they do not assert the statistical numbers in the tables above. After three tests for `run_all.py` were added (relative `--output-root`, summaries from earlier runs), the count is 21 passed in about 12 s.

## Not covered by this report

- `index.html` and the three files in `pages/` were read for structure only; their in-page calculations and "Model checks" tables were not executed.
- Only one environment (Linux, Python 3.11, the pinned versions) was used.
- No judgement is made here on which of `results.md` or the committed summaries is the intended reference for Tests 6 and 7.
