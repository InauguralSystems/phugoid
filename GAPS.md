# Upstream gaps surfaced by phugoid

The forcing-function ledger (fleet standard): language/runtime/stdlib gaps
this consumer hits get RECORDED here and upstreamed — never silently worked
around. Each entry says what was needed, what exists today, and what was done
locally in the meantime.

## Open

### G1 — no polynomial root-finder or general eigenvalue routine in the stdlib
**Upstreamed: EigenScript#1042 (2026-08-24).**
**Hit at rung 0 (2026-08-23).** Extracting flight modes needs the eigenvalues
of a 4×4 state matrix (equivalently the roots of its characteristic quartic).
`lib/linalg.eigs` stops at `eigenvalues_2x2`; `lib/numerics.eigs` has
`power_iteration` (dominant eigenvalue only, and not complex). phugoid
hand-rolled Faddeev–LeVerrier (characteristic polynomial from a matrix) and
a Durand–Kerner complex root-finder in `modes.eigs` — both are generic and
belong in `lib/linalg`/`lib/numerics`, validated here against published
eigenvalues (Caughey eq. 5.54/5.95) and by residual/Vieta identities.
**Candidate upstream API:** `charpoly of A` and `poly_roots of coeffs`
(complex roots as [re, im] pairs), or a direct `eigenvalues of A`.

### G2 — no complex-number support in the stdlib
**Upstreamed: EigenScript#1043 (2026-08-24).**
**Hit at rung 0 (2026-08-23).** Mode analysis is intrinsically complex-valued.
phugoid represents complex numbers as `[re, im]` lists with hand-rolled
`cadd/csub/cmul/cdiv/cmag` (`modes.eigs`), all five unit-checked directly against
hand-computed values (the CU check family — the root-finding oracles alone
are structurally blind to these helpers; a halved cdiv survived them). Workable, but every consumer doing
signal processing or root-finding will re-roll the same five functions
(lib/engineering.eigs's own `dft` already returns `[re, im]` pairs with no
shared arithmetic on them). **Candidate upstream API:** a `lib/complex.eigs`
with the arithmetic + polar helpers, adopted by `engineering.dft`.

### G3 — `log` builtin saturates below 1e-10, silently
**Upstreamed: EigenScript#1041 (2026-08-24).**
**Hit at rung 0 (2026-08-23, round-15 blind review).** The runtime clamps
`log` inputs below 1e-10 to ln(1e-10) = -23.0259 (verified:
`log of 1e-15 == log of 1e-10`; 2e-10 and up compute correctly). This is
presumably the finite-by-construction design (no -inf), but it is a SILENT
plateau: numeric code fitting log-domain data (our exponential-decay
estimator) got a confidently wrong answer — 4-14% off, measured — when a
small-amplitude signal decayed through the clamp range, because the
relative sample floor admitted clamped samples. Local mitigation: an
absolute 1e-9 sample floor in `t_half_exp` plus an amplitude-0.001 grid
row. **Upstream question:** is the clamp documented semantics, and should
it be? A lint hint or doc note for log-of-tiny would have saved the hunt;
consumers doing likelihoods or entropies in log space will hit the same
plateau.

