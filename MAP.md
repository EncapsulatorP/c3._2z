# MAP — what is in this repository and how the parts connect

This file is a map. It adds no results and changes none. Every description and status label below is taken from the repository's own text (`README.md`, `results.md`, `RESEARCH_ARCHIVE.md`, the scripts' printed summaries, `index.html`); the source phrase is quoted next to each label.

## What works today

- **All eight test scripts and all three application scripts run to completion** with their default parameters, in about 25 seconds in total (Python 3.11; versions in [`requirements.txt`](requirements.txt)). Record: [`checks/run_report.md`](checks/run_report.md).
- **One command runs them all** and prints a summary table without writing into `outputs/`: `python run_all.py --applications`.
- **Smoke tests**: `python -m pytest tests -q` (18 tests, about 12 seconds), also run by CI on `dev`, `qa`, `main`.
- **Tests 1, 3, 4 and Applications 1–3 reproduce the numbers in `results.md`.** Tests 2 and 5 reproduce them except for a few values listed in the run report. For Tests 6 and 7 a fresh run reproduces the committed `outputs/*/summary.txt`; those summaries and `results.md` give different numbers (side-by-side tables in the run report).
- **`index.html` is self-contained**: one file, no build step, no data files to load. Open it in a browser. It links only to images in `assets/`.

## The three parts

The repository holds three parts that share a subject (power towers, digit representations of `299792458`, Recamán) and do not exchange data:

1. **Python experiments** — eight numbered scripts at the top level plus three in `applications/`. Each is self-contained (no script imports another), takes `--output-dir`, and writes CSV, PNG and a `summary.txt`.
2. **Reference outputs and write-ups** — `outputs/`, `applications/outputs/`, `results.md`, `RESEARCH_ARCHIVE.md`. These record what the scripts produced.
3. **Prime Lab** — `index.html` and three earlier versions in `pages/`. All calculations run in the browser, in JavaScript inside the page. The page does not read `outputs/` and the scripts do not write anything the page uses.

```mermaid
flowchart LR
  subgraph PY["Python experiments"]
    T1["omega_stability_tests.py"]
    T2["omega_stability_tests2.py"]
    T3["omega_stability_tests3.py"]
    T4["omega_stability_tests4.py"]
    T5["omega_stability_tests5.py"]
    T6["omega_stability_tests6.py"]
    T7["omega_stability_tests7.py"]
    T8["omega_stability_tests8.py"]
    A1["applications/heavy_tailed_ml_optimization.py"]
    A2["applications/pathological_root_finding.py"]
    A3["applications/shadow_thresholds.py"]
  end
  subgraph OUT["Reference outputs"]
    O1["outputs/omega_stability/"]
    O2["outputs/omega_stability2/"]
    O3["outputs/omega_stability3/"]
    O4["outputs/omega_stability4/"]
    O5["outputs/omega_stability5/"]
    O6["outputs/omega_stability6/"]
    O7["outputs/omega_stability7/"]
    O8["outputs/omega_stability8/"]
    AO["applications/outputs/"]
  end
  subgraph DOC["Write-ups"]
    R["results.md"]
    RA["RESEARCH_ARCHIVE.md"]
    RD["README.md"]
  end
  subgraph WEB["Prime Lab (browser, self-contained)"]
    IDX["index.html"]
    PG["pages/*.html"]
    AS["assets/"]
  end
  T1 --> O1
  T2 --> O2
  T3 --> O3
  T4 --> O4
  T5 --> O5
  T6 --> O6
  T7 --> O7
  T8 --> O8
  A1 --> AO
  A2 --> AO
  A3 --> AO
  O1 --> R
  O2 --> R
  O3 --> R
  O4 --> R
  O5 --> R
  O6 --> R
  O7 --> R
  AO --> R
  O1 --> RD
  R --- RA
  RD --> IDX
  RD --> RA
  IDX --> AS
  PG --> AS
  RD --> AS
  T8 -. "reuses the positional map of" .-> T6
  T8 -. "cites results of" .-> T2
  T8 -. "cites results of" .-> T5
  RUN["run_all.py"] -. runs .-> PY
  SM["tests/test_smoke.py"] -. imports and runs .-> PY
```

