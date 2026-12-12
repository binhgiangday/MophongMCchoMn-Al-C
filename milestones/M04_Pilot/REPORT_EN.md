# M04 · Acceleration and preliminary τ-MnAl scan

**Prioritize 575–650 K for finer sampling.** At L = 8 the maximum of the magnitude fluctuation estimator moved from 600 K on the refined grid to 625 K in a longer three-temperature check. This one-grid-step sensitivity matters more than the apparent precision of an individual peak. Neither a Curie temperature nor thermodynamic-limit critical behavior is established.

[Validation record](BACKEND_VALIDATION.md) · [Results and figures](../../results/M04/README.md) · [Reproduction](../../simulations/M04_pilot/README.md) · [Transcript](EXECUTION.log)

## Model and implementation

The sole eligible input is [Nieves et al., Phys. Rev. B 96, 224411 (2017)](https://doi.org/10.1103/PhysRevB.96.224411). Published inputs (A) are a = b = 2.755 Å, c = 3.473 Å, moment 2.296 μB, and J = (34.749, 20.926, 15.089, −7.456, 5.225) meV. The five shells contain (4, 2, 4, 8, 8) neighbors. Keep the M00 anisotropy discrepancy documented and use the Section III default kᵤ = 0.248412061 meV/spin and kB = 0.08617333262 meV/K from the material file. Each cell carries a classical unit spin. Boundaries are periodic, the applied field is zero and dipolar interactions are omitted.

$$H=-\tfrac12\sum_{ij}J_{ij}\,\mathbf s_i\cdot\mathbf s_j-k_u\sum_i s_{iz}^2.$$

The directed sum counts each bond twice. Derived (C) saturation magnetization is 807,777 A/m. The moment enters the unit conversion only. Synthetic benchmark parameters are isolated. No DFT, alternate exchange data, retuning or MnAlC simulations were used.

MATLAB through Octave remains the reference. Select the optional batch kernel in configuration. Numba compiles the sequential float64 loop without fast math. Both use independent uniform sphere proposals, site selection with replacement and immediate accepted updates. The predeclared [gates](../../simulations/M04_pilot/protocol.md) passed, including 216 identical replay decisions, 134 accepted, zero maximum observed ΔE discrepancy, restart and 14 independent statistical comparisons. The largest absolute between-engine standardized difference was 1.934. See [the full validation](BACKEND_VALIDATION.md) for exact targets, tolerances and M03 Octave cross-checks.

## Measured throughput

| L | Reference /s | Batch /s | Numba /s | Batch over reference | Numba over batch |
|---:|---:|---:|---:|---:|---:|
| 6 | 9,606 | 33,602 | 6,655,200 | 3.50× | 198× |
| 8 | 9,841 | 35,689 | 9,998,253 | 3.63× | 280× |
| 12 | 10,082 | 36,682 | 10,371,998 | 3.64× | 283× |
| 16 | 10,453 | 39,058 | 9,895,362 | 3.74× | 253× |

Each rate averages two eight-sweep trials from FM z at 650 K. Sampling includes RNG, kernel work and in-memory recording. These short measurements are sensitive to timing noise. [Individual timings](../../results/M04/performance) separate initialization, sampling, observable reduction and JSON I/O. For example, seed 4501 took 1.919, 0.319, 0.267 and 0.354 ms respectively. First-call warm-up with one discarded sweep took 1.057 s. Compilation alone took 1.111 s in a separate process. The validated Numba path was fastest and was used for both physical phases. Batch estimates used 5 million attempts/s before I/O. A segment holds up to 5,000 sweeps and proposal buffers up to 128 sweeps.

## Equilibration study

M03 found very low longitudinal ESS at 300 K, approximately 3.5–7.1 per 1,000 observations. Start at case 3 and extend selectively. Each L = 6 test uses three seeds for each of FM z, random and A-AFM z. Require ESS ≥ 100 per chain, block width ≥ 5τ, SE ratio 0.6–1.6 on doubling block width, half means within four combined SE and the 75% running mean within three full SE of the endpoint. Check pairwise differences against four combined SE across all starts. These are pilot diagnostics. Assess signed z separately without requiring a particular sign or inducing reversals.

| T (K) | Discard + measure | Minimum ESS for e / m / absolute z / signed z | Interpretation |
|---:|---:|---|---|
| 900 | 2,000 + 5,000 | 650 / 487 / 466 / 214 | All nine pass all channels |
| 650 | 5,000 + 10,000 | 246 / 106 / 130 / 26 | All pass the first three. Only one passes signed z |
| 300 | 10,000 + 20,000 | 698 / 170 / 7.4 / 3.2 | Only e and m pass throughout |
| 300 | 20,000 + 50,000 | 1,720 / 207 / 8.1 / 3.9 | Axial sampling remains INCONCLUSIVE |

At 650 K only four chains passed magnitude and one passed absolute z at case 3. At 300 K zero, seven, nine and nine chains passed magnitude across cases 3–6. In the longest run at 300 K mean magnitudes span 0.813–0.816, signed means −0.331 to +0.362 and absolute axial means 0.439–0.608. Filtering to |m_z| > 0.5 gives only 1–8 changes of sign per chain. This is a proxy for large reorientations. Opposite signs are consistent with symmetry, while very small ESS even after removing sign indicates inadequate angular sampling.

## Temperature scan

Independent FM z starts at L = 6 and 8 cover 50–1000 K every 50 K. Added 525, 575, 625, 675 and 725 K to cover the requested region and the low side of the broad heat capacity feature. Initial schedules were 10,000 + 20,000 with one seed below 500 K, 5,000 + 10,000 with three seeds from 500 to 750 K and 2,000 + 5,000 with one seed above. Across 94 chains, within-chain checks passed for 94 energies, 79 magnitudes, 39 absolute z and 25 signed z. The [full grid](../../results/M04/temperature_scan/final_summary.csv) retains every point.

| K | m at L = 6 | m at L = 8 | e at L = 8 (meV/spin) |
|---:|---:|---:|---:|
| 50 | 0.9720 | 0.9712 | −107.55 |
| 300 | 0.8145 | 0.8083 | −83.81 |
| 600 | 0.4449 | 0.4002 | −43.74 |
| 625 | 0.3783 | 0.3365 | −39.35 |
| 650 | 0.3274 | 0.2646 | −35.52 |
| 900 | 0.1399 | 0.0933 | −19.61 |
| 1000 | 0.1230 | 0.0821 | −17.06 |

At 600 K and L = 8 the original magnitude ESS was only about 44–84. A separate [longer subset](../../results/M04/temperature_scan/extended_summary.csv) used three new seeds per point with 20,000 + 50,000 sweeps. Magnitude ESS rose to 397–607 there, but signed z ESS was 32–79. All nine longer chains passed for energy, magnitude and absolute z. Physical phases totaled 63 + 94 + 9 chains and 1,198,504,000 attempted updates.

| K | Longer L = 8 mean magnitude | χ_m (meV⁻¹) | Cᵥ (meV/spin/K) |
|---:|---:|---:|---:|
| 600 | 0.40886 ± 0.00173 | 0.05794 ± 0.00194 | 0.18052 ± 0.00200 |
| 625 | 0.32982 ± 0.00217 | 0.07706 ± 0.00186 | 0.17336 ± 0.00214 |
| 650 | 0.26150 ± 0.00202 | 0.06720 ± 0.00118 | 0.14323 ± 0.00135 |

Use e = H/N, m = |Σsᵢ|/N, polarization magnitude μ₀Mₛ⟨m⟩, and Cᵥ = N Var(e)/(kBT²). Reduced estimators are N Var(X)/(kBT). Only signed X = m_z represents longitudinal equilibrium response to a conjugate energy field when fully sampled. Absolute z and magnitude are finite-size fluctuation statistics. The same distinction applies to each staggered vector. The Binder statistic is 1 − ⟨m_z⁴⟩/(3⟨m_z²⟩²). No AFM phase or reliable Binder crossing is inferred.

Each chain contributes 20 contiguous blocks. Errors are one delete-one-block jackknife SE, jointly recomputing moments. Recompute discrete maxima from 2,000 block bootstrap draws with seed 7404. On the 25 K refined grid preliminary finite-size pseudocritical maxima of χ_m were 625 [625,650] K and 600 [600,650] K for L = 6 and 8 respectively. Heat capacity maxima were 575 [550,600] K and 600 [600,600] K. The longer L = 8 subset gives 625 [625,625] K for χ_m. Its largest heat capacity occurs at the lower boundary, so this subset cannot bracket that maximum.

Brackets are conditional 2.5th–97.5th percentiles of the **grid index in kelvin**. A single selected grid point still has finite resolution. Slow modes, a single start type, limited seeds and lattice sizes are outside that uncertainty estimate. Error bars can understate uncertainty where blocks remain correlated.

## Priorities for M05

Use 5–10 K spacing from 575 to 650 K with shoulders at 550 and 675 K, multiple larger lattices, independent starts and at least three seeds. Begin near the feature with 20,000 + 50,000 sweeps and adapt to autocorrelation and block stability, including higher moments. Resolve orientational mixing independently before interpreting axial response or finite-size scaling. No formal convergence study was undertaken here.