### G4 — observer value-channel window is a fixed 10 samples; a slow mode under a fast cadence reads `diverging`, confidently
**Upstreamed: EigenScript#1044 (2026-08-24).**
**Hit at rung 1 (2026-08-24, observer grading layer).** The value-channel
predicates classify over a window of the last **10 observed samples**
(docs/reference/PREDICATES.md), with no per-binding control. The claim
that a mode slower than the window cannot fold is refuted. With two
reversals and absolute net movement at most 0.35 times the path, the
window can qualify (EigenScript #3206). At swarm cadence 74 the fleet
detects 17/396 per unit and noise 96/98. A short window can still
give a confident false alarm. The
phugoid (T = 46.9 s) replayed at 1 Hz reads `diverging` on stretches of
its rising and of its falling quarter-cycles, and `stable` or `equilibrium`
elsewhere; it never reads `oscillating` (on the next runtime, of 176 samples
from t = 105 s: 55 `diverging`, 83 `stable`, 38 `equilibrium`). (O.ph1s.t280:
OLD improving, NEW stable; the pinned
divergence rows in `tests/observer_check.eigs`). The same signal decimated
to 5 s cadence (9.4 samples/cycle) reads `oscillating` correctly at every
probe point. `dynamics` already documents the entropy-channel cadence
sensitivity ("sampling every step … everything reads equilibrium",
physics.eigs header); the value-channel version is sharper because
`diverging` is an alarm verdict a consumer would act on. A frame-locked
consumer (this repo's whole premise: verdicts at a frame deadline) cannot
decimate per binding without hand-building shadow bindings per timescale —
exactly the multi-timescale gray band the proposal predicted would break
first. **Upstream question:** should the window be per-binding
configurable (samples or seconds), or should a slow-fold detector widen it
adaptively? A time-aware window (seconds, not samples) matches how flight
modes are specified. Local mitigation: the O checks pin today's misreads
as `divergence`-class rows so an upstream windowing change flips them
loudly and rung 1 re-grades.

Current next-runtime pin: O.ph1s.t280 is `stable`, class `divergence`.
The recent ten one-second steps satisfy the documented <1% step band,
but the aircraft still executes its analytically live 46.9 s oscillation;
D2 sees no recent running lower best.

### G5 — value-channel verdicts are unit-dependent below |v| ≈ 1
**Upstreamed: EigenScript#1045 (2026-08-24); original unit-triplet defect
closed on main a7a4ca3.** The following measurements describe v0.43.0.
The replacement deliberately has a 0.001 characteristic floor; round 2
marks the remaining SP floor regime BELOW-FLOOR, with physical seeds.
See ORACLE.md, "Re-grade against EigenScript main", for current grading.
**Hit at rung 2 (2026-08-24, observer grading layer).** The value channel's
relative step `rel = Δv/(1+|v|)` degenerates to an ABSOLUTE deadband for
sub-unit magnitudes, so the verdict depends on the binding's UNIT.
Measured (the `O2.units.*` triplet in `tests/observer_lat_check.eigs`):
one physical trajectory — the spiral mode's bank angle, 0.05 rad decaying
with t½ = 14.9 s, probed while still halving every 15 s — reads
`converged` in radians and `moving` in degrees or milliradians. The
radians verdict is also wrong on its own terms (0.7° off wings-level and
actively rolling), but the inconsistency is the sharper defect: no
physical semantics can depend on a representation choice. First exposed
here because phugoid is the first consumer carrying sub-unit AND
super-unit bindings for the same physics (`dynamics`' oscillators are
O(1) by construction). Same family as G4: verdict correctness currently
depends on the sampling cadence (G4) and the unit (G5), neither of which
is physics. A fast-mode sibling of G4 was also measured (not separately
upstreamed — it is the same window mechanism from the other side): the
roll mode (t½ = 0.56 s) reads `stable` mid-decay when the 10-sample
window spans only 0.36 t½, and `improving` correctly when the cadence
puts ~3.6 t½ in the window (`O2.roll.fast` / `O2.roll.matched`).

### G6 — `linalg.solve_linear` returns null on a singular system, silently
**Hit at rung 3 (2026-08-25).** Building the "controller inert" plant by
zeroing the sim's control derivatives crashed the rung-1 trim solver with
`cannot index null` at `x[j] is x[j] + step[j]` — three frames away from
the cause. Root: with the elevator column of the trim Jacobian identically
zero the system is singular, and `lib/linalg.solve_linear` returns **null**
rather than raising (verified directly: a 3x3 with a zero row returns null,
no error). The caller then indexes it. Same silent-null family as W4, but
in a numeric routine where the caller cannot distinguish "singular" from
"bug in my matrix construction". **Candidate upstream API:** raise, or
return a result carrying an `ok` flag like this repo's own estimators do —
a solver that cannot say "singular" forces every caller to re-detect it.
Local mitigation: the plant was rebuilt to zero the GAIN instead (which is
the more faithful inert-controller fault anyway); `trim_solve` still does
not check, which is recorded here rather than silently patched, because
the honest fix is upstream.
Upstreamed as **EigenScript#1047**.

### G7 — #915's write-path gate arms PER-INTERPRETER-STATE and monotonically; a bare string arms it
**2026-11-30 status on phase2-consumers-3 / eeaa3d12:** the state-wide
gate remains; this gap is not closed. The entropy cost attribution below
is **HISTORICAL v0.41.0 / 301026d**. Phase2 d5104997 removed scalar numeric
entropy updates and shares one numeric value recorder between observed
and `unobserved:` assignments. This is already present at
phase2-consumers-2 / f9f3e49b; it is not a PC2→PC3 semantic regression.
C6 now checks retained numeric signals and paired costs. Write/floor near
1 does not prove missing samples or finer arming. Current measurements,
noise and bars are in ORACLE.md's “PC3 profile contract” section and
`evidence/runtime-next/pc3-profile-2026-11-30.md`.

Found at rung-3 blind-critic round 10, corrected at round 11, 2026-08-25,
`eigenscript` v0.41.0 / EigenScript@301026d. Upstreamed as
**EigenScript#1046**.

Round 10 measured the effect and published the wrong mechanism ("arms per
module"). Round 11 refuted it from the source and the runtime. The truth
is broader:

`obs_needed` is **one flag on `EigsState`** (`src/eigenscript.h:561`), set
in `compile_ast` (`src/compiler.c:3717`) and documented there as
*"Monotonic: a later unit that reads the observer turns it on for good."*
There is no per-module arming to make finer — there is a single bit per
interpreter state (one per process for the CLI; an embedder running
several `EigsState`s gets one each, which the header stresses was "a real
bug when it was not"). So:

**One verdict read anywhere in the process — in a dead function, in a
different file, in an eagerly-resolved `load_file` target
(`obs_gate_resolve_static_loads`), or as a bare string constant — arms
entropy bookkeeping for every assignment in every module of that program.**

Reproduction. `wlib.eigs` is a 200k-frame observed write loop containing
no observer construct of any kind. It is loaded from four different mains.
n=5 medians, two rounds, plus the gate's own verdict:

| main | `EIGS_OBS_GATE_STATS` for wlib | 1 | 2 |
|---|---|---|---|
| A: loads wlib only | `unobserved` | 0.153 | 0.151 |
| B: loads a **different file** holding a never-called `if oscillating of z:` | **`observed`** | 0.219 | 0.219 |
| C: same, but `if z > 0.0:` (control) | `unobserved` | 0.155 | 0.154 |
| D: `msg is "report"` at module level, no observer construct at all | **`observed`** | 0.223 | 0.223 |

Row B is the refutation of "per-module": a read-free module compiles as
`observed` because a *different file* held a dead read. Row D is the wider
trigger: `const_pool_names_observer` scans the constant pool for bare
names, so a string literal `"report"` costs +48% on a program that uses no
observer feature.

Historical consequences measured in this repo's C6 gate
(`tests/test_ap_profile.sh`), in the runtime epoch of this entry. These
do not establish current equal work: #1049 now retains numeric samples
in armed unobserved loops; unarmed programs omit that history (see
ORACLE current-runtime ledger):
- `write/floor` was read as "observed writes cost +44% over the unobserved
  floor". It is not measuring intrinsic write cost. Neutering only the four
  predicate reads inside `run_read` — a function the `write` variant never
  enters, identical line count so parse and layout costs are held fixed —
  drops it from ~1.45 to ~1.03, and forcing the gate open for both files
  (`EIGS_OBS_FORCE=1`) collapses the differential entirely (write/noread
  1.09, 0.91), proving the two workloads are equivalent and the spread is
  all arming.
- Against a read-free control module (`tests/ap_profile_noread.eigs`),
  `noread/floor` is **1.0 within noise** (1.02–1.11 quiet across ten n=5
  rounds). In a program with NO verdict read anywhere, an observed scalar
  write really is ~free — which is what the pre-rung-3 probe reported, and
  rung 3's round-1 review withdrew it as unreproducible. **The claim was
  true in its regime and the withdrawal was wrong**; nobody had identified
  the regime variable. It does not generalise to a program that reads
  verdicts, which is the case that matters for a consumer.
- Attribution, corrected twice more since this entry was written. The
  "intrinsic write cost is indistinguishable from zero" framing is
  CIRCULAR: `noread` and `floor` are both states in which the entropy walk
  does not run (an unarmed program, and an `unobserved:` block), so their
  ratio is a tautology of the definition, not a measurement about writes.
  Stated correctly for a program that reads verdicts at all — which an
  autopilot does — the split is **reads-direct ~75% and observed-write
  bookkeeping ~25%**, and #915 elides the 25% only where no read exists
  anywhere. The instrument is not clean either: `run_read` executes 133,286
  more observed assignments than `run_write`, so the numerator contains
  write cost; a confound-free variant reads 76.7/23.3 against the shipped
  formula's 81.6/18.4. Read it as "roughly three-quarters", not to a digit.
  What does NOT survive is the 22% "writes" first published, or the "94/6"
  that briefly replaced it.
- LIVE (still enforced in `tests/test_ap_profile.sh`, `WA_BOUND`): pinned as
  `write/noread > 1.15` with a planted fault, so the day upstream scopes
  arming, C6 fails and says to re-attribute and close G7. On
  `phase2-consumers-3` (EigenScript eeaa3d12) the gate's paired estimator
  reads 1.19, 1.20 and 1.21 locally and 1.214 in CI (calibration median
  1.3031, single-pair IQR .1708): a margin of 0.04-0.06, less than one IQR.
  The one re-measure before failing is the only mitigation; if it flakes on
  CI, re-justify or widen the bound from a measurement, never silently.

What a fix has to cover, which is more than "make it per-binding": the
single `EigsState` bit, `obs_gate_resolve_static_loads`'s eager
resolution, the always-conservative `OP_IMPORT` path, and the constant-pool
name scan. Splitting observer-reading code into its own module — round
10's suggested workaround, and what EigenScript#1046 originally
recommended — **does not work**; row B measures it not working.

This strengthens rung 3's upstream argument rather than weakening it: the
reason #915's gate cannot help an autopilot is not only that reads
dominate, but that a single read anywhere in the program disarms the write
optimisation everywhere. `unobserved:` remains the workaround, and is what
rung 3's `sup_run` already does.

## Watch (not yet blocking)

### W1 — `dft` is O(n²); fine at rung 0, will not scale to swarm telemetry
`lib/engineering.dft` at n≈470 costs ~1s of the rung-0 suite. Rung 4's
N-aircraft telemetry grading will want a real FFT (radix-2 is ~60 lines of
EigenScript). Upstream when the need is measured, not before.

### W2 — `^` is bitwise XOR, not power
Not a bug — documented behavior, and `pow of [a, b]` exists. Recorded because
numeric-code authors habitually write `x ^ 2` and get a silent wrong number
(caught here in the first probe script). A lint hint for `^` between float
operands might be worth an upstream issue if it bites again.

### W3 — no ODE integrator in the stdlib; second consumer re-roll
`lib/calculus.eigs` has quadrature only. `dynamics` hand-rolled
semi-implicit Euler (`physics.eigs step`); phugoid has now hand-rolled
RK4 + Euler twice (`sim.eigs`, and `latsim.eigs` at rung 2 — the
integrator can't be shared without function-valued plumbing the rungs
don't otherwise need), validated by the S0/T0 parity and dt-invariance
checks. Two consumers re-rolling the same numerics is the G1/G2 shape one
rung earlier. Candidate upstream API: `lib/ode.eigs` with `rk4_step` /
`semi_implicit_step` over a user derivative function. Upstream when a
third consumer rolls one, or when rung 4's swarm makes integrator cost a
measured concern.

### W4 — missing dict-field access is a silent null
`d.k` on a dict without `k` returns null silently (v0.41.0; exit 0).
Bit in round 2 of the rung-1 review: a checker copying `res.k` off the
WRONG estimator's result (which has `n_extrema`, not `k`) tripped
nothing, letting an estimator-alias mutation survive — the anti-alias
k-pins had to be designed around comparing against null instead of
relying on field access erroring. Likely intended fail-soft semantics
(the #971/#975 reform track owns the policy); recorded so rung-2+
checkers keep the pattern: pin a field only via a comparison a null
cannot pass.

### G8 — observer trajectory lives on an ENVIRONMENT SLOT, so containers cannot carry it
Found at rung-4 round 1; **rewritten at round 2 and again at round 3**,
2026-08-26. Upstreamed as **EigenScript#1048**.

**Two earlier versions of this entry were false, and both failed the same
way.** Round 1 claimed a runtime-sized population "cannot be observed
per-aircraft at all" — refuted by `eval`. Round 2 weakened that to "only a
lexical name, so it forces generated source, costing lint and AOT" —
refuted by closures, which do it with ordinary lintable source. Each was a
NEGATIVE claim published after testing a handful of forms. The entry now
states the mechanism, from which every case follows.

**The mechanism.** Observer trajectory is keyed to an environment slot:
`env_obs_slot(Env *e, int idx)` returns `e->obs[idx]`
(`src/eigenscript.h:1352`), and line 346 says outright *"The Value carries
no observer state."* A per-entity channel therefore needs a persistent env
slot per entity.

| form | persistent env slot? | trajectory |
|---|---|---|
| distinct named locals | yes | works |
| closure captured local | yes | works, N at runtime |
| `eval`-generated names | yes | works, N at runtime |
| dict field `ch.a` | no — a Value in a container | none |
| list element `xs[0]` | no — a Value in a container | none |
| function parameter | frame dies each call | none |
| `for`-body local | fresh env per iteration | none |
| `loop while`-body local | one env, persists | works — and INTERLEAVES if it reads several entities |

**What the gap actually is:** containers cannot carry observer state, so a
fleet (a list) or a registry (a dict) cannot be observed element-wise, and
per-entity observation needs one binding per entity. The failure mode is
sharp — the obvious loop reading `fleet[i]` through one local does not lose
resolution, it MANUFACTURES verdicts, because the window becomes the
round-robin interleave and a monotonically decaying trajectory reads
`oscillating`. Rung 4's first draft shipped exactly that in every arm.

Upstream ask, now correctly weighted: make dict-field and list-element
assignment carry trajectory keyed by (container identity, key) — with
closures available this is convenience, not necessity, but it is the form
consumers reach for first and its absence fails silently.

### G9 — `unobserved:` is not semantically neutral
Found at rung-4 blind-critic round 4, 2026-08-26. Upstreamed as
**EigenScript#1049**. The missing numeric-initializer history described
below is an archived finding, subsequently repaired by #1049. Current
armed unobserved writes retain numeric samples; stored entropy/dH folding
is still elided, and nonnumeric behavior needs its own contract. The
current profile work checker distinguishes these channels explicitly.

Historical behavior: `unobserved:` is documented and used as a PERFORMANCE tool, but an
assignment inside it is not merely uncounted — it is absent from the
observer's window. A binding whose initialiser sits inside an
`unobserved:` block therefore carries a different history for up to WINDOW_N reads, then re-converges:

```
initializer observed   : oscillating hits = 19
initializer unobserved : oscillating hits = 18
```

Identical trajectory, identical reads, different verdict counts.

**How it surfaced.** Two channel forms that must agree — four hand-written
named locals, and N closures each capturing its own local — disagreed by
exactly one hit on every channel (`[1,17,17,1]` against `[0,16,16,0]`).
The only difference was that the closure form built its channels inside
`unobserved:`, because constructing N channels is setup. Moving it out
restored agreement exactly. This rung's fleet-vs-solo oracle is what
caught it, and `W6.closure.eq.named.*` is now the standing tripwire.

**Why it matters beyond this repo:** `unobserved:` is the sanctioned
workaround for G7/#1046 (any import arms the observer, so it is the only
elision tool available) — and the recommended mitigation is not
verdict-preserving. A consumer wrapping setup for speed silently changes
what the observer later says, with no diagnostic.

### Next-runtime regrade note (2026-11-19)
The O2 spiral unit triplet now reads improving in every unit (agree): a
positive exponential decay makes significant running lower bests at every
sample, which D2 recognizes. Numeric why now reports raw displacement,
so the scalar mirror calibration is +5→-5 = -10.0; the older entropy-zero
measurement above remains historical. The reported P3.unitdep diagnostics came from c3’s deliberately corrupted
output: D2 changed its donor-bucket population, so its expected diagnostic
count was stale. The clean producer and direct unit probes pass the
unchanged guard; the derivation is in `evidence/runtime-next/regrade-2026-11-19.md`
(section 2) and `evidence/runtime-next/p3-derived-rows.txt`.


### Slow modulation near the divergence boundary

EigenScript #3207/#3211 changes the divergence decision on modulated
decay. The remaining sensitivity described in #3210 matters for
envelope rates between 0.96 and 1. In C5.sp.c010 the v0.49.1 baseline
is 128 diverging and 104 converged. A relative perturbation of order
1e-9 changes it to 127 and 105. These below-floor counts describe the
exact input only. [Probe and results](ORACLE.md#observer-measurements-for-eigenscript-v0491).