Solid arrows: "writes" or "is summarised in" or "links to". Dotted arrows: a relation by text or by tooling, with no import. There is no arrow between the Python side and Prime Lab because none exists in the files.

## Status labels

The labels asked for are Exact / Proved / Numerical / Conjectural / Open. In the repository's own text:

- **Exact** appears for unit conversions (`index.html`: "Unit tree and exact conversions", "Exact coefficient"), for the log update (`README.md`: "the update is exact wherever both logarithms are defined") and for the blind spot (`results.md`: "`omega3(2, 8) = 0` exactly").
- **Conjectural** is the heading of the Recamán part (`README.md` and `index.html`: "Conjectural · Recamán and exclusion models").
- **Open** appears in `README.md` ("remains an open question") and, in substance, for the operator `T` (`results.md`: "has not yet been plugged in").
- **Numerical** appears as "numerically stable" (`results.md`, Test 1) and describes every script: finite sweeps, random samples with a fixed seed, matched null models.
- **Proved** does not appear anywhere in the repository. No item below carries it.

Where the repository describes an item without using one of the five words, the label is marked † and the description it rests on is quoted, so the owner can confirm or replace it.

## Python experiments

No script imports another. All use `numpy`; Tests 1–7 and the applications also use `matplotlib`; Tests 5–7 use `mpmath`. Inputs are command-line parameters with defaults (`--help` lists them); there are no input data files.

