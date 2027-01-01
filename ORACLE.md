# The rung-0 oracle — written before any code

This file is the quality bar for rung 0 (grader-first: the oracle exists and is
validated before any flight model is written). Every check below is inspectable
by an outside critic: a published number, a stated tolerance, and a planted
fault that proves the check can fail. **Tolerances may not be widened without a
written justification in this file recording the measured discrepancy and why
it is print-rounding rather than a defect.**

## Observer measurements for EigenScript v0.49.1

These results supersede the earlier observer interpretations below.
The aircraft equations, truth rows, read populations and tolerances are unchanged.

### Swarm and controls

**Complete blindness at cadence 74 is refuted.** A window spanning
0.79 period can include two reversals with absolute net movement at
most 0.35 times the path (EigenScript #3206). Aircraft 0 at spread .02
detects 5/99. The other three cells detect 4/99 each, giving **17/396**
in each of rad, deg and mrad. No false all-clear appears in 96 rows.
All four aircraft/spread signatures agree at seven cadences. Only 74
differs by one read, refuting both exact collapse there and the old
differences at 124 and 148.

**The one-detection phase bound is refuted.** At offsets 0, 7, 18, 37,
55 and 66, aircraft 0 detects 4, 5, 5, 5, 4, 5 and aircraft 1 detects
4, 4, 5, 5, 4, 5. Each denominator is 99 at the first two offsets
and 98 elsewhere. All twelve cells detect, for **55/1180** overall.

**Complete separation from noise is refuted.** Both channels trigger
at 74, though noise triggers much more often. At 104 both saturate.
The cadence profiles distinguish these inputs. All twelve live cells
show a strong cadence response, refuting the flat radian exception.
Quiet trim and monotone controls still give zero detections.

| Full-window detections | 74 | 84 | 94 | 104 | 114 | 124 | 134 | 148 |
|---|---|---|---|---|---|---|---|---|
| ac0, .05, degrees | 4/99 | 52/86 | 61/76 | 67/67 | 60/61 | 54/55 | 49/50 | 44/45 |
| Matched noise | 96/98 | 85/85 | 75/75 | 66/66 | 60/60 | 54/54 | 49/49 | 44/44 |

The shared profile binding mixes aircraft. It produces 0, 5978 and
23986 oscillations at N=1, 4 and 16. Wider folding accounts for the
increases. At N=2, ceilingmore produces 1278 because raw-step divergence
takes precedence on 1717 alternating-drift windows (EigenScript #3208).
These counts measure interleaving. They do not grade aircraft motion.

### Closed-loop supervision

Each oscillating verdict selects gain for subsequent steps. Restoring
only the 0.30 cutoff makes the first differing verdict improving instead
of oscillating on c102, p365 and p370. The totals below measure new
closed-loop trajectories. Indices and index sums are zero-based.

| Stream | Reads | Oscillating indices | Other verdicts | Runs / longest |
|---|---:|---|---|---|
| c010 | 300 | none | 128 diverging, 104 converged, 28 stable, 3 equilibrium, 37 improving | 16 / 75 |
| c102 | 29 | 12, 15, 16, 17, 18, 19 | 3 diverging, 3 stable, 5 moving, 12 improving | 7 / 12 |
| p365 | 109 | 16, 29, 106 | 97 moving, 9 improving | 12 / 76 |
| p370 | 108 | 16, 41, 42, 54, 67, 101, 105 | 92 moving, 9 improving | 18 / 33 |

The blind c102 and first-sighting-at-3.70 s claims are **refuted**.
c100 and c102 each trigger six times starting at 12. Both phugoid
cadences trigger at 16 (62.05 and 62.90 s respectively). The sparse
sweep cannot establish disjoint physical bands. p045 and p100 give no
oscillations and 365/888 and 118/400 diverging respectively. Inner-loop
chatter remains refuted with zero engagements and 3941/8000 diverging.
Matched supervision still flickers 17 times.

Scaling the observed seed and samples by 1000 changes 135, 54 and 3
labels on c010, c020 and c102 respectively. All SP streams remain
BELOW-FLOOR. Halving the initial SP excitation changes 4, 43 and 0
labels respectively. Halving the phugoid excitation changes 4/109 on
p365 and 6/108 on p370. This refutes p365 invariance. Both are empirical.
Neither phugoid edge stream changes under unit conversion.

**Sensitivity (EigenScript #3210).** Suppressing the modulated-decay
veto locally restores c010 to 140 diverging and 92 converged. With the
v0.49.1 veto (#3207/#3211) the exact baseline is 128/104. Keep the
physical seed and multiply each observed pitch rate by
`1 + ε cos(7.1 i)` at zero-based index i. Equivalently, the probe adds
`q * ε * cos(7.1 i)` to q. At ε of 1e-10, 1e-9 and 1e-8 the counts
are 128/104, 127/105 and 140/92. Slow modulation with envelope rates
between 0.96 and 1 can change diverging, stable or converged. The pins
apply to unperturbed inputs only. c020 reproduces the old 62/15 and
remains unchanged under these probes.

The AP suite checks 261 assertions, including onset for p365 and
oscillating index sums for both phugoid edges. All 20 AP plants retain
exact red sets. P3 checks 72 sites with 64 plants. The moving donors
for c3 and c21 yield 12 and 16 false-clear diagnostics respectively,
plus one unit mismatch each. The tail plants return five detections
to moving because the original donor bucket is empty.


**Runtime provenance:** observer verdicts, seeds and timing measurements in
older rung narratives are historical v0.43.0 results unless explicitly
re-graded. The final “Re-grade against EigenScript main” section records
the archived a7a4ca3 result; its round-2 seed/floor/coverage corrections
supersede the affected older interpretations within that epoch. The
current-runtime ledger below distinguishes current observations and the
revised mandatory work/budget contract; historical tables stay verbatim.

## Source of truth

Caughey, David A., *Introduction to Aircraft Stability and Control*, Course
Notes for M&AE 5070, Cornell University, 2011.
<https://courses.cit.cornell.edu/mae5070/Caughey_2011_04.pdf>
§5.2–5.3 (equations 5.48–5.101). Caughey's data is from Nelson, *Flight
Stability and Automatic Control*, 2nd ed. (his ref [2]), whose 747 tables trace
to Heffley & Jewell, *Aircraft Handling Qualities Data*, NASA CR-2144 (1972).

Airframe: **Boeing 747, Mach 0.25 powered-approach configuration, standard sea
level** (Caughey eq. 5.48). Chosen over the proposal's example airframes
(Navion / Cessna-182) because this is the one public dataset where the source
publishes *every link of the chain* — nondimensional coefficients, dimensional
derivatives, the assembled state matrices, the characteristic quartics, their
roots, and the derived mode quantities — so each stage of our pipeline has an
independent printed answer, not just the endpoints. The full input data is in
`DERIVATIVES.md` and `data/b747_approach.eigs`.

## The pipeline under test

```
nondimensional coefficients + flight condition       (primary data, exact)
  → dimensional stability derivatives                (L1)
  → longitudinal / lateral state matrices A          (L2)
  → characteristic quartic coefficients              (L3)
  → roots (complex)                                  (L4)
  → mode quantities: ωn, ζ, T, t_half, N_half        (L5)
```

and, independently, the **measurement scripts** that will grade rung-1+
trajectories (M1–M3 below).

## Checks and tolerances

Printed values are rounded; the source computed later stages from unrounded
intermediates (verified by hand for A33: rebuilding from the printed Mẇ =
−0.0002 gives −0.4906, from the unrounded −0.000241 gives the printed
−0.5015). So each stage is computed from **our own unrounded chain** and
compared against the printed value at that stage, with tolerance = print
rounding plus a small margin.

Per-value tolerance rule, used by every L-check: with d = number of decimal
places in the printed value, pass iff
`|ours − printed| ≤ 0.7·10⁻ᵈ` **or** `|ours − printed| ≤ 0.0015·|printed|`.

### L1 — dimensional derivatives (vs Caughey eq. 5.51 and 5.91)

Longitudinal: Xu=−0.0212, Xw=0.0466, Zu=−0.2306, Zw=−0.6038, Zẇ=−0.0341,
Zq=−7.674, Mu=0.0, Mw=−0.0019, Mẇ=−0.0002, Mq=−0.4381.
Lateral: Yv=−0.0999, Yp=0.0, Yr=0.0, Lv=−0.0055, Lp=−1.0994, Lr=0.2468,
Nv=0.0012, Np=−0.0933, Nr=−0.2314; ix=−0.1559, iz=−0.0492.

### L2 — state matrices (vs eq. 5.52 and 5.93)

All 16 entries of each printed A, same per-value rule. The folding conventions
(Zẇ and Mẇ absorption in the longitudinal rows; Ixz cross-inertia priming in
the lateral rows) are exactly what these entries pin down.

### L1U/L2U — formula-term unit checks on a synthetic all-nonzero dataset

53 checks driving `dim_derivs_*` and `a_*` with a SYNTHETIC dataset in which
every coefficient is nonzero and θ₀ = 0.2, compared at **10⁻⁹ relative**
against expectations computed by an independent double-precision
implementation of the same published formulas (Python; generated, not
hand-transcribed). Exists because round-6 review multiplied a wrong moment
arm into the Mu term and swapped tan θ₀ → sin θ₀ and the whole suite stayed
green: the 747 dataset has zeros exactly where those terms live
(C_mu = C_Lu = C_Du = C_yp = C_yr = 0, θ₀ = 0), and P8 cannot help — a wrong
formula on poisoned data fails against the published values exactly like a
right one. P8 additionally poisons the synthetic dataset (including the
u₀-cancelling C_Lα̇/C_mα̇ terms, whose independence from u₀ was itself
measured here) so the family is red-coverable; its 10 structural entries
join the manifest exemption list.

### CU / L5.unit extensions (rounds 6–7)

Direct unit checks on the numeric internals that the chain oracles are
structurally blind to, each bought by a survived mutation:

- **CU (11 checks):** `cadd`/`csub`/`cdiv`/`cmul`/`cmag`/`poly4_eval` against hand-computed
  values at 10⁻⁹ — round-7 review HALVED cdiv's denominator and everything
  stayed green, because Durand–Kerner self-corrects under delta scaling, so
  residual/Vieta/root-match oracles never see the helpers. (This also makes
  GAPS.md's "validated here" claim for the complex helpers true directly,
  not just transitively.) Inputs scale under P8 while the wants stay fixed —
  an expectation written in terms of the plant's scale would track it and
  never fail (measured on the first attempt, then rewritten).
- **L5.unit.thresh (4 checks):** the oscillatory/real classification
  threshold (`osc_im_threshold`, 10⁻⁶) pinned from BOTH sides — a pair at
  im = 2·10⁻⁶ must classify oscillatory, at 5·10⁻⁷ real. Round-7 drifted
  the inline constant 10⁵× with every check green. Literal-fed, no data
  plant can move them: manifest class structural.
- **L5.unit stability contract (4 checks):** stable entries carry
  t_half = ln2/(−re), unstable ones t_double = ln2/re (both mode kinds),
  ζ < 0 for an unstable pair — round-7 gutted `t_double` to 999.0 and no
  check ever exercised an unstable root; the modes_of doc-comment also
  described a t_half<0 encoding the code never implemented (fixed).

### L3 — characteristic quartics (vs eq. 5.53 and 5.94)

Longitudinal: λ⁴ + 1.1066λ³ + 0.7994λ² + 0.0225λ + 0.0139.
Lateral:      λ⁴ + 1.4385λ³ + 0.8222λ² + 0.7232λ + 0.0319.
Same per-value rule, applied to each coefficient.

### L4 — roots (vs eq. 5.54 and 5.95)

Longitudinal: short period −0.5515 ± 0.6880i; phugoid −0.00178 ± 0.1339i.
Lateral: Dutch roll −0.08066 ± 0.7433i; roll −1.2308; spiral −0.04641.
Per-value rule on each real and imaginary part, from OUR quartic.

Additionally the root finder alone is checked on the PUBLISHED quartic
coefficients three ways:
1. **Residuals**: |p(z)| ≤ 10⁻¹⁰ for every returned root — exact, no
   rounding dependence.
2. **Vieta**: Σroots = −c1 and Πroots = c4, each to 10⁻¹⁰ — exact.
3. Match to the published roots with **5·10⁻⁴ absolute** per component.
   *Justification for the wider tolerance (measured 2026-08-23, first run):*
   the published roots were computed from unrounded coefficients; rooting the
   printed (rounded) quartic shifts the phugoid pair by up to 2.1·10⁻⁴ on the
   imaginary part (0.13368934 vs printed 0.1339) and 9.1·10⁻⁶ on the real
   part — c4 alone is printed 0.29% off its unrounded value and the small
   phugoid pair absorbs most of that. 5·10⁻⁴ covers the measured rounding
   shift with ~2× margin while still flipping on plant P2's +1% coefficient
   perturbation (which moves the Dutch-roll pair by ~10⁻²).

### L5 — mode quantities (vs eq. 5.55–5.56, 5.96–5.101)

ζ_sp=0.6255, ωn_sp=0.882 s⁻¹, T_sp=9.13 s; ζ_ph=0.0133, ωn_ph=0.134 s⁻¹,
T_ph=46.9 s; ζ_DR=0.1079, ωn_DR=0.7477 s⁻¹, T_DR=8.45 s, N½_DR=1.016;
t½_roll=0.563 s, t½_spiral=14.93 s. Same per-value rule.

### M1 — period estimators on synthetic signals

Two independent estimators (extrema-spacing with parabolic refinement —
round 18 replaced positive-peaks-of-detrended after demonstrating a false
REFUSAL inside the 2% claim at ζ=0.30, φ near 2π, 3.2–4.6-cycle windows:
the envelope mean that detrend subtracts pushed decayed peaks under the
amplitude floor; extrema of the raw signal are baseline-free, the same
cure the damping estimators got in round 1, and the failing corner is now
grid row z30_phi60;
Hann-windowed DFT with the peak taken as the largest LOCAL spectral maximum,
sub-bin interpolated, via `lib/engineering.dft`) on synthetic damped
sinusoids `e^(−ζωn t)·cos(ωd t + φ)` with known truth, over a grid covering
the published regimes: ζ ∈ {0.013, 0.107, 0.30}, phases φ ∈ {0, 1.0, 2.0,
4.5} at ζ = 0.107 and φ ∈ {0, 1.5, 2.5, 5.0} at ζ = 0.30, a DC offset case, and
DC offset cases of BOTH signs (historical: they were added when round-8
gutted `detrend` under the old positive-peaks estimator; since the
round-18 extrema rewrite the period estimator is baseline-free by
construction, and `detrend` — now serving only the DFT path — was
re-measured in round 19 as genuinely clean-signal-invisible there, within
0.07% even at dc=100, so it moved to the known-unpinned ledger), and an
off-grid window length (n=360). Pass: measured T within **1%** of truth
for ζ ≤ 0.11, **2%** at ζ = 0.30 (both estimators).

*History (all bought by measurement, 2026-08-23):* the first DFT
implementation used a rectangular window; it carried a −4.0% image-leakage
bias at ζ = 0.30, and round-1 blind review then demonstrated it breaking the
1% claim *inside* the stated regime at off-grid phases (+1.09% at φ=4.5) and
window lengths (−1.33% at n=360) — the original grid's two phases sat in
good pockets, so the written claim was wider than the tested claim. The
Hann window fixed both (worst off-grid error 0.043%; ζ = 0.30 bias +0.23%).
Round-3 review then found the same claim-wider-than-grid vice one regime
over: at ζ = 0.30 with φ ∈ {1.5, 2.5, 5.0} the *global*-peak picker falsely
REFUSED ("fewer than 3 cycles" with 6.07 cycles in window) because the
decaying envelope's monotone leakage skirt at bin 1 (mag 2.25) beat the mode
peak at bin 6 (mag 1.80). The picker now takes the largest LOCAL spectral
maximum — a skirt has no local max, a mode does — measured to 0.25% worst
across the full phase sweep at ζ = 0.30 with every refusal pin intact. Each
review round's breaking phases became permanent grid rows.

### M2 — damping estimators on synthetic signals

Log-decrement (successive half-period spans) for ζ ≤ 0.30: the estimator's
stated guarantee is **5%** relative, but the grid checks run at **0.5%** —
round-5 review gutted the exact conversion `δ/√(4π²+δ²)` to its small-angle
approximation `δ/2π` (a systematic +4.83% at ζ = 0.30) and the 5% rows let
it through while this file claimed 0.01% capability; measured estimator
error is ≤ 0.013%, so 0.5% pins the exact formula with 38× margin. Envelope
least-squares fit for the heavy case ζ = 0.6255 (log-decrement runs out of
usable ratios): ζ within **10%** relative (its own small-angle mutant is
+28% at this ζ and is caught). Aperiodic: exponential-fit t½ within **2%**
on pure decays with the published roll/spiral rates, including near-boundary accepting rows
at exactly the declared minimums — 8 usable samples for the exponential
fit and 2 spans for log-decrement (round-11 raised the 8 to 400 and
round-12 to 12 and the 2-span floor to 4, and round-15 the DFT length
floor to 100 — all all-green, because every accepting row sat far above
the minimum; the dr_n50 row now pins the DFT length floor too; the exact-boundary rows pin the
declared constants against RAISING, and a 7-sample refusal row pins the
8-sample floor against LOWERING — round-13 dropped it to 6 all-green
between the 5-sample refusal and 8-sample acceptance rows; the round-8
bin-3 lesson applied to acceptance minimums, both directions).

**Small signals (#20).** The two new manifest rows keep the same
tolerances as the original cases. `M2.thalf.amp_tiny` starts at
1e-12 and halves each second for 40 samples spaced 0.1 s apart.
`M2.envelope.amp_tiny` scales the heavy oscillator to amplitude
1e-12. On the release pin the old cutoff refused both. P4 moves
the half-life by 5% and P5 replaces the damping estimate with 0.05.
Each planted fault must also fail its new row.

*Known-unpinned implementation details (recorded rounds 5–6, deliberate):*
(a) the span-AVERAGING inside both period and damping estimators,
(b) the parabolic AMPLITUDE refinement in `find_extrema` (the TIME half
graduated to PINNED with the round-18 extrema rewrite — its removal now
reds the 0.1% peaks rows; round-14 had measured it unpinnable under the
old estimator),
(c) the `1e-6·hmax` floor in `half_spans` and the `abs` in `sig_absmax`
(the old `find_peaks` 1e-3 floor left with the round-18 rewrite),
(d) `detrend` on the DFT path (round-19: gutting it stays within 0.07%
even at dc=100 — the Hann window concentrates the offset in bins 0–2 and
local-max picking ignores it),
(e) `find_extrema`'s one-sample edge exclusion width,
(f) the relative `1e-9·m` sample floor in `t_half_exp` for noise rejection,
and (g) the span midpoint-vs-endpoint timestamp convention in `half_spans` (round-23:
both survive mutation on clean signals — a uniform time shift cancels in
every slope/ratio consumer; noise rows at rung 1 are the honest pin).
Removing any of these moves clean-signal errors but keeps them far under
any honest tolerance. All earn their keep on noisy signals, which enter
the grid at rung 1; pin them then with noise rows rather than pretending a
clean-signal tolerance can see them.

*Design note bought by measurement (2026-08-23):* the first implementation
detrended by the window mean and took ratios of positive-peak amplitudes; on
a *decaying* signal the mean is a phase-dependent baseline and biased ζ by
+21% (φ=0) to −37% (φ=1) at ζ = 0.107. Both damping estimators therefore
work on **peak-to-trough spans of the raw signal** — successive-extrema
differences are exactly self-similar for a damped sinusoid and any constant
baseline cancels, which is also what lets the heavy-damping case keep three
usable spans where the |detrended| envelope had lost its tail to the
baseline shift. After the change the grid measures ζ to better than 0.01%.

### M3 — estimator honesty

Estimators must REFUSE (return a sentinel, distinct from a number) rather
than returning a garbage number when the signal cannot support the estimate.
**Every refusal path of every estimator is pinned** (round-2 blind review
gutted the unpinned ones — `zeta_envelope` and `t_half_exp` — into
hard-coded answers and the whole suite stayed green): sub-cycle windows for
the three oscillatory estimators (incl. exactly-2-extrema refusal and exactly-3-extrema acceptance rows
pinning the rewritten period estimator's floor from both sides, rounds
19-20, and an n=9 three-cycle row pinning the DFT length guard at <=9), growing-signal AND zero-signal rows
for the exponential fit and a growing-signal row for the envelope fit
(rounds 9 and 11 each found one of these paths guttable all-green) (round 9 deleted the envelope's
"not decaying" branch all-green — the pin list had covered only the
exponential's), the DFT's declared 3-cycle boundary —
pinned from BOTH sides AND at the constant itself: ~2.5 cycles must refuse,
the dr_4cyc row (4.02 cycles, bin 4) must be answered, and the dr_bin3 row
(3.31 cycles, spectral peak in bin 3) must be answered — round-7 drifted
the constant 3 → 5 all-green (accepting rows all sat at 6+ cycles), and
round-8 then drifted it 3 → 4, which dr_4cyc could not see either; only a
bin-3 accepting row pins the declared value exactly — plus the DFT's minimum-length path,
the envelope fit on a truncated heavy-damping window, and the exponential
fit on both a too-short and a growing signal.

## Planted-fault matrix — validates the checkers, not the code

Run by `tests/test_planted.sh`. Each plant must flip **exactly the named
check(s) to FAIL** while the others stay green; a plant that flips nothing
fails the harness itself. A checker that has never failed has not been shown
to work.

| Plant | Injected into | Must go red |
|---|---|---|
| P1 | Cmα sign flipped in the checker's in-memory dataset before derivation | L1 (Mw), L2, L3, L4, L5 longitudinal chain |
| P2 | lateral quartic coefficient c1 perturbed +1% before rooting | L4 lateral root match |
| P3 | root finder gutted (returns its initial guesses) | L4 both |
| P4 | synthetic generator detuned: time-dilated so period AND decay rates are +5% vs declared truth (ζ preserved) | M1: all grid-row checks, both estimators (the hand-rolled n9 row excepted); all seven M2 t½ checks; M1.peaks.min3extrema; M2.logdec.minspans through the refusal arm (the dilated window drops below 3 extrema) |
| P5 | the ζ result is replaced by a constant 0.05 after the estimator runs (validates the comparator; estimator-wiring faults are covered by the mutation requirement below) | M2 ζ checks (all grid ζ values are >5% away from 0.05 by construction) |
| P6 | folding dropped: Mẇ terms omitted from longitudinal A | L2 (A31/A32/A33), L3, L4 phugoid/sp |
| P7 | every refusal result forced to ok=1 before its check | all 13 M3 refusal checks, nothing else |
| P8 | every dataset input poisoned (nonzero values scaled, zeros made nonzero, inertias scaled unevenly, θ₀ tilted, unit-check root lists scaled) | every data-derived check — 136 of 180 (the synthetic unit dataset and the CU/stability unit inputs are poisoned too) — leaving green only the pub-literal solver/exact checks (P2/P3's territory) and the structural constants |
| P10 | every DFT result forced into a refusal before its check | the 18 M1.dft checks, red THROUGH the refusal arm of `check_result` — which round-8 review gutted to print PASS with nothing noticing (no clean run or plant had ever driven a refusal through it) |
| P13 | grid time dilation ×1.0011 — ~1.1× the 0.1% peaks arm, inside every other (round-25 measured the original ×1.002 leaving a sub-1.4× widening window on the executed tolerance) | exactly the 18 M1.peaks checks |
| P14 | grid ζ inflated ×1.0055 — ~1.1× the 0.5% damping arm | exactly the 18 M2.logdec checks |
| P17 | every `check_abs` value displaced by 1.1× its own site tolerance | the 24 nonzero-abs-arm checks (residual/Vieta, solver root-match, sort tolerances, the poly4 root check; one near-boundary solver site whose honest discrepancy opposes the displacement stays green — measured and pinned) — round-27 found the abs arm's executed tolerance could widen ~2.4× before any plant noticed |
| P18 | every `check_pub` value displaced by 1.1× the site's effective bound, in the direction of the honest discrepancy | all 81 published-chain checks — the pub arm's effective pin was ~1.43× |
| P16 | the M0.gen checked value ×(1+1.1·10⁻⁹) — ~1.1× its own 10⁻⁹ arm | all 51 M0.gen/M0.gen1/M0.genN wiring checks — round-23 found this comparator was the one arm without a displacement plant at its own scale (P12 displaces at order-1), so an executed-tolerance slack there survived everything and let a real 0.001-rad wiring fault back through |
| P15 | the modes unit-family scale factors (u₀ of the synthetic dataset, `unit_scale`, `cu`) ×(1+1.1·10⁻⁹) — ~1.1× the 10⁻⁹ tight arm | the 51 tight-arm checks (five sub-proportionally scale-sensitive entries sit under the 1.1× displacement and stay covered by P8) (L1U/L2U/CU/L5.unit families, structural and u₀-independent entries excepted) — round-22 added slack to the EXECUTED tolerance at a comparison call site, decoupling it from the printed token; the other plants displace at percent scale, so sub-percent widenings slid under every gate. These three pin each effective tolerance from above at its own scale. |
| P12 | the φ and DC arguments zeroed at the grid generator call | exactly the 20 M0.gen/M0.gen1 wiring checks on rows where either is nonzero — round-21 zeroed φ inside the generator, zeroed DC, and swapped the two call-site arguments, and every gate stayed green: φ and DC are the only row parameters that never enter the expected truth, so only a direct t=0 wiring identity (sig[0] = dc + cos φ, bit-exact) can see them; the both-zero rows are reachable via P16 and carry class plantable |
| P11 | `comparator_check.eigs p11`: the `expect()` helper fed two deliberately-wrong pairs | both must FAIL — round-10 review gutted `expect()` to a tautology and every gate stayed green; with it vacuous, a 2× rel-tolerance widening in checklib slipped every remaining gate |
| P9 | every solver root nudged by 3·10⁻⁸ before the exact-arm checks, putting residual/Vieta errors inside (10⁻¹⁰, 10⁻⁶) — a band no natural run produces (DK residuals jump ~10⁻⁶ → ~10⁻¹¹ between iterations 5 and 6) | exactly the 12 L4.exact checks; a call-site tolerance widened to 10⁻⁶ turns this plant green and is caught |

`tests/test_planted.sh` asserts each plant's **full** measured red set —
the exact total FAIL count, one representative per family, and green-side
exclusions — because round-3 review showed that subset assertions let 26
checks be hardcoded vacuous with the matrix still green.

**Manifest rule (rounds 4, 11 and 12):** `tests/check_manifest.txt` lists every
check NAME with a coverage class AND its per-site tolerance token (column 4,
emitted as the third token of every check line and identity-checked like
the name — round-11 widened one check's `decimals` argument 100× and the
name-only manifest could not see it: tolerance arguments are data too —
and round-12 then edited a comparator PROBE argument into a tautology with
name and count intact, so `comparator_check`'s table-driven probes emit a
full `spec=kind|ours|ref|param|want` token (round-13 flipped a probe's ARM
to a tautology while the argument token stayed intact — the kind is data
too), identity-checked as class
`selftest`; round-20 extended the same rule to the estimator GRID — each
row emits a `params=` token of its generator arguments, identity-checked
as class `rowparams`, after a wholesale row-parameter swap survived under
an intact name+tolerance — and gave the rel arm a tight-scale probe pair
after a +1e-6 absolute slack, invisible at the 0.01/0.05 probe scale,
un-pinned all ~70 1e-9 unit checks), and `test_planted.sh` enforces (a) the unplanted
name set equals the manifest exactly — identity, not count, because round-4
review deleted one check and double-counted another under an intact
population pin; (b) every `plantable` name appears in the red-set union
across all plants — round-4 found 57 checks (the entire lateral chain among
them) outside every red set, so hardcoding them vacuous survived the matrix;
(c) a `structural` name (a builder constant no data plant can move, e.g. the
θ̇ row `[0,0,1,0]` — 10 entries) must never redden, or the exemption is
stale. Regenerating the manifest requires a written justification here.

Additional harness rule (mechanical-gates): every test script counts the
checks it executed and **fails unless the count equals its declared, pinned
population** (the check set is fixed, so the pin is exact, not a floor), so a
broken loader or a silently-skipped section cannot print an OK. Pinned:
`modes_check.eigs` runs exactly 180 checks; `measure_check.eigs` exactly 128;
`comparator_check.eigs` exactly 15. Check *identities* are pinned by the
manifest rule above. The residual/Vieta "exact" tolerance is a named
constant in `tests/checklib.eigs` (`exact_tol`), value-pinned by the
comparator self-test — round-4 review widened an inline call-site copy
10,000× with nothing noticing.

Two further round-3 lessons live in the checks: `modes_of`'s sort branches
are exercised with hand-ordered inputs (`L5.unit.*` — the ordering contract
had been riding on Durand-Kerner's accidental output order; round-14
added a wn/im-DISCORDANT pair row after mutating the sort key wn->im
survived — every prior row had the two orders coincide), and θ₀ is
actually read by the A-matrix builders (gravity terms and the φ̇ row) so a
corrupted trim pitch fails L2 instead of passing silently as a dead value.

The comparator tolerances themselves live in one place
(`tests/checklib.eigs`) and are boundary-self-tested by
`tests/comparator_check.eigs` with just-inside/just-outside pairs on every
arm — because round-2 blind review widened an inline tolerance 10× and the
entire suite, planted matrix included, stayed green. The peak-spacing checks
run at 0.1% (against the estimator's 1% guarantee) to pin the parabolic
refinement, whose removal was measured at +0.33% error.

Blind-review rounds are additionally expected to mutation-test the checkers
themselves (perturb a published value, gut an estimator or a refusal path,
widen a tolerance — in a copy) and treat any mutation the suite survives as
a top-severity finding.

## Exit gate for rung 0

1. All L and M checks green, all eighteen plants red in exactly the declared way.
2. Blind-critic rounds dry (two consecutive rounds with no actionable gap).
3. CI green on the pushed repo (devcontainer, pinned EIGS_REF=v0.41.0).

---

# Rung 1 — the longitudinal 3-DOF model, graded by rung 0

Written before the model, per the grader-first rule. Rung 1's deliverable is
the first actual flight model; rung 0's estimators and chain are the grader.
Tolerances below were claimed first and then pinned against measurement; any
widening needs a written justification here, same rule as rung 0.

## The pipeline under test

```
nonlinear longitudinal 3-DOF model (sim.eigs)
  → trim solver (level flight at the dataset condition)          (S1)
  → numerical Jacobian at trim vs the rung-0 A matrix            (S0)
  → SP-subspace IC free response → w(t) → short-period T, ζ      (S2)
  → elevator pulse → u(t) → phugoid T, ζ (both period estimators)(S3)
  → invariances: dt-halving, amplitude-halving, control-scaling  (S4)
```

**Two excitation designs were replaced by measurement on 2026-08-24 —
the first drafts of this section prescribed an elevator DOUBLET for S2
and a held STEP for S3; both failed honestly and the failures are part
of the rung's yield:**

- **Held step (S3 draft):** the step moves the trim point, so the phugoid
  oscillates about a FASTER equilibrium (u settled ≈ 283 ft/s, +1.4%) and
  both period estimators read T ≈ +1.3% off the original-trim chain value
  — agreeing with each other, disagreeing with the reference, because they
  were measuring a different operating point. Cure: a 20 s return-to-trim
  pulse; the free response then rings about the original trim (measured
  after the change: T within 0.03%).
- **Doublet (S2 draft):** the SP at ζ = 0.6255 leaves only ~2 clean
  extrema before its 3rd (amplitude ratio 0.089 per extremum) drowns in
  the phugoid the doublet co-excites (w-contamination ~0.035 vs the 3rd
  SP extremum's 0.002; measured across 2 s and 0.5 s doublets, q and w
  channels, and a quadratic detrend that the dominant SP itself corrupts).
  The estimator floor is 3 extrema, so the natural-input grading REFUSES —
  the first measured instance of the proposal's two-timescale prediction,
  at the estimator layer. Cure: the S2 excitation is the SP-subspace
  initial condition p_ph(A)·e (Cayley–Hamilton: the phugoid pair's
  quadratic annihilates its own subspace), built entirely from pinned
  chain quantities; the free response is a clean single-mode decay with
  4 usable extrema. The mode quantities being graded are properties of
  the dynamics, not of the excitation — S4 proves that where an elevator
  path exists, and a plant that poisons the sim's dataset still reddens
  every graded quantity under this IC (Q9).

plus **M1X**, the estimator bridge: the rung-0 estimators re-validated on
synthetic single- and two-mode signals built from the rung-0 roots, in the
same windows the sim grading uses, BEFORE any sim signal is graded. Needed
because the rung-0 M1 grid stops at ζ = 0.30 while the short period sits at
ζ = 0.6255, and because every sim signal is mixed-mode where the grid was
single-mode. (Extrema spacing is exactly T/2 for a damped sinusoid at any ζ
— the maxima of e^(σt)cos(ωt+φ) sit at tan(ωt+φ) = σ/ω, a uniform shift —
so the period estimator has no structural ζ limit; M1X measures the
sampling/refinement error actually achieved in the SP regime.)

## Reference values — the two layers stay separate

Every graded quantity is compared against the rung-0 chain **computed
in-harness** (`modes_of ∘ dk_roots ∘ charpoly4 ∘ a_lon` on the same dataset),
never against hardcoded copies of the published numbers. Chain-vs-published
is already pinned by L1–L5; sim-vs-chain is rung 1's own layer. Hardcoding
printed values here would stack the print-rounding tolerance on top of the
estimator tolerance and blur which layer failed.

## The model contract

The nonlinear model must **linearize exactly to the rung-0 A at its own
trim**: aerodynamic coefficients linear in (α, α̇c̄/2V, qc̄/2V, δe) about the
dataset trim point; the α̇ dependence solved in closed form (the nonlinear
counterpart of the Zẇ/Mẇ folds — α̇·(1 + K/V) = α̇₀ with K = QS·C_Lα̇·c̄/(2Vm),
which reduces to the printed 1/(1−Zẇ) factor at trim); constant thrust along
body x (the assumption already embedded in Xu's 2·CD term); level trim θ = α.
Control derivatives C_Lδe/C_mδe are **nominal and excitation-only** (declared
unsourced in sim.eigs — the public dataset has no control column); S4.ctl
scales BOTH by 1.5× (round-6 review caught the first draft scaling only
C_mδe while this sentence claimed the plural) and proves the graded mode
quantities do not depend on them.

## Checks and tolerances

### S0 — linearization parity (16 checks)

Central-difference Jacobian of the sim's derivative function at the solved
trim, per-entry against `a_lon` of the rung-0 chain: relative arm
3·10⁻³, plus a **per-entry absolute arm** sized ~2× that entry's own
measured trim-offset mechanism (`s0_abs` in sim_check.eigs). The first
draft claimed a single `5·10⁻³` absolute arm "sized for the θ-column";
measurement replaced it twice:

1. The solved trim sits at α_trim ≈ −5.4·10⁻⁵ rad (closing the 0.03% gap
   between the printed C_L = 1.108 and W/QS = 1.1084), and the dominant
   offset is **u₀·α_trim, not g·α_trim**: A13 = ∂u̇/∂q picks up −w_trim ≈
   0.0143 — 3× the drafted arm. A13's arm is 0.03; A24 (g·sinθ_trim
   mechanism, 0.00175 measured) gets 0.004.
2. A single wide arm makes every |entry| < arm/reltol unplantable:
   killing Xu outright moves A11 by only 0.021, invisible under a 0.03
   arm (measured against the first draft). Regular entries (worst honest
   diff 6.1·10⁻⁵ at A12) get 10⁻³; the doubly-small folded entries A31/A32
   get 10⁻⁵/10⁻⁶ so the fold-drop plant Q2 and the 5% C_mα plant Q1 are
   visible at their own scales. A34 (= Mẇ·A24, both sides ~0 at a
   near-zero-θ trim) is manifest class structural, with A41–A44 (the
   θ̇ row).

Measured on the first green run: every relative discrepancy ≤ 1.3·10⁻³
(A12), every absolute one inside half its arm.

### S1 — trim (5 checks)

At the solved trim: |u̇| ≤ 10⁻⁹, |ẇ| ≤ 10⁻⁹, |q̇| ≤ 10⁻¹¹ (units ft/s², rad/s²).
Held 60 s through the integrator: max |u − u_trim| ≤ 10⁻⁶ ft/s and
max |q| ≤ 10⁻⁹ rad/s — equilibrium is defined by the equations, so a trim
that drifts is a wrong trim or a broken integrator, not a tolerance case.

### S2 — short period from the SP-subspace IC (5 checks)

Free response from `sp_subspace_ic` (w-displacement 2 ft/s), w-channel,
window [0, 16 s] at 0.02 s cadence — 4 usable extrema. `T_sp` within
**1%** of the chain value; `ζ_sp` within **2%** by BOTH log decrement and
envelope fit (tightened from the drafted 10% after measuring +0.15%; the
envelope's own small-angle mutant is +28% at this ζ, so 2% still pins the
exact conversions with ~13× margin). Measured first green run: T −0.17%,
ζ +0.15% (both estimators). The nonlinear phugoid re-injection at the
graded amplitude (wamp = 2.0) is 2.8·10⁻⁴ of the first extremum,
measured from the 4th extremum's ratio deviation — round-4 review
corrected the first published figure (6.9·10⁻⁵), which had been measured
at wamp = 0.5; re-injection scales linearly with excitation amplitude,
confirming genuine second-order coupling. The M1X bridge bounds ~2.2×
the graded-regime value.

### S3 — phugoid from the elevator pulse (6 checks)

Elevator pulse (+0.005 rad for 20 s, back to trim), u(t) from t = 45 s
(the pulse-edge SP is dead: e^(−0.5515·25) ≈ 10⁻⁶), 1.0 s cadence, 280 s
run (~5 phugoid cycles). `T_ph` within **0.5%** by BOTH period estimators
(tightened from the drafted 1% after measuring −0.002% / −0.03%); `ζ_ph`
within **2%** by log decrement (tightened from 5%; measured −0.19%).

### S4 — invariances (18 checks)

The graded quantities must be properties of the MODEL, not of the numerics
or the excitation. Each invariance re-runs both sims and re-grades all six
quantities (T_sp, ζ_sp×2, T_ph×2, ζ_ph) against the base run:
- **dt** halved (recording cadence preserved via doubled decimation):
  each moves < **0.1%**.
- **amplitude** halved (IC w-displacement 1 ft/s; pulse +0.0025 rad):
  each moves < **0.5%** (bounds the operating point's nonlinearity).
- **ctl**: C_mδe × 1.5, re-trimmed: each moves < **0.2%** — the nominal
  control derivatives are excitation-only.

### M1X — the estimator bridge (14 checks)

Synthetic signals from the chain roots (σ, ω of each mode), truth known,
graded in the exact windows/cadences the sim grading uses:
- **M1X.sp** — single-mode SP at the chain's (σ_sp, ω_sp), S2 sampling,
  phases {2.0, 4.5}: T within 1%, ζ within 2% by both estimators (6).
  The ζ = 0.6255 regime the rung-0 grid never covered. Phases are chosen
  so the 4th extremum sits inside the 16 s window as the sim signal does
  (first extremum ≤ 2.3 s): φ = 0 puts an extremum on find_extrema's
  excluded edge sample and φ ∈ [~0.3, 1.7] pushes the 4th extremum out,
  hitting the envelope's already-pinned refusal (measured on the first
  harness run — both are estimator boundaries recorded at rung 0, not
  sim regimes).
- **M1X.sp2** — SP + phugoid contaminant at 2·10⁻⁴ of the generator
  amplitude (6.2·10⁻⁴ of its first extremum) ≈ 2.2× the graded S2 run's
  measured re-injection: same arms (3). At 10⁻³ the 4th extremum drowns
  and T degrades to −2.3% (measured) — the bridge bounds the sim regime
  with margin; it does not claim an arbitrary stress, and the contaminant
  is not raised to manufacture a rounder margin (~3.6·10⁻⁴ extrapolates
  to −0.8% T error against the 1% arm — too near the cliff).
- **M1X.ph2** — phugoid + 1% second harmonic (the nonlinear residual
  shape of the S3 window; the pulse-edge SP is dead there by
  construction), S3 cadence over a DELIBERATELY different window length
  (190 samples → 4.05 cycles → DFT bin 4, where S3's 236 → bin 5): T
  within 0.5% both estimators, ζ within 2%, k pinned at 4 (see above
  for the count). Round-4
  review showed that with both k-pins on the same literal, an alias plus
  a forged `k: 5` at the one shared call site satisfied both pins and
  survived the full planted matrix; with the bins different, no single
  literal passes both — a forger has to re-implement the peak picker.
  Round 5 added the Tp dual: `n_extrema` pinned at 10 (S3) and 8 (here),
  so the mirror alias (Tp fed by the DFT) reds the clean run too (5).

### O — observer verdicts, graded second (tests/observer_check.eigs, 11 checks)

The graded channels replayed through an observed binding; the physics
truth table written first; each pinned read compared to it, every check
labeled `agree` (verdict matches physics) or `divergence` (verdict
measured to contradict physics — pinned so an upstream change flips it
loudly). Measured 2026-08-24, the first external grading of observer
verdicts against a mode-structure oracle:

- **agree (8):** trim hold → `converged`; SP replay at 1 s cadence
  (~9 samples/cycle) → `oscillating` while the mode lives, `converged`
  once it has died into the re-injection floor; phugoid replay at 5 s
  cadence (9.4 samples/cycle) → `oscillating` at every probe point,
  bare-word and named form.
- **divergence (3):** phugoid replay at 1 s cadence (47 samples/cycle,
  window 10 samples) → `stable` / `diverging` / `stable` at the three
  probe points, physics truth `oscillating` at all three. The verdict is
  confidently wrong on quarter-cycles of a mode slower than the window —
  the multi-timescale prediction landing at the observer layer, upstreamed
  as GAPS.md **G4**. The pins flip the day upstream changes the
  windowing; that flip is the re-grade signal, not a rung-1 bug.

Observer plants o1 (replay frozen at the first sample — must redden the
9 motion-expecting checks and must NOT redden the settledness checks,
which a constant legitimately satisfies) and o2 (replay replaced by a
large alternation — reddens those 5), together covering all 11.

## Rung-1 planted-fault matrix — validates the graders, not the model

Run by `tests/test_sim_planted.sh`, same rules as rung 0: each plant flips
EXACTLY its declared red set (full count + representatives + green-side
exclusions), every plant run executes the full pinned 76-check population,
manifest identity (name + tolerance token) + plantable coverage enforced
against `tests/sim_manifest.txt`. Red sets measured 2026-08-24; the exact
lists are the assertions in the harness.

| Plant | Injected into | Measured red set |
|---|---|---|
| Q1 | C_mα × 1.05 in the SIM's dataset copy only (the chain reference stays clean, so the differential fires) | 5: S0.a32, S2.T, S3 (all — C_mα moves the phugoid too: ~0.6% in T, 4% in ζ) |
| Q2 | α̇ terms zeroed in the sim copy (C_Lα̇ = C_mα̇ = 0) — the nonlinear analog of rung-0's P6 fold-drop | 10: S0 folded rows a21–a23, a31–a33; S2 (all three); S3.ζ |
| Q3 | integrator degraded RK4 → Euler at the same dt | 6: S2.T, S3.ζ (Euler's numerical damping is ~25% of the phugoid's physical σ at dt = 0.05), and 4 of the S4.dt comparisons (Euler is dt-sensitive by construction) |
| Q4 | trim α offset +0.01 rad after the solver | 19: S1 (all 5), S0 a12/a13/a21/a22/a24/a31 (Jacobian at a non-equilibrium point), S2.T, S2.ζenv, the 2 SP ζ identity pins (the corrupted run shifts the extrema counts), 4 S4 spillovers |
| Q5 | thrust term dropped | 18: S1 (all), S2 (all incl. the 2 SP ζ identity pins), S3 (the three tolerance checks — the period identity pins keep their bins), 5 S4 spillovers |
| Q6 | grading timeline dilated ×1.02 (dt handed to the sim-signal estimators only) | exactly the 3 sim period checks; ζ green (dilation preserves ζ); S4 green (both sides dilated) |
| Q7 | M1X generator time-dilated ×1.05 (P4's shape) | exactly the 5 bridge period checks |
| Q8 | every graded ζ replaced by 0.05 after the estimator, identity field CARRIED | exactly the 10 ζ checks, through the NUMERIC arm — enforced by a no-refusals assertion in the harness. History: the round-6 field-less replacement red through the accessors' refusal arm instead, leaving 12 checks' truth wiring unexecuted by any plant; round-7 review demonstrated a truth-argument self-compare mutation surviving where pre-accessor Q8 had caught it. Carrying the field restores the numeric path; the accessor/null arms belong to Q12–Q15. |
| Q9 | sim dataset copy broadly poisoned (C_Lα, C_D, C_mq, C_Lq, C_L, W, g scaled — rung-0 P8's shape, for S0 coverage) | 16: S0 all plantable entries except the Q1/Q2-only a21-fold slot, S2 (all), S3 (the three tolerance checks — the identity pins keep their bins); S1 GREEN — the trim solver correctly finds the poisoned model's own equilibrium, which is the point of S1 |
| Q10 | the RE-RUN side of every S4 grading corrupted (dt ×1.02, ζ ×1.03) after the base gradings are banked | exactly the 18 S4 comparators — which stay green under every model-side plant (both sides move together) and so need their own comparator-validation plant |
| Q11 | the period_dft RESULT corrupted (T ×1.01, k+1) through a wrapper on the true DFT call site (rung-0 P10's estimator-wiring class) | exactly the 4 Td checks: S3.Tdft, S3.Tdft.k, M1X.ph2.Tdft, M1X.ph2.Tdft.k. History: round-1 blind review aliased `period_dft` → `period_peaks` at the grading call site and the whole suite stayed green (every other plant reds the two period estimators together, so nothing separated the "independent" pair — five checks were silent duplicates). The first fix claimed the wrapper itself was the defense ("under an alias Q11 flips nothing"); round-2 review refuted it by aliasing INSIDE the wrapper argument — Q11's result-corruption fired identically because the estimators agree within tolerance, and v0.41.0's silent-null missing-field access (W4) meant copying `res.k` off a peaks result tripped nothing. The load-bearing defense is therefore the two **k-pins** (`check_exact` on the DFT's spectral bin, a field only the real DFT produces): under ANY alias k is null and the CLEAN run goes red — verified against both review mutations. Q11's remaining job is proving the four Td checks can fail. |

| Q12 | the Td slot fed by `period_peaks` — the rounds-1/2 ALIAS itself, permanently installed as a plant | 7: the k-pins, the base and S4 Td rows via the `as_td` accessor refusal, and M1X.ph2.Tdft (the T values agree within tolerance — the very agreement that made the alias invisible; before the round-6 accessors this red set was just the 2 k-pins). Added after round-3 review found the k-pins' null-rejection arm had zero executed coverage: widening `check_exact` to tolerate null ("defensive W4 handling") survived all three suites and silently re-disabled the anti-alias defense. Q12 drives a null through that arm on every planted-matrix run — the round-2 verified-by-hand claim is now a repeatable harness assertion (the guards'-guards pattern: rung-0's P10/P11 class, one level further out). |

| Q13 | the Tp slot fed by `period_dft` — round-5's MIRROR alias, installed as a plant | 7: the n-pins plus the Tp rows through the `as_tp` accessor (2 before the round-6 accessors). Round-5 review found the anti-alias defense was one-sided: rounds 1–4 hardened only the Td slot, so feeding Tp from the DFT survived every suite (five checks silently duplicating the Td family). The dual pins — `check_exact` on `n_extrema`, a field only the real extrema estimator produces, values differing 10 vs 8 per the round-4 one-literal lesson — red the CLEAN run under the mirror alias; Q13 proves their null arm fires. |

**The slot-identity enumeration (closing the rounds-1/2/4/5 class, not its
instances):** every estimator SLOT in the grading helpers now carries a
`check_exact` pin on a field only its true estimator produces, all pinned
values distinct — S3.Tdft.k=5, M1X.ph2.Tdft.k=4 (spectral bin, DFT only);
S3.Tpeaks.n=10, M1X.ph2.Tpeaks.n=8 (`n_extrema`, extrema estimator only);
S2.zlog.nr=2, S3.z.nr=8 (`n_ratios`, log decrement only), S2.zenv.nf=3
(`n_fit`, envelope fit only — the ζ estimators previously returned
identical `{ok, ζ}` shapes, so a ζ-slot alias had no field to trip until
measure.eigs grew the identity fields; rung-0 suites unaffected, additive).
S2's T slot needs no pin: a DFT alias there refuses outright on the
1.75-cycle SP window and reds the clean run through `check_result`.

**Round 6 extended the enumeration one layer out, to the CONSUMER read
sites:** the helper-slot pins could not see a check ROW rewired to the
wrong-but-agreeing result (demonstrated twice: S4's phTd rows fed from
Tp, and the M1X zlog rows fed from zenv — both survived every suite).
Every read of a paired-estimator result now goes through an identity
ACCESSOR (`as_td`/`as_tp`/`as_zl`/`as_ze`) that refuses unless the
result carries its own estimator's identity field, so a cross-wired read
reds its check on the clean run via the refusal arm (both round-6
mutations verified caught). Accessor refusal arms are exercised every
planted run: Q12/Q13 for the period pair, Q14/Q15 for the ζ pair (Q15,
the SP-side slot swap, is round-7's addition — and Q8/Q10's fabricated
dicts deliberately CARRY the identity fields so those plants keep
validating the numeric comparator rather than being absorbed by the
accessors; see the Q8 row). **Declared residual depth limit:** a
simultaneous accessor-gut plus row-alias double mutation on the M1X sp
rows survives (single mutations of either kind are caught); double-fault
depth is beyond the rung-1 armor bar by decision, recorded here so a
later rung can revisit rather than rediscover.

| Q14 | the ζ-slot alias: `zeta_envelope` in grade_ph's log-decrement slot (the two agree within tolerance on the phugoid, so only the identity machinery can see it) | 6: S3.z + S3.z.nr + the three S4 phz rows + M1X.ph2.z, all through `as_zl`'s refusal arm and the nr pin's null arm — the accessor-era plant added with the round-6 read-site fix. |

| Q15 | the SP-side ζ slots SWAPPED (envelope in the log-decrement slot and vice versa) — q14's dual | 16: the S2 ζ rows and pins, the six S4 sp ζ rows, and the six M1X sp ζ rows, all through the accessor refusal / null arms. The only plant driving `as_ze`'s refusal arm with a real wrong-estimator result. |
| Q16 | every check_below/check_relabs value displaced 1.1× its own site's executed tolerance (structural S0 sites exempt, cross-checked by the manifest's never-red rule) | 16: the 5 S1 + 11 plantable S0 checks. Added at rung-2 round 1, which found the executed comparator tolerance unpinned across 6 orders in the rung-2 twin — rung-0's P15/P17 class, inherited by both rungs at once. |

Observer plants o1/o2 are declared in the O section and enforced by
`tests/test_observer.sh`.

## Loop closure (round 8, 2026-08-24) — what the loop certified and what it did not

Eight blind rounds, every round productive (rounds 1–7 each surfaced a
real defect, all in the GRADING APPARATUS, never the physics — round 6
independently re-derived the whole aero model from Caughey's conventions
and confirmed deriv() correct). Round 8's closure audit, recorded per the
evidence-of-absence rule:

**Certified:** the published chain and estimator grids (rung 0, intact);
S0–S4 + M1X with the plant matrix (15 at rung-1 closure, since grown by
the rung-2 loop's cross-rung fixes to 20), slot-identity pins, read-site
accessors (all four refusal arms plant-driven), no-refusals numeric-arm
guards on Q8 and Q10, manifest identity + class-vocabulary enforcement;
the observer layer with both o-plants; CI green on every round's push.

**Known-unexercised (deliberate, bounded):** (a) the shell harnesses' own
FAIL branches (the harness-of-harness regress ends here); (b) accessor-gut
+ row-alias DOUBLE mutations; (c) sim-harness window/cadence parameters
are pinned only through the k/n identity integers — arm-sized drifts are
equivalent mutants; (d) the S2 re-injection magnitude (2.8·10⁻⁴) sizing
the M1X.sp2 bound is a recorded measurement, not a live check — a model
change pushing it toward ~6·10⁻⁴ stales the bridge claim before any arm
reds, so rung 2 should re-measure it when the model grows.

## Exit gate for rung 1

1. All S, M1X and O checks green (76 + 11, populations pinned); all twenty
   Q plants and both o plants red in exactly the declared way; rung-0
   suite untouched and green.

---

# Rung 2 — the lateral 3-DOF model: three timescales, and the level-set stress

Written before the model, per the grader-first rule. The rung-0 lateral
chain (L1–L5: Dutch roll −0.08066 ± 0.7433i, roll −1.2308, spiral
−0.04641) is the reference; the rung-0 estimator grid is ALREADY validated
in exactly these regimes (the `dr_*` rows are the Dutch-roll parameters;
the M2 aperiodic rows are the published roll/spiral rates) — rung 0
anticipated this rung. The genuinely new stress is the proposal's: every
lateral state oscillates symmetrically about ZERO, where
`entropy_of_num` is blind by construction (H(x) = H(−x)), so the observer
verdicts must ride the #294 value channel; and one binding (φ) carries
THREE timescales (roll t½ 0.56 s, DR T 8.45 s, spiral t½ 14.9 s).

## The pipeline under test

```
nonlinear lateral 3-DOF (latsim.eigs), longitudinal state frozen at trim
  → symmetric-flight trim = the origin, exactly            (T1)
  → numerical Jacobian at the origin vs the rung-0 a_lat   (T0)
  → mode-pure annihilator ICs (Cayley–Hamilton products):
      DR-pure  → v(t) → T (both period estimators), ζ      (T2.dr)
      roll-pure → p(t) → t½ by exponential fit             (T2.roll)
      spiral-pure → φ(t) → t½ by exponential fit           (T2.spiral)
  → invariances: dt, amplitude, control-derivative scaling (T3)
  → M2X bridge: the estimators in rung-2's exact windows,
    single-mode and mixed                                  (M2X)
  → observer verdicts incl. the level-set pins             (O2)
```

The excitation design inherits rung 1's measured lesson directly: control
inputs co-excite modes whose timescales defeat the estimator floors, so
precision grading uses mode-pure ICs built from pinned chain quantities —
here the full annihilator products (the lateral quartic factors as
DR-quadratic × roll × spiral; killing two factors leaves the third's
subspace). A rudder-doublet run exists for the OBSERVER layer (the
product-shaped multi-timescale signal), not for precision grading.

## The model contract

`deriv_lat` over [v, p, φ, r] with the longitudinal state frozen at the
rung-1 trim (u = u₀, w = 0, θ = θ₀ — the standard decoupled lateral
model; full coupling is rung 3): coefficients linear in (β, pb/2V, rb/2V,
δa, δr); gravity enters as g·sinφ·cosθ₀; the Ixz cross-inertia handled
EXACTLY by solving the coupled moment pair (Ix·ṗ − Ixz·ṙ = L,
Iz·ṙ − Ixz·ṗ = N — algebraically identical to the chain's primed
ix/iz/(1−ix·iz) form, verified by hand before coding); φ̇ = p + tanθ₀·r.
Its Jacobian at the origin must equal `a_lat` entry-by-entry. Aileron/
rudder derivatives are nominal and excitation-only (the dataset has no
control columns); T3.ctl scales all of them ×1.5.

## Checks and tolerances (claims written first; measurements recorded after)

- **T0 (16):** rel 10⁻⁶ / abs 10⁻⁸ — far tighter than drafted, because
  the exact-origin trim removes every rung-1 offset mechanism: measured
  worst discrepancy on the first run was **2.2·10⁻¹⁶** (machine epsilon;
  the model is exactly linear at h-scale perturbations about the origin),
  so the arms sit 7+ orders above any libm delta while catching faults at
  their own scale. Structural (zero/unit on BOTH sides by construction,
  no data fault can move either): a23, a31, a32, a33, a43. a12 and a34
  are zero only because the DATA has C_yp = 0 and θ₀ = 0 — R9 poisons
  both, so they are plantable.
- **T1 (6):** all four residuals at the origin ≤ 10⁻¹² (measured exactly
  0 — symmetric flight IS the trim, identically); 60 s hold:
  max |v|, max |p| ≤ 10⁻⁹.
- **T2 (8):** DR T within **1%** by both estimators (measured −0.002% /
  −0.10%), ζ within **2%** (measured +0.008%); roll t½ within **1%**
  (tightened from the drafted 2%; measured +0.10% — the grading window is
  2.5 s ≈ 3.5 half-lives, shortened from a 5 s draft after the bridge
  showed a 9-half-life window's tail drowning in any contaminant, see
  M2X); spiral t½ within **1%** (measured +0.002%). Plus the three
  identity pins: Tdft.k = 5, Tpeaks.n = 11, z.nr = 9 (the 45 s / 0.2 s
  window). Round 5 added **T2.ctl (6)**: the dual-surface doublet — the
  only run in which the six control derivatives multiply a nonzero
  deflection — DR graded from its free response against the same chain
  references (measured −0.02% / +0.14% / +0.15%), the response SIGNS
  pinned at mid-doublet (C_lδa > 0 ⇒ p > 0; C_nδr < 0 ⇒ r < 0), and
  max|p| pinned as a gearing regression value. The one-literal rule holds WITHIN this rung's shared call
  path (T2's bin 5 vs M2X's bin 6); T2's k = 5 does repeat rung-1's
  S3 value across programs — safe, because a producer-level forgery in
  the shared measure.eigs still reds the k = 4 and k = 6 windows, but
  the first draft of this sentence claimed distinctness from every
  rung-1 site, which was false (round-1 review).
- **T3 (14):** dt halved < 0.1% and amplitude halved < 0.5% for all
  five graded quantities; ctl (all six control derivatives ×1.5) on the
  CONTROL-EXCITED doublet run: the graded DR moves < 0.2% AND max|p|
  scales by 1.5 within 2% (the measured gain: 1.5000070). The first
  draft ran the ctl invariance on the mode-pure IC runs — which never
  deflect a surface, so all five rows compared bit-identical runs and
  reversed, 1000×-geared controls shipped green (round-5 review). The
  aperiodic modes have no ctl rows now BY DECISION: their graded runs
  are zero-input, so a control invariance there is structurally
  meaningless — the control path is graded where controls actually act.
- **M2X (11):** single-mode DR in a DELIBERATELY different window (52 s →
  6.15 cycles → bin 6, one-literal rule) with its own k/n/nr pins
  (6, 12, 10); DR + spiral-drift contaminant (amplitude 5% — the
  baseline shape the span estimators claim immunity to, and deliver:
  ζ measured +0.46% under it); roll decay + DR contaminant at 10⁻³
  (measured: at 5·10⁻³ over a 5 s window the tail drowned and t½ read
  −4.9% — the 2.5 s window plus measured-scale contaminant keeps the
  bridge inside the sim regime, the rung-1 sp2 discipline); spiral +
  DR contaminant at 5·10⁻³. Sim-signal impurities MEASURED (round 2:
  nonlinear run vs exact-linear RK4, same IC/dt, max channel diff over
  amplitude): roll 2.5·10⁻⁵ (bridge bound 40×), spiral 1.7·10⁻⁴ (29×),
  DR 1.25·10⁻³ (drs 5% bound 40×) — the first draft's "10⁻⁴ scale"
  understated the DR residual ~12×; these are the recorded numbers the
  bounds are judged against, per rung-1's closure item (d).
- **Identity armor, inherited:** the DR trio reuses the rung-1 identity
  fields/pins/accessors (k, n_extrema, n_ratios — distinct pinned values
  from rung 1's sites, per the one-literal rule). Roll and spiral are
  graded by the SAME estimator (t_half_exp) against truths 26× apart, so
  a row swap reds numerically and no identity field exists or is needed;
  cross-kind rewires red via field mismatch. Alias plants replicate the
  rung-1 set for the DR slots only.

## O2 — observer verdicts (the rung's reason to exist)

Written-first physics truths, graded as `agree`/`divergence` rows like
rung 1:

All measured 2026-08-24; 13 checks in `tests/observer_lat_check.eigs`
(8 agree, 5 divergence):

- **The level-set pair (the headline, agree-class):** on the DR replay at
  1 s cadence (v swinging ±5 through zero), `report of v` reads
  **oscillating** at all three probe points — the #294 value channel
  handling exactly the motion the entropy channel cannot see. The
  blindness itself is pinned via the MIRROR identity, not prose: a
  +5 → −5 assignment registers `why == 0` exactly (zero entropy change
  across a full reversal, H(x) = H(−x)), while the 5 → 2.5 control row
  registers |why| ≈ 0.21 — proving the instrument is alive, so the zero
  is the identity, not a dead probe. (The first draft planned to pin
  `how is v == 0`; probing showed `how`'s semantics don't isolate the
  identity — the mirror pair does, cleanly.)
- **The unit triplet (divergence-class — G5, the rung's NEW upstream
  finding, EigenScript#1045):** one physical trajectory (the spiral-pure
  bank-angle decay, still halving every 15 s at the probe) replayed in
  radians reads `converged`, and in degrees or milliradians reads
  `moving` — `rel = Δv/(1+|v|)` degenerates to an absolute deadband
  below |v| ≈ 1, making verdicts depend on the binding's unit. The
  proposal predicted level-set blindness would be the lateral rung's
  stress; the measured surprise one layer deeper is that the VALUE
  channel has its own sub-unit degeneracy.
- **The window-vs-timescale pair (G4's fast side):** the roll decay
  (t½ = 0.56 s) reads `stable` mid-decay at 0.02 s cadence (window spans
  0.36 t½ — `improving`'s contraction test cannot fire; divergence) and
  `improving` correctly at 0.2 s cadence (window ≈ 3.6 t½; agree).
  With G4's slow side, the pair says verdict correctness is
  window-to-timescale relative in both directions.
- **φ carries three timescales** (rudder-doublet run): `oscillating`
  during the DR phase (agree ×2); the sub-milliradian spiral tail reads
  `converged` while still actively decaying (divergence — G5's
  small-magnitude corollary).
- Observer plants: o1 (frozen replay → the 10 motion-expecting checks)
  and o2 (an UNEQUAL-magnitude alternation → the 7 non-oscillating
  pins). o2 deliberately differs from rung 1's: a pure ±A alternation is
  entropy-invisible by the very identity being pinned, so the magnitudes
  must differ for the mirror-flip pin to red (measured before pinning).

## Rung-2 planted-fault matrix

Same rules (exact red sets, full 73-check population every run, manifest
identity + class vocabulary, no-refusals guards on the fabricating
plants R8/R10 from the FIRST commit — rung 1's rounds 7–8 lessons are
load-bearing here, not relearned). Twenty-two plants (fourteen at first
build; R15–R22 added by review rounds 1–8), red sets measured
2026-08-24 and asserted exactly in `tests/test_latsim_planted.sh` —
the counts below are the CURRENT (round-6) reality; the graded control
run added at round 5 grew eleven of them:
R1 C_nβ ×1.05 (7: weathercock rows + DR periods incl. the ctl run's +
spiral), R2 Ixz dropped (14: every primed row + DR incl. ctl + roll),
R3 Euler (5: DR ζ incl. ctl, roll t½, their dt-invariances), R4 all
states offset from the origin (20: T1 complete + parity + ctl +
spillovers), R5 C_lβ ×1.3 (12: dihedral — spiral, DR incl. ctl, roll,
a DFT bin flip), R6 grading-dt ×1.02 (6: all sim periods and t½s; ζ
green), R7 M2X generator dilation (12, incl. the count pins and gen.s1
identities), R8 ζ→0.05 / t½→1.0 with fields carried (8, numeric arm
asserted), R9 broad poison incl. C_yp/C_yr made nonzero and θ₀ tilted
(19), R10 rerun-side corruption (the 13 graded T3 comparisons, numeric
arm asserted — the gain row correctly stays green), R11/R12/R13 the
Td/Tp/ζ slot aliases (9 each: pins + accessor-refused rows incl. ctl),
R14 t½ result ×1.05 (4: exactly the aperiodic rows), R17 generator
body corrupted (12: the wiring identities), R18 controls
reversed/geared (3: exactly the sign and amplitude wiring pins — the
round-5 class), R19 the ctl run's grading dt alone dilated (2: exactly
the ctl period rows — round-6 review rewired those rows to the
mode-pure run's agreeing results and every suite stayed green; the
row-rewire class needs a RUN-SEPARATING plant, since identity pins
read the source object, not the row's wiring, and the ζ row already
had its separator in R4), R20 the M2X.drs grading alone corrupted (3:
exactly the drs rows — round 7 fed them from the agreeing single-mode
grading; r7/r17 corrupt both generators together, so the mixed/pure
pair needed its own separator), R21 the dt-rerun gradings alone
corrupted (5: exactly the T3.dt rows — round 7's cross-rerun swap:
self-compares are caught by R10, dt↔amp swaps by this plant, ctl↔other
swaps by R19; the same round extended the ROW-token mechanism to every
graded RUN's call-site parameters — a rerun whose dt is silently not
halved is the round-3 P12 class again, and the manifest row identity
now sees it in both rungs — with rung-1 twins Q20/Q21), R15 every check_below/
check_relabs value displaced 1.1× its OWN site's executed tolerance,
structural sites exempt (17: the 6 T1 + 11 plantable T0 — added after
round-1 review widened check_below's executed bound ×10⁶ with every
suite green, rung-0's P15/P17 executed-tolerance class; the same fix
went to rung 1 as Q16, whose S1/S0 comparators had the identical
unpinned shape), R16 every check_rel value displaced 1.1× its own
executed rel arm in the DIRECTION of the honest discrepancy (31 as of round 5: all
tolerance rows — round-2 review found round 1's fix two-thirds done:
check_rel, the third comparator, had no displacement plant, and a
single-site ×10 executed widening survived every suite; the direction
rule is rung-0 P18's, added after the same round measured a rung-1 site
whose honest offset absorbed 6% of an always-positive displacement's
margin; rung 1 got the twin as Q17, 36 rows). All three comparators in
both rungs are now pinned at 1.1× their executed scale. Round 3 then
zeroed the M2X.drs contaminant with every suite green — bridge
contaminant amplitudes are P12-class parameters (they never enter any
expected truth, so no tolerance arm can see them) — and rung-0's
round-20 ROWPARAMS class was inherited: every bridge generator call in
BOTH rungs now emits its executed arguments as a `ROW` token,
identity-checked against the manifest's `rowparams` lines (verified:
the zeroed contaminant now fails the row-identity diff). Round 4 then
showed the token pins the PRINT, not the USE — a body-level
decontamination inside the generator kept the token intact and every
suite green — so the OTHER half of rung-0's P12 defense was inherited
too: gen.s0/gen.s1/gen.len wiring identities per bridge row (sig[0]
and sig[1] recomputed bit-exactly from the same arguments; the length
against n), with R17/Q18 (generator body corrupted: a1 nudged
1.1·10⁻⁹, contaminant dropped, one sample short) proving all twelve
can fail in each rung. Populations 56 → 68 and 64 → 76. Round 4 also
retired the rowparams cross-platform risk with evidence (the pinned
devcontainer reproduces the full-precision tokens bit-exactly, CI run
32792297147) and recorded M2X.rollc's executed margin: 1.9× (rel error
5.1·10⁻³ against the 1% arm — the one bridge row inside the 2×
brittleness band; every other row has ≥4.3× headroom).

**Round 8 (final) — the run-USE class and closure.** Round 8 found the
round-4 lesson (the token pins the print, not the use) unapplied to
RUNS: a rerun body ignoring its amplitude argument, or a ctl rerun
built from the unscaled derivatives, made invariance rows compare a run
to itself — three single-line mutants survived every suite (rung-1 ctl
gutted, the rung-1 twin of rung-2's round-5 vacuity that was never
twinned back; rung-1 ph amplitude ignored; rung-2 spiral amplitude
ignored; the sp/dr/roll amplitudes were covered only by plant-spillover
luck). Closed with **run-USE gain rows**: each amp rerun's window
amplitude must be 0.5× its base run's (measured 0.4963–0.5001), and
each ctl rerun's excitation must scale ×1.5 (rung-1 S4.ctl.gain
measured 1.5112; rung-2's T3.ctl.gain already existed) — with vacuity
plants Q22/Q23/R22 proving every gain row can fail, and all three
round-8 mutants verified to red the CLEAN run. Populations 76 → 79
(rung 1) and 73 → 76 (rung 2); plants 22 + 22.

## Loop closure (rung 2, round 8 of 8, cap reached)

Both loops ran to their 8-round caps, every round productive, and every
finding in BOTH loops was in the grading apparatus — the physics was
never faulted (independently re-derived at rung-1 round 6 and rung-2
round 1). **Certified:** the full three-rung differential stack with
plant-driven coverage of every comparator's executed tolerance (1.1×
displacement, both rungs), every estimator slot and consumer read-site
(identity pins + accessors + alias plants), generator and run print AND
use (ROW tokens + gen.s0/s1/len + gain rows + body/vacuity plants),
cross-rerun row-rewire separators (R19–R21, Q20/Q21), the control path
where controls act (signs, gearing, measured ×1.5 gains in both rungs),
manifest identity incl. tolerance tokens, rowparams and class
vocabulary, and the observer layers (24 verdict pins, 4 o-plants, the
mirror identity, the G5 unit triplet). **Known-unexercised, by
decision:** the shell harnesses' own FAIL branches; accessor-gut +
row-alias DOUBLE mutations; O2 channel wiring beyond the incidentally
protected probe; arm-sized window/cadence drifts on runs pinned only
through their identity integers (the ctl doublet's parameters are
pinned via the pamp/gain regression rows only); and the recorded
sim-impurity magnitudes, which are measurements, not live checks —
rung 3 should re-measure them when the model grows.

## Exit gate for rung 2

1. All T, M2X and O2 checks green (populations pinned); every plant red
   in exactly the declared way; rung-0 AND rung-1 suites untouched and
   green.
2. Blind-critic rounds: until dry (two consecutive clean) or 8 rounds —
   the rung-1 cap, with the identity armor arriving pre-built this time.
3. CI green on the pushed branch (devcontainer, EIGS_REF=v0.41.0).


---

# Rung 3 — the autopilot: closed-loop control, and the observer as the supervisory layer

Written before the controller, per the grader-first rule. The reference
values below were computed from the rung-0 chain BEFORE any control code
existed (`A_cl = A + B·K`, then the same `charpoly4 → dk_roots →
modes_of`), so the closed-loop truth table is a prediction, not a
description.

## Scope, and what is deliberately NOT in this rung

The ladder listed rung 3 as "6-DOF + control tapes, byte-exact replay
gate". Two deliberate changes, both recorded so they are decisions rather
than drift:

- **6-DOF is deferred.** None of this rung's three predictions need it;
  the longitudinal 3-DOF plant of rung 1 already carries the modes the
  controller acts on. 6-DOF is a large lift orthogonal to the question
  being asked, and would dilute it.
- **The byte-exact replay gate is deferred, because today it would be
  VACUOUS by construction.** The sim contains no nondeterminism — no RNG,
  no clock, no human input — so a same-seed two-process diff passes
  trivially and would certify nothing. The replay gate arrives with its
  nondeterminism source (sensor noise, or human control input), not
  before. Recorded as known-unexercised rather than shipped as a green
  check that measures nothing.

What this rung IS: the first phugoid model that **acts**. Rungs 0–2 grade
free responses; nothing ever consumed a verdict. Here a controller closes
the loop, and the observer is graded as a component of that loop.

## The pipeline under test

```
longitudinal 3-DOF plant (rung 1, unchanged)
  + elevator control column B from the nominal control derivatives
  → inner loop: classical pitch-rate feedback, de = de_trim + kq·q   (C0, C2)
  → closed-loop Jacobian vs A + B·K                                  (C0)
  → measured closed-loop modes vs predicted eigenvalues, 3 gains     (C2)
  → invariances: dt, amplitude, gain-scaling                         (C3)
  → supervisory layer: damper ENGAGED/DISENGAGED by observer verdict (C4)
  → the three pre-registered predictions                             (C5)
  → observer read-path cost profile                                  (C6)
```

## The closed-loop reference (computed 2026-08-25, before the controller)

`B = [0, −8.4264, −0.5574, 0]` from the nominal C_Lδe/C_mδe, with the same
Zẇ/Mẇ folds as `a_lon`. Law `de = de_trim + kq·q`, so `A_cl = A + B·K`
with `K = [0,0,kq,0]`:

| kq | SP T (s) | SP ζ | phugoid T (s) | phugoid ζ |
|---|---|---|---|---|
| 0.00 | 9.1341 | 0.62542 | 46.918 | 0.013245 |
| 0.25 | 9.1510 | 0.66997 | 49.233 | 0.024916 |
| 0.50 | 9.2681 | 0.71236 | 51.438 | 0.035855 |
| 1.00 | 9.8615 | 0.79164 | 55.580 | 0.055945 |

Monotone in both modes, which is itself a check: a controller that damps
the short period while *degrading* the phugoid has the sign wrong (the
first gain tried during design did exactly that — phugoid ζ went to
−0.045 — and the chain caught it before any sim ran).

## Checks and tolerances (claims first; measurements recorded after)

- **C0 — closed-loop parity (16):** central-difference Jacobian of the
  CONTROLLED derivative function at trim vs `A + B·K`, per-entry, with
  **rung 1's S0 arms, not rung 2's** — corrected after measurement: this
  is the longitudinal plant, whose trim sits at a small non-zero α, so
  the entries that are structurally zero in the chain matrix are
  O(u₀·α_trim) here (worst **0.01405** at a13, measured at kq = 0.5).
  Round 15 corrected two stories attached to that number. It is NOT
  `−w_trim`: measured, `−w_trim = 0.015188` against `J[0][2] = 0.014054`,
  7.5% apart, so the identity was an approximation stated as an equality.
  And `0.01428` is not "rung 1's sibling row" — it is **rung 3's own value
  at kq = 0**. The residual is linearly gain-DEPENDENT (0.014283, 0.014168,
  0.014054, 0.013825, 0.013366 at kq = 0, 0.25, 0.5, 1, 2), because
  `B[0] = 0` makes the *reference* `A_cl[0][2]` gain-free while the
  measured sim Jacobian moves — the elevator reaches `w` and `q`, which
  feed `u̇` through the nonlinear aero. C0 runs at kq = 0.5 only, so the
  residual's gain-dependence is real, small, and unmeasured. Rung
  2 reached machine epsilon only because its lateral trim is the exact
  origin. Arms: rel 3·10⁻³ with per-entry absolute arms as in rung 1.
  This pins that the controller's linearization is the matrix the
  predictions were computed from — without it, C2 could pass against a
  plant that is not the one the oracle describes.
- **C1 — trim preserved (5):** with kq = 0 the closed-loop model must
  reproduce rung 1's S1 exactly (residuals ≤ 1e-9, 60 s hold), proving
  the controller is a no-op at zero gain rather than a new plant.
- **C2 — closed-loop modes graded (22):** nine graded rows plus their
  identity pins and the four separate `C2.ph.*` rows — for kq ∈ {0.25, 0.5, 1.0}, the
  SP-subspace free response of the CLOSED loop, graded by rung-0's
  estimators against the predicted A_cl eigenvalues above: T within
  **1%**, ζ within **2%**, plus the identity pins (k/n_extrema/n_ratios,
  values distinct per site per the one-literal rule). `C2.ph.zlog`, the
  separate phugoid-IC row, ships a **5%** ζ arm — the phugoid's log
  decrement is read off a longer, softer envelope than the three kq rows'
  — and residual 0.16%, so the arm is loose but not load-bearing. It was
  declared nowhere until round 8 found it.
- **C3 — invariances (8):** dt halved < 0.1%; excitation amplitude halved
  < 0.5% (declared here and MISSING from the first draft — added at
  round 1); and a **gain-USE witness** — the measured ζ must MOVE with kq
  in the predicted direction and magnitude (rung-2 round-8's lesson: an
  invariance row is only a test if the varied parameter reaches the
  dynamics; here the gain is the parameter, so its effect is the pin).
- **C4 — supervisory layer (population pinned in harness):** the damper
  is engaged/disengaged by `report of q`, not by a hand-written trigger.
  Physics truth table written first: engaged during the transient,
  disengaged once settled. Rung 3 ships no `agree`/`divergence` manifest labels (rungs 1–2 used them
because those rungs graded verdicts as their deliverable); here the
distinction lives in each pin's own comment, and the DIVERGENT ones —
verdicts that contradict physics — are `C5.p1.inner.{diverging,converged}`
(a decaying mode reported as diverging half the time) and the blind
cadences `C5.sp.{c010,c020,c040,c102}` (round 18: this enumeration was written at round 5 and never grew when rounds 15 and 17 added two more blind rows).
- **C5 — the three pre-registered predictions** (below). Since round 12
  the inner verdict stream is pinned for run STRUCTURE as well as content
  (`runs = 37`, `maxrun = 260`) — and since round 16 for order proper.
  Round 15 wrote down that run count is reversal-invariant and then round
  16 found the same is true of `maxrun`, so "pinned for ORDER" had been
  false for this stream: reversing all 8000 verdicts passed 96/96, every
  plant and the manifest, while turning decaying run lengths (260, 258,
  256…) into growing ones — the verdict signature of an *amplifying* mode,
  which is the one thing a supervisory layer exists to distinguish from a
  healthy one. `C5.p1.inner.didx` and `C4.ph.oidx` (index sums over one named class per
  stream (round 19: this said "dominant class", but `inner` keys on
  `diverging` at 3934 against `converged` at 4056 — the second largest) bind it; round 15 had applied that checksum to
  `C5.p4` alone, the fourth twinning miss in this loop. The counts alone could not
  see it: a count-preserving repack (group by category in first-appearance
  order, so the multiset is exactly what the trajectory produced and every
  plant still reds) turned 37 maximal runs into 4 and left 85/85, all 16
  plants, the manifest and lint green — while "an autopilot would fight a
  healthy mode half the time" silently became "it flips once in 400 s".
  Round 12 justified `maxrun` as "a quarter period — T/4 = 257 samples vs
  260 measured". **Round 13 refuted that, and it was wrong twice in
  cancelling directions.** This stream never engages the gain (`.osc` and
  `.engagements` are both pinned at 0, so `sup_run` holds kq at 0.0 for all
  8000 steps), so the plant flown is `A`, not `A + B·K` — period 46.918 s,
  T/4 = 234.6 samples, not 257. And the segments in a cycle are
  260/220/198/260, so the longest is 0.277 of a period, not 0.25, and it
  *decays* (260, 258, 256, 254…), making it an initial-condition transient
  rather than a period invariant. A wrong plant (−9%) cancelled a wrong
  fraction (+11%) into an agreement that looked exact. `maxrun` is an order
  FINGERPRINT and is labelled as one. What genuinely ties to the physics is
  `runs`. **Round 18 corrected the decomposition, which was itself two
  cancelling errors** — the same pattern round 13 condemned, inside round
  13's own replacement sentence. Published: "4 × 400 s / 46.918 s = 34.1
  transitions plus 3 start-up runs = 37". That charges the non-cyclic
  start-up window to the 4-per-period law (+1.08) and omits the
  `runs = transitions + 1` term (−1.00), netting +0.08 onto 37.10. There
  are also **four** start-up segments, not three — `stable:9`,
  `equilibrium:1`, `diverging:32`, `converged:211` (253 samples = 12.65 s);
  the 211-sample `converged` run belonged to no cycle and was named
  nowhere. Correct: 3 start-up transitions + 4 × (400 − 12.65) / 46.918 =
  33.02 cyclic transitions + 1 = **37.02**. Verified against the segment
  dump: the first cycle is 260+220+198+260 = 938 against T/dt = 938.35, and
  later cycles sum to 939 — agreement to within a sample, not exact.
  **Round 14 deleted a second false clause from this same sentence.** Round
  13's replacement added "and it tracks gain across the ramp (kq 0.5 → 35,
  kq 1.0 → 31)", which is refuted by the premise six lines above it: if the
  gain never reaches the dynamics, nothing derived from this trajectory can
  track it. Measured — quadrupling `eff_gain` to 2.0 leaves every one of
  the nine `C5.p1.inner` rows bit-identical, and plants s1 (gain sign
  flipped) and s2 (gain inert) red **zero** of them. Three consecutive
  rounds got this one pin's justification wrong.
  What that actually establishes is worth more than the clause it replaces:
  **`kq` is provably inert on this row**, and its inertness is the
  refutation itself — `osc = 0` means the supervisory layer never engages,
  so the gain is never applied. The two rows pinned at 0 (`.osc`,
  `.engagements`) ARE the witness. The row's ROW token still carries
  `params=0.5`; it is carried for identity, not because the run uses it,
  and that is now stated rather than left to look like a USE witness. This is the repack class round 3 closed for `C5.p4`'s onset and
  round 4 for `C4.ph`'s horizon, never applied to the one stream that IS
  the result.
- **C6 — read-path profile (a RATIO gate, not an absolute budget):**
  **HISTORICAL v0.41.0 / 301026d**; the current PC3 contract is below.
  The then-shipped gate asserted
  three ratio FLOORS — read/write, write/floor, and (since round 10)
  write/noread — plus a CEILING on write/floor (3.0). No µs/read and no
  µs/frame is asserted anywhere; the absolutes below are context, not
  arms. FIVE planted faults: one per arm, plus `file_pin`'s (round 23). read/write has no ceiling deliberately (load
  INFLATES it — 3.38 measured on unmutated code); write/floor can have one
  because load DEFLATES it (0.98 measured at round 7), so the arm cannot
  flake in the direction load pushes. Baseline
  probe measured 2026-08-25 before this rung: **0.70 µs/read**, read path
  = 64% of a write+read workload, and observed *scalar* writes ≈ free
  (0.31 s vs a 0.30 s fully-unobserved floor over 200k frames, n=5
  medians). **Numbers
  corrected at round 1** — n=5 medians on the shipped program (120k
  frames): read 0.501 s, write 0.243 s, floor 0.169 s, so read/write =
  2.06 and write/floor = 1.44; repeated runs land in **1.95–2.13** for
  read/write — the first draft's "2.09–2.8×" was falsified at round 4 and
  round 5 measured 1.94 on a quiet box. Round 8 then measured **1.81** on a
  quiet box, below that floor, so the honest reproduction spread across
  ~20 whole-gate runs here is **1.75–2.50**, plus 3.38 under concurrent
  load. The margin over the 1.5 bound is ~17% at the low end. Both
  bound literals are identity-pinned against their declared values, and
  each variant's EXECUTED work is pinned too (round 5 halved the floor
  variant's loop and the gate reported a greener ratio while every suite
  stayed green). That spread is a REPRODUCTION note, not an arm —
  read/write has no ceiling, deliberately: a concurrent-load run on this box
  measured read/write = 3.38 on unmutated code, so a ratio ceiling there
  would flake on a shared runner. (write/floor's ceiling is safe for the
  opposite reason — load deflates that ratio.) What pins the workload instead is the read
  POPULATION: round 6 measured the per-predicate split and found
  `oscillating of u` fires **0** times in 120k frames (conv 11563, stable
  65157, div 56566 = the pinned 133286), so a hit count cannot see that
  read at all — deleting it (−25% of the read path, ratio 1.98 → 1.67,
  outside this very window) and adding three more copies (+75%, → 2.91)
  both left the pin matching and the suite green. The four read sites are
  also counted against the source, and `READ_SITES` is published in the
  variant's own output as `read 133286 480000`. Round 7 then showed both
  of those layers bind something other than the executed loop body, and
  that round 6 fixed only `run_read` while its two siblings kept the
  counter-only pin — the repo's own twin-the-fix rule (mechanical-gates
  §94) broken by the fix for the finding that motivated it. Deleting TWO
  of `run_floor`'s four per-frame writes left `floor 120000` matching,
  collapsed the floor 45%, and turned write/floor from 1.44 into **2.59**,
  taking the published 78/22 read/write split with it (round 8 re-measured
  the mutant at 57/43 rather than the 67/33 first recorded — a DERIVED
  number that was never itself measured); moving the
  zero-hit read out of the measured loop, and adding a fifth read spelled
  `if not (oscillating of q):`, both evaded the site grep entirely. The
  three measured bodies are now pinned by IDENTITY (comment- and
  blank-stripped hash plus line count, so a body that hashed to nothing
  cannot pass vacuously); round 8 retired the grep, which caught nothing
  the hashes miss. Round 8 also found the CALL SITE free —
  `run_floor of (0)` kept every layer matching while the measured floor
  became 0.008 s of interpreter startup and write/floor read 28.75 against
  a published 1.44 — so each variant now prints its own line from its own
  loop counter and the gate matches the whole output exactly. Round 9 then
  found the pins stop at the three function bodies while the MODULE LEVEL
  stayed free: eight lines of `unobserved:` busywork before the dispatch —
  definitionally not read-path cost — left every body hash, line count and
  exact output matching while moving the published read/write from 2.13 to
  **3.47**. That is the one direction with no arm, since read/write has no
  ceiling, and "the read path dominates" is this rung's whole upstream
  argument; everything outside the three bodies is now pinned by the same
  comment-stripped hash. Verified: all three round-7 mutants, an
  equal-line-count constant swap, `run_floor of (0)`, a fabricated extra
  output line, round 9's warmup insertion and an `N` change all fail
  loudly; a FULL-LINE comment — at module level or inside a body — does
  not (a comment appended to a code line does red the gate: fail-safe, and
  round 8 corrected that claim, which had been stated unscoped). Both bounds are
  single-sourced constants shared with their planted faults, after round
  4 found that editing a gate's literal alone left its own fault citing
  the old value and the suite green. The gate takes **median of 5**, not 3 —
  round-2 review caught an unmutated write/floor pair reading 0.96 under
  median-of-3, which is below the bound; three samples do not insulate a
  20% margin on a shared runner. The first attribution here — "of the 0.332 s of
  observer cost, 78% is reads and 22% is writes" — was **wrong about the
  22%**, and so was this section's withdrawal of the earlier probe.
  Round 10 measured the missing regime variable. Against a read-FREE
  module (`tests/ap_profile_noread.eigs`) an observed scalar write is
  **indistinguishable from the unobserved floor** — noread/floor measured
  0.88, 1.04, 1.11, 1.21, 0.88 across five n=5 rounds, i.e. 1.0 within
  noise — which is what the withdrawn probe reported.
  The +44% is EigenScript#915's arming penalty, and round 10 published the
  wrong MECHANISM for it — "module-granular" — which round 11 refuted from
  the source and the runtime. `obs_needed` is a single flag on `EigsState`
  (`src/eigenscript.h:561`), set in `compile_ast` and documented there as
  monotonic. A read in a dead function or another file can still arm
  the interpreter state. The bare `"report"` string in the old probe
  no longer arms an otherwise read-free program (GAPS.md **G7**,
  upstreamed as EigenScript#1046 — whose first
  version carried round 10's wrong granularity and a workaround, "split
  reads into their own module", that is measurably ineffective).
  Round 13 then showed the "intrinsic write cost is
  indistinguishable from zero" framing is **circular**: `noread` and
  `floor` are BOTH states in which the entropy walk does not run (an
  unarmed program, and an `unobserved:` block), confirmed by
  `EIGS_OBS_GATE_STATS` — read/write/floor compile `observed`, `noread`
  `unobserved`. So `noread − floor ≈ 0` is a tautology of the definition,
  not a measurement about writes, and it invites exactly the wrong
  conclusion for a program like `sup_run`. Stated correctly: **for a
  program that reads verdicts at all — which an autopilot does — the split
  is reads-direct ~75% and observed-write bookkeeping ~25%** (write 0.231
  vs floor 0.160), and #915 can elide that 25% only in a program with no
  reads anywhere, i.e. never here. That is why `sup_run` wraps its
  integrator in `unobserved:`. The 22% first published and the "94/6" round
  10 replaced it with were both wrong; this is the third attribution and
  the first that names its regime. This makes the rung's
  upstream argument stronger: #915's gate cannot help an autopilot not
  merely because reads dominate, but because one read anywhere in the
  program disarms the write optimisation everywhere in it.
  The gate asserts all three ratios plus the ceiling (so `floor` and
  `noread` are load-bearing rather than numbers nobody reads), and each
  arm carries a planted fault proving it can reject. `write/noread` is the
  noisiest pair in the gate (1.21-1.59 across five rounds, two separate
  processes), so it re-measures once before failing, as `write/floor`
  already does. Shipped as
  `tests/ap_profile.eigs` + `tests/test_ap_profile.sh`, gating the
  read/write RATIO (measured 1.75–2.50×, bound 1.5×) rather than a wall
  time, because absolute budgets flake on shared CI runners while the
  ratio is a property of the runtime. If reads are ever made O(1) the
  gate fails BY DESIGN and says so in its own failure message — that is
  the signal to re-measure and re-justify, not a regression.

  **Two inconsistent per-write costs sit in this paragraph and P2 imports
  one of them.** The baseline probe above reports observed scalar writes
  as ≈ free (0.31 s against a 0.30 s fully-unobserved floor over 200k
  frames), i.e. ~0.01 µs/write; the round-1 numbers here yield 0.123
  µs/write, an order of magnitude more. The text says round 1 "corrected"
  the probe, but never states that the free-writes finding is superseded —
  and P2's entire verdict is the ratio between a measured slope and a
  number derived from one of these two. Recorded at round 38; which of
  them is right is a rung-3 question this rung does not settle.

## The three pre-registered predictions (recorded before the build)

1. **Verdict-driven INNER-loop damping will limit-cycle.** A controller
   that modulates the damper gain continuously on a discrete verdict at
   inner-loop rate will chatter at the band boundary — the same failure
   Eigen-Geometric-Control shows (99% of ticks sign-flipping, 94% of
   control budget spent fighting itself), sourced here from the observer's
   band quantization rather than from the control law. Measurable: command
   sign flips per tick, and the estimators reporting a spurious oscillation
   at the sampling frequency.
2. **Verdict-driven SUPERVISORY control will hold, at a measurable lag.**
   Engagement latency ≈ the window duration; the closed-loop response
   while engaged still matches the C2 predictions.
3. **No single observation cadence serves both longitudinal modes.**
   The window is 10 SAMPLES, so the window's SPAN scales with cadence, and
   the mode is visible only inside a band of spans.
   Short period (T = 9.13 s) and phugoid (T = 46.9 s) differ by 5.1×, so
   the cadence that makes one observable makes the other useless. This is
   G4 escalated from "wrong verdict" to "unsatisfiable requirement", and
   it is the strongest argument EigenScript#1044 will get.

**Historical predictions.** The claimed cadence boundaries below are refuted by the [closed-loop measurements](#closed-loop-supervision).

**Both predictions 1 and 2 were REFUTED by measurement, and the
refutations are the rung's main result.** Recorded here in full, since a
pre-registered prediction that survives contact unchanged teaches less
than one that does not:

- **Prediction 1 (inner-loop chatter) — WRONG, and "blind" understated
  it.** At inner-loop rate the 10-sample window spans 1% of a cycle, and
  on a smoothly DECAYING phugoid the classifier never once says
  `oscillating` (0 of 8000 reads). But it is not silent — it alternates
  between **`diverging` (3934, 49%)** and **`converged` (4056, 51%)**,
  because a window that short sees a locally monotone slice of a sinusoid
  and calls it a trend. The ACTUATOR is silent (0 engagements, since only
  `oscillating` triggers it); the OBSERVER is loud and wrong. An autopilot
  acting on this would command corrective action against a healthy
  decaying mode half the time. Pinned as `C5.p1.inner.{osc,diverging,
  converged,engagements}`.
- **Prediction 2 (supervisory holds cleanly) — HALF WRONG.** Supervision
  does act on a persistent regime (**56** `oscillating` verdicts in 80
  reads on the phugoid at a matched cadence), but the engagement
  **flickers 17 times** in a single phugoid episode, because the raw
  verdict carries no hysteresis at the band boundary. A damper cycling on
  and off 17 times is not "holds". A control consumer needs a debounce
  the predicates do not provide. Pinned as `C5.p2.sup.toggles = 17`,
  `C4.ph.osc = 56`, and — since the layer's actual output is the
  actuator timeline — `C4.ph.first_engaged = 19`. Round 4 justified that
  row as "recorded at decim 50 against cadence 100, so it is an
  independent read rather than an alias of the verdict onset"; round 11
  showed the arithmetic does not support it — with `cadence/decim = 2`
  exactly, 19 is the identity `2·onset + 1` = 2·9+1. The row still earns
  its place, but for a different reason than the one published: it is the
  only row that proves the gain reaches `rec.engaged` at all, and plants
  s7 and s12 red it. (These are the
  round-1 re-measurements on the corrected IC; the first draft published
  59 and 15 from the looping trajectory.)
- **Prediction 3 — CONFIRMED; its stated MECHANISM was refuted at round
  15.** The conclusion holds: for the short period there is no usable
  cadence at all. The explanation published with it — "blind because the
  window is shorter than a period" — was falsified by the rung's own
  shipped row. `C5.sp.c050` has a window spanning **0.55** of the SP period
  and reports `oscillating`. Swept, the response is a two-sided BAND, and
  only the lower edge had ever been published:

  | cadence | window span | span / T_sp | verdict |
  |---|---|---|---|
  | 0.4 s (`c040`) | 4 s | 0.438 | blind — last blind |
  | 0.42 s (`c042`) | 4.2 s | 0.460 | **sighted** — visibility starts near HALF a period |
  | 0.5 s (`c050`) | 5 s | 0.547 | sighted — the row that refuted the story |
  | 1.0 s (`c100`) | 10 s | 1.095 | sighted — last sighted |
  | 1.02 s (`c102`) | 10.2 s | 1.117 | blind again — the FIRST blind |

  (Spans are against the **kq = 0** short-period T = 9.1341 s. Round 15's
  first version of this table quoted the kq = 0.5 period and put the edges
  at cadence 22 and 60; round 16 corrected both — the runs fly at gain 0,
  and swept at one-cadence resolution the edges are 21 and 51 — and round 16's own replacement pinned 52 without testing 51, so the lower edge was bracketed adjacently and the upper was not. Round 17 measured a 2% sensitivity change moving the upper edge a full cadence with all 98 checks and every plant green. Both edges are adjacent now. That is the
  wrong-plant error round 13 caught on `maxrun`, recurring inside the fix
  for round 15's finding.)

  **Historical v0.43.0 result with a fabricated zero seed; superseded by
round 2 below.** The two edges have different causes: below, too little of a fold in the
  window to classify; above, the G5 horizon — by the time the window fills
  (10 reads; the window is 10 deltas, so it is full at read index 9, at
  10·cadence·dt — which is how the table above computes 4.2 s at cadence
  21) the mode is under the deadband. Prediction 3 and the horizon
  law were written up as separate findings and they meet here. All four
  edge rows are now pinned, so no windowing change can restore the monotone
  "fast = blind, slow = too late" story — the same defect round 2 closed
  for `C5.p4`'s ramp, recurring in the neighbouring table.
  The sighted rows all report exactly once, *after* the mode has decayed
  (t ≥ 4.2 s for a mode gone by ~5 s; at the earliest sighted cadence the
  latency is still ~2.3 decay constants). Detection latency and phase lag
  are the same quantity, so a windowed verdict cannot act on a well-damped
  transient. **Prediction 3's PHUGOID half was asserted and never measured
  until round 18.** The claim is that no single cadence serves both modes;
  only the SP side had been swept. Measured, the phugoid never says `oscillating` at
  any cadence inside the SP's sighted band and is first sighted at a 3.70 s
  interval, so the two bands are DISJOINT and the pre-registered claim
  holds on both sides — shipped as `C5.ph.{p045,p100}`. **"Blind" is the
  wrong word**, as this rung's own prediction-1 write-up says: the observer
  is not silent, it is loud and wrong. At 1 Hz — the literal case G4 /
  EigenScript#1044 is built on — the phugoid yields FIVE verdict classes and
  **120 `diverging` reads on a healthy decaying mode**, which strengthens
  prediction 3. Round 19 also found `improving` (30 reads at 1 Hz)
  pinned nowhere. Round 20 corrected the count in both directions: the
  runtime's numeric `report` vocabulary is exactly SEVEN
  (`obs_num_report` — oscillating, diverging, improving, converged,
  equilibrium, stable, moving), so `improving` is the seventh class and
  `moving` (round 13, "a FIFTH verdict class") the sixth. The rung now
  exhibits all seven. The "six classes at 1 Hz" figure counted six pinned
  ROWS, one of which is a zero. Both rows now carry a closed
  distribution and an order checksum; round 18 shipped them pinning only
  `osc = 0`, so relabelling the whole stream to `diverging` — the exact
  mutation round 18 had just closed on a020 — passed 116/116 and every
  plant. Round 18 also flew 0.40 s, the SP's LAST BLIND cadence, outside
  the band it was meant to overlap; the in-band cadence is 0.45 s.
  Note "visibility starts near HALF a period" does NOT generalise: the
  phugoid's lower edge is a 37 s window span against T = 46.9 s, i.e. 0.79
  of a period. The complement holds
  too: the lightly-damped phugoid (ζ = 0.036, ringing for many periods)
  IS actionable — 56 of 80 reads at a matched cadence.

**The design law, corrected at round 1 — it takes TWO conditions, and the
first draft named only one.** Round-1 review swept the excitation
amplitude and found the verdict fraction moving, which looked like a
refutation of the persistence law. Re-measured on a physically valid
trajectory (see the IC correction below), the truth is sharper than
either version:

| phugoid excitation | onset read | last `oscillating` read | verdicts / 80 |
|---|---|---|---|
| uamp 0.2 | — | — | **0** |
| uamp 0.25 | 9 | 18 | 7 |
| uamp 0.30 | 9 | 38 | 23 |
| uamp 0.35 | 9 | 53 | 34 |
| uamp 0.40 | 9 | 58 | 40 |
| uamp 0.45 | 9 | 78 | 56 |
| uamp 0.50 | 9 | 78 | 56 |
| uamp ≥ 1.0 | 9 | 79 (last read) | 56 |

**Corrected at round 2.** The first draft sampled only the two ends of
this table and called the result a sharp cliff with "no graceful
degradation". Probing the 2.5× interval between them shows a clean
monotone **ramp**, and the mechanism is better than a threshold: the
onset is identical at every amplitude (read 9, the window filling), and
only the CUTOFF moves. The mode decays, |q| falls under the absolute
band, and from that read onward `oscillating` stops for good. The
apparent "flat 56–57 across a 16× range" was never an invariance — it is
**saturation**, the crossing pushed past the end of the 400 s run, so the
count is capped by the window rather than by the physics. So:

> **A verdict is actionable iff (a) the regime persists beyond ~1–2
> observation windows, AND (b) the observed channel still clears the
> deadband — and since a decaying mode's amplitude falls, (b) is a
> HORIZON in time, not a gate. Supervision does not switch off; it runs
> out. Larger excitation buys a later crossing and a longer horizon,
> monotonically.**

For a sub-unit channel like pitch rate the band is absolute
(EigenScript#1045), so that horizon depends on the unit and the
excitation rather than on the dynamics.

That is G5's third independent sighting and the first where it changes
what an actuator does. Pinned as `C5.p4.a0{20,30,35,40}` over **nine** field names — **32** rows
(counted from the manifest, not from memory). This sentence said "twelve"
until round 18 and then "eight field names, 25 rows" until round 19; both
were written by hand and both were wrong. That figure was exactly
true at round 7 and then went stale three times over: round 14 deleted
a020's two `-1` rows as vacuous, and rounds 14/15/17 added `runs`, `oidx`,
`conv`, `stable`, `equil` and `cidx`. Every distribution and order family now applies to all four ramp rows
including the clean-zero one. `runs` and `oidx` are the exception and stay
inside the `osc > 0` guard: `oidx` is vacuous at `osc = 0`, and a020's
`cidx = 3124` is the maximum possible index sum for 71 converged reads in
0…79, so `conv` + `cidx` already determine that stream uniquely and
`a020.runs` would be an equivalent mutant. Round 19 checked that rather
than assuming it,
four rows spanning the ramp plus the clean zero, all sited MID-ramp
rather than at the saturated end, since a row at saturation (uamp 0.5:
horizon 78 against a last read of 79) flips by one under any perturbing
plant and measures brittleness rather than signal.

## The round-1 correction: the phugoid IC was flying loops

Recorded because it invalidated the first version of every headline
number. `sp_subspace_ic` (rung 1) normalises the excitation on the **w**
channel — correct for the w-dominant short period it was written for.
Rung 3 reused it for the PHUGOID, which is u-dominant (|v_u/v_w| = 6.75
on the annihilator column used), so normalising on w rather than u
over-scales the excitation by **6.75×**; demanding 5 ft/s of w landed at
a scale factor of 938 only because the raw column's normalisation is
arbitrary. The fix moved both knobs at once — `w=5.0` (scale 938.4) to
`u=2.0` (scale 55.6), a **16.9×** reduction — of which the channel is
6.75× and the remaining 2.5× is the amplitude literal. (Round-5 review:
the first draft called that 938 a component ratio — wrong by ~137×.
Round-6 review: the fix's own text then attributed the whole 16.9× to
the channel. The measured consequences below were right both times; the
stated cause was wrong both times. A causal story is a hypothesis
however precise it sounds.) The
"phugoid episode" started 97° nose-down and flew **7 complete pitch
loops**, with airspeed swinging from −9 to 714 ft/s on a linear-aero
model valid near Mach 0.25. Nothing in the rung could see it — the
supervisory rows graded no mode quantity, and the excitation amplitude
appeared in no ROW token.

Three fixes, all inherited from lessons rungs 1–2 had already paid for:
`mode_ic` now takes a scale CHANNEL (rung 2's `lat_mode_ic` had this
from the start — the twin was never applied to rung 1's helper); the ROW
token carries the whole initial condition, so any change to the
excitation breaks manifest identity; and **C2.ph grades the supervisory
IC at fixed gain against the phugoid prediction** (T +0.036%, ζ −0.16%),
so the run is now proven to be the mode it is named after. On the
corrected trajectory every qualitative finding survived — the numbers
moved (osc 59→56, toggles 15→17) but blindness, flicker and the cadence
law all held.

## Rung-3 planted-fault matrix

Same rules, and the rung-1/2 armor arrives PRE-BUILT from the first
commit (identity pins with distinct values, read-site accessors, ROW
tokens on every generator AND graded run, USE witnesses on every varied
parameter, displacement plants at 1.1× executed tolerance for all three
comparators, no-refusals guards on fabricating plants, manifest identity
+ class vocabulary). Plants planned, red sets measured then pinned:
The SHIPPED matrix, with red counts measured from
`eigenscript tests/ap_check.eigs <plant>` — rung 2's convention, which
this section's first draft did not follow. (Round-8 review: the list here
was the *planned* one and had gone wrong for five plants — s5, s12 and
s13 were mis-described, s15 as written did not exist, and s16 was missing
while the exit gate counted 16. A planned list left in place reads as a
measured one.)

| Plant | Injected into | Reds |
|---|---|---|
| s1 | gain sign flipped (the design error the chain caught before any sim ran) | 73 |
| s2 | gain never reaches the dynamics — controller inert, every row still claiming its gain | 71 |
| s3 | Euler instead of RK4 | 60 |
| s4 | trim offset by 0.01 rad | 133 |
| s5 | amplitude/linearity witness vacuity (`C3.lin.shrinks`) | 1 |
| s6 | grading-dt dilation (estimator side only) | 6 |
| s7 | verdict stream frozen — supervisory layer inert | 132 |
| s8 | ζ/T constant-replaced with the identity field carried | 13 |
| s9 | broad dataset poison (CLa/Cma/Cmq/W) | 110 |
| s10 | dt-rerun grading separator | 1 |
| s11 | ζ estimator slot alias | 16 |
| s12 | verdicts forced to `oscillating` — the dual of s7 | 141 |
| s13 | `check_below`/`check_relabs` displacement at 1.1× the executed tolerance | 17 |
| s14 | `check_rel` displacement at 1.1× the executed tolerance | 19 |
| s15 | phugoid DFT slot aliased to `period_peaks` (makes `as_td` live) | 2 |
| s16 | its mirror — the extrema slot fed by the DFT (makes `as_tp` live) | 1 |

C6's four RATIO planted faults live in `tests/test_ap_profile.sh` — one per arm
(read/write floor, write/floor floor, write/floor ceiling, write/noread
floor) — and are counted separately; they are not part of this 16.

**Two arms, one measurement (round 15).** Since `noread/floor` is ~1.0 by
construction, `write/noread` and `write/floor` are near-duplicates — 1.42
and 1.40 in the same run, same bound, both faults at ratio 1.00.
`write/noread` earns its place by naming the regime (its denominator is an
unarmed *program*, not an `unobserved:` block), so its failure is the
diagnostic that says "upstream scoped the arming, re-attribute and close
G7". It is not extra coverage, and the four-arm count should not be read
as four independent facts.

**Instrument confound in the read/write split (round 14).** `run_read`
executes 133,286 more observed assignments than `run_write` — the `hits`
counter, itself pinned — so `(read − write)`, the numerator of the "~75%",
contains write cost. A confound-free variant with an identical assignment
population (bare predicate statements instead of `if …: hits is hits + 1`)
measures 76.7/23.3 against the shipped formula's 81.6/18.4 in the same
session, and the shipped formula's own run-to-run spread is 74–82%. The
published ~75/25 survives, but the instrument is not clean and the number
should be read as "roughly three-quarters", not to a digit.

**The twinning failure became a GATE (round 20).** Eight consecutive
rounds found the same defect — a row family added to one verdict stream
and not its siblings — five of them inside the fix for the previous
round's finding, and twice with accompanying text asserting the fix was
complete. Prose did not stop it. `tests/ap_manifest.txt` now carries a
`streamfam` matrix declaring, per stream, which row families it has and
why any are absent; `tests/test_ap_planted.sh` enumerates the streams from
their ROW tokens and fails if one has no line, or if a declared family's
rows are missing. Round 20 validated it with three planted faults —
a new undeclared stream, a deleted family row, and a vacuous stream list —
and the third caught a real bug in the gate itself (`set -e` aborted at an
empty `grep` before the vacuity check could speak).

**But round 21 showed the gate did not bind its own defect class, and that
those three plants are why.** All three are declaration↔manifest
consistency faults; not one is a *twinning* fault. The gate read each line
in isolation and never compared a stream to its peers, so adding `cidx` to
one of five converged-bearing streams passed fully green — and the tree was
shipping exactly that: `cidx` sat on the four SMALLEST converged-bearing
streams and was absent, silently, from the three largest, because an
absence inside a comma list is not a missing line. Rebuilt as a matrix:
the stream count is identity-pinned, every ROW token must end `.run` (a
rename removed two streams from the enumeration undetected), and every
stream must carry each index family any PEER carries or name it in a
`skip=<fam>:<why>` token. Re-validated with three NEW plants of the right
class — a family on one sibling only, a renamed ROW token, and a dropped
stream count — plus the original three.

The lesson generalises past this repo: **a gate's planted faults must come
from the defect class the gate exists to stop — and the fault must exercise
the REAL gate, not a copy of its logic.** Round 23 found the second half
the hard way: round 22's two new plants each re-implemented their gate's
logic against a synthetic input, so `file_pin() { : ; }` and `peer_ok() {
return 0; }` each gutted a gate with its own plant still printing PASS —
verbatim the failure round 22 had just closed, one round later. Both now
call the real function over a dirty input and require nonzero, the shape
`tests/test_lint.sh` had used all along.

**Round 24 then found the SAME defect in round 23's own new plants**, in
the commit that named it: the three manifest-enforcement plants were two
inline copies of the gate's pipeline plus one tautology (it grepped a name
the manifest declares `structural` against the plantable branch, which can
never see it), and two of the five arms had no plant at all. Gutting all
five left the suite at exit 0 still printing PASS. All five arms are now
extracted as functions — `manifest_identity`, `rowparams_identity`,
`coverage_ok`, `structural_ok`, `class_ok` — each with an in-class plant
that calls it on a dirty input and a guard that the mutation applied; each
verified to reject its fault, accept the clean input, and have its plant
fire when the arm is gutted.

Three rounds running, the fix for "the plant does not exercise the gate"
had that same defect. The property is now checkable rather than asserted:
every enforcement arm in this rung is a named function with an executed
in-class plant, and gutting any one of them reds — round 25 verified that
for all five independently.

**The geometric reading, which is what terminates the recursion.** Each of
these layers exists to certify the one below it, and the recurring defect
was always that the new layer lay *parallel* to the old one rather than
transverse to it — a plant that re-implements its gate is the same point
drawn twice, so it has no component along the axis that matters. It looks
like a layer (it has code, it prints PASS, it could fail in principle) and
detects nothing. **"Delete the gate and require its plant to red" is the
transversality measurement**: parallel layers don't move when the thing
beneath them is removed; transverse ones must. That test is what makes the
property checkable instead of an assertion, and it is why this stops here
rather than needing a further layer to certify the certifier. Round 25 also
made the last DECLARED exemption derivable — `skip=<fam>:<why>` reasons are
now proved against the manifest's own rows (an absent class must either
have an `exact=0` row or fall out of a closed distribution; a skipped
`oidx` on a stream that oscillates must have a position pin), which needed
`reads` rows on the four ramp streams to make the closure total.
**CLOSED for all four rungs.** Rungs 0, 1 and 2 carried near-identical
COPIES of these arms with no plants at all — and four copies of a check is
itself the defect class this loop kept finding, so the fix is one shared
implementation (`tests/manifestlib.sh`) with one set of plants, not four
more copies. `mf_validate` runs an in-class fault against each real arm on
every suite run. Verified by gutting each of the five arms to `return 0`
and confirming its plant reds — 15 combinations across the three suites,
plus a control showing the clean library passes all five.
Converting them surfaced two defects the copies had hidden: rung 0's class
arm `continue`d on every kind but two, so its 15 `comparator` rows never
reached it at all (the derived-exemption failure one layer down, and
exactly what round 25 predicted); and no copy rejected an unexpected
manifest KIND, only an unexpected class — a new kind could enter any
manifest and escape coverage silently. Both now fail loudly, each with its
own plant. The `file_pin` plant also gained
the two guards its sibling had and it lacked: a `cmp -s` check that the
mutation applied at all, and a single-sourced hash (it had duplicated the
constant, breaking this file's own round-4 rule). Round 22 applied it back
across the repo and found two more instances, both now fixed: C6's four
plants all synthesise a ratio and feed it to the comparator, so `file_pin`
— the layer that actually stops "the measured workload silently became a
different workload", the defect rounds 5, 8 and 9 found — had **no plant at
all**; and the streamfam gate's own six validating faults existed only as
prose, so relaxing the peer rule back to round 20's form left the suite
green. Both now ship as executed plants that run every time. Three faults that all
probe the same easy axis certify that axis and nothing else, and read as
thorough validation.
**Round 22 found the second reason it did not bind — and it was worse than
the first.** `dist=none` was both the blanket exemption from the peer rule
AND the truthful declaration of an under-covered stream, so the seven
`C5.sp.*` rows that emitted verdicts and pinned nothing escaped by the very
token that declared the gap. The rule ran on exactly the eight streams
already covered: it could not fire on the shipped tree, and could not fire
if the hole were widened. The hole was live — relabelling `C5.sp.c010`'s
300 reads to `diverging`, the same mutation this rung records as closed for
`a020` and `C5.ph`, passed 137/137 and every plant.
Both fixed: all seven cadence streams now carry the full distribution,
`runs`, `maxrun` and both index sums (56 rows, and their `.equil`
classifications were corrected twice by the manifest's own
structural/plantable guard), and the exemption is now DERIVED rather than
declared — a `cl_run` ROW token carries 8 params and a `sup_run` token 9,
so a stream that emits verdicts cannot claim `dist=none` however its line
reads. Verified by plant.
Absences that remain are declared AND proved: `C5.p4.a020` is `equiv` for
`runs`/`maxrun` (its `cidx` is the maximum possible index sum, which forces
the order), and the `C2/C3` rows emit no verdicts at all — now checkable
from their ROW arity rather than taken on trust.
It also made an inconsistency visible that no round had named: the same
family is spelled three ways across streams (`diverging`/`div`,
`converged`/`conv`, `equilibrium`/`equil`). The gate declares actual
suffixes rather than papering over it; normalising the spellings would
churn ~20 pins and is deferred, not forgotten.

**Margin note (round 12).** Two arms ship with sub-15% headroom on a
shared runner: `write/floor` (bound 1.15, measured 0.98 once under load at
round 7; retired on phase2-consumers-3, see the table below) and
`write/noread` (bound 1.15, measured 1.21–1.59 on v0.41; on
phase2-consumers-3 / eeaa3d12 the gate reads 1.19–1.21 locally and 1.214
in CI, a 0.04–0.06 margin). Each gets
exactly one re-measure before failing. `read/write` was given no ceiling
because load inflates it; these two floors are the mirror risk and the
retry is the whole mitigation. If either flakes on CI, the fix is to widen
with a re-justification here — not to add retries.

**Known-unexercised (deliberate, bounded), rung 3:** (a) the three ratio
arms bound each pair but not the read/write SPLIT they support — with all
of them green the split could in principle move a long way, and it is
published as a measurement, not asserted; (b) C0's gain-independence is
structural (`B[0] = 0`), stated but not measured — all 16 C0 rows run at
kq = 0.5; (c) the C6 absolutes (read/write/floor/noread wall times) are
context and are asserted nowhere; (d) the shell harnesses' own FAIL
branches, as in rungs 1 and 2; (e) the `at`/`onset`, `horizon` and `reads` row families sit outside the streamfam matrix entirely — it peer-compares `idx` families only, so a future stream missing one of those is invisible to the gate (round 23; `C5.sp.*`'s interiors, which this entry described until round 22 pinned them, are now covered); (f) **prediction 2's
second clause is not measured** — "the closed-loop response while engaged still matches the C2
predictions" was pre-registered, and no shipped check grades the
supervisory trajectory against the C2 predictions (`C2.ph` certifies the
EXCITATION, explicitly, not that run). Round 13 caught it missing from
both the write-up and this list. It is neither confirmed nor refuted; it
is UNMEASURED, and rung 3 ships saying so rather than quietly dropping a
pre-registered clause.

## Exit gate for rung 3

1. All C checks green (217, population pinned); every one of the 16
   plants red in exactly the declared way; the C6 gate green including
   all FIVE of its planted faults (one per arm, plus file_pin's);
   rungs 0–2 suites untouched and green.
2. Blind-critic rounds: until dry (two consecutive clean) or 8 rounds.
   **This was exceeded, deliberately and on the record.** The cap round
   (8) returned FAIL with a live forgery hole, so shipping on it would have
   shipped an unverified fix; every round since has also found a real
   defect, so the find rate never justified stopping. Rounds 13-21 were
   dominated by two self-inflicted classes — an invented causal story, and
   a fix reaching one member of a symmetric set — the second of which is
   now a gate. A round cap is the wrong terminator when the find rate is
   undiminished; the honest report is the round count and what each found.
3. CI green on the pushed branch.
4. The three predictions each reported with their measurement — including
   any that failed to reproduce.

---

# Rung 4 — the SWARM: the cost of observation while observing

Scope opened 2026-08-26, immediately after rung 3 merged. Rungs 0-3 stress
observer SEMANTICS deeply and load it trivially (~12 bindings at 60 Hz).
This rung is the SPEED half: N independent aircraft, each a rung-1
longitudinal 3-DOF model with its own observed state and its own
per-aircraft predicates, with separation/conflict detection as the natural
consumer of the verdicts.

**The physics needs no new oracle.** Each aircraft is rung 1's model, so
each one's free response still grades to rung 0's chain quantities through
the same estimators. That is the ladder working as designed: rung 4 adds
LOAD, not new truth. Any new grading here would be a smell.

Round 43 found this sentence — exit-gate item 1, the claim that licenses
the whole rung — had **no gate anywhere**. W1..W6 grade trim literals,
cross-arm digest equality, IC dispersion and IC-equals-trim; not one of
them grades a PROPAGATED trajectory, and no rung-4 file loaded
`measure.eigs` or `modes.eigs` at all. "Needs no new oracle" had been read
as "needs no check". §103: attention follows the gates, not the risk.

It is now W7, and the claim is TRUE. Four aircraft propagated at the
shipped dispersion, u-channel from t = 10 s, graded through rung 1's own
estimators against rung 0's chain eigenvalue (T = 46.9177 s, ζ =
0.013245):

| | Tpeaks | Tdft | ζ |
|---|---|---|---|
| tolerance (rung 1's) | 0.005 | 0.005 | 0.02 |
| worst of ac0..ac3 | 1.5e-4 | 7.9e-4 | 2.0e-3 |

Inside tolerance by one to two orders on every row. An unchecked true
claim is still unchecked: W7 is the rung's only tie back to rung 0's
eigenvalues, and it carries four plants — the fleet collapsed to one
channel copied N times (which passes every numeric row and is caught only
by reading them per aircraft), the estimator-slot alias rung 1 bought as
q12/q13, a 2% error in the grading timestep, and a fabricated ζ carrying
its own `n_ratios` so it must red numerically.

## What is being measured

The observer's marginal cost curve vs N — "the cost of observation while
observing" — in THREE arms, because emission is gated per compilation
unit, not per binding, so an armed unit pays the walk on every assignment
including scratch:

- **ceiling** — observed integration/qobs; reads/evals instrumentation is
  unobserved. The historical naive all-on label overstated this. The design
  named `EIGS_OBS_FORCE=1` here; round 5 found nothing in the repo sets it,
  and nothing needs to: the module holds predicates, so it is armed anyway
  (G7). The arm is what it always measured; the description was wrong.
- **disciplined** — `unobserved:` around the hot math, observation only on
  the state the predicates actually read (the best a programmer can write
  today);
- **floor** — hot loop wrapped in an armed process; on the current runtime
  numeric history remains, while entropy/dH work is elided (#1049).

`ceiling - disciplined` = what `unobserved:` ergonomics buy, and how
painful they were to apply (a language-design finding in itself).
`disciplined - floor` is the measured source-shape difference. It does not
alone isolate wanted observation or establish an arming design; numeric
history is retained by the armed floor, absent in the unarmed program.

## Pre-registered predictions (recorded 2026-08-26, BEFORE the swarm exists)

Registered here so they can be refuted rather than confirmed. Rung 3
refuted two of three, which is the point.

- **P1 — the G7 consequence.** EigenScript#1046 established that observer
  arming is per-`EigsState` and monotonic. So in one process, ONE
  aircraft reading a verdict arms entropy bookkeeping for EVERY assignment
  of ALL N. Prediction: in the disciplined arm, reducing how many aircraft
  READ verdicts buys ~nothing on the write side; only `unobserved:` blocks
  buy anything. Refutable by measuring disciplined-with-1-reader against
  disciplined-with-N-readers and finding the write cost differs.
- **P2 — linearity and its slope.** Observer cost should be LINEAR in N,
  with slope = (per-assignment observer cost) x (observed assignments per
  aircraft per frame). Rung 3's C6 measured the per-assignment cost on one
  channel; P2 predicts rung 4's slope FROM that number. Refutable by a fit
  that is superlinear, or whose slope misses the C6-derived prediction.
- **P3 — the consumer inherits rung 3's defect at scale.** Per-aircraft
  predicates on N aircraft in steady flight will reproduce rung 3's
  finding: the observer is confidently WRONG on a healthy decaying mode.
  Prediction: a separation/conflict detector built on verdicts fires on
  healthy aircraft, at a rate that does not fall with N. Refutable by a
  clean verdict stream.
- **P4 — the standing proposal prediction.** What breaks first will NOT be
  the physics.

## The AOT arm is BLOCKED, and stated as such rather than quietly dropped

The proposal specifies this rung as a VM-vs-AOT observed-throughput
differential. Scoping it surfaced **ouroboros#119** before any swarm code
existed: the AOT compiles `report of x` and BARE predicates (`diverging`),
but fails on `diverging of x` with "AOT: only named calls supported"
(`aot/compile.eigs:1200-1203` — a predicate with an operand parses as a
call whose callee is not an ident, so it never reaches the `aot_predicate`
path).

That subset is exactly inverted for this rung. Bare predicates read the
LAST-OBSERVED binding, so with N aircraft assigned per frame a bare read
can only ever see the last one — measured: two channels with genuinely
different verdicts (`diverging` vs `oscillating`), where the bare read
sees only the second. For N > 1 the bare form is not inconvenient, it is
SEMANTICALLY WRONG, and the `of` form is the only correct one. So the AOT
arm is scoped to what compiles today and re-opens when #119 lands. The
three-arm VM curve — the headline number — is unaffected.

## Measurement discipline (inherited, not re-derived)

Everything rung 3's C6 gate learned applies here and is not re-litigated:
n=5 medians; ratios rather than wall times, because absolute budgets flake
on shared runners; bound literals identity-pinned; the executed workload
pinned by whole-file hash so the measurement cannot silently become a
different measurement; and every arm's planted fault drawn from the defect
class that arm exists to stop, exercising the real gate (mechanical-gates
SS97-100).

## Exit gate for rung 4

1. Each aircraft's physics still grades to the rung-0 chain — the swarm
   must not be a new model, only N of the old one.
2. The three-arm curve measured at several N, with the fit published and
   its slope compared against the C6-derived prediction.
3. All four predictions reported WITH their measurement, including any
   that fail to reproduce, and any refuted one stated as refuted.
4. Blind-critic rounds until dry (two consecutive clean). A round cap is
   the wrong terminator while the find rate is undiminished (rung 3, 25
   rounds); if the cap is exceeded, say so and why.
5. CI green on the pushed branch, and the shipped entry points exercised —
   a dry loop certifies only the surface its critics ran.
6. **Every claim about what the AIRCRAFT is doing graded against a
   measured physics truth, not against a verdict column — and stated with
   its UNIT.** Round 10 extended this: the observer's zero-band is an
   absolute threshold, so a verdict depends on the numeric magnitude of
   the channel and not only on its shape. Re-expressing pitch rate in
   degrees left the physics identical and inverted every substantive P3
   claim while the gate still printed OK. Rung 3 already swept rad/deg/
   mrad (`tests/observer_lat_check.eigs`); rung 4 did not carry the axis
   forward. A claim about the observer is not a claim until its unit is
   stated. Also: do not grade a seven-class lattice on one scalar — round
   9 collapsed `converged` (a false all-clear) and `moving` (no claim)
   into a single divergence count, which is round 8's bucketing defect one
   level up.** Added at round
   9, which found P3 had been rewritten five times without one: each
   rewrite read the observer's own labels and reported them as the state
   of the world, so `converged` became "the aircraft is quiescent" while
   it was swinging 4.5–8.8 ft/s peak-to-peak. Rungs 1 and 2 both write the
   truth table first; rung 4 did not, and inverted its headline five times
   in a row as a direct result. The observer is the thing under test and
   cannot be its own oracle. Pinning every column of the wrong table still
   cannot catch a wrong table.

7. **Every prediction carries a VERDICT and a gate.** Added at round 21,
   which found P2 was the only one of the four with neither — no claim ID,
   no planted fault, no assertion on a fit or a slope anywhere in the repo
   — while both clauses of its registered refutation condition had been
   met since round 3. P3, which had a gate from round 1, was rewritten
   seven times because every round attacked it. Attention follows the
   gates, so an ungated prediction is the one that goes wrong quietly.
8. **A refutation condition that a TOTAL FAILURE satisfies is a defect in
   the prediction.** Added at round 20: P3's "refutable by a clean verdict
   stream" is met by the radian/ac0/sp0.02 cell, whose stream is quiet
   only because the detector is dead and which is confidently wrong on 98%
   of its reads. P4's "what breaks first will NOT be the physics" has the
   same shape — any failure not labelled physics satisfies it, including
   total failure. Registered conditions get re-read against the failure
   modes the rung actually found, not only against the ones it expected.

## First measurements (2026-08-26) — recorded before the gate exists

**Provenance, corrected at round 7.** This table was taken at 3000 frames
with a throwaway driver and NO committed producer — the fourth instance in
this rung of a published measurement that nothing in the repo can
regenerate. The shipped harness is `tests/swarm_profile.eigs` at 1500
frames over the ladder 1/4/16, hash-pinned, and it is what
`tests/test_swarm_profile.sh` asserts on every run. Round 29 moved the
ceiling/floor assertion from the ladder's WORST point to its largest, on
the argument that small N is unresolvable under load. **Round 30 proved
that was a relaxation and it is reverted.**

The demonstration: a mutant that guts the ceiling arm's observation for
n < 8 — identical fleet digests, identical self-report, only the
observation shape changed — passed at 0.92 and 0.99, and had been fatal
before the change. The argument was also backwards on this rung's own
data: the table above has the ratio SMALLEST at small N (1.343 at N=1
against 1.489 at N=32), so small N is exactly where a partial loss of
observation shows first. The move dropped the verdict at the two most
sensitive points, and the accompanying NOTE asserted a *cause* ("that
point is noise") for a value that was in fact the regression.

**Round 32 found round 31's witness closed the hole at N=1 only, and the
real witness is the PREDICATE, not the read.** `hits` cannot serve above
N=1 because P4's collapse drives it to zero there — which is exactly what
a gutted arm produces — so an N-scoped gutting (guts for n>1, leaves n==1
intact) reproduced the pristine self-report bit for bit at every ladder
point, and `disciplined` at N=16, the N where the DU claim is asserted,
was witnessed by nothing.

A read counter was not enough either: the mutant kept the read loop and
moved it inside `unobserved:`, reading the channel 24000 times while
observing none of them. What distinguishes an observing arm is that its
**predicate ran**. Every observing arm counts predicate evaluations from
inside both branches of a conditional on the predicate — **and round 33
showed that is still not enough.** The counter sits in `unobserved:`
blocks the gutting mutant already opens, so preserving it costs one line;
and the gate publishes its own target (`evals == n * frames`), so a mutant
that gets the read count right already knows the eval count. **A counter
whose expected value the gate can DERIVE is a target, not a witness.**

**So the arms read `oscillating`, not `diverging`.** `diverging` collapses
to 0 above N=1, which means at N=4 and N=16 — the ladder points where the
DU claim is asserted — the healthy value and the gutted value were the
same number. `oscillating` does not collapse; it *manufactures* verdicts
on the interleave, which is round 1's original P4 finding, giving
**0 / 5533 / 19850** across the ladder. Those are not derivable from `n`
and `frames`, so they are banked as values, and a gutted arm can only
match them by copying three constants from a pristine run — a
categorically louder mutation than a `+1`. It is a swap, not an addition — but that
reasoning is not the evidence, and round 34 caught the same
assert-instead-of-measure shape here too: the call count is equal, yet the
TAKEN BRANCH changed, since `hits is hits + 1` is an observed assignment
that ran 0 times under `diverging` and 19850 of 24000 times under
`oscillating`. **Measured** rather than argued: interleaved n=9 at N=16,
median 2.788 s under `oscillating` against 2.833 s under `diverging`,
i.e. −1.6% and inside noise. Residual, stated: at N=1 the channel is clean and
a decaying phugoid gives `oscillating` 0, so healthy and gutted coincide
there. Historically N=1 relied on the CF timing minimum; the current
contract replaces that dependence with stored fold state and an actual
positive N1 query. Original historical measurements are retained below.

Both counters increment inside `unobserved:` so they pay no entropy walk.

**The instrumentation is NOT cost-neutral, and the earlier claim that it
"is common to every arm and cancels in the ratios" was wrong in both
halves (round 33).** `unobserved:` is a runtime construct, and the blocks
executed per channel read are not common — measured: `ceiling`,
`disciplined` **2**; `ceiling0`/`ceiling0pb` **1**; `floor` **0** (its
counter sits inside an arm-wide block); `swarm_unarmed.eigs` has no
`unobserved:` block at all.

**This paragraph has now been wrong four times, and round 35 caught the
fourth — the first one that erred toward PASS.** Working it through
properly, arm by arm, because every previous attempt reasoned about it in
the aggregate and got a sign wrong:

- **`ceiling`/`floor`, `ceiling`/`unarmed`.** The numerator executes 2
  blocks per read, the denominator 0. Unequal additive cost,
  numerator-heavy, so the ratio moves **away from 1** — which for a
  `> bound` assertion is toward **PASS**.
- **`ceiling0`/`floor`.** Numerator 1, denominator 0 — same direction,
  half the magnitude. (Round 37: the previous version filed this under
  "2 blocks", eight lines below the measured line saying `ceiling0`
  executes one. Direction survived, magnitude did not.)
- **`ceiling0pb`/`floor`.** Numerator 1, denominator 0 — and this is the
  **only two-sided bound in the file** (`[0.85, 1.20]`), so
  "numerator-heavy ⇒ biased toward PASS" does not hold: pushing the ratio
  up moves it toward the UPPER bound, i.e. toward FAIL. The previous
  version omitted this pair entirely.
- **`ceiling`/`disciplined`.** Both execute 2 blocks per read over
  `n*frames` reads, so the added cost is exactly equal. Equal *additive*
  cost on *unequal* baselines still compresses a >1 ratio **toward 1**,
  i.e. toward **FAIL**. This pair alone is conservative.

Round 34's version said the numerator "pays strictly more than its
denominators" (false for the `ceiling`/`disciplined` pair) and that
toward-1 means toward PASS (backwards), then concluded the residual was
"where it is not zero, conservative" — inverting the sign a fourth time,
in the unsafe direction. Round 35's replacement then mis-filed
`ceiling0` and omitted `ceiling0pb`, for a fifth. **A paragraph that
catalogues its own four errors has now made five**; the reason each time
was reasoning about the arms in aggregate instead of enumerating them. The magnitude is a few opcodes against
a full RK4 per aircraft-frame and every shipped ratio still lands inside
its published band, so nothing needed re-banking; the point is the
method.

The magnitude is small (a few opcodes against a full RK4 per
aircraft-frame) and every shipped ratio still lands inside its published
band, so nothing needed re-banking. Instrumenting a measured workload is
legitimate; **asserting without measuring that the instrumentation is
neutral is the defect** — and this paragraph has now committed that error
three times, twice while fixing it. This instrumented the identity-pinned workload and
the hashes were re-banked against it — a decision, not an accident, taken
because the alternative was leaving the second headline unwitnessed at the
N where it is asserted.

**Round 31 found the same mutant class one arm over, and the fix for it is
free.** `disciplined` — the arm carrying the second headline, that
`unobserved:` buys back essentially the whole penalty — could have its
verdict read deleted outright, with bit-identical fleet digests and the
whole suite green. That is worse than the ceiling case, because this
section says the disciplined arm measures within noise of the floor, so a
disciplined arm that *is* the floor is a null result indistinguishable
from the claim **by timing in principle**. Every assertion in the harness
puts the observed arm in the numerator, so a denominator arm that stops
observing was invisible.

The discriminator was already on stdout and thrown away: every arm prints
`<arm> <n> <frames> <hits> <digest>`, and nothing asserted `hits`. It is
asserted now, at zero extra cost — and the invariant turned out to be
richer than expected. `ceiling` and `disciplined` reported 877 at N=1 and
**zero** at N=4 and N=16 while the arms read `diverging`; `ceiling1` and
`onereader` held 877 at every N. That was **P4's finding in the hits
column**: the first
pair read N aircraft through one loop-local binding, so above N=1 the
window becomes the round-robin interleave and `diverging` stops firing,
while the second pair read one aircraft through one binding.

**That shape is now INVERTED, because round 33 swapped the arms to
`oscillating`** — the collapse is precisely why `diverging` could not
serve as a witness above N=1. The shipped counts are **0 / 5533 / 19850**
for `ceiling`/`disciplined` and **0 at every N** for `ceiling1` and
`onereader`: the shared-binding arms *manufacture* verdicts on the
interleave, and the clean single-channel arms report none on a decaying
phugoid. Same P4 finding, read off the predicate that survives it. (Cost
of the swap: those two single-channel arms lose the only non-derivable
witness they ever had. They are executed by no gate here, and that is
recorded rather than left to be discovered.) (The first
version of this check asserted "observing arms fire" from the N=1 sample
alone and red on the honest N=4 run — the one-cell generalisation this
rung keeps finding, committed while fixing an instance of it.)

What made the relaxation tempting is that the old gate could not tell
contention from a dead arm. It can now: **contention does not reproduce
and a dead arm does**, so a sub-bound point is re-measured twice more and
gated on the median of three. Costs nothing on a healthy run, ~2 s on a
loaded one, and the mutant above reds with both points reproducing
(0.954 → 0.961, 0.996 → 0.996). Every ladder point carries a verdict
again. The table below is
therefore kept as a RECORD of a one-off sweep to N=32, not as a
reproducible artifact, and P2's fitted answers derived from it carry that
caveat. Reproducing them needs a deliberate re-run at 3000 frames, which
would change the pinned hash and is a decision rather than an accident.

Taken at 3000 frames (50 s at 60 Hz), n=5 per point, on the 2-core/4GB dev
box. **Minima, not medians**: the spread between the fastest and slowest of
five reached 28% under contention, and the minimum is the least-contended
sample. Medians are shown where the spread matters.

| N | ceiling | floor | ceiling/floor |
|---|---|---|---|
| 1 | 0.399 | 0.297 | 1.34 |
| 2 | 0.750 | 0.524 | 1.43 |
| 4 | 1.456 | 1.022 | 1.42 |
| 8 | 2.829 | 1.983 | 1.43 |
| 16 | 6.090 | 4.093 | 1.49 |
| 32 | 13.011 | 8.741 | 1.49 |

Round 46: for forty-six rounds this headline was a TWO-SIDED claim
enforced by a ONE-SIDED floor. Every ceiling-family gate in
`tests/test_swarm_profile.sh` asked only whether the ratio was large
enough — `ceiling/floor > 1.15`, `ceiling/disciplined > 1.20`,
`ceiling0/floor > 1.20` — and nothing anywhere bounded any of them above.
Adding scratch observed work to the ceiling arm, touching no fleet state
and no predicate, printed **"the ceiling arm costs 3.0597x the floor"** as
a PASS while this sentence said 1.3–1.5x and the table below said
1.343–1.489. All five witnesses stayed bit-identical, because every one of
them detects an arm doing LESS work; at N=2 the padded arm and the real
one both report `2 1500 2588 559690091 3000 3000`.

Two reachable paths, and the second needs no repo edit at all: a source
change plus the re-bank the identity pin itself instructs, or an upstream
runtime change making the observer walk dearer — which is precisely the
quantity this rung exists to measure, and would have been reported as a
LOUDER PASS with every pin, digest and counter intact.

All four ratios are now two-sided at 1.90, a bound clearing the whole
1.34–1.66 population this harness has produced across sessions rather than
one fitted to today's run, and applied to every one of them in a single
change rather than one per round. The plant is a MEASURED ARM, not a
literal handed to the comparator: `run_ceiling_more` in the driver is the
ceiling arm plus that scratch work, and the gate requires the band to
reject it — measured 3.2083x against the 1.90 bound, with the real ceiling
at 1.4233x in the same run.

**The headline: naive all-on observation costs ~1.3-1.5x the unobserved
floor, and the ratio GROWS SLOWLY with N** across 1 to 32 aircraft — 1.343,
1.431, 1.425, 1.427, 1.488, 1.489, i.e. +10.8% end to end and a step from ~1.427 at
N=2..8 to ~1.488 at N≥16 — with N=1 the outlier at **1.343**, 6% below
that plateau, which is a bigger gap than the 4.3% step itself. (Round 43:
those two plateau figures were hand-picked representatives of their
clusters rather than defined quantities, which is why the step read 4.3%
against a derivation's 4.2%. Defined as the MEAN of their rows they are
mean 1.428 at N=2..8 and mean 1.488 at N≥16, a 4.2% step, with N=1's
1.343 sitting 6% below the lower one; all four are now computed from the
banked table by tests/test_verdicts.sh rather than transcribed.) (Round 40:
this said "a clean step from ~1.427 at N≤8", which erases exactly the
small-N structure round 30 used to revert round 29's relaxation — the
ratio is SMALLEST at small N, which is why the worst-point gate matters.
The "+10.8% end to end" in the same sentence is computed from 1.343, not
from 1.427.) (Round 23: this said "does not grow
with N" while sitting directly above that column. It is also forced by the
P2 section below — the observer's per-aircraft cost drifts +26% over
N=8→32 against the floor's +10%, so the ratio must rise. Round 2 corrected
the range and left the non-growth clause standing.) (The
first write-up said "1.4-1.6x", which overstated both tables — the maximum
observed is 1.49 at 3000 frames; at 1500 frames round 2 recorded 1.42,
round 28 measured 1.50 and round 34 measured **1.66** at N=1. Each
"maximum" has been the maximum of the runs available when it was written,
never a ceiling — and the small-N points, being the shortest runs, drift
most. The headline range is the banked 3000-frame sweep's; the 1500-frame
harness reports a wider one and is not re-banked against it.)

**P2 — REFUTED, on both clauses of its own registered condition, and it
took twenty rounds to say so because it was the only prediction with no
gate.**

P2 said: *"Refutable by a fit that is superlinear, or whose slope misses
the C6-derived prediction."* Both clauses fire on ORACLE's own numbers,
and both have been visible since round 3:

- **Slope.** The observer's marginal cost, fitted as `ceiling − floor`
  against N, is **45.0 µs per aircraft-frame**. C6's **0.123 µs** per
  observed scalar write times a hand count of ~150 assignments predicts
  **18.4 µs**. That is a **2.45× miss**.

  *(Round 38 corrected the C6 constant from 0.154 to 0.123, moving the
  prediction 23.1 → 18.4 and the miss 1.95× → 2.45×. The old value divided
  by **480 000**, which is not a write count: it is `i * READ_SITES`,
  printed by `run_read`, a different variant. `run_write` and `run_floor`
  are identical loops differing only in the `unobserved:` wrapper, and the
  body is FIVE assignments — `u, w, q, th, i` — over N = 120 000, so the
  divisor is 600 000. `tests/test_verdicts.sh` now counts the assignments
  out of the source instead of carrying the number, because round 37's
  "derivation" had been reverse-engineered to reproduce 0.154 and
  asserted equality against it — certifying the conclusion. P2's verdict
  does not flip: clause 2 fires harder, so the error was in the safe
  direction, but the magnitude published under exit-gate item 2 was
  wrong.)* The write-up recorded the ~1.9× and filed it
  as "a comparison that does not close" — which is the refutation
  condition, described rather than applied.
- **Superlinearity.** Per-aircraft observer cost rises **+26%** from N=8
  to N=32 (35.3 → 44.5 µs). (Round 45: that is a TWO-POINT drift, and N=8
  is the MINIMUM of a U-shaped series in both arms — observer
  34.0/37.7/36.2/35.3/41.6/44.5, floor 99.0/87.3/85.2/82.6/85.3/91.1 — so
  the pair runs from each series' minimum to its maximum. Hand-picked
  endpoints, the defect round 43 fixed for the plateau figures, sitting
  inside the clause that decides P2. It is mitigated but not repaired by
  both arms using the SAME pair, which is the only reason the comparison
  survives. The statistic the clause is actually about is the exponent of
  a log-log fit: the observer scales as **N^1.067** against the floor's
  **N^0.979**. Superlinear, and more so than the floor — but far more
  weakly than "+26% against +10%" implies, and that gap is why the
  write-up 70 lines below already says "approximately linear with a small
  superlinear drift at the top, not linearity confirmed" while this
  section says REFUTED on BOTH clauses. Clause 1 is better read as WEAKLY
  supported; **P2's refutation stands on clause 2**, the 2.45x slope miss,
  which does not depend on any endpoint choice.) The write-up assessed linearity as
  "approximately linear with a small superlinear drift at the top" — but
  it did so on the fit `0.272 N − 0.083`, which is the **FLOOR** column,
  the arm with no observer in it, whose drift over the same range is
  +10%. Round 3 had already noted that fit was the floor's; the linearity
  verdict was still being read off it eighteen rounds later. On the arm
  P2 is actually about, the drift is more than double.

Two figures that earlier rounds retired as unreproducible are simply
points of this table rather than fits: 34.0 µs is its N=1 point (round 3 published 33.5, which this table does not produce)
and 41.6 µs its N=16 point (round 8).

**Why this sat undetected while P3 was rewritten seven times:** P3 had a
gate from round 1, so every round attacked it. P2 had no claim ID, no
planted fault and no assertion anywhere in the repo — `test_swarm_profile.sh`
asserts two ratios and nothing about a fit, a slope or the C6 comparison.
The component without an oracle is the one that goes wrong quietly, and
the loop's attention followed the gates rather than the risk.
`tests/test_verdicts.sh` now recomputes both fits, the C6 comparison and
both clauses from the banked table, with planted faults that make each
clause stop firing. The timing itself stays where it belongs, in
`test_swarm_profile.sh`; what is gated here is the arithmetic that turns
the sweep into a verdict.

What survives from the earlier write-ups, unchanged: Round 1 argued "the ratio is flat, therefore cost is
linear in N", which is a non-sequitur — a flat ratio is consistent with
any common functional form, including both arms being quadratic.
Linearity has to come from fitting an arm against N. Round 1's replacement
then published **0.021 + 0.113 N**, which is the fit for the 1500-frame
HARNESS while the table above is the 3000-frame sweep, with the dataset
switch unstated. Round 2 caught it: that fit under-predicts every row of
its own table by ~2.3x.

The fit for the table as published is **0.272 N − 0.083, R² = 0.9986** —
which is the FLOOR arm's, and is published here only because round 3
found it had been mistaken for the observer's. The fit exit-gate item 2
is about is the observer arm's, `ceiling − floor` against N:
**0.13499 N − 0.10485, R² = 0.99751**. Round 41: that fit's intercept and
R² were computed by the gate and discarded, so the only fit ORACLE
published with an R² was the arm the gate itself says must not carry the
verdict — and P2's "a fit that is superlinear" clause had no R² anywhere.
Both are pinned now.
Two honest caveats, both from round 2: six points against two parameters
is thin, and the per-doubling floor ratios climb — 1.76, 1.95, 1.94,
**2.06, 2.14** — which is what the negative intercept encodes. The data
is consistent with linear-plus-overhead and mildly inconsistent with
strict proportionality at N ≥ 16. Reported as "approximately linear with
a small superlinear drift at the top", not as linearity confirmed.

P2's refutation criterion also asks for the slope against the C6-derived
prediction, and **round 3 found the published number was not a slope**.
The 33.5 µs figure was the N = 1 POINT, not a fit; and the fit that was
published alongside it (0.272 N − 0.083) is an OLS fit of the FLOOR
column — the arm with no observer in it — so neither number was the
observer's marginal cost.

Fitted properly, `ceiling − floor` against N: **45.0 µs per aircraft-frame**
from the 3000-frame table, **~28 µs** from one run of the 1500-frame harness (unrecorded and
unreproducible as published — an earlier figure of 41.6 µs has no committed
producer, round 8). Against
C6's ~0.123 µs per observed scalar write that implies ~366 observed
assignments per aircraft-frame, against a hand count of ~150 for four
`deriv` calls plus RK4 — **~2.4x, not the ~1.5x first published** (and not the ~1.9x that stood until round 38 corrected the C6 divisor).
Reported as a comparison that does not close: either the hand count is
short, or a container walk costs more than a scalar write, and this rung
has not separated them.

The estimator took four attempts and the failures are worth recording,
because each confused a different thing with noise. (1) Exclude points
whose fixed cost exceeds a share of the run — discarded usable data, and
on the faster CI container excluded two of three and hard-failed. (2)
Subtract the fixed cost instead — correct, because it is a BIAS present in
both numerator and denominator, but it does nothing about noise. (3) Skip
points whose ARM spread is large — called every point unresolvable on a
loaded box while the ratios themselves were steady at 1.47/1.49. (4) Take
the MINIMUM of paired ratios — an extreme order statistic, so one
contention event dominated it and produced ratios of 0.79 and 0.89, i.e.
paired runs where the ceiling came out FASTER than the floor.

What works: the **median of five PAIRED ratios**, with the measured fixed
cost subtracted. Pairing makes correlated load cancel; the median absorbs
the pairings where it did not. One implementation serves every ratio the
gate asserts — round 5 had left the disciplined/unarmed check on unpaired
single minima while the headline ratio had moved on, so it still failed at
small N for the reason the headline had already fixed. Three consecutive
green runs on a contended box (1.37 / 1.38 / 1.46).

The fixed cost is measured with a one-frame run and SUBTRACTED from every
arm — it is a bias present in both numerator and denominator. There is no
exclusion filter and no `NVALID >= 2` guard; an earlier version of this
paragraph described both in the present tense after the code had dropped
them (round 8). Every ladder point produces a ratio.

**And the filter then failed CI — correctly.** The devcontainer is ~3x
faster than this box, so the same 1500-frame runs put fixed cost at 19%
(N = 1) and 6% (N = 4) there; both were excluded, one point survived, and
the `NVALID >= 2` guard refused to call that a curve. That is the gate
declining to measure rather than reporting a one-point line, which is the
behaviour the derived filter exists to produce. The fix was more work per
point, not a looser filter: the ladder stays 1/4/16 — round 4 recorded a change to 4/16/32 that was never applied, and round 5 caught the comment contradicting the code, and N = 32 is valid
on both machines.

The disciplined and unarmed arms are asserted with the same PAIRED
estimator as the headline ratio, at the largest ladder point. An earlier
version of this paragraph claimed they were judged on the numbers the
table printed; round 7 found that false — the assertions re-measure, which
is unavoidable because a paired ratio cannot be assembled from two
independent minima. Stated plainly rather than repaired into a lie.

**`unobserved:` buys back essentially the whole penalty** — the
disciplined arm measures within noise of the floor and of the unarmed
control at every N. "Within noise" is the honest phrasing: round 2
measured disciplined 8% BELOW floor at one N, which is an inversion and
therefore a ±10% noise floor on this box. That is enough to say the
penalty is bought back and not enough to resolve what remains.

Round 45: "reports the rest" was false, and the sentence it replaced was
worse. The residual was published at NO N and gated at NO N — the only
assertion touching the arm was `ceiling/disciplined > 1.20`, one-sided,
against the ceiling, at the largest ladder point only. With `ceiling/floor`
at 1.40–1.46 that permits `disciplined/floor` up to ~1.17–1.22, an ungated
band roughly double the ±10% this paragraph calls unresolvable — while
"What is being measured" above names `disciplined − floor` as the number
that justifies or kills #915's natural successor.

Measured now, paired median of five with the fixed cost subtracted, the
same estimator as every other ratio in the rung:

| arm / floor | N=1 | N=4 | N=16 |
|---|---|---|---|
| disciplined, run 1 | 0.9948 | 1.0342 | 1.0154 |
| disciplined, run 2 | 1.0203 | 1.0091 | 1.0155 |
| unarmed, run 1 | 0.9855 | 1.0132 | 1.0166 |
| unarmed, run 2 | 0.9449 | 0.9980 | 1.0267 |

Twelve ratios over two independent runs, spanning 0.9449–1.0342: inside
the ±10% noise floor in both directions at every ladder point, with the
worst point ~4.5 points of margin rather than the ~3x a single run
suggested. The second run is reported because the first alone would have
overstated the margin by half — the one-sample generalisation this rung
has committed before. The headline is CONFIRMED rather than merely
asserted, and the residual is now gated two-sided at ±10% — the band this
paragraph already published, not one fitted to the numbers above.

Two caveats, both one-directional and both against the gate rather than
for it. The `unarmed` rows carry a known systematic: the control lives in
its own driver and neither imports linalg nor solves the trim, so
subtracting the same fixed cost over-subtracts from it and biases
`unarmed/floor` DOWN, toward the 0.90 edge where its worst point sits.
And round 2's historical 0.92 at one N is the same edge. If this gate ever
fires low on the unarmed arm, suspect the fixed-cost subtraction before
the claim; `disciplined/floor` shares its driver with the floor and has no
such bias.

What made this invisible for forty rounds is worth recording, because it
is not "nobody looked". Every witness this rung built — banked `hits`,
the fleet digest, `reads`, `evals`, the frame count — detects an arm doing
LESS work. Round 45's mutant makes the disciplined arm do MORE: one frame
in three integrated in observed context, the exact regression this headline
denies. Its self-report is BIT-IDENTICAL to pristine on all five fields,
the full suite passes twice, and `disciplined/floor` at N=16 goes
1.0327 → 1.2663. A witness set built entirely against one direction of
error says nothing about the other. The full four-arm table is `tests/test_swarm_profile.sh`'s
output, which is the shipped harness — round 1 found the first table
unreproducible from the artifact, measured with a throwaway driver that
was never committed.

**P1 — its registered condition is UNSATISFIABLE by construction, which
the repo's own source says. Round 23, applying exit gate item 8 to the
third of four predictions.**

P1 is registered as *"refutable by measuring disciplined-with-1-reader
against disciplined-with-N-readers and finding the write cost differs"*.
`swarm.eigs` states the opposite in a comment written at rung 4:
*"comparing DISCIPLINED against ONEREADER cannot test arming, because both
wrap the integration, so neither pays write cost whatever the arming
granularity is."* The difference that clause reads is zero whether P1 is
true or false. Item 8 has now caught **all four** registered
conditions — P3's (a dead cell satisfies it), P4's (any failure not
labelled physics satisfies it), P1's (its discriminator cannot
discriminate), and P2's (an arm that does no work drives `ceiling − floor`
to 0, so the slope misses the C6 prediction and P2 reads REFUTED off a
dead harness, for exactly the reason P3's reads REFUTED off a dead cell —
round 24. P2's verdict is sound on other grounds; its condition is not). That is a fact about how the predictions were written, not
about the observer, and it is the most transferable thing this rung
produced.

**P1's practical claim is CONFIRMED, and it is now MEASURED rather than
argued.** Round 22 gated an *argument* — that a negative read share is
impossible — having justified doing so with "no committed producer".
Round 23 found both halves false. The producer ships
(`tests/swarm_profile.eigs` dispatches `ceiling1`/`ceiling0`/`onereader`
and is hash-pinned in `test_swarm_profile.sh`), and a negative share is
not impossible: it is the ordinary sign flip of a ~1.5%-of-total quantity
taken as the difference of two ~5 s wall times, and the same N=32
measurement came out **-2.8%** and **+5.2%** ninety seconds apart. The
published **+29.8%** at N=32 does not reproduce — three re-runs gave
+5.2%, +1.7%, -2.8% — and is withdrawn.

**Round 24 found round 23's replacement gate was the same defect one file
over.** It gated `disciplined/onereader` — the very pair `swarm.eigs` says
cannot test arming, because both arms wrap the integration so neither pays
write cost either way. It was also one-sided and flaky: three runs of that
ratio on this box gave **0.9889, 1.0432 and 1.2135**, and the 1.2135 run
FAILED its own 1.20 bound. A gate whose subject reports 0.99 and 1.21 is
measuring the box. (The published "~1.01, dropping 31 of 32 readers" was
wrong twice over: the ladder tops out at N=16, so it is 15 of 16, and the
shipped gate measured 0.9889 — the opposite side of 1.0.)

What is gated now is `ceiling0/floor`, which is different in kind.
`ceiling0` is the unwrapped ceiling shape with **zero** verdict reads, so
if arming were per-binding or liveness-scoped it would collapse onto the
floor. It does not — measured **1.2428** and **1.4173** on two runs, both
far above 1. That is EigenScript#1046's per-`EigsState` arming being paid
by a hot loop that reads no verdict at all, it is what P1's mechanism half
is actually about, and it CAN fail, and its planted fault is now a
MEASUREMENT rather than a literal: `ceiling0pb` is the same arm with its
assignments wrapped in `unobserved:` and the loop statements left
observed — what per-binding or liveness-scoped arming produces — returning
the **identical fleet digest**, so only the observation shape differs. It
collapses to **~0.99** — nine independent medians-of-five span 0.898–1.041,
with the suite's own run at 0.9900 — against 1.38–1.45 for the shipped
arm: a factor of ~1.4 across the bound.

The bound is 1.20. Twelve interleaved medians-of-five separate the two
populations cleanly — per-`EigsState` 1.408–1.481, per-binding 0.955–1.067
— but the margin claim needs stating honestly: **one earlier session
measured `ceiling0/floor` at 1.2428**, which is 3.6% above the bound, not
the ~15% the twelve-sample band suggests. Raising 1.10 → 1.20 to buy the
plant headroom moved some of the risk onto the real assertion, whose
failure text says "#1046 needs re-grading". Both sides are now measured
rather than asserted, and that residual is recorded rather than smoothed. (Round 26: two different single
values, 0.9445 and 0.9855, had been published for this one measurement,
and eight of nine re-measurements exceed the lower one. A counterfactual
quoted as a point estimate is the same defect as a slope quoted from one
run.) Round 25 built the counterfactual;
the plant had been `ratio_ok 1.00`, which proves the bound can fail but not
that the arm can produce the failing value.

**The read share stays ungated, and that is the finding rather than a
gap.** Differencing `ceiling` against `ceiling0` does not resolve on this
box either: one run gives a 36% read share, another 0.6%, and on the first
`ceiling1` (ONE reader) measured MORE than `ceiling` (sixteen), which is
impossible. A second, independent estimator therefore reaches the same
verdict the wall-time differences did — the arms are within noise of each
other here — which is what makes "the mechanism is NOT resolved" a
measurement rather than a shrug.

**P1 is CONFIRMED in its practical form. Its mechanism is HALF resolved:
the ARMING half is settled, the READ half is not.** Round 25 refined a
verdict that had said "MECHANISM IS NOT RESOLVED" flatly since round 1.

- **Resolved.** `ceiling0/floor` — the unwrapped shape with zero verdict
  reads — measured **1.35–1.48 in every one of seven interleaved
  replicates**, and 1.24/1.42/1.48 across three earlier sessions. Arming
  is paid by a hot loop that reads no verdict at all, which is
  EigenScript#1046's per-`EigsState` granularity, and the counterfactual
  confirms it discriminates: wrapping the assignments in
  `unobserved:` while leaving the loop statements observed — what
  per-binding arming would produce, digest held identical at
  `4466955440` — drops the same ratio to **~0.99**, which the gate's 1.20
  bound rejects. (The description "every assignment" was inexact: **six of
  thirteen** remain unwrapped (counted mechanically from
  `tests/swarm_profile.eigs`, not by hand — the previous two counts were
  each invalidated by a later round's edit to that same function), including a `local i is 0` inside the frame
  loop, which is why the arm sits just under 1.0 rather than well below.
  Round 26 counted five of eleven; round 32 then added `local reads is 0`
  and `reads is reads + 1` to that same function and never updated the
  count, and round 38 fixed a different wording of this sentence and
  missed this one — an unpinned hand count invalidated twice by later
  rounds' own edits. Round 39.)
- **Not resolved.** The read share, `(ceiling − ceiling0)/(ceiling −
  floor)`, ranges **-5.6% to +27.6%** over those same seven replicates,
  and `ceiling1` (ONE reader) measured faster than `ceiling` (sixteen) in
  **2 of 7** — an ordering that cannot happen. Dropping 15 of 16 readers
  per frame at the gated ladder point saves nothing this box can resolve.

**Two retracted sentences lived on in this paragraph until round 25.**
"Dropping 31 of 32 readers" described a sweep the shipped gate does not
run — the ladder tops out at N=16. And "a negative share is impossible, so
the split is noise" was the premise round 23 declared false and round 24
deleted the gate for; it survived here as the stated *reason* the split is
called noise, while two of round 25's seven replicates put negative shares
on the board. The honest argument is the one already in the preceding
clause: the sign is unstable and the ordering violates.

Worse, the gate ENFORCED the error. `P1.verdict` pinned an exact-string
match on "31 of 32", so correcting it failed the suite — attention follows
the gate, and this gate pointed at the one clause that must not change
while the false clause beside it was invisible. It is re-pinned on the
verdict's substance and on the absence of the retracted premise.

Two explanations remain live for the read half and this box cannot
separate them. **The read share is not published as a mechanism.**

**P3 — CONFIRMED, and the mechanism splits in two. Seven rewrites. Rounds
1–8 graded the observer against its own verdict columns; round 9 fixed
that with a measured physics truth but then re-collapsed the grading into
one scalar; round 10 found the axis the verdict actually depends on — the
UNIT — which rung 3 already swept and rung 4 never carried forward.**

Round 1 read the result as a property of the observer; round 2 found it
cadence-dependent; round 6 dispersion-dependent; round 7 found a fourth
variable (which aircraft); round 8 found five classes hidden in a bucket;
round 9 found there was no physics truth table at all. **Round 10 found
that the headline was a property of the RADIAN SCALING**, and that the
gate certifying it passed unchanged on output where every substantive
claim had inverted.

**The truth, measured with the observer uninvolved** (`truth_row` in
`tests/swarm_p3.eigs`; whole integration inside `unobserved:`), peak-to-peak
over the first and last phugoid period of the 400 s run. **All four rows
are published**, not just the shipped dispersion — round 39 found the
sp=0.02 pair stated only in prose and therefore graded by loose floors
while quoted to three digits, and those are the rows the radian/ac0/sp0.02
dead cell rests on, which is P3's sharpest claim:

| aircraft | u p-p, first period | u p-p, **last period** |
|---|---|---|
| 0 (amp .0240) | 8.44 ft/s | **4.52 ft/s** |
| 1 (amp .0466) | 16.41 ft/s | **8.80 ft/s** |
| 0 (amp .0096) | 3.37 ft/s | **1.81 ft/s** |
| 1 (amp .0186) | 6.56 ft/s | **3.52 ft/s** |

The first two rows are dispersion 0.05, the last two 0.02. Every cell —
including the amplitude — is matched against the producer as a whole row,
in order, with `ft/s` adjacent and the decay direction asserted. (Round
41: the amplitude column was previously matched by a wildcard while this
sentence claimed otherwise, and the four values were hand copies of a
code comment. `truth_row` emits the amplitude now, so the column has a
producer like every other cell.)

**The unit is ft/s, and this section said m/s at seven sites until round
36.** The model is wholly imperial — `sim_core.eigs` declares the state
vector as `(ft/s, ft/s, rad/s, rad)`, and the dataset carries
`g = 32.174 ft/s²`, `rho` in slug/ft³, `S` in ft², `W` in lb, and
`u0 = 279.1` = Mach 0.25 at sea level in ft/s. Rungs 0-3 label the same
variable ft/s at seven sites; rung 4's P3 section labelled it m/s at
seven. `truth_row` performs no conversion, so the numbers were always
ft/s and only the label was wrong.

Two things about that are worth more than the correction. It sits
**inside exit gate item 6**, the item written at round 10 because "a claim
about the observer is not a claim until its unit is stated" — the rung
swept the *observed* channel through rad/deg/mrad and got the unit wrong
on the channel it uses as *ground truth*, in the same paragraph. And it
overstated the rung's central severity claim by **3.28x**: "swinging
4.5-8.8" is 4.5-8.8 ft/s, which in SI is 1.38-2.68 — a third of what the
metric label asserted. The values were pinned
exactly and the dimension was pinned by nothing — "pinning every column of
the wrong table cannot catch a wrong table", one axis over.

ζ≈0.013, decaying ~7–8% per cycle but **alive for the whole run**. So the
physics truth is `oscillating` at every read, at every cadence, in every
unit. Two things are then graded separately, because round 9's single
`div = reads − osc` lumped them and could not see the inversion:

- **detect** — the observer got it right (`oscillating`).
- **false all-clear** — `converged`/`stable`/`equilibrium`: the observer
  affirmatively says *settled* about an aircraft that is swinging. The
  dangerous direction.
- `moving` is neither. It is the documented no-claim label, and the first
  9 reads of any channel are a partial window (`OBSERVER_WINDOW_N` = 10)
  where the observer *by spec* cannot claim anything. Counting those as
  contradictions inflated every round-9 rate by exactly 9 reads per row —
  the published "best cell 29% divergent" is **20.8%** once excluded,
  which sat on the 20% boundary the gate itself used. All rates below are
  full-window, including `p3_fleet`'s — round 11 found that one had no
  exclusion at all while this sentence claimed otherwise. Round 13 then
  found its boundary off by one, for precisely the reason round 12 gave
  for moving it. The fleet rate is **0.789** (0.803 on EigenScript main, see the re-grade section at the end).

  **Round 14: the buckets now PARTITION the full-window count.** `fosc`
  had been graded at `asn>9` while `fquiet`/`fnoclaim` were graded at
  `asn>10` — a vestige of an artifact-eviction boundary round 13 had
  already made unnecessary. They failed to sum to `full` in 38 of 46 rows,
  so the false-all-clear rate quoted below (98–99%) was a numerator over
  one population divided by a denominator over another, biased low. A rate
  whose numerator and denominator range over different populations is not
  a rate. Claim `P3.partition` now checks the arithmetic on every row.

**Historical P3 analysis.** The zero-detection, phase, amplitude and disjoint-noise claims below are refuted by the [current grid](#swarm-and-controls).

**The unit-INVARIANT half — the detection failure.** At cadence 74 a
10-sample window spans 0.79 of a phugoid period. Measured, all **twelve**
cadence-74 rows (2 aircraft x 2 dispersions x 3 units): **detection = 0**,
in radians, degrees and milliradians alike, on every read of the run —
while the aircraft is still swinging 4.5–8.8 ft/s peak-to-peak. The
observer misses the live mode entirely.

**This one number was measured wrong three rounds running, and twice the
error was in the harness rather than the observer.** Round 10 reported
1.0%; round 11 reported 0%; round 12 reported 1-of-100 and published it as
*"a real detection of a real oscillation"*. Round 13 settled it: the
channel is seeded by its DECLARATION (`local q is …` is an assignment,
and upstream `observer_slot_record_value` seeds on the first assignment
and pushes nothing), so a `0.0` declaration makes the first pushed delta a
fictitious 0 → trim jump. That artifact rides in the window until it is
evicted, which is exactly why it landed on the single read the
full-window filter admitted — and why round 12 mistook it for physics.
Round 11's 0% was correct; round 12's "fix" reverted round 11's seed and
promoted the artifact. Round 12 also left the two graders in this one file
on opposite conventions: `make_vchannel` seeded with the real value while
`p3_row` seeded with 0.0.

Two things are needed together, and are in place now: seed the channel
with the aircraft's real state at t=0, **and** shift the sample grid to
`f % cad == cad - 1` so the first sample lands exactly one cadence later.
Round 11 had the first without the second, which put its first gap at one
FRAME against one CADENCE for every later gap — an uneven delta that
suppressed the signal and broke deg/mrad byte-identity. With both, every
pushed delta is real physics over exactly one cadence and there is no
boundary read to exclude.

*Round 11 corrected this paragraph three times over.* Round 10 said
"detection = 1.0%" and "all twelve rows" of a sweep that then had eight;
both were wrong, and the 1.0% was not a detection at all. It was the
channel's `local q is 0.0` initialiser: a fictitious jump from 0 to the
trim pitch rate, which the oscillation family reads as a reversal, firing
exactly once per channel at the read where the window first fills. This is round 5's own finding ("the initialiser is a sample") reaching a
second site: rung 4 applied it to channel CONSTRUCTION (#1049) and never
to the channel's initial VALUE, though `swarm_check.eigs` had been
accounting for it all along ("exactly 1 per channel is the initialiser
sample").

**Round 12 then found round 11's fix carrying its own artifact.** Priming
from a pre-loop assignment removed the fictitious 0 but left the first
inter-sample gap at one FRAME (0.05 s) while every later gap is one
CADENCE (~3.7 s). On that one-delta window the observer reported
`stable` — a false-all-clear-class label — and it differed between deg
and mrad, breaking the byte-identity that is the sole evidence for the
round-6/7 downgrade. Worse, the uneven gap *suppressed the one true
detection*, which is how round 11 came to report 0%. Priming now happens
inside the loop, so every gap is one cadence; deg and mrad are
byte-identical again and the real 1-of-100 detection is visible. Three
successive rounds each measured this number wrong, twice from an artifact
of the harness's own channel priming rather than of the observer.

Round 12 corrected round 10's "`oscillating` cannot fire whatever the
numbers are scaled to" by pointing at `osc=5` in the deg/mrad cadence-74
rows. Those five reads were the seed artifact too: with a real seed they
are `osc=0`.

**But the original sentence is not right either, and round 14 found the
reason: PHASE.** Holding the seed and the even spacing exactly as shipped
and moving only where the sample grid starts, `oscillating` fires in **3
of 12** phase cells (ac0 at phase 37; ac1 at phases 7 and 37). Phase is
the FIFTH hidden variable found in this single row — after cadence,
dispersion, aircraft and unit — and each of the previous four inverted a
published claim the moment it was swept. So the strong form is retired.
What holds at every phase tested, and is what the gate asserts, is that
the observer detects **at most one read out of ~99**. (The swing figures
quoted above are the sp=0.05 aircraft; the sp=0.02 pair swing 1.81 and
3.52 ft/s in the final period. Round 15: this section had attached
"4.5–8.8 ft/s" to all twelve cadence-74 rows, which is true of six.) Blind in effect, not blind by
construction.

**The unit-DEPENDENT half — the severity.** *Which* wrong answer you get
is EigenScript#1045's absolute zero-band, so it depends on the numeric
magnitude of the channel, not its shape:

| unit | detect at cad 74 | **false all-clear, ALL 8 cadences** |
|---|---|---|
| rad (shipped) | 0 | present at **every** cadence; peak **98–99%** |
| deg | 0 | **0 of 32 rows** |
| mrad | 0 | **0 of 32 rows** |

Round 16 widened this from cadence 74 to the whole grid, and it holds more
strongly than the narrow version claimed: **0 of the 64 non-radian rows
carry a false all-clear at any of the eight cadences**, while every radian
cadence has at least three of its four cells carrying one. (The peak was
quoted as "97–98%" through round 15; measured it is 98/99, 98/99, 98/99,
97/99 — **98.0–99.0%**. The gate's own integer division floored 98.99 to
98 and corroborated the wrong figure.)

Identical physics, identical cadence, identical window. In radians the
per-sample step (~6e-4 rad/s) straddles the `dh_zero` = 1e-3 deadband and
the observer reports `converged`/`stable`; rescaled, the same trajectory
returns `moving` — still failing to detect, but no longer issuing a false
all-clear. deg and mrad are byte-identical to each other, which is the
signature of a threshold rather than a scale.

**So rounds 6 and 7 are downgraded.** The dispersion axis and the aircraft
axis were the same axis as the unit: amplitude and unit enter the deadband
identically, as the magnitude of the channel. In degrees, aircraft 0 and 1
and dispersions 0.02 and 0.05 all produce byte-identical rows **at cadence 74** — now measured by a
committed producer (round 11 added the sp=0.02 unit rows; this had been
the sole evidence for the round-6 downgrade, and nothing produced it).
Round 12 found that round 11's own priming had *broken* this identity in
a partial-window read, and fixed the priming rather than the claim.

**Round 14 scoped this to cadence 74 and had it backwards; round 15
measured the whole grid.** Round 14 read two cells of a sweep that covered
one dispersion at three cadences and concluded the amplitude axis
"survives the rescaling once the cadence is long enough". Over the uniform
grid, in degrees, the four (aircraft × dispersion) cells are
**byte-identical at six of eight cadences** — 74, 84, 94, 104, 114 and
134 — and at the other two (124, 148) they differ by exactly **one read**.
Cadence 134 is *longer* than 124 and identical, so there is no "long
enough" boundary at all. The collapse is near-universal and the two
exceptions are single-read deadband crossings.

Round 14's own claim was refutable from the rows it shipped without
running anything: three of the four degree cells at cadence 148 are
identical (`fosc=34`) and only the largest-amplitude cell is 35. The
downgrade of rounds 6 and 7 therefore stands **more** strongly than
round 14 allowed, and is pinned as claim `P3.unitid`. What
round 7 called "two aircraft in one fleet disagreeing" is one deadband
crossing seen twice.

**P3's registered confirmation — the nuisance rate — and a threshold that
was tuned to the data.** P3 predicts a detector that *fires on healthy
aircraft*, refutable by "a clean verdict stream". Truth is `oscillating`,
so detection rate and alert-on-a-healthy-aircraft rate are the same
number. Round 10 asserted `max detect < 90%` and called it "no clean
row" — a bound set by where the data happened to stop (nothing had
exceeded 80% in a sweep ending at cadence 148). Round 11 forced a
committed producer for the cadence sweep, which extended it, and
detection reaches **100%** at cadence 104 (in degrees; 98.5% in radians),
where a 10-sample window spans 1.11 phugoid periods. The round-10 gate would have
declared P3 *refuted* at the exact point the evidence for it is
strongest. The claim now asserts the direction P3 actually predicts:
some cadence must make the detector fire on a measurably healthy
aircraft, and one does, on every read of a 67-read window.

So there is no usable operating point, rather than no clean row: below the
window the detector is blind (0%) and, in radians, issues a false
all-clear on 98–99% of reads; at a cadence where it sees the mode it
alerts on **every** read of entirely normal flight.

**The 100% cell is NOT evidence of a mode, and three rounds of controls
were needed to find that out — the first two could not have.**

Round 16 ran a fleet at dispersion 0: exactly at trim, no phugoid,
`oscillating` 0 of 67. **Degenerate** — trim pitch rate is exactly 0, so
the channel spans 3.3e-17 rad/s, and because `0.0 × 57.3 == 0.0 × 1000`
its three "units" are one measurement written three times. It excludes an
alarm that fires on a *frozen* channel, which was never the hypothesis.

Round 17 replaced it with monotone channels — two exponential decays and
a ramp — measured `oscillating` 0 in all 18 cells, and published *"the
detector is a detector, and now that is measured rather than assumed"*.
**Also unable to fail, for a different reason.** Every arm of
`obs_num_oscillating` upstream requires step-sign flips or direction
reversals, and a strictly monotone channel has none at any amplitude, τ,
cadence or unit; swept over 1176 cells the answer is 0 everywhere. An
outcome invariant to every knob is not a measurement. That is the
round-14 "the bound cannot fail" shape for the third time in this rung.

Round 18 ran the control the predicate can actually reject: **stationary
aperiodic noise** at the phugoid's own peak-to-peak amplitude (0.02643
rad/s, which is `truth_row`'s own `q_pp_first` for ac0 at the shipped
dispersion) — no mode, no period, full of reversals. It reads
`oscillating` on **75/75** at cadence 94 in all three units and **65/66,
66/66, 66/66** at cadence 104. That is the fleet's best
cell, reproduced by a channel with no mode in it at all.

**So the round-17 conclusion is retracted — and round 19 found the
retraction itself overstated, for the same reason.** Round 18 ran the
noise control at cadences 94 and 104 only. Those are the two cells where
the phugoid *also* reads ~100%: the only cells on the grid where the
contrast is invisible. Stated over the whole grid, "cannot distinguish a
phugoid from noise" is false. Run at the fleet's own eight cadences:

| cadence | 74 | 84 | 94 | 104 | 114 | 124 | 134 | 148 |
|---|---|---|---|---|---|---|---|---|
| phugoid (deg, ac0, sp .05) | **0%** | 60% | 80% | 100% | 98% | 95% | 70% | 76% |
| aperiodic noise, same amplitude | **98%** | 100% | 100% | 100% | 100% | 100% | 100% | 100% |

**A single verdict at a single cadence carries no mode information** — at
cadence 104 the two channels are indistinguishable at 100%. **The
detection PROFILE carries it, but only where the channel clears the
deadband**, and round 20 found the mechanism as first stated to be false.

The claim was "the noise channel has no period, so its detection is
cadence-invariant, while the phugoid's is shaped by the window/period
ratio". It was measured on one hand-picked cell — the maximum-spread cell
of the twelve the driver prints. **In the shipped unit there is a cell
with a period that is perfectly cadence-invariant**: in radians, aircraft
0 at dispersion 0.02 detects **0% at all eight cadences**, while carrying
**98–99% false all-clear** at every one of them, and while
`P3.truth.alive` certifies that same aircraft as still swinging (1.81 ft/s
and 1.03e-3 rad/s peak-to-peak in the final period). Flatness is not the
signature of periodlessness — it is what an absolute deadband produces
once it swallows the channel: below the band every cadence reads alike
because nothing reads at all. Eleven of twelve cells do show the shaped
profile; the twelfth is dead, and the gate now requires a flat cell to be
*simultaneously* dead and confidently wrong, which is what distinguishes
the two causes. And
at cadence 74 the two are not merely separable but **disjoint and
inverted** — 0 of 99 against **96 of 98** — the observer detects the
channel with no mode and misses the one with a mode.

**P3's registered refutation condition is met in that cell, and it is not
a refutation.** P3 says "refutable by a clean verdict stream". The
radian/ac0/sp0.02 cell has a completely alert-free stream at every
cadence — zero detections, no nuisance alerts at all. Read literally,
that is the refutation. It is nothing of the kind: the stream is quiet
because the detector is *dead*, and the same cell is confidently wrong
about the aircraft on 98% of its reads. The pre-registration was written
assuming quiet meant correct. Recorded here rather than quietly reading
past it, because a refutation condition that a total failure satisfies is
a defect in the prediction, not evidence for it — and it is the one
part of this rung's bar that was never re-examined after the observer
turned out to have a magnitude-dependent blind band.

That is the honest statement of P3's severity, and it is stronger than
either earlier version: a verdict-driven detector read at one cadence is
uninformative at best and exactly wrong at worst, and recovering the mode
requires sweeping the cadence — which is to say, doing the observer's job
outside the observer. What the monotone rows still show is narrower and
is labelled as such: the predicate does not fire on drift. That is a
statement about the implementation, not about the fleet.

**The controls also carry the sharpest unit-dependence evidence in the
rung.** One identical monotone decay lands in three *different* verdict
classes, on every read, depending only on the unit:

| channel | rad | deg | mrad |
|---|---|---|---|
| decay, τ=350 s | `converged` 75/75 | `stable` 75/75 | `moving` 75/75 |
| linear ramp | `diverging` | `diverging` | `diverging` |
| aperiodic noise | `oscillating` 75/75 | `oscillating` 75/75 | `oscillating` 75/75 |

The split is total in each unit. (Round 17 published it as 75/76 with a
stray `moving=1`; round 18 found that asymmetry was its own seed
artifact — `local q is 0.0` had come back in the control, the exact
defect that cost rounds 10 through 13 in `p3_row`, in the same file
carrying the comment forbidding it. Its fictitious 0 → A jump was also the
only sign reversal in the "monotone" control, so that channel was not
monotone in its first window.) The τ=90 s decay does **not** split as
cleanly — its degree rows are a `stable`/`moving` mix — so this is a
property of the slow decay, not of monotone channels generally.

The ramp row is the control on the control: a signal that is *growing* is
detected at every scale, so the unit does not decide everything. It is
specifically the small-magnitude end of the lattice that the absolute
deadband distorts (EigenScript#1045).

**The N half — CONFIRMED, but construction-bound, and that is a weaker
statement than round 9 made.** P3 predicts a rate "that does not fall with
N". Measured (`p3_fleet`, one closure channel per aircraft): exactly
0.803 from N=2 to N=16 on EigenScript main (0.789 on v0.43.0; re-graded at phugoid#8, see the re-grade section at the end). But `fleet_ic` gives aircraft *i* an N-independent
initial condition, `frame_step` has no inter-aircraft coupling, and each
aircraft owns its channel — so each alert set is N-independent and the
union is monotone in N. **The rate cannot fall, by construction.** It is
kept as a regression guard (it would fire if channels started sharing
state, which is rung 4's P4 defect) and it is NOT evidence about observers
at scale. A real test needs inter-aircraft coupling, which this rung does
not have. Also recorded plainly: the separation/conflict detector P3 names
as its consumer **does not exist** — "alert" here is `verdict ==
"oscillating"`, nothing more.

**Two corrections to round 9's own numbers.** The claim that the observer
"reports `converged`/`stable`/`equilibrium` on 108 of 109 reads" was
false — 108 was `div`, which includes 10 `moving`. The quiescent-label
counts are **98** and **97**. The cadence sweep now has a committed
producer (round 11 — it had lived only in `swarm.eigs` comments, the fifth
producerless claim in this rung). It is non-monotone with
**aircraft-dependent peaks**: ac1 at cadence 104 (98.5%), ac0 at 124
(94.5%).

**Five successive readings of this one curve were wrong in five different
ways.** Round 11 said the aircraft become identical at long cadence and
the amplitude dependence vanishes "as on the unit axis". Round 12 refuted
the mechanism — the unit axis drives false-all-clear to 0 for *both*
aircraft, which is not what happens here — but replaced it with two
assertions round 13 then showed were **run-length coincidences**, true at
the shipped 8000 frames and nowhere else:

| frames | 6000 | 8000 | 10000 | 12000 |
|---|---|---|---|---|
| `fosc` ac0/ac1 at cad 134 | 24/24 | 35/35 | 45/**46** | 45/**56** |
| `fquiet` ac0/ac1 | **10/0** | **14/2** | **19/6** | **34/11** |

"Equal detection" and "the detection count is frozen from 134 to 148" both
dissolve as the run lengthens. **One thing survives every run length
tested**, and it is the one that matters: at long cadence the
small-amplitude aircraft issues far more false all-clears than the large
one. The amplitude dependence did not vanish; it moved into the dangerous
column. That is what `P3.tail` pins, with a margin taken from the
smallest gap measured rather than from the shipped run.

**The transferable part, and why six gates missed it.** Every gate so far
pinned the observer's OUTPUT — first the `converged` column, then all
seven columns, then a divergence scalar. But a verdict column is what the
observer says, and each claim was about the aircraft. Pinning every column
of the wrong table cannot catch a wrong table, and collapsing a
seven-class lattice to one number cannot catch a re-labelling. The gate
now grades detection and false-all-clear separately, over three units,
against measured physics — and `tests/test_swarm_p3_planted.sh` plant c9
deletes the unit rows and requires the claims to REFUSE to certify, so the
axis cannot be dropped again silently.

**P4 — its registered condition is VACUOUS, and the substance behind it
is nevertheless earned. Round 22, applying exit gate item 8 to the
prediction that item 8 itself names.**

P4 as registered says *"what breaks first will NOT be the physics"*. Any
failure not labelled physics satisfies that, including total failure of
the entire rung — which is exactly the defect item 8 was written for, and
round 21 added item 8 while leaving P4's verdict standing unqualified. A
non-vacuous P4 would have predicted something discriminating, and the
obvious candidate is available and was measured all along: **the six arms
must remain digest-identical while at least one observer-layer claim is
refuted.** That is checkable, it is gated (`W2.arm{1..6}.digest`, plant
`w2` for an arm that silently integrates fewer frames, plant `w5` for a
saturating digest), and it holds — the arms differ only in observation and
their fleet digests match exactly, across every round of this rung, while
the observer layer produced the refutations catalogued above.

So P4's substance stands and is gated; its registered *condition* does not
discriminate and is recorded as defective rather than counted as evidence.
The verdict below is kept for what it measured.

**P4 — CONFIRMED, but the finding is WEAKER than first published, and the
first version was false.** What broke first was not the physics: it was
the observer's channel model. Round 1 found every arm reading all N
aircraft through ONE loop-local binding, which makes the window the
round-robin interleave and MANUFACTURES verdicts — measured, a
monotonically decaying trajectory reads `oscillating` when it shares a
binding. That part stands and is the real defect.

The claim built on it did not. The first write-up said EigenScript "has no
addressable observer channel for a runtime-sized population" and that the
swarm "cannot be written correctly today", and capped `run_named4` at four
"because that is the only addressable form the language has". **Round 2
refuted it: `eval` synthesizes named bindings at runtime and they carry
trajectory correctly**, through the real predicate lattice, with the
generated `define` eval'd once at startup so the hot loop pays nothing.
Verified here at four channels (two decaying, two oscillating, correct
`moving`/`oscillating` per channel) and by the reviewer at N = 32 matching
`run_solo` exactly.

**Both the original claim and its first correction were false, and round 3
refuted the correction the same way round 2 refuted the original.** Round 1
said a runtime-sized population could not be observed at all (`eval`
refutes it). Round 2 replaced that with "only a lexical name, so it forces
generated source, costing lint, static checking and AOT" — and a CLOSURE
does it with ordinary static source that lints normally, N chosen at
runtime, verified at N = 32 against this rung's own `run_solo` oracle with
zero mismatches.

Three rounds, three negative claims published after testing a handful of
forms — two of them to upstream repos. The fix is not a fourth patch but a
different kind of statement: **observer trajectory is keyed to an
ENVIRONMENT SLOT** (`env_obs_slot(Env*, int)` returns `e->obs[idx]`,
`src/eigenscript.h:1352`; line 346: *"The Value carries no observer
state"*). Every case follows from that — named locals, closure captures and
eval'd names each own a persistent slot and work; dict fields and list
elements are Values inside containers and carry nothing; a function
parameter's frame dies each call. A mechanism does not acquire exceptions
the way an enumeration does.

What survives as the gap: **containers cannot carry observer state**, so a
fleet cannot be observed element-wise and per-entity observation needs one
binding per entity. The failure is silent — the obvious loop manufactures
verdicts rather than refusing. That is the ask now filed upstream, weighted
as convenience rather than impossibility.

**A NEW upstream finding, and the rung's second: `unobserved:` is not
semantically neutral (GAPS G9, EigenScript#1049).** An assignment inside
one is absent from the observer's WINDOW, not merely uncounted, so a
binding initialised inside an `unobserved:` block carries a different
history for up to WINDOW_N subsequent reads and then re-converges exactly
— 19 hits against 18 on an identical trajectory with identical reads,
differing at exactly the window-fill boundary. A mid-stream elision gives
EQUAL totals (46 vs 46) and four differing reads, which is the case a
consumer checking counts would miss. It surfaced because the closure channel form
disagreed with the hand-written one by exactly one hit per channel, and
the only difference was that it built its channels inside `unobserved:`,
which is the obvious thing to do with setup. `W6.closure.eq.named.*` is
now the standing tripwire, verified to red under exactly that mutation.

This matters beyond the rung: `unobserved:` is the sanctioned workaround
for G7/#1046, so the recommended mitigation for the arming penalty is not
verdict-preserving.

Note the contrast with rung 3's C6, where reads dominated writes ~2:1 on a
deliberately read-heavy micro-shape. That conclusion is SHAPE-SPECIFIC, not
a property of the observer, and this rung is the counter-example.

# Re-grade against EigenScript main (phugoid#8, 2026-09-30)

phugoid#8 asked for every red against EigenScript main to be classified
against this repo's physical oracle rather than against whatever the
runtime now prints. Re-measured on main **a7a4ca3** (the issue's table was
taken on fed280f) and on the **v0.43.0** pin, all 19 scripts, one at a
time, each under `timeout`. Classes: (A) phugoid's own defect, pre-existing
on the pin; (B) a runtime regression, filed upstream, the script stays red;
(C) an intended runtime change that moved a verdict or a count, re-graded
only with a physical justification; (D) a lint finding.

## What moved upstream

One change accounts for every class-C row: **EigenScript#1045**, the
value channel's relative step is now `Δv / max(|v|, |v_prev|, 0.001)`
instead of `Δv / (1 + |v|)`. Below |v| ≈ 1 the old form was an absolute
deadband, so the verdict depended on the unit the binding was stored in
and on the excitation amplitude. That was this repo's G5 finding. The
default window (#1044) is unchanged at 10. #1049 (`unobserved:` keeps
the value sample) is not attributed separately in any verdict row below;
its cost shows up in the B row.

## The oracle used for every class-C re-grade

The physics this repo grades against is linear modal dynamics (the rung-0
chain). Two things it does not depend on are the unit a channel is stored
in and, for a free response, the excitation amplitude. So a verdict stream
that is right for the physics must be **invariant** under both, and the
truth band on a live oscillatory mode is `oscillating`. The following **round-1 table is historical and includes the fabricated
zero seed**. Round 2's physical-seed variation table below replaces it;
passing one variation does not certify invariance under the other:

| stream family | reads differing, channel ×1 vs ×1000, v0.43.0 | same, main | `oscillating` v0.43.0 → main |
|---|---|---|---|
| C4.ph | 18 of 80 | 0 | 56 → 56 |
| C5.p1.inner | 3650 of 8000 | 0 | 0 → 0 |
| C5.ph.p045 / p100 / p365 / p370 | 529 / 250 / 100 / 75 | 0 / 0 / 0 / 0 | 0/0/0/1 → 0/0/0/1 |
| C5.p4.a020 / a030 / a035 / a040 | 80 / 57 / 46 / 40 | 0 each | 0/23/34/40 → 57 each |
| C5.sp.c010 … c102 (7 streams) | 75, 75, 47, 45, 39, 26, 28 | 113, 45, 21, 20, 15, 4, 10 | c100 1 → 7, c102 0 → 3, rest unchanged |

- Every **phugoid** stream is exactly unit-invariant on main and was not
  on v0.43.0. The four p4 amplitudes (0.2 to 0.4) give one identical
  stream on main (osc 57, onset 9, horizon 79, the last read). That is the
  linear homogeneity the physics requires for an identical sample tape;
  this is not a guarantee for regenerated nonlinear feedback trajectories.
  Round 2 below measures both axes after fixing the initial history.
- `oscillating` never fell on any stream.
- The **short-period** streams stay unit-dependent on main, because they
  cross below the 0.001 rad/s characteristic scale early in the run and
  the verdicts ride the absolute floor (`1e-6`) that the scale's design
  makes unit-dependent. Round 2 marks **every SP verdict row BELOW-FLOOR** in
  `tests/ap_manifest.txt`, citing the deliberate floor in #1045. These
  rows certify runtime behavior only and are excluded from physics-graded
  observer claims. **Superseded:** round 1 called read 9 the SP's own fold.
  Its seed was zero while the aircraft's initial q was 0.001954899167907798
  rad/s, fabricating a rise. With the physical seed c042/c050 never
  say oscillating; c100 detects 6 reads starting at 12 and c102 2 starting at 16.
  No read-9 detection is now credited to the aircraft.

Round-1 measurements, superseded for AP seeds/hits below: `tests/ap_profile.eigs`'s read
variant gives 76551 hits at ×1 and ×1000 on main, and 133286 against
77766 on v0.43.0. `tests/swarm_p3.eigs` gives 96 verdict rows in which
every radian row equals its degree and milliradian twins on main (31 of
32 differed on v0.43.0). Of its 164 pinned lines, 44 moved: 31 radian
rows, 8 monotone-decay rows, 1 noise row and the 4 N-sweep rows. **No
degree or milliradian verdict row moved.** #1045 made radians read what
the other units already read.

## Round-1 ledger (historical; round-2 corrections below supersede it)

| script | v0.43.0 | main a7a4ca3 | class | resolution |
|---|---|---|---|---|
| `test_swarm_profile` | red: `load_file` from `/tmp` | same | **A** (phugoid#7) | probe driver moved under the repo root. The script then runs to its timing bands and is still red on both runtimes; see the B row below |
| `test_swarm_profile` (bands) | red: `unarmed/floor` 0.87 at N=1, band [0.90, 1.10] | red: `ceiling/floor` 1.11, bound > 1.15 | **B** | the floor arm's driver runs about 40% slower than on v0.42.0 while the unarmed control does not. Bisected to EigenScript b4f60ac (#1096 GC trigger), filed as **EigenScript#1442** with a 20-line repro (3.4×). On main the floor is about 15% slower again, because #1049 keeps the value sample inside `unobserved:`. That was bisected to 2eabdd5 (floor 2445 → 2801 ms against its parent 24acd59) and filed as **EigenScript#1443**. So `ceiling/floor` fails first. Neither bound is re-banked, because a cost claim has no physical justification to re-grade against |
| `test_lint` | green | red: W024 ×3 | **D** | `swarm.eigs` run_ceiling / run_disciplined and `tests/swarm_profile.eigs` run_ceiling_more read N aircraft through one binding **on purpose**: that interleave is the cost witness (rounds 31-34 above), not a per-aircraft verdict. Each site carries a reasoned `# lint: allow W024`. Not a lint false positive, so nothing was filed |
| `test_observer` | green | red: O.sp.t29 | **C** | `converged`/agree → `moving`/divergence. On v0.43.0 this trajectory reads `converged` in ft/s and `stable` in mm/s, so the old agreement was G5. At t = 20 to 29 s the SP (t½ 1.26 s) is below 2e-5 of its IC, and w carries a phugoid residue moving about 1% of \|w\| per sample, ten times the settle tolerance. That is a 46.9 s mode seen through a 10 s window (G4). Plants: o1 9 → 10, o2 5 → 5 |
| `test_observer_lat` | green | red: 3 rows | **C** | O2.units.rad `converged` → `moving`: the triplet now reads one verdict in every unit and stays a divergence, because at t½ = 14.9 samples the half-window contraction is 0.79 > 0.7. O2.roll.fast `stable` → `moving`: v0.43.0 read `stable` in rad/s and `moving` in mrad/s, and the chain's roll root gives a 2.4% step per sample. O2.phi.t35 `converged`/divergence → `oscillating`/**agree**: the old truth label was wrong. phi changes sign at t = 27-28, 30-31 and 35-36 s; that is the Dutch roll (T 8.45 s, t½ 8.59 s) still ringing at 7%. Plants: o1 10 → 12, o2 7 → 6 |
| `test_ap` | green | red: 104 C4/C5 rows | **C** | re-banked from main's streams (table above); 30 closing rows added (217 → 247) |
| `test_ap_planted` | green | red: 73 → 133 | **C** | re-derived by running each plant on main. Every plant's C0-C3 red set is identical to v0.43.0's; only C4/C5 moved. S1 75, S2 77, S3 43, S4 128, S7 140, S9 119, S12 134. **Superseded at round 2:** 23 assertions had been wrongly exempted as structural. Verdict-corruption plants restore them; all assertion sites now enroll, including fixed-count comparators |
| `test_ap_profile` | green | red: read hits | **C** | 133286 → 76551 (unit-invariant on main, see above) |
| `test_swarm` | green | red: W5.stream.live | **C** | 208 → 268, per channel 41/61/61/45 → 67/67/67/67. The four aircraft differ only in amplitude. The 164 P3 lines were re-banked after the claims |
| `test_swarm_planted` | green | red: 2 reds, expected 1 | **C** | follows W5.stream.live; its W1 plant reds exactly W3.dispersion again once the clean value is re-banked |
| `test_swarm_p3_planted` | green | red: 17 claim failures | **C** | see "P3 on main" below |

`test_comparator`, `test_modes`, `test_measure`, `test_planted`, `test_sim`,
`test_sim_planted`, `test_latsim`, `test_latsim_planted` and
`test_verdicts` are green on both runtimes and were not touched.

## Historical P3 on main: the radian-only false all-clear is gone

Rung 4's P3 section above published, as its sharpest finding, that the
false all-clear exists **only in radians**: a 98-99% peak, 30 of 32 radian
rows, 0 of 64 others. The monotone decay split three ways (`converged` /
`stable` / `moving`), and the amplitude dependence survived at long
cadence in the false-all-clear column. Each of those was the #1045
deadband. On main, over the same 96 rows: **zero false all-clears in any
unit**, every radian row identical to its twins, the monotone decay reads
`moving` in all three units, and at cadence 134 the two aircraft detect
35 and 35 (now 49 and 49 on v0.49.1). P3's truth rows (the observer uninvolved) are unchanged, so the
phugoid is alive on every read and all of this is the observer moving
toward the physics.

`tests/p3claims.sh` therefore **refuses** the old defect class rather than
certifying it. P3.unitdep reds on any false all-clear in any unit and on
any radian row that differs from its twins. P3.monoclass requires `moving`
in all three units. P3.tail requires the two aircraft to detect within one
read of each other at cadence 134. The zero-detection claim at 74 is refuted (P3.detect74).
The 100% peak on a healthy aircraft remains (P3.nuisance).
The fleet rate is 0.803 at N = 2, 4, 8 and 16, up from 0.789, and
per-aircraft counts are 62 each (on v0.43.0 they were 40/60/60/44 with a
0 aircraft, the deadband-killed one).

Plant harness: 65 → 64 plants (n5 retired, since its site asserted the
removed defect), 76 → 72 assertion sites, and every site still fires.
c11, c12, c27 and c31 were re-aimed at the new claims. The other changed
expectations were re-derived by running each plant, and
`tests/test_swarm_p3_planted.sh` lists why.

## Superseded statements above (history, not current)

Historical sections before this re-grade describe v0.43.0 and may include
consumer seed defects. Their observer counts and general invariance claims
are superseded by the round-2 measurements below. In particular:
rung 3's SP band upper edge at cadence 51 ("first blind") and its G5
horizon story, and the C5.P4 ramp and "supervision runs out" law (on main
every tested amplitude sights the phugoid to the last read). Also
prediction 1's `converged` 4056 (378 on main, with physically seeded
`diverging` now 3941) and G5's unit triplet (closed upstream). In rung 4: the
98-99% radian false-all-clear peak, the three-way monotone split and the
long-cadence amplitude tail, and the 0 / 5533 / 19850 interleave counts
(0 / 5974 / 21126 on that snapshot, now 0 / 5978 / 23986).

## Green on main only

On v0.43.0 these scripts are now red **by design**, since they pin main's
verdicts: `test_observer`, `test_observer_lat`, `test_ap`,
`test_ap_planted`, `test_ap_profile`, `test_swarm`, `test_swarm_planted`
and `test_swarm_p3_planted`. The Dockerfile pin stays at v0.43.0 until a
release carries #1045 (the issue's last box). `test_swarm_profile` is
red on both runtimes (B: EigenScript#1442 on both, plus #1443 on main).
With the interleave hits re-banked to main's values, a v0.43.0 run now
stops earlier, at the hits check (5533 against the banked 5974). The
0.864/0.868 band reading in the ledger was taken with only the class-A fix
applied.

## Round 2: physical observer histories and honest enrollment

The blind critic rejected round 1's read-9 interpretation and its 23
structural exemptions. This round corrects consumer defects (class A),
qualifies the #1045 re-grade (class C), and keeps the class-B timing
failures visible. No runtime is edited and no push is made.

### Floor decision, reproduced rather than inferred

[The owner's #1045 comment](https://github.com/InauguralSystems/EigenScript/issues/1045#issuecomment-5575612700)
explicitly chooses default scale 0.001 to reject float noise near zero,
retain geometric decay until the floor, and collapse the original unit
triplet. Unit freedom is expressly limited to above that floor. The
remaining absolute scale is deliberate design, so no new issue is filed.

The critic's import-free `minimal_sp_covariant.eigs` uses eleven
consecutive physical samples, the first as the seed and ten real deltas.
On a7a4ca3 it prints:

```text
unit=1 verdict=stable
unit=1000 verdict=moving
unit=1000 verdict=stable
```

The exact import-free repro (plain invocation, no arguments):

```eigs
# Eleven consecutive q samples from C5.sp.c100, original reads 13..23.
# First value seeds the binding; ten real deltas fill the default window.
define replay(unit) as:
    local samples is [-3.416187747964679e-05, -3.777042239283379e-05, -3.849665914765455e-05, -3.69352315498508e-05, -2.7719650978667825e-05, -2.3301983646494314e-05, -2.0687945928875783e-05, -1.8146741077752694e-05, -1.5104636104863381e-05, -1.4233502465454527e-05, -1.0529768360695782e-05]
    local q is samples[0] * unit
    local i is 1
    loop while i < (len of samples):
        q is samples[i] * unit + 0.0
        i is i + 1
    local verdict is report of q
    print of f"unit={unit} verdict={verdict}"
replay of 1.0
replay of 1000.0
set_observer_scale of 1.0
replay of 1000.0
```

The third replay also converts the floor from 0.001 to 1.0. This isolates
the absolute floor from plant nonlinearity or feedback. On v0.43.0 the
first two reads are converged/stable; the scale API is absent. A unit
conversion without converting this dimensional policy is not invariant.
We do not tune the floor downstream to obtain favorable verdicts.

Every C5.sp verdict assertion is explicitly BELOW-FLOOR in the manifest:
the seed is 0.001954899167907798 rad/s, but the trajectory promptly drops
below 0.001 rad/s; each stream includes characteristic-floor reads. Its
exact distributions/onsets are not physical grading. The `.seed` rows
check input-history fidelity; the numerical C2 modal oracles remain
physical checks of the plant, independent of observer verdicts.

The critic's plain-argument `minimal_seed.eigs` was also re-run before
editing the consumer. Its same physical tape gives:

| Initial q seed (rad/s) | Pin | Candidate |
|---|---|---|
| fabricated 0 | converged | oscillating |
| physical 0.001954899167907798 | converged | moving |

This isolates history fabrication from the floor policy. S17 reinstates
that exact consumer defect and makes the named seed checks fail.

### Seed audit

Every executable report, motion-predicate and why site was traced to its
binding creation and channel generator. Thirty false constant seeds are
corrected, including write/floor workload twins. The only intentionally
false state left is the explicit S17 negative plant. The old column
below identifies the fabricated state in f1910ba; lines are current.

| File:line (current) | Binding | Old seed → actual initial sample |
|---|---|---|
| `autopilot.eigs:159` | qobs | 0 → state0[2] (SP 0.001954899167907798 rad/s) |
| `swarm.eigs:338` | q0 | 0 → fleet[0][2] |
| `swarm.eigs:339` | q1 | 0 → fleet[1][2] |
| `swarm.eigs:340` | q2 | 0 → fleet[2][2] |
| `swarm.eigs:341` | q3 | 0 → fleet[3][2] |
| `swarm.eigs:403` | solo q | 0 → s[2] |
| `swarm.eigs:431` | closure q | 0 → fleet[i][2], passed as v0 |
| `tests/observer_check.eigs:64` | z | 0 → hold.u[0] |
| `tests/observer_check.eigs:76` | x | 0 → recS.w[0] |
| `tests/observer_check.eigs:98` | y | 0 → recB.u[45] |
| `tests/observer_check.eigs:118` | w1 | 0 → recB.u[45] |
| `tests/observer_lat_check.eigs:82` | x | 0 → recd.v[0] |
| `tests/observer_lat_check.eigs:117` | urad | 0 → recs.phi[0] |
| `tests/observer_lat_check.eigs:118` | udeg | 0 → recs.phi[0] × 57.29577951308232 |
| `tests/observer_lat_check.eigs:119` | umr | 0 → recs.phi[0] × 1000 |
| `tests/observer_lat_check.eigs:150` | z1 | 0 → recr.p[0] |
| `tests/observer_lat_check.eigs:166` | z2 | 0 → recr2.p[0] |
| `tests/ap_profile.eigs:29` | run_read.u | 0 → 280.0 (generator at t=0) |
| `tests/ap_profile.eigs:30` | run_read.w | 0 → 3.0 (generator at t=0) |
| `tests/ap_profile.eigs:32` | run_read.th | 0 → 0.02 (generator at t=0) |
| `tests/ap_profile.eigs:52` | run_write.u | 0 → 280.0 (generator at t=0) |
| `tests/ap_profile.eigs:53` | run_write.w | 0 → 3.0 (generator at t=0) |
| `tests/ap_profile.eigs:55` | run_write.th | 0 → 0.02 (generator at t=0) |
| `tests/ap_profile.eigs:66` | run_floor.u | 0 → 280.0 (generator at t=0) |
| `tests/ap_profile.eigs:67` | run_floor.w | 0 → 3.0 (generator at t=0) |
| `tests/ap_profile.eigs:69` | run_floor.th | 0 → 0.02 (generator at t=0) |
| `tests/ap_profile_noread.eigs:26` | run_noread.u | 0 → 280.0 (generator at t=0) |
| `tests/ap_profile_noread.eigs:27` | run_noread.w | 0 → 3.0 (generator at t=0) |
| `tests/ap_profile_noread.eigs:29` | run_noread.th | 0 → 0.02 (generator at t=0) |
| `tests/swarm_p3.eigs:477` | control q | 0 → decay amp, ramp 0, or deterministic noise value at t=0, in the chosen unit |

Already-valid seeds, including a valid zero now read from its record:

| File:line | Channel and seed evidence |
|---|---|
| `swarm.eigs:104` | cost interleave: actual current fleet sample; deliberate sharing, no per-aircraft physics claim |
| `swarm.eigs:142` | cost interleave: actual current fleet sample; deliberate sharing, no per-aircraft physics claim |
| `swarm.eigs:174` | cost interleave: actual current fleet sample; deliberate sharing, no per-aircraft physics claim |
| `swarm.eigs:199` | cost interleave: actual current fleet sample; deliberate sharing, no per-aircraft physics claim |
| `swarm.eigs:240` | cost interleave: actual current fleet sample; deliberate sharing, no per-aircraft physics claim |
| `tests/swarm_profile.eigs:71` | padded cost interleave: actual current fleet sample |
| `tests/swarm_p3.eigs:61` | P3 closure / row / phase / dead-channel control: actual aircraft q, with unit conversion when used |
| `tests/swarm_p3.eigs:193` | P3 closure / row / phase / dead-channel control: actual aircraft q, with unit conversion when used |
| `tests/swarm_p3.eigs:423` | P3 closure / row / phase / dead-channel control: actual aircraft q, with unit conversion when used |
| `tests/swarm_p3.eigs:604` | P3 closure / row / phase / dead-channel control: actual aircraft q, with unit conversion when used |
| `tests/observer_lat_check.eigs:179` | doublet phi: initial record is physically 0 |
| `tests/observer_lat_check.eigs:100` | mirror instrument: actual synthetic first sample +5 |
| `tests/ap_profile.eigs:31` | synthetic q: generator sin(0)=0; valid zero |
| `tests/ap_profile.eigs:54` | synthetic q: generator sin(0)=0; valid zero |
| `tests/ap_profile.eigs:68` | synthetic q: generator sin(0)=0; valid zero |
| `tests/ap_profile_noread.eigs:28` | synthetic q: generator sin(0)=0; valid zero |

`swarm.eigs:271`'s never_read argument is never executed: it arms a cost
program without creating a sampled channel. Closure callers pass actual
state (`swarm.eigs:462`, `tests/swarm_p3.eigs:346`), never null.
Named/solo/closure swarm samples now also use
`f % cadence == cadence - 1` so initial and subsequent gaps are equal,
as P3 already did. Cost interleave channels deliberately remain shared.
The resulting W5 liveness count is **248**, replacing round 1's 268.
The original CI run rejected `W5.stream.live exact=268 val=248`; the
affected pin/candidate swarm scripts were re-run against the corrected
bank. The physical-seed probe gives **62 per aircraft** at base, ×1000
and half excitation (248 total in each arm). This checks counts, not
complete label streams. W5 remains an empirical liveness count, with
mode truth separately checked by W7/P3.


### Physical variations and plant enrollment

**Historical variation table.** The [v0.49.1 measurements](#closed-loop-supervision) supersede the onset and invariance conclusions, including the grade for p365.

The critic's `ap_variants.eigs` was re-run against this tree, replacing
its zero seeds with `state0[2]`, with unit conversion, and adding a
half-scale replay of the identical tape. All **17** probe baselines
match the real `sup_run` and the ×1 replay read for read. Counts below
compare complete label streams including partial-window reads. ×1000
regenerates the same plant with a converted observer channel;
half-excitation regenerates the nonlinear feedback trajectory. Replay
columns hold the original physical tape fixed.

| Stream | Reads | ×1000 differences | Half-excitation differences | Replay ×1000 | Replay ×½ | Grade |
|---|---:|---:|---:|---:|---:|---|
| C5.sp.c010 | 300 | 113 | 8 | 113 | 8 | BELOW-FLOOR |
| C5.sp.c020 | 150 | 45 | 40 | 45 | 40 | BELOW-FLOOR |
| C5.sp.c040 | 75 | 21 | 11 | 21 | 11 | BELOW-FLOOR |
| C5.sp.c042 | 71 | 20 | 9 | 20 | 9 | BELOW-FLOOR |
| C5.sp.c050 | 60 | 18 | 8 | 18 | 8 | BELOW-FLOOR |
| C5.sp.c100 | 30 | 8 | 0 | 8 | 0 | BELOW-FLOOR |
| C5.sp.c102 | 29 | 10 | 0 | 10 | 0 | BELOW-FLOOR |
| C4.ph | 80 | 0 | 0 | 0 | 0 | physical at tested variations |
| C5.p1.inner | 8000 | 0 | 350 | 0 | 0 | EMPIRICAL |
| C5.ph.p045 | 888 | 0 | 38 | 0 | 0 | EMPIRICAL |
| C5.ph.p100 | 400 | 0 | 23 | 0 | 0 | EMPIRICAL |
| C5.ph.p365 | 109 | 0 | 0 | 0 | 0 | physical at tested variations |
| C5.ph.p370 | 108 | 0 | 1 | 0 | 0 | EMPIRICAL |
| C5.p4.a020 | 80 | 0 | 12 | 0 | 0 | EMPIRICAL |
| C5.p4.a030 | 80 | 0 | 12 | 0 | 0 | EMPIRICAL |
| C5.p4.a035 | 80 | 0 | 0 | 0 | 0 | physical at tested variations |
| C5.p4.a040 | 80 | 0 | 0 | 0 | 0 | physical at tested variations |

All seven SP streams fail unit invariance. No SP verdict row in this
manifest is physics-graded. The c042/c050 onset/oidx checks are removed
because no oscillating read exists: osc=0 already rejects a fabricated
sighting. The `.seed` checks independently grade input-history fidelity.
c100/c102 retain onset pins 12/16, explicitly BELOW-FLOOR. C2's numeric
period/zeta and amplitude/dt checks remain unchanged.

Only C4.ph, p365, a035 and a040 qualify as physical observer streams at
the tested variations. Other phugoid distributions are EMPIRICAL:
unchanged tape scaling cannot prove regenerated amplitude invariance.
The p4 baseline still reaches read 79 at all four shipped amplitudes,
but halving a020/a030 changes 12 reads, so the general amplitude law
is superseded. p370's one changed read also prevents calling its exact
edge a physical invariant.

Longitudinal point replays: ×1000 preserves **11/11** expectations.
Half-excitation preserves **9/11**: O.sp.t29 moving → stable and
O.ph1s.t120 stable → converged. These two are now `empirical`; remaining
point checks retain their classes at both tested variations. Lateral
replays: half-excitation preserves all **11 motion-verdict rows**; the
two mirror checks were also run but their generator was unchanged in
that arm. ×1000 preserves all **12 verdict/identity rows**, while O2.mirror.mag fails its absolute 0.1
entropy threshold. That row is now `instrument`, not a unit-invariant
physics grade. Scaling entropy's input need not preserve an absolute
threshold on the entropy difference.
AP's physically seeded synthetic profile yields **76552 hits** at base
and ×1000, **84542** at half harmonic excitation: an empirical work
checksum, not a modal quantity. No timing bound is changed.

All 23 previously plantable rows changed to structural in 82bb6f7 are
retained and plantable again. Their executed rejecting plants are:

| Formerly exempt assertion | Executed rejecting plant |
|---|---|
| C5.sp.c100.conv | s18, s20 |
| C5.sp.c100.cidx | s18, s20 |
| C5.sp.c102.conv | s18, s20 |
| C5.sp.c102.cidx | s18, s20 |
| C5.ph.p365.runs | s18, s20 |
| C5.ph.p365.maxrun | s18, s20 |
| C5.ph.p045.conv | s18, s20 |
| C5.ph.p045.equil | s18, s20 |
| C5.ph.p045.cidx | s18, s20 |
| C5.ph.p100.conv | s18, s20 |
| C5.ph.p100.equil | s18, s20 |
| C5.ph.p100.cidx | s18, s20 |
| C5.p4.a020.conv | s18, s20 |
| C5.p4.a020.cidx | s18, s20 |
| C5.p4.a030.conv | s18, s20 |
| C5.p4.a030.equil | s18, s20 |
| C5.p4.a030.cidx | s18, s20 |
| C5.p4.a040.conv | s18, s20 |
| C5.p4.a040.equil | s18, s20 |
| C5.p4.a040.cidx | s18, s20 |
| C5.p4.a035.conv | s18, s20 |
| C5.p4.a035.equil | s18, s20 |
| C5.p4.a035.cidx | s18, s20 |

S18 alternates the real supervisor's verdicts to converged/equilibrium
and rejects every one of these 23. S19 forces improving. S17 restores
the false-zero seed and rejects all seven C5.sp.*.seed checks (58 reds).
S20 displaces actual exact-comparator results by one, including fixed
populations. This calibrates comparators; it does not claim a verdict
mutation changes read count. S13 includes the four fixed kinematic
parity comparators rather than exempting them.

Clean population **250** = 247 + seven seeds − four vacuous onset/index
checks. Executed S1–S20 red counts:
**64,65,40,125,1,6,135,13,128,1,16,131,21,19,2,1,58,154,126,210**.
The union is **250/250 distinct assertion sites**. Complete sets are in
`tests/ap_plant_reds.txt`; the gate diffs each executed set, checks the
population, forbids structural assertion classes, and then requires
every site to fire. These are executed results, not inferred coverage.
A count-preserving substitution of C2.k025.zlog by C5.sp.c010.seed in
S1's 64 reds makes the actual shell gate fail `plant s1 red set drifted`.
The unchanged representative red/green predicates would accept that
substitution; the complete-set comparison rejects it.

The first complete swarm-plant attempt reached W9 but exhausted the
1,500,000 KiB virtual-memory cap after 532 seconds. Its wrong-dt plant
computed a baseline DFT per aircraft only to discard it and recompute;
W11 similarly computed the identical DFT twice. The owned test fixture
now chooses the planted timestep/estimator before estimating. W9 still
rejects all eight period rows and W11 all four extrema identity rows;
W12 uses only the deliberately aliased damping estimator. No tolerance,
input tape or enrollment requirement changed. This is removal of unused
fixture work, not evidence that a runtime memory defect was fixed.
The final 12-plant run completed in **924 seconds**, with red counts
**1,6,6,9,1,24,1,4,8,4,4,4** and all **60** sites enrolled. P3 completed
all **64** plants and **72** tagged witness sites.

### Final CI runs

All **19 scripts on both runtimes** completed: candidate **18/19** green,
pin **10/19** green. Nine pin failures are expected against these main-only
banks. Candidate's sole red is the unchanged class-B swarm timing gate,
tracked in EigenScript#1442/#1443; it is not re-banked. The final candidate
ratios were 1.15 (N=1) and 1.11 (N=4), below the naive-cost requirements.

Each script used the exact inner CI command
`EIGENSCRIPT=eigenscript bash "$t"`, one at a time under `nice -n 10`,
`ulimit -v 1500000`, `EIGS_STRICT=1`, with the runtime's src first on PATH.
Timeout was 900 seconds except the full swarm plant matrix (2100 seconds:
14 measured checker invocations at about 99 seconds each plus margin) and
lint (60 seconds). Exit 124 is named HANG; **no completed run hung**.
An initial parent run was interrupted to resize the swarm budget; its
partial log and the later OOM attempt are retained, not reported as passes.
Candidate `test_swarm.sh` completed in 274 seconds and
`test_swarm_planted.sh` in 924 seconds. Logs and all attempt timings are
under `/tmp/phugoid-8-r2/` (`ci.tsv`, `logs/`); the table uses the final
attempt of each script/runtime pair.

| Script (`tests/`) | Pin rc | Candidate rc | Candidate last line |
|---|---:|---:|---|
| `test_ap.sh` | 1 | 0 | PASS: 250/250 rung-3 checks green |
| `test_ap_planted.sh` | 1 | 0 | PASS: all 20 rung-3 plants flip exactly their declared checks |
| `test_ap_profile.sh` | 1 | 0 | PASS: C6 arming planted fault rejected (ratio 1.00 <= 1.15) |
| `test_comparator.sh` | 0 | 0 | PASS: 15/15 comparator boundary checks green |
| `test_latsim.sh` | 0 | 0 | PASS: 76/76 rung-2 checks green |
| `test_latsim_planted.sh` | 0 | 0 | PASS: all 22 rung-2 plants flip exactly their declared checks |
| `test_lint.sh` | 0 | 0 | PASS: planted fault (unused variable) is caught |
| `test_measure.sh` | 0 | 0 | PASS: 126/126 estimator checks green |
| `test_modes.sh` | 0 | 0 | PASS: 180/180 oracle checks green |
| `test_observer.sh` | 1 | 0 | PASS: observer layer graded; both plants flip exactly their declared checks |
| `test_observer_lat.sh` | 1 | 0 | PASS: rung-2 observer layer graded; both plants flip exactly their declared checks |
| `test_planted.sh` | 0 | 0 | PASS: all 18 plants flip exactly their declared checks |
| `test_sim.sh` | 0 | 0 | PASS: 79/79 rung-1 checks green |
| `test_sim_planted.sh` | 0 | 0 | PASS: all 22 rung-1 plants flip exactly their declared checks |
| `test_swarm.sh` | 1 | 0 | PASS: P3's 164 pinned rows reproduce (4 physics truth, 96 verdict over a uniform 3x2x2x8 grid, 12 phase cells, 6 equilibrium + 18 monotone + 24 noise controls, 4 N-axis) |
| `test_swarm_p3_planted.sh` | 1 | 0 | PASS: all 64 P3 claim plants red exactly their own claim set and count, every tagged witness has a plant, and the claims precede the row pins |
| `test_swarm_planted.sh` | 1 | 0 | PASS: all 12 rung-4 plants flip exactly their declared checks, and every check is red under some plant |
| `test_swarm_profile.sh` | 1 | 1 |       loop, bisected to 2eabdd5, EigenScript#1443) on top of #1442. Not re-banked. |
| `test_verdicts.sh` | 0 | 0 | PASS: P2's refutation clauses fire with plants; P1's verdict text is pinned and its measurement lives in test_swarm_profile.sh |

The Git metadata for this worktree is mounted read-only. Class commits
are delivered from `/tmp/phugoid-8-r2/committed` in
`/tmp/phugoid-8-r2/phugoid-8-r2.bundle`; the original worktree remains at
f1910ba with the completed edits. No push is performed.

### Distilled lesson

Round 1's fake q=0 made the healthy-history interpretation depend on a
rise the aircraft never made. Physical seeding is now twinned through
every observer channel and explicit input-history checks are calibrated
with that same fault. Declaring a constant expectation structural had
also suppressed the corruption it should reject (p045 forced converged).
Complete executed red sets and a plantable-only vocabulary now enforce
the correction. With a dimensional observer scale, unit conversion must
include that scale to preserve shape classification; below-floor pins
and identical-tape replays cannot certify modal physics.

## Current-runtime claim ledger and work contract (2026-10-04)

The v0.43.0 research tables and the final a7a4ca3 regrade above are
**archives**, not a current-runtime acceptance verdict. `test_verdicts.sh`
continues to check their arithmetic, mutations and historical verdict text.
It does not publish a fresh P2 fit, reader cost share or timing mechanism
proof. All historical table cells above are retained verbatim.

Current evidence below used EigenScript
`e1e613dc7e58f772f9f80c829d5a5c351ef6d118`, strict default JIT, the same
1500-frame arm code at phugoid `e52478e4282a0487a73d595435bfc343148ceba8`
plus the reviewed file-pin calibration correction. Binary SHA256:
`784d94e1781e727edf3ba5d2a06942cd94b68b809d63c01bfa2bcb8d7b3bf570`.
Receipts: retained `1621-phugoid-wall.log`, complete
`phugoid-later-diagnostic-run/{manifest,result}.json`, and independent
55-pair/110-output audit. The earlier mandatory gate exited on CF; the
later diagnostic deliberately did not claim acceptance (rc3). Its fixed
cost was .076 s; the earlier CF measurement used .063 s. These are
separate declared populations, not one spliced timing sweep.

| Current comparison | Paired median | Old criterion outcome | Current mandatory criterion |
|---|---:|---|---|
| ceiling/floor N1/4/16 (earlier CF remeasurement) | 1.1489 / 1.1092 / 1.1589 | >1.15 refuted / refuted / supported | <1.90 at EACH N; missing work checked separately |
| ceiling/disciplined N16 | 1.1397 | >1.20 refuted | <1.90 |
| ceiling/unarmed N16 | 1.3704 | >1.20 supported | <1.90 |
| disciplined/floor N1/4/16 | .9679 / 1.0543 / .9816 | [.90,1.10] all supported | unchanged [.90,1.10] at EACH N |
| unarmed/floor N1/4/16 | .7436 / .8636 / .8668 | [.90,1.10] all refuted low | existing <=1.10 only; no lower bound |
| zero-reader ceiling0/floor N16 | 1.1410 | >1.20 refuted | <1.90 |
| entropy-elision ceiling0pb/floor N16 | .9884 | (.85,1.20] supported | unchanged executable integrity band |
| actual added-work ceilingmore/floor N4 | 2.5089 | rejected by <1.90 | unchanged real extra-work rejection, >=1.90 |

There are **five failed later criteria plus the original CF failure**.
The current contract explicitly retires CF>1.15, BOTH DU>1.20 minima,
zero-reader P1>1.20 and the unarmed/floor .90 lower requirement. This
changes release enforcement; it does not relabel the old results green.
A correct faster implementation need not waste a minimum amount of time.
The gate still reports every original ratio and supported/refuted old
criterion, uses the same full five-pair arithmetic and historical CF
three-median remeasurement, and retains every workload point and bank.
No alternative permissive gate or narrower suite is introduced.

The semantic distinction is concrete. An **armed** unobserved numeric
write keeps value samples and numeric trajectory (#1049), but elides
stored entropy/dH folding. The separately compiled **unarmed** program
lacks that numeric history. Equal work between those programs is not a
current premise. Source shapes and costs must be reported separately:
the zero-reader/counterfactual timings no longer straddle 1.20 reliably,
so they are neither a P1 timing mechanism proof nor a rejected plant.

(The paragraphs from here to the end of this section describe the checker
as it was through v0.48.0. On the next runtime a numeric binding has no
entropy history, and the checker reads retained numeric values and container
folds: "Next-runtime autopilot and stored-work regrade (2026-11-19)" below
is the present contract.)

`tests/swarm_work_check.py`, called by the mandatory profile gate, derives
untimed copies of the exact pinned source. It reads stored qobs
`last_entropy`/`dh` after the final-frame actual read and local derivative
V immediately before its actual return. No hook assigns either target.
Compact counts distinguish observed ceiling/zero-reader integration from
elided disciplined/floor/counterfactual integration, and observed
ceiling/disciplined qobs from elided floor qobs, at N1/4/16. V's dh length
is zero in BOTH cases (one assignment per fresh call); stored
`last_entropy` is essential. Current entropy alone is not evidence,
because snapshot queries can recompute it without replacing stored state.
Ordinary stdout, digest/counters and exact 4*N*frames derivative-call
populations must agree. No reader hook enters a timed or unarmed file.
These untimed hooks do not prove identical compiled paths or costs.

The positive N1 companion calls the same actual `run_ceiling`, with only
frames150/dt=.5 substituted, unchanged .05 spread, model, trim and schedule.
Feasibility observed hits1, digest280833547, reads/evals150. Before that
bank grants acceptance, the checker requires ordinary and instrumented
outputs/physical states to agree on both VM and JIT. Its real
constant-false predicate must fail the named semantic query witness while
all 150 physical rows remain byte-identical. Real assignment/integration
elisions and N-scoped gutting must likewise fail by name with physics
correct; disabling each new witness demonstrates missing enforcement.
The existing 12 w1..w12 swarm plants, actual partial-observed disciplined
SEMANTIC fault, extra work, dispatch, reduced-work and real file-pin
controls remain required. Comparator arithmetic alone is not their
execution evidence. Current ordinary VM and JIT runs both measured the
partial-observed control's 96,000 derivative calls as 32,000 folded and
64,000 elided, with the unchanged digest/hits/reads/evals; the checker
rejected it by `semantic.integration-fold` while physics held.

The retained real partial-observed COST calibration subsequently measured
paired median1.0036 (OVH .065 s) and returned rc2: the [.90,1.10] band did
NOT reject it. This refutes guaranteed current cost detection of that
semantic fault. Its original failed r2 receipt remains archived, rather
than being relabeled green. That receipt retained the median/actual
source/terminal status but deleted raw pair files through the original
function's cleanup; it cannot support independent raw-ratio recomputation.
No time threshold changes follow from it.

The independently reviewed replacement cost control is predeclared ONCE:
actual `run_disciplined` plus the EXACT existing `run_ceiling_more` scratch
block, retaining pad<360, at N16/frames1500. Model, trim, schedule, ordinary
stdout, physical digest, hits and read/eval populations must remain
unchanged. The same full five-pair arithmetic and existing `in_band` must
reject it ABOVE1.10. A lower-side failure is not a valid added-cost control;
in-band execution remains a hold, and the work amount must not be tuned.
The external actual-function runner saves every timestamp, arm output and
raw rounded ratio only AFTER each recorded timed endpoint. The comparator
and arithmetic are not rewritten. This control's measurement is pending
until the exact source and receipt instrumentation pass independent review.

Instruction-count benefit is a different claim from cross-arm native wall
ratios. Exact #1621 base/candidate callgrind measurements reduced floor
Ir by 6.5440% and ceiling Ir by 5.7357%; unarmed was +.0604%. Ordinary
outputs were byte-identical. Native wall samples are broad and do not
support a precise wall-speed gain; RSS populations overlap. No new P2
scaling fit, precise reader share or wall-speed claim follows.

**Validation state:** this contract's implementation and its new controls
require actual green receipts; the preceding diagnostic/feasibility work
is not those receipts. The released runtime pin remains v0.43.0. Testing
coordinated future-runtime sources does not establish published-pin
compatibility or authorize a release, consumer closure or a 16-consumer
acceptance waiver.

## Next-runtime profile remeasurement (2026-11-19)

This is a measurement record, not a changed release bar.  It compares the
v0.48.0 pin with EigenScript `045c8a1c37c17b7709300386c765920e884c7fdb`
using five interleaved runs of each runtime; the raw runs, estimator and
host-noise spreads are in `evidence/runtime-next/profile-2026-11-19.md`.

- **C6:** the literal `read/write > 1.5` claim is false on the next runtime:
  the paired-run median is 1.457 (range 1.341--1.487), versus 1.679
  (1.623--1.776) on v0.48.0.  The narrower, measured statement is that this
  workload's read-bearing arm remains more expensive than its write-only arm,
  by about 1.46x here.  No bound is changed in this measurement task.  If that
  narrower statement is adopted in a later contract change, a `> 1.25` floor
  would sit below every next-runtime sample with 6.8% margin to the observed
  minimum; that is a proposal, not a repair applied here.
- **Swarm stored work:** the direct, uninstrumented counters and fleet digests
  are identical on both runtimes at N=1, 4 and 16: hits are 0, 5974 and 21126;
  reads/evaluations are 1500, 6000 and 24000.  The stored-work claim remains
  true.  The checker that instruments numeric trajectories could not complete
  on the next runtime as it stood at this measurement: it compared the numeric
  `last_entropy` field, which is null there (the next runtime documents that
  numeric observation uses the value channel, not entropy).  It has since been
  rewritten to read retained numeric values and container folds ("Next-runtime
  autopilot and stored-work regrade" below); it completes its 53 executions
  there and reports four legacy calibrations as decisions.
- **Swarm cost curves:** at N=1, 4 and 16, next-runtime ceiling/floor medians
  were 1.080, 1.087 and 1.085; disciplined/floor medians were 1.006, 1.046 and
  0.995.  Thus the current upper-cost and residual-band claims remain true,
  while the already-retired historical `>1.15` slowdown is again refuted.
  The old-runtime ratio spreads (max minus min) were respectively
  0.067/0.166, 0.176/0.078 and 0.048/0.068, quantifying this host's noise.

## Next-runtime trim comparison (2026-11-19)

W1 resolves drift between the root computed by this run and the unchanged
historical stored root.  For solve coordinates, its local bound is

`2 * (abs(J(x_run)^-1 r(x_run)) + stored_correction)`.

The fixed `stored_correction` is pinned in `tests/trim_allowance.eigs`
(`trim_pinned_correction`; not in `swarm_unarmed.eigs`, which holds the stored
constants and whose code lines `tests/test_swarm_profile.sh` pins by a hash) and is
`[4.438787974791476e-17, 4.302209886930405e-17,
1.491252458565451e-11]` for `[alpha, de, thrust]`.  It is not evaluated from
the constants at run time.  It was derived on both runtimes with (from the
repository's root: `load_file` resolves beside the program's own file):

```sh
cat >stored-root.eigs <<'EOF'
load_file of "data/b747_approach.eigs"
load_file of "sim.eigs"
load_file of "swarm_unarmed.eigs"
load_file of "tests/trim_allowance.eigs"
P is sim_params of [b747_approach of null, ctl_nominal of null]
x is [0.0-5.441621027333612e-05, 5.274186534184886e-05, 51919.293822831365]
print of (trim_root_correction of [x,P])
EOF
NEW/src/eigenscript stored-root.eigs
OLD/src/eigenscript stored-root.eigs
rm stored-root.eigs
```

NEW printed `[-4.4387879747914757e-17, 4.302209886930404e-17,
-1.4912524585654507e-11]`; OLD printed
`[-4.4387879747914744e-17, 4.3022098869303963e-17,
-1.4912524585654507e-11]`.  The only safety factor is **2**.  The first copy
is the two explicit root-distance terms.  The added copy is the combined
budget for residual/Jacobian evaluation-floor error and the local nonlinear
remainder: respectively `4.438787974791476e-17`, `4.302209886930405e-17`
and `1.491252458565451e-11` plus this run's printed corrections in the three
solve coordinates.  Thus the margin is numerical and component-wise rather
than an assumption that the current solve stopped farther from the root.
Alpha is propagated through `[u0*cos(alpha),u0*sin(alpha),0,alpha]`.

The resulting allowance and the smallest drift certain to be caught in either
direction are below.  The latter is `allowance + baseline difference` in the
bad direction; the cross-runtime guarantee is the larger runtime value.

| field | NEW allowance | OLD allowance | certain drift (either runtime/direction) |
|---|---:|---:|---:|
| trim0 | 2.6965751076599745e-18 | 2.696575107660662e-18 | 2.696575107660662e-18 |
| trim1 | 4.9554628877203205e-14 | 4.955462887720334e-14 | 5.338663303563597e-14 |
| trim2 | 0 | 0 | 0 |
| trim3 | 1.7755151899165856e-16 | 1.7755151899165903e-16 | 1.9128022900075626e-16 |
| de | 1.7208839547720646e-16 | 1.7208839547721603e-16 | 1.8539697714446602e-16 |
| thrust | 6.058523279913398e-11 | 5.965009834261804e-11 | 6.786119041331741e-11 |

The bidirectional plant matrix catches exactly 32 of 36 plants on each
runtime.  The `1e-16` twelfth-digit plants for `trim3` and `de` are UNDER in
both directions: `1e-16` is below their cross-runtime resolutions
`1.9128022900075626e-16` and `1.8539697714446602e-16`.  Every plant prints
the same allowance as its clean control, demonstrating that a changed stored
constant cannot enlarge its own bound.  The older `w3` displacement of
`1e-6` remains six W1 failures.

## Next-runtime observer regrade (2026-11-19)

O.ph1s.t280 pins `stable` (OLD `improving`) and retains class `divergence`.
The 1 Hz window is ten seconds, shorter than a quarter of the analytically
46.9 s phugoid. Its recent steps fit the documented <1% stable band;
it sets no recent running lower best, so D2 does not say improving.
The live decaying oscillation is still oscillating by the aircraft model.
G4 and tests/observer_check.eigs name the same stable pin. The three
O2.units probes now pin improving/agree: the positive spiral angle decays
with t-half≈14.9s, setting a significant lower best at every one-second
sample. OLD's contraction-only test abstained (moving); D2's documented
lower-is-better convention recognizes this decay. Numeric `why` is now
raw displacement; the +5→-5 calibration pins -10.0, replacing the OLD
entropy identity pin of zero. The frozen plant consequently reddens that
calibration as well as the other twelve O2 checks (13 in total).

## Next-runtime autopilot and stored-work regrade (2026-11-19)

This snapshot had 258 AP checks, the original 250 plus eight
improving-count checks keeping the distributions closed on C4.ph, the
inner stream, both phugoid edge streams and the four P4 streams. An
independent implementation of the documented predicates and the controlled
flight equations/RK4 reproduces all10,620 actual samples across17 baseline
streams. It derives the51 changed count/order fingerprints and each
plant’s new observer-derived red set; non-observer numeric fault families
retain their analytical expectations. SP fingerprints remain BELOW-FLOOR,
not physics grades. In the independent predicate model, unit conversions of the phugoid
tapes preserve their complete new distributions; all unit sensitivity remains in already
qualified SP rows. No aerodynamic reference or physical tolerance moves.

AP ROW tokens retain every original declaration. Only their final four
solved state components admit W1’s conditioned rounding allowances
[2e-13,1e-11,0,4e-14]: mode_ic adds the identical clean modal vector to
the trim state. Controls/cadences/populations remain exact numeric identities;
int/double spellings compare as Decimal. The embedded comparator rejects
1e-6 displacement in every input and missing/duplicate/non-finite rows;
the original live parameter-corruption plant remains mandatory.

The reported P3.unitdep diagnostics were c3’s deliberate corruption,
printed when its expected diagnostic count drifted. D2 changes which
rows have a moving donor: c3 had 19 eligible radian rows plus one identity
failure (20, formerly21); c21 had 40 eligible non-radian/non-74 rows plus
identity (41, formerly49). c31 now corrupts improving, still exactly one
monoclass failure. Clean96-row unit identity and zero-false-clear guards
are unchanged. Independent equations/RK4 plus predicates reproduce all96
rows and all42 synthetic controls; all64 claim plants cover all72 sites.

Numeric bindings now expose value history rather than entropy. The
actual-source N1 probes retain all6,000 fresh derivative V values and the
full10-step/11-value qobs window in both ceiling and floor. The checker
requires that work at every N1/4/16 ladder shape. RK4 also stores the
non-numeric k1 list once per step: its last_entropy is positive only for
observed integration, zero inside unobserved. This existing container
channel witnesses the integration fold independently of numeric history.
Hooks inspect the actual bindings and add no line-qualified history reader
(which would enable additional storage). Physics, populations, VM/JIT and
constant-false-query witnesses remain live. Boxing only V while reading
its sole value in arithmetic preserves physics but loses its numeric
channel; freezing qobs preserves integration but loses its sample window.
Both new faults must be rejected, at every ladder N, and removing their
named guard must expose the lost enforcement.

**HISTORICAL phase2-consumers-1 / b9881574 (superseded by the PC3 profile
contract below):** Four legacy required-red controls remain mandatory red DECISIONs:
qobs-elided at N1/4/16 and qobs/predicate gutting at N1. Numeric history
survives unobserved, and the N1 nominal query hits are already zero, so
these controls no longer remove the work the old checker required. They
are not made green or removed. Integration-elided at all three N and the
partial-observed disciplined plant still remove/change real container
folds and must be rejected. The checker records all19 controls and53
executions, returns nonzero for the four policy decisions, and the profile
gate preserves that result while measuring its original cost curves.
No cost bound or historical cost figure is changed or adopted as a new bar.
Each moved expectation’s reason is beside it in the tests; the derivations
behind the counts and the red sets are in `evidence/runtime-next/`
(`regrade-2026-11-19.md` says which file holds which).

## PC3 profile contract (2026-11-30)

Runtime under test: **phase2-consumers-3 / eeaa3d12**. Baseline:
**phase2-consumers-2 / f9f3e49b**, rebuilt from a source archive with the
same release flags, without copying a binary or altering an existing
runtime checkout. Both original failures reproduce on the baseline:
C6 exits 1 at write/floor; stored-work exits 2 with the same four
DECISIONs. The old pin's GitHub run 44830918275 is also failed; its
log download returned no content, so the failing CI checks are unverified.

The cause predates both pins: phase2 **d510499771060246cadcbf15561d4f967bb04caf**
(squashed onto main by **f685b613 / #1758**) routes numeric assignments to
`observer_slot_record_num`. Observed updates add age/alias maintenance;
elided updates call the same recorder. Neither computes scalar entropy.
Numeric samples, steps and running-best state survive `unobserved:`;
non-numeric entropy/equality work can still be elided. The relevant
observer functions are byte-identical across f9f3e49b→eeaa3d12. No semantic
regression or within-interval timing cause was established, so no runtime
regression repro is claimed. G7's state-wide gate remains open as a gap.

Seven counterbalanced, adjacent pairs per comparison, no concurrent local
heavy job; preflight `uptime` load1 <1.5. Raw outputs/timestamps, runtime
hashes and commands are retained in `evidence/runtime-next/pc3-profile-2026-11-30/`;
the complete tables and method are in the sibling `.md` report. IQRs use
inclusive quartiles. This box remains noisy after a quiet preflight:
unchanged write/write on PC3 has median 1.0339 and IQR .0549 (PC2 .3244);
swarm N16 floor/floor has median 1.0186 and IQR .0646. Differences inside
these floors are unresolved, not evidence of zero work or a speedup.

| PC3 comparison | Paired median | IQR | Current requirement |
|---|---:|---:|---|
| AP read/write | 1.7001 | .4279 | unchanged >1.5 |
| AP write/floor | 1.0106 | .1199 | [.70,1.50] integrity band; old >1.15 is HISTORICAL v0.41.0/301026d |
| AP write/noread | 1.3031 | .1708 | unchanged >1.15 (live); gate readings 1.19–1.21 local, 1.214 CI: margin 0.04–0.06, under one IQR |
| AP forced write/noread | .9875 | .2952 | attribution control, not a new bound |
| swarm ceiling/floor N1/4/16 | 1.1586 / 1.1112 / 1.0658 | .0421 / .0215 / .0589 | unchanged <1.90 each |
| swarm disciplined/floor N1/4/16 | .9645 / 1.0084 / 1.0088 | .0396 / .1153 / .1410 | unchanged [.90,1.10] each |
| swarm unarmed/floor N1/4/16 | .7942 / .8456 / .8406 | .0807 / .0615 / .0509 | unchanged <=1.10 each; .90 minimum already retired |

The new AP W/F band clears its measured median by .3106 below and .4894
above (>2.5 and >4 measured IQRs); its real work is checked separately.
The retained 3.0 ceiling is unchanged. Equality is valid for numeric
history, so the old “observed writes must cost >15% more” requirement
and ~75%/25% entropy attribution are superseded, not fitted to another
positive slowdown. Old comparator plants remain archival checks. New
band controls reject .50 and 2.00 and accept 1.00. The unchanged >1.5 and
>1.15 bounds are not newly justified at precision finer than this noise;
the three full acceptance repetitions are separate holdout runs.

AP's untimed checker derives hooks from the actual pinned write/floor
functions. All five bindings must retain the same complete numeric
signals, and the 11 values are checked against the independently computed
generator/counter. Holding q constant must fail by name in BOTH arms.
Timed workloads are unchanged; only their comments move. Asserted AP
ratios now use five adjacent AB/BA pairs instead of separate medians.

Swarm retains every original execution. The three qobs-elided controls
wrap numeric assignment without removing numeric work or predicates;
they now require equality of all retained numeric values/relative/raw
steps/exact flags/best/since with the ordinary ceiling. Frozen qobs and
boxed V remain mandatory red at every ladder N; integration-elision,
partial-observed and above-N1 missing-query faults remain mandatory red.
The original N1 gutting is retained as a HISTORICAL zero-hit blind spot;
the EXACT SAME mutation additionally must fail `semantic.query` on the
positive N1 companion, on VM and JIT, with all 150 physical rows unchanged.
Removing the named guard must accept that same retained output. This is
**55 executions, 17 required-red controls, 3 equality controls and 1
historical blind-spot execution**. All costs and digests keep their old
bars. The unarmed program lacks the armed floor's numeric history, so its
.79–.85 ratios do not imply lost required work.

Local PC3 acceptance: AP **3/3**, swarm **3/3 successful runs**, all six
preflight loads <1.5 and gated input hashes unchanged. One additional
swarm attempt failed at D/F N1=.7828 after load rose above 4; its failure
is retained, and the unchanged retry used load <.75 for 60 seconds. All
remaining **20/20** scripts passed serially (all 22 script families
covered). Full commands/result lines, spreads and limitations are in the
evidence report above. No hosted/ASan or second-machine validation is claimed.
