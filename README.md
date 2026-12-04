<div align="center">

<a href="https://encapsulatorp.github.io/c3._2z/"><img src="assets/omega-readme-banner.svg" alt="Omega Stability: layered logarithmic curves and power-tower geometry. Opens the live page." width="62%"></a>

# c3.2z

**Power tower composition in physical constants like the speed of light · Prime power tower composition Forms · Omega wave power towers**

Write the speed of light as a number, stack its digits into a tower of powers, then nudge the tower or change the units and watch what stays the same.

**[Live page](https://encapsulatorp.github.io/c3._2z/)** · **[Results](results.md)** · **[Map](MAP.md)** · **[Run it](#run-it)** · **[Mirror page](https://encapsulatorp.github.io/repos/c3._2z/)** · **[EncapsulatorP site](https://encapsulatorp.github.io/#home)**

<a href="https://encapsulatorp.github.io/c3._2z/"><img src="assets/prime-forms-walkthrough.png" alt="Animated walkthrough of the unit tree, prime towers, and Ω wave plate. Opens the live page." width="560"></a>

</div>

This project studies **how perturbations travel through power towers and what survives a change of representation**. The analytic framework uses iterated logarithms to measure how a perturbation at the output of a tower propagates back through its layers. Prime Forms extends that inquiry by changing the units used to write the speed of light and reversing the order of prime-indexed maps.

## Best results

[![Test 1 base sweep: the perturbation that reaches the seed of a depth-three tower falls from 0.970 at c = 1.01 to 4.65 × 10⁻¹³² at c = 2.5](assets/readme/tower-sweep.svg)](outputs/omega_stability/conclusions.md)

| # | Result | In one line | Status | Open it |
| ---: | --- | --- | --- | --- |
| 1 | **The digit tower of c** | `299792458` m/s → count prime factors per digit → `122121213`; with every exponent capped at two → `122121212` | Exact | [Unit tree](index.html#unit-tree) |
| 2 | **Each unit system has a cycle** | Metric values end, US customary values repeat every 42 digits, nautical values every 154 | Exact · whole-number arithmetic | [Every unit system](index.html#units-compared) |
| 3 | **A logarithm carries a nudge down one layer** | log<sub>b</sub>(x + δ) − log<sub>b</sub>(x) = ln(1 + δ/x) / ln b, wherever both logarithms are defined | Exact | [Test 1 script](omega_stability_tests.py) |
| 4 | **The blind spot at 8** | ω₃(c, x) = log<sub>c</sub>(x) − 3 gives ω₃(2, 8) = 0, because 8 = 2³ | Exact | [Test 3 summary](outputs/omega_stability3/summary.txt) |
| 5 | **Digit reversal has a clean carrier** | P<sub>b</sub>(rev) − P<sub>b</sub> = Σ dᵢ (b<sup>m−1−i</sup> − bⁱ); the reversal congruences held on 500 unseen samples per valid base | Exact identity · checked out of sample | [Test 8 summary](outputs/omega_stability8/summary.txt) |
| 6 | **Two prime layers, two orders** | T<sub>q</sub>∘T<sub>p</sub> and T<sub>p</sub>∘T<sub>q</sub> both fix Ω = W(1) ≈ 0.56714329 with slope Ω² ln p ln q; their half-difference starts at the second harmonic | Stated identity † · computed on the page | [Ω towers](index.html#omega-towers) · [wave plate](assets/omega-tower-waves.png) |
| 7 | **The tower computation is stable** | 100 direct-versus-stable comparison points agree to 1.66 × 10⁻¹⁰; across 1.01 ≤ c ≤ 2.5 the smallest remainder, 4.65 × 10⁻¹³², sits at the upper endpoint | Numerical | [Test 1 conclusions](outputs/omega_stability/conclusions.md) |
| 8 | **The double-log coordinate L₂ = ln ln x** | Gradient descent reaches loss 9.86 × 10⁻³² in 40 steps (raw coordinate: 2.000); Newton converges in 5 iterations (raw coordinate: 25) | Numerical † | [Applications](applications/) · [results](results.md) |
| 9 | **The first digit carries the stability split** | On 1000 random 9-digit strings at 250 decimal digits, first-digit Benford probability recovers the split with AUC 0.994 and accuracy 96.2% | Numerical † | [Test 5 summary](outputs/omega_stability5/summary.txt) |
| 10 | **Recamán at 8, against matched walks** | Recamán reaches 8 at index 16; 0.444 of matched random walks reach 8 within 64 terms; at base π Recamán sits at the 14.3rd percentile of the null | Numerical † | [Test 3 conclusions](outputs/omega_stability3/conclusions.md) |
| 11 | **Obstruction spectrum across bases** | Cross-layer disagreement rate 0.4710 on bases 10, 5, 2; peak-signature disagreement 0.7350 on bases 10, 7, 5, 3, 2; base 5 has the largest odd-prime peak delay, 0.4350; Recamán changes first-break signature 252 times, the matched walk 234 | Numerical † · numbers under owner review | [Test 6](outputs/omega_stability6/summary.txt) · [Test 7](outputs/omega_stability7/summary.txt) · [run report](checks/run_report.md) |
| 12 | **Recamán and exclusion models** | Wall filters, duplicate counts and alternative step rules compared over finite runs | Conjectural | [Recamán lab](index.html#conjectural) |

<sub>Order: exact statements first, then numerical records, then the conjectural part. Statuses use the repository's own wording, collected in [MAP.md](MAP.md#status-labels); † marks a label read from a description, for the owner to confirm. Row 11 quotes the committed `outputs/*/summary.txt`, which a fresh run reproduces; `results.md` records different values for Tests 6 and 7, and [checks/run_report.md](checks/run_report.md) sets the two side by side. The word "Proved" appears nowhere in this repository.</sub>

## Prime Lab · every tab

[`index.html`](index.html) is one self-contained page: no build step and no data files. The live copy is at **[encapsulatorp.github.io/c3._2z](https://encapsulatorp.github.io/c3._2z/)**. The main tour cycles through 17 stops; the Conjectural tab sits beside the tour.

| # | Tab | What you can examine | Open it |
| ---: | --- | --- | --- |
| 1 | **What it does** | The speed of light read as a power tower, digit by digit: the primes, their exponents, and the top | [live](https://encapsulatorp.github.io/c3._2z/#chain) · [source](index.html#chain) |
| 2 | **Every unit system** | One speed in each unit system: metric values end, US customary values repeat every 42 digits, nautical values every 154 | [live](https://encapsulatorp.github.io/c3._2z/#units-compared) · [source](index.html#units-compared) |
| 3 | **Cycle behind the digits** | Decimal remainders r → 10·r mod d beside doubling θ → 2θ mod 1, both computed with whole numbers | [live](https://encapsulatorp.github.io/c3._2z/#modular-cycle) · [source](index.html#modular-cycle) |
| 4 | **Unit tree** | The unit selector and tower controls, with the exact coefficient of each unit | [live](https://encapsulatorp.github.io/c3._2z/#unit-tree) · [source](index.html#unit-tree) |
| 5 | **Phase slots and read-back** | An ideal phase-modulation spectrum driven by digit-factor layers | [live](https://encapsulatorp.github.io/c3._2z/#phase-slots) · [source](index.html#phase-slots) |
| 6 | **Prime Forms** | The drawings that the tower settings produce | [live](https://encapsulatorp.github.io/c3._2z/#prime-forms) · [source](index.html#prime-forms) |
| 7 | **Logistic fork** | Even and odd mirror responses as the strands are swapped or biased | [live](https://encapsulatorp.github.io/c3._2z/#logistic-fork) · [source](index.html#logistic-fork) |
| 8 | **3D lattice** | A 32 × 32 field seeded by the digit heights; average adjacent cells to view it at coarser resolutions | [live](https://encapsulatorp.github.io/c3._2z/#lattice) · [source](index.html#lattice) |
| 9 | **Hopf detector** | Projecting an orbit to a detector and varying the pump setting | [live](https://encapsulatorp.github.io/c3._2z/#dimensions) · [source](index.html#dimensions) |
| 10 | **Ω towers** | One fixed point, many stabilities: every prime layer T<sub>p</sub> sends Ω to Ω | [live](https://encapsulatorp.github.io/c3._2z/#omega-towers) · [source](index.html#omega-towers) |
| 11 | **Ω light loop** | An ideal Beer–Lambert feedback loop x → e<sup>−g·x</sup> with fixed-point transmission W(g)/g | [live](https://encapsulatorp.github.io/c3._2z/#omega-light) · [source](index.html#omega-light) |
| 12 | **Wave plate** | The Order of Waves: the two orders 5 → 7 and 7 → 5 as sum and difference traces | [live](https://encapsulatorp.github.io/c3._2z/#order-of-waves) · [source](index.html#order-of-waves) |
| 13 | **From the thread** | Zolton’s original question and its path through Goldbach, Collatz, the logistic quarter-turn, Catalan’s disk and the prime-layer wave | [live](https://encapsulatorp.github.io/c3._2z/#thread-notes) · [source](index.html#thread-notes) |
| 14 | **Gain sweep** | Stability thresholds across a family of towers driven by one gain | [live](https://encapsulatorp.github.io/c3._2z/#gain-title) · [source](index.html#gain-title) |
| 15 | **Controls** | Which part is doing the work? Two controls for the strand experiment | [live](https://encapsulatorp.github.io/c3._2z/#research-controls) · [source](index.html#research-controls) |
| 16 | **Model checks** | A table of invariants with live measurements, and a button that copies the current settings | [live](https://encapsulatorp.github.io/c3._2z/#model-checks) · [source](index.html#model-checks) |
| 17 | **Who made what** | The author of every section of the page | [live](https://encapsulatorp.github.io/c3._2z/#authorship) · [source](index.html#authorship) |
| 18 | **Conjectural** | Recamán walls, photonic blockade, wall trees, duplicates and finite-run checks | [live](https://encapsulatorp.github.io/c3._2z/#conjectural) · [source](index.html#conjectural) |

<p align="center">
  <a href="assets/c32z-walkthrough.png">
    <img src="assets/c32z-walkthrough.svg" alt="Five scenes from Prime Lab" width="50%">
  </a>
</p>

<p align="center"><a href="assets/c32z-walkthrough.png">Animated walkthrough (APNG)</a> · <a href="assets/prime-forms-walkthrough-still.png">Still preview</a> · <a href="assets/prime-forms-walkthrough.svg">Animated SVG</a> · <a href="pages/prime-forms.html">Earlier gallery</a> · <a href="pages/prime-forms-index-dark.html">Dark version</a> · <a href="pages/prime-forms-neon.html">Living SPEC &amp; neon study</a></p>

## What is in here

Three parts share one subject: power towers, the digits of `299792458`, and Recamán.

```mermaid
flowchart LR
  subgraph PY["Python experiments"]
    T["omega_stability_tests.py … tests8.py<br/>eight numbered tests"]
    A["applications/<br/>three applications"]
  end
  subgraph OUT["Reference outputs"]
    O["outputs/omega_stability … 8/<br/>CSV · PNG · summary.txt"]
    AO["applications/outputs/"]
  end
  subgraph DOC["Write-ups"]
    R["results.md"]
    RA["RESEARCH_ARCHIVE.md"]
    M["MAP.md"]
  end
  subgraph WEB["Prime Lab · runs in the browser"]
    IDX["index.html<br/>18 tabs"]
    PG["pages/<br/>three earlier versions"]
    AS["assets/"]
  end
  subgraph TOOLS["Tooling"]
    RUN["run_all.py"]
    SM["tests/test_smoke.py"]
    CK["checks/run_report.md"]
  end
  T --> O
  A --> AO
  O --> R
  AO --> R
  R --- RA
  M -. describes .-> PY
  M -. describes .-> WEB
  IDX --> AS
  PG --> AS
  RUN -. runs .-> PY
  SM -. imports and runs .-> PY
  RUN -. recorded in .-> CK
```

| Module | Question it answers | Writes to | Status |
| --- | --- | --- | --- |
| [Test 1](omega_stability_tests.py) | Is the depth-three residue computation stable across z and c, and where does the base sweep place its minimum? | [`outputs/omega_stability/`](outputs/omega_stability/) | Numerical · the log update is Exact |
| [Test 2](omega_stability_tests2.py) | Does the seed `299792458` give a base-invariant chain under a digit operator T? Null model of the placeholder rule | [`outputs/omega_stability2/`](outputs/omega_stability2/) | Open · null model Numerical † |
| [Test 3](omega_stability_tests3.py) | Is x = 8 a blind spot at base 2, and how does Recamán's visit to 8 compare with matched random walks? | [`outputs/omega_stability3/`](outputs/omega_stability3/) | Exact for the blind spot · Numerical † for the comparison |
| [Test 4](omega_stability_tests4.py) | Does a normalized entropy score separate the named digit states? | [`outputs/omega_stability4/`](outputs/omega_stability4/) | Numerical † |
| [Test 5](omega_stability_tests5.py) | How do base 10 and the prime shadows 5 and 2 compare at 250 decimal digits, and which cheap digit features predict the split? | [`outputs/omega_stability5/`](outputs/omega_stability5/) | Numerical † |
| [Test 6](omega_stability_tests6.py) | Multi-base obstruction signature on bases 10, 5, 2; Recamán against a matched walk | [`outputs/omega_stability6/`](outputs/omega_stability6/) | Numerical † |
| [Test 7](omega_stability_tests7.py) | The same on bases 10, 7, 5, 3, 2, with a first-break depth beside the peak | [`outputs/omega_stability7/`](outputs/omega_stability7/) | Numerical † |
| [Test 8](omega_stability_tests8.py) | A 16-item modularity checklist for the digit-reversal map used by Tests 6 and 7 | [`outputs/omega_stability8/`](outputs/omega_stability8/) | Exact identity · controls Numerical † |
| [Application 1](applications/heavy_tailed_ml_optimization.py) | Gradient descent in L₂ beside raw x | [`applications/outputs/heavy_tailed_ml_optimization/`](applications/outputs/heavy_tailed_ml_optimization/) | Numerical † |
| [Application 2](applications/pathological_root_finding.py) | Newton's method in L₂ beside raw x | [`applications/outputs/pathological_root_finding/`](applications/outputs/pathological_root_finding/) | Numerical † |
| [Application 3](applications/shadow_thresholds.py) | A log-level jump score on Recamán and Collatz(27) | [`applications/outputs/shadow_thresholds/`](applications/outputs/shadow_thresholds/) | Numerical † |
| [Prime Lab](index.html) | The interactive page: 18 tabs, listed above | runs in the browser | Exact, Numerical † and Conjectural tabs, per [MAP.md](MAP.md#prime-lab--indexhtml) |

Each script is self-contained and takes `--output-dir`. The Python side and Prime Lab share topics and exchange no data; [MAP.md](MAP.md) has the full table, the named examples and the shared topics.

## Try it yourself

<details>
<summary><b>Try 1 · Build the digit tower by hand</b> — take <code>299792458</code> and count prime factors digit by digit</summary>

Count prime factors with multiplicity in each digit. A prime counts once; 4 = 2² and 9 = 3² count twice; 8 = 2³ counts three times.

| Digit | 2 | 9 | 9 | 7 | 9 | 2 | 4 | 5 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Count | 1 | 2 | 2 | 1 | 2 | 1 | 2 | 1 | 3 |

Read the counts in order: `122121213`. Cap each count at two and the last digit changes: `122121212`.

**Result (exact):** the single change is the third factor of 2 in 8 = 2³. Change the unit in the [unit tree](index.html#unit-tree) and the digits, and the tower, change with it; the speed is the same physical quantity throughout.
</details>

<details>
<summary><b>Try 2 · The blind spot at 8</b> — what is log<sub>2</sub>(8) − 3, and what happens at base √2?</summary>

The depth-three alignment residual is ω₃(c, x) = log<sub>c</sub>(x) − 3.

- Base 2: 2³ = 8, so log₂(8) = 3 and ω₃(2, 8) = 0.
- Base √2: (√2)⁶ = 8, so log<sub>√2</sub>(8) = 6 and ω₃(√2, 8) = +3.

The Recamán sequence 0, 1, 3, 6, 2, 7, 13, 20, 12, 21, 11, 22, 10, 23, 9, 24, 8 reaches 8 at index 16; you can write it out by hand.

**Result (exact):** ω₃(2, 8) = 0 because 8 is a perfect dyadic cube. Test 3 then compares Recamán with matched random walks at the other bases: `python omega_stability_tests3.py --output-dir /tmp/omega3`.
</details>

<details>
<summary><b>Try 3 · A tower you can do in your head</b> — c = 2, z = ½</summary>

The seed is u = 2z and the tower is c^(c^(c^u)). With z = ½ the seed is u = 1, and with c = 2:

2¹ = 2, then 2² = 4, then 2⁴ = 16.

Taking log₂ three times walks back down: 16 → 4 → 2 → 1. Test 1 sends a small perturbation ε = 10⁻⁶ down the same three steps and records what arrives at the seed.

```bash
python -m pip install -r requirements.txt
python omega_stability_tests.py --output-dir /tmp/omega-stability
```

**Result (numerical):** in the recorded sweep at z = 1 the remainder falls from 0.970 at c = 1.01 to 4.65 × 10⁻¹³² at c = 2.5, the curve drawn above.
</details>

<details>
<summary><b>Try 4 · One fixed point for every prime</b> — put x = Ω into T<sub>p</sub>(x) = Ω·p<sup>Ω−x</sup></summary>

Ω = W(1) ≈ 0.56714329 solves Ω = e<sup>−Ω</sup>.

At x = Ω the exponent Ω − x is zero, so p⁰ = 1 and T<sub>p</sub>(Ω) = Ω for every prime p. Both orders T<sub>7</sub>∘T<sub>5</sub> and T<sub>5</sub>∘T<sub>7</sub> therefore fix Ω, with the same slope Ω² ln 5 ln 7 there.

**Result:** the two orders agree to first order and separate at second order; the [Ω towers tab](index.html#omega-towers) computes the comparison and [The Order of Waves](assets/omega-tower-waves.png) draws it.
</details>

### Run it

<details>
<summary><b>All eleven scripts with one command</b> — about 25 seconds</summary>

```bash
python -m pip install -r requirements.txt
python run_all.py --quick            # reduced parameters, a few seconds
python run_all.py --applications     # default parameters, eight tests and three applications
python -m pytest tests -q            # 21 smoke tests
```

`run_all.py` prints one table (exit code, runtime, key numbers, comparison with the committed summaries) and writes to `checks/_run/`, leaving `outputs/` as it is. A recorded run is in [checks/run_report.md](checks/run_report.md).
</details>

## Next steps

Research directions and proposals, in the repository's own terms. The first four come from the remarks in [results.md](results.md); the proposals come from the [steward handoff](docs/handoffs/pilot-steward-handoff.md).

| Path | Why it matters | Next decisive step | Status |
| --- | --- | --- | --- |
| The real digit operator T | Test 2 runs on a placeholder rule (cyclic adjacent sum modulo the base, `299792458` → `186616930`); the chain in the [research archive](RESEARCH_ARCHIVE.md) starts `299792458` → `133732252` | Put the intended one-line rule into `T(...)` in [Test 2](omega_stability_tests2.py) and rerun the cross-base and null-model comparison | Open |
| Obstruction beyond the first digit | First-digit Benford probability reaches AUC 0.994 in Test 5 | Stratify samples by leading digit and recompute the AUC within each stratum | Open · numerical |
| First-break depth between prime bases | With base 10 as reference the first-break disagreement rate is 1.000 | Compare first-break depths between prime bases, for example base 5 against base 7 | Open · numerical |
| Recamán at non-dyadic bases | At base π Recamán sits at the 14.3rd percentile of the null | Run 10,000 null walks at bases e and π for a p-value | Open · numerical |
| One reference for Tests 6 and 7 | `results.md` and the committed summaries record different values | Owner chooses the reference; the other gets a dated note | Proposal · owner decision |
| Recamán and the toy optical blockade | A quantitative correspondence would link the conjectural tab to the optical model | State the correspondence to be tested and the finite runs that would measure it | Conjectural · open question |
| A shared `omega/` package | `auc_score`, `recaman_sequence`, `canonicalize_coefficients` and the named constants exist in several scripts | Move identical copies first (`constants`, `stats`), with the committed summaries as acceptance check | Proposal |
| One registry of experiments | The archive and `results.md` list seven tests; `run_all.py` lists eight | One `experiments.toml` feeding the runner, the smoke tests and the map | Proposal |
| A bridge between the scripts and Prime Lab | The two parts share topics and exchange no data | A links panel or an `outputs/index.json` the page can read; a change for the page's authors and the owner | Proposal |

## Help pages

The background, kept from the earlier README. Open what you need.

<details>
<summary><b>Analytic tower framework</b> — the seed, the tower and the exact log update</summary>

Start with the seed $u=2z$ and the depth-three tower $c^{c^{c^u}}$. Taking a logarithm transfers an additive perturbation back one layer. For a layer with base $b$ and unperturbed output $x$, the update is exact wherever both logarithms are defined.

$$
\log_b(x+\delta)-\log_b(x)=\frac{\ln(1+\delta/x)}{\ln b}.
$$

The script applies this update through the tower to recover the perturbation at the seed. It also sweeps the base to ask whether the response selects an interior minimum. In the recorded sweep at $z=1$, over $1.01\le c\le 2.5$, the smallest absolute remainder was at the upper endpoint. [Sweep results and validation](outputs/omega_stability/conclusions.md)

The earlier work also uses $L_2(x)=\ln\ln x$ as a coordinate for numerical optimization and root-finding. The [research archive](RESEARCH_ARCHIVE.md) preserves the original README, experiment inventory, and null models.

</details>

<details>
<summary><b>Two constructions in Prime Forms</b> — units change the digit tower; order changes the wave</summary>

**A change of units changes the digit tower.** Write the vacuum speed of light as `299792458` in metres per second. Counting prime factors with multiplicity in each digit gives `122121213`. Capping each count at two gives `122121212`. The single change is the third factor of $2$ in $8=2^3$. You can reproduce the calculation with the unit selector and tower controls. The speed is the same physical quantity throughout, and the encoding depends on the displayed number.

**Reversing two layers preserves the slope and changes the wave.** Let $\Omega=W(1)$ and set $T_p(x)=\Omega p^{\Omega-x}$ for prime $p$. Both compositions $T_q\circ T_p$ and $T_p\circ T_q$ fix $\Omega$ and have derivative $\Omega^2\ln p\ln q$ there. For distinct primes their second derivatives differ. With a small sinusoidal input around $\Omega$, the mean-subtracted half-difference of the two outputs therefore has a leading second harmonic. The Ω towers screen computes the comparison, and [The Order of Waves](assets/omega-tower-waves.png) draws it.

</details>

<details>
<summary><b>Explore the implementation</b> — opening Prime Lab from a local checkout</summary>

Open [index.html](index.html) in a browser from a local checkout to run Prime Lab. The gallery combines a draggable lattice, prime forms, and feedback experiments. Neo developed the visual layout and the helper that exports the current settings and live checks as a Markdown specification. The main tour cycles through 17 stops, including [From the original thread](index.html#thread-notes).

| Screen | What you can examine |
| --- | --- |
| [Optical phase slots](index.html#phase-slots) | An ideal phase-modulation spectrum driven by digit-factor layers |
| [Logistic fork](index.html#logistic-fork) | Even and odd mirror responses as the strands are swapped or biased |
| [Hopf detector](index.html#dimensions) | Projecting an orbit to a detector and varying the pump setting |
| [Gain sweep](index.html#gain-title) | Stability thresholds across a family of towers driven by one gain |

<p align="center">
  <a href="assets/c32z-walkthrough.png">
    <img src="assets/c32z-walkthrough.svg" alt="Five scenes from Prime Lab" width="50%">
  </a>
</p>

[Animated walkthrough (APNG)](assets/c32z-walkthrough.png)

</details>

<details>
<summary><b>Reproduce the analytic sweep</b> — Test 1 in two lines</summary>

```bash
python -m pip install numpy matplotlib
python omega_stability_tests.py --output-dir /tmp/omega-stability
```

The [reference outputs](outputs/omega_stability/) include the base sweep, the perturbation profiles, and a comparison against direct evaluation. The [applications](applications/) show the double-log coordinate in optimization and root-finding.

</details>

<details>
<summary><b>From the original thread</b> — where the project started</summary>

The project grew from Zolton’s question about which patterns in the digits of the speed of light could survive a change in representation. The [original walkthrough](index.html#thread-notes) follows that question through the Goldbach and Collatz examples, the logistic quarter-turn, Catalan’s disk, and the prime-layer wave experiment.

[![Animated walkthrough of the unit tree, prime towers, and Ω wave plate](assets/prime-forms-walkthrough.png)](assets/prime-forms-walkthrough.png)

[Still preview](assets/prime-forms-walkthrough-still.png) · [Animated SVG](assets/prime-forms-walkthrough.svg) · [Earlier gallery](pages/prime-forms.html)

</details>

<details>
<summary><b>Conjectural · Recamán and exclusion models</b></summary>

The [Recamán lab](index.html#conjectural) compares wall filters, duplicate counts, and alternative step rules over finite runs. Each count refers to the selected rule and step count. A quantitative correspondence with the toy optical blockade remains an open question.

</details>

<details>
<summary><b>Where things are</b> — map, runner, run report, smoke tests</summary>

- [MAP.md](MAP.md) lists every script, output folder and page: the question each one answers, what it reads and writes, which part of `results.md`, this README or `index.html` it backs, and its status in the repository's own wording.
- [run_all.py](run_all.py) runs the eight `omega_stability_tests*.py` scripts in order and prints one summary table: `python run_all.py` (add `--applications` for the three application scripts, `--quick` for reduced parameters). It writes to `checks/_run/` and leaves `outputs/` as it is.
- [checks/run_report.md](checks/run_report.md) records a full run: command, runtime, exit code and key numbers for each script, next to the numbers in `results.md`.
- Smoke tests: `python -m pip install -r requirements.txt` then `python -m pytest tests -q`.

</details>

---

**Still open:** the real operator T behind the digit chain; an interior canonical base c* (the recorded sweep over 1.01 ≤ c ≤ 2.5 places its minimum at the upper endpoint); what the obstruction signature measures beyond the first digit; a quantitative correspondence between the Recamán lab and the toy optical blockade.

## Credits

The project grew from Zolton’s question about which patterns in the digits of the speed of light could survive a change in representation. The page lists [who made what](index.html#authorship), section by section: Zolton Farkas · GPT and Codex · Gemini (Neon) · Claude. Neo developed the visual layout and the helper that exports the current settings and live checks as a Markdown specification. Every credit and signature stays attached to its work.

[The README as it stood before 4 December 2026](docs/README-before-2026-12-04.md) · [Research archive](RESEARCH_ARCHIVE.md) · [Module map](MAP.md) · [Figure generator](assets/readme/make_tower_sweep.py)