| Script | Question it answers (repo wording) | Main inputs (defaults) | Writes to | Backs | Status |
| --- | --- | --- | --- | --- | --- |
| [`omega_stability_tests.py`](omega_stability_tests.py) | "Verify that the depth-3 residue computation is numerically stable across a sweep of `z` values and base values `c`, and search for an interior canonical base `c*`." | `eps` 1e-6; `z` ∈ [0.1, 2.0], 500 points; `c` ∈ [1.01, 2.5], 500 points; symmetry base 1.5 | `outputs/omega_stability/`: `summary.txt`, `test1_residue_vs_z.{csv,png}`, `test2_residue_vs_c.{csv,png}`, `test3_symmetry_breaking.{csv,png}`, `validation_direct_vs_stable.csv` | `results.md` § Test 1; `README.md` § Analytic tower framework and § Reproduce the analytic sweep; `outputs/omega_stability/conclusions.md` | **Numerical** — "numerically stable"; the log update itself is **Exact** — "exact wherever both logarithms are defined" |
| [`omega_stability_tests2.py`](omega_stability_tests2.py) | "Test whether the seed `299792458` (speed of light) produces a base-invariant chain under a digit operator `T`, and characterize the null-model behavior under the placeholder rule." | seed 299792458; bases 8, 10, 16; 1000 random seeds per base; 60 steps max; rng seed 123457; valuation base 10 | `outputs/omega_stability2/`: `summary.txt`, `valuation_summary.txt`, `base_{8,10,16}_seed_chain.{csv,png}`, `base_{8,10,16}_null_model.csv`, `null_steps_histogram.png`, `null_terminal_rates.png`, `valuation_decomposition.csv`, `valuation_pairwise_deltas.{csv,png}` | `results.md` § Test 2 and Remark 1; `RESEARCH_ARCHIVE.md` § Digit-Chain Operator; `outputs/omega_stability2/conclusions.md` | **Open** — "The scientific object (the real operator `T`) has not yet been plugged in"; the null model of the placeholder is **Numerical** † — "null-model characterizations only" |
| [`omega_stability_tests3.py`](omega_stability_tests3.py) | "Test whether `x = 8` is a structurally selected point ('blind spot') at dyadic base 2, and whether the Recaman sequence's visit to 8 is anomalous versus a matched random-walk null model." | bases 2, 2.01, √2, 1.5, e, π; target x = 8, depth 3; 64 Recamán terms; 4000 matched random walks, rng seed 12345 | `outputs/omega_stability3/`: `summary.txt`, `test1_depth3_residual_vs_x.{csv,png}`, `test2_blind_spot_vs_base.{csv,png}`, `test3_recaman_sequence.csv`, `test3_hit_window_summary.csv`, `test3_hit_index_histogram.png`, `test3_aligned_hit_profiles.png` | `results.md` § Test 3 and Remark 4; `outputs/omega_stability3/conclusions.md` | **Exact** for the blind spot — "`omega3(2, 8) = 0` exactly because `log_2(8) = 3`"; **Numerical** † for Recamán vs null — "matched random-walk null model" |
| [`omega_stability_tests4.py`](omega_stability_tests4.py) | "Define a normalized residue-robustness score from digit entropy and test whether it separates named digit states." | states `111111111`, `122121212`, `233732252`; base 10 | `outputs/omega_stability4/`: `summary.txt`, `test4_state_metrics.csv`, `test4_metric_bars.png` | `results.md` § Test 4 | **Numerical** † — "a useful first-order discriminator" (deterministic metrics on three strings, no sampling) |
| [`omega_stability_tests5.py`](omega_stability_tests5.py) | "Compare stability across a composite positional layer (base 10) and prime positional shadows (bases 5, 2) using 250-decimal-digit arithmetic, and evaluate whether cheap digit features can predict the stability class." | 1000 random 9-digit strings; bases 10 / 5 / 2; 250 dps; fixed rng seed | `outputs/omega_stability5/`: `summary.txt`, `sample_metrics.csv`, `feature_screening.csv`, `diagnostics.png` (the committed directory holds `tests_results.png`) | `results.md` § Test 5 and Remark 2 | **Numerical** † — "1000 random 9-digit integers, mpmath 250 dps" |
| [`omega_stability_tests6.py`](omega_stability_tests6.py) | "Compute a multi-base obstruction signature for each digit string and test whether cheap features recover the cross-layer disagreement, comparing Recaman against a matched random walk." | 1000 random 9-digit strings; bases 10, 5, 2; 250 dps; 64 Recamán terms; named examples `light_speed`, `balanced_12`, `mixed_2357`, `repunit` | `outputs/omega_stability6/`: `summary.txt`, `example_invariants.csv`, `random_obstruction_metrics.csv`, `random_feature_screening.csv`, `recaman_obstruction.csv`, `matched_random_walk_obstruction.csv`, `random_obstruction_diagnostics.png`, `sequence_obstruction_diagnostics.png` | `results.md` § Test 6; `RESEARCH_ARCHIVE.md` § Positional Layers and Obstruction Signature | **Numerical** † — "Random-Band Obstruction Spectrum (1000 samples)"; the script's summary adds "weaker than a theorem" and "the sequence claim should stay provisional" |
| [`omega_stability_tests7.py`](omega_stability_tests7.py) | "Extend the obstruction framework to 5 bases including all primes up to 7, add a first-break depth metric alongside the peak metric, and re-characterize the Recaman vs null-walk comparison." | 1000 random 9-digit strings; bases 10, 7, 5, 3, 2; 250 dps; 256 Recamán terms; anchor tolerances 0.125 / 0.125 / 0.075 | `outputs/omega_stability7/`: `summary.txt`, `example_invariants.csv`, `random_obstruction_metrics.csv`, `random_feature_screening.csv`, `random_benford_residuals.csv`, `recaman_obstruction.csv`, `matched_random_walk_obstruction.csv`, `random_obstruction_diagnostics.png`, `sequence_obstruction_diagnostics.png` | `results.md` § Test 7 and Remark 3 | **Numerical** † — "Random-Band Spectrum (1000 samples, 9-digit integers)"; sequence evidence described as "mixed but directionally consistent" |
| [`omega_stability_tests8.py`](omega_stability_tests8.py) | From its summary: a "Modularity crash-test" of "the coefficient-evaluation map used by Tests 6-7", against a 16-item checklist (carries, reconstruction, base dependence, null models, out-of-sample rules, …). | bases 2, 3, 5, 10, 11, 12; constants `299792458`, `133732252`, `233732252`, `122121212`, `111111111`; 1000 digit shuffles; nearby window 5000; 500 out-of-sample strings | `outputs/omega_stability8/`: `summary.txt`, `constant_base_scan.csv`, `control_effect_sizes.csv`, `out_of_sample_rules.csv` | Not referenced in `results.md`, `README.md` or `RESEARCH_ARCHIVE.md` (they describe seven tests) | **Exact** for the reversal identity — "The exact identity is `P_b(rev) - P_b = sum d_i (b^(m-1-i) - b^i)`"; controls are **Numerical** † — "Reverse-gap percentiles against digit-shuffled controls" |
| [`applications/heavy_tailed_ml_optimization.py`](applications/heavy_tailed_ml_optimization.py) | "Minimize `0.5 * (L2(x) − 3)²` where `L2(x) = log(log(x))`, starting from a very large scale." | target L2 = 3; 40 steps; learning rates 5e11 (raw) and 0.6 (L2) | `applications/outputs/heavy_tailed_ml_optimization/`: `summary.txt`, `raw_gd.csv`, `l2_gd.csv`, `optimization.png` | `results.md` § Application 1; `README.md` (links `applications/`) | **Numerical** † — a 40-step run with stated losses |
| [`applications/pathological_root_finding.py`](applications/pathological_root_finding.py) | "Solve `L2 + 0.05 sin(5 L2) = 5` (a perturbed equation with no closed form) using Newton's method." | Newton in raw `x` and in `L2` | `applications/outputs/pathological_root_finding/`: `summary.txt`, `raw_newton.csv`, `l2_newton.csv`, `comparison.png` | `results.md` § Application 2 | **Numerical** † — iteration counts and residuals |
| [`applications/shadow_thresholds.py`](applications/shadow_thresholds.py) | "Identify anomalous steps in the Recaman and Collatz(27) sequences using a multi-level log jump score `max(\|ΔL1\|, \|ΔL2\|, \|ΔL3\|)`." | Recamán and Collatz(27) sequences | `applications/outputs/shadow_thresholds/`: `summary.txt`, `recaman.csv`, `collatz.csv`, `shadow_thresholds.png` | `results.md` § Application 3 | **Numerical** † — ranked jump scores on finite sequences |

### Named examples shared by the scripts

From `RESEARCH_ARCHIVE.md`: `light_speed` = `299792458`, `mixed_2357` = `233732252`, `balanced_12` = `122121212`, `repunit` = `111111111`. Test 8 adds `expected_next` = `133732252`. Tests 2, 4, 6, 7, 8 each define their own copy of these values.

## Reference outputs

| Path | Produced by | Contents | Summarised in |
| --- | --- | --- | --- |
| `outputs/omega_stability/` | Test 1 | sweep CSVs and plots, `summary.txt`; `conclusions.md` is hand-written (the script does not write it) | `results.md` § Test 1; `README.md` links `conclusions.md` |
| `outputs/omega_stability2/` | Test 2 | seed chains and null model per base, valuation tables, `summary.txt`, `valuation_summary.txt`; hand-written `conclusions.md` | `results.md` § Test 2 |
| `outputs/omega_stability3/` | Test 3 | residual sweeps, Recamán sequence, hit-window summary, `summary.txt`; hand-written `conclusions.md` | `results.md` § Test 3 |
| `outputs/omega_stability4/` | Test 4 | state metrics, bar plot, `summary.txt` | `results.md` § Test 4 |
| `outputs/omega_stability5/` | Test 5 | per-sample metrics, feature screening, `summary.txt`, `tests_results.png` | `results.md` § Test 5 |
| `outputs/omega_stability6/` | Test 6 | obstruction metrics for random band, named examples, Recamán and matched walk, `summary.txt` | `results.md` § Test 6 (numbers differ from this directory's `summary.txt`; see run report) |
| `outputs/omega_stability7/` | Test 7 | as Test 6 with five bases, Benford residuals, `summary.txt`, two extra PNGs (`*_tests.png`) that the current script does not write | `results.md` § Test 7 (numbers differ from this directory's `summary.txt`; see run report) |
| `outputs/omega_stability8/` | Test 8 | base scan, control effect sizes, out-of-sample rules, `summary.txt` | not yet summarised in `results.md` |
| `applications/outputs/*/` | Applications 1–3 | per-method CSVs, one plot and `summary.txt` each | `results.md` § Application 1–3 |

## Write-ups

| File | What it is | Status wording it carries |
| --- | --- | --- |
| [`README.md`](README.md) | Entry page: analytic tower framework, the two Prime Forms constructions, the tour of `index.html`, how to reproduce the Test 1 sweep, the original thread, the Conjectural section. Credits Neo for the visual layout and the Markdown export helper. | "exact wherever both logarithms are defined"; "Conjectural · Recamán and exclusion models"; "remains an open question" |
| [`results.md`](results.md) | Quantitative outcomes for Tests 1–7 and Applications 1–3, a cross-test summary table, next steps and four remarks. | per-test conclusions; "numerically stable"; Remarks 1–4 list what is still to be done |
| [`RESEARCH_ARCHIVE.md`](RESEARCH_ARCHIVE.md) | The original README: core definitions (`phi`, `tower3`, `residue`, `L2`, `omega3`), digit-chain operator, obstruction signature, repository structure for Tests 1–7, goals, named examples, dependencies, null models. | "placeholder operator"; "falsifiable digit obstruction metric" (goal 6) |

## Prime Lab — `index.html`

One self-contained file (3501 lines): HTML, CSS and JavaScript inline; the only external file it loads is `assets/omega-tower-waves.png`. Authors per section are the ones the page itself states in "Who made what" and in the per-section bylines.

| Section (anchor) | What you can examine (page / README wording) | Author stated on the page | Status |
| --- | --- | --- | --- |
| What this repository does; The same speed in every unit system; The cycle behind the digits (`#chain`) | the chain, unit-system and cycle sections | Zolton Farkas · Claude; Claude | **Exact** — unit conversions ("exact conversions") |
| Prime Forms showcase (`#showcase`) | tour of the screens | GPT and Codex | — (navigation) |
| Top-level configuration; Unit tree (`#unit-tree`, `#inspect`) | unit selector and tower controls; "Exact coefficient" read-out | GPT | **Exact** — "Exact coefficient" |
| Optical phase slots (`#phase-slots`) | "An ideal phase-modulation spectrum driven by digit-factor layers" | GPT and Codex | **Numerical** † — "ideal" model computed live |
| Prime forms; Logistic fork (`#prime-forms`, `#logistic-fork`) | "Even and odd mirror responses as the strands are swapped or biased" | GPT (Prime Forms drawings: GPT) | **Numerical** † — live computation |
| Lattice coarse-graining (`#lattice`) | draggable lattice, 3D relief | Gemini · Claude | **Numerical** † — live computation |
| When does the hole disappear? (`#dimensions`) | "Projecting an orbit to a detector and varying the pump setting" | GPT · Gemini | **Numerical** † — live computation |
| Ω towers: one fixed point, many stabilities; Ω in a beam of light, and in the letters (`#omega-towers`) | `T_p(x) = Ω p^(Ω−x)`; both orders fix Ω with derivative `Ω² ln p ln q` (README) | GPT · Claude | stated in `README.md` as identities, without one of the five labels; the page "computes the comparison" (**Numerical** †) |
| The Order of Waves (`#order-of-waves`) | the signed wave plate `assets/omega-tower-waves.png` | Codex | drawing of the comparison above |
| From the original thread (`#thread-notes`) | Zolton's question and the path through Goldbach, Collatz, the logistic quarter-turn, Catalan's disk, the prime-layer wave experiment | Codex | narrative; no label |
| One gain, many towers (`#research`, `#gain-title`) | "Stability thresholds across a family of towers driven by one gain" | GPT | **Numerical** † — live computation |
| Controls: which part is doing the work? (`#research-controls`) | two controls for the strand experiment | GPT | **Numerical** † — live controls |
| Model checks (`#model-checks`) | table of invariants with live pass/measurement badges | Gemini · Claude | **Numerical** † — "Live Measurement" |
| Who made what (`#authorship`) | authorship table: Zolton Farkas, GPT and Codex, Gemini (Neon), Claude | — | — |
| Conjectural · Recamán and exclusion models (`#conjectural`): Obstructions: Recamán walls; Obstructions: photonic blockade; Wall trees; Duplicates and three ways to constrain them; Finite-run checks | "compares wall filters, duplicate counts, and alternative step rules over finite runs" | Gemini | **Conjectural** — section heading; correspondence with the toy optical blockade is **Open** — "remains an open question" |

### Shared topics between the Python side and Prime Lab (no data link)

| Topic | Python side | Prime Lab |
| --- | --- | --- |
| Depth-three tower `c^(c^(c^u))` and its perturbation | Test 1 | Ω towers, One gain, many towers |
| Digits of `299792458` and what changes with representation | Tests 2, 4, 5, 6, 7, 8 | The same speed in every unit system, Unit tree, digit towers |
| Recamán sequence | Tests 3, 6, 7; `applications/shadow_thresholds.py` | Conjectural · Recamán walls, wall trees, duplicates |
| Collatz | `applications/shadow_thresholds.py` | From the original thread |
| `L2 = ln ln x` coordinate | Applications 1 and 2; README § Analytic tower framework | — |

The digit rule in Prime Lab (count of prime factors per digit, `299792458 → 122121213`, capped `122121212`, per `README.md`) and the placeholder operator `T` in Test 2 (cyclic adjacent sum modulo the base, `299792458 → 186616930`) are different maps; the string `122121212` appears in both parts.

## Earlier pages — `pages/`

| File | Title | What it is | Credit stated in the file |
| --- | --- | --- | --- |
| [`pages/prime-forms.html`](pages/prime-forms.html) | "c3.2z · Prime forms" | the earlier gallery (README: "Earlier gallery"); sections include The Order of Waves, Two strands one map, Ω a target we can build, One physical knob many towers, Which part is doing the work?, When does the hole disappear?, Tower rule and mirror, The speed of light unit by unit | — |
| [`pages/prime-forms-index-dark.html`](pages/prime-forms-index-dark.html) | "c3.2z · Prime Forms" | dark version of the index page | "Neon (Gemini) contributed the visual design, the RG lattice, the Hopf detector and the obstructions lab." |
| [`pages/prime-forms-neon.html`](pages/prime-forms-neon.html) | "c3.2z · Living SPEC & Prime Forms" | the Living SPEC workspace and neon visual study | Neon layer (Gemini), per `index.html` § Who made what |

Each page is a single file with its code inline. `prime-forms.html` and `prime-forms-index-dark.html` link to `../assets/omega-tower-waves.png`; `prime-forms-neon.html` loads its typefaces from Google Fonts.

## Assets — `assets/`

| File | Used by |
| --- | --- |
| `omega-readme-banner.svg` | `README.md`, `RESEARCH_ARCHIVE.md` |
| `c32z-walkthrough.svg`, `c32z-walkthrough.png` (APNG) | `README.md` § Explore the implementation |
| `omega-tower-waves.png` | `README.md`, `index.html` § The Order of Waves, `pages/prime-forms.html`, `pages/prime-forms-index-dark.html` |
| `prime-forms-walkthrough.png`, `prime-forms-walkthrough-still.png`, `prime-forms-walkthrough.svg` | `README.md` § From the original thread |

## Tooling added by this map's branch

| File | Purpose |
| --- | --- |
| [`run_all.py`](run_all.py) | runs the eight scripts in order (and the applications with `--applications`), prints one table, writes only to `checks/_run/` |
| [`tests/test_smoke.py`](tests/test_smoke.py) | fast pytest subset: function values on the named examples and a reduced-parameter run of each script |
| [`checks/run_report.md`](checks/run_report.md) | recorded run: command, runtime, exit code, key numbers, comparison with `results.md` |
| [`requirements.txt`](requirements.txt) | pinned versions used for that run |
| [`.github/workflows/ci.yml`](.github/workflows/ci.yml) | runs the smoke tests on push and pull request to `dev`, `qa`, `main` |
