# M05 · Systematic τ-MnAl Monte Carlo convergence study

**Main result.** For L = 8, 12 and 16 the main FM scans with 20,000 discarded and 50,000 recorded sweeps per seed pass the predeclared magnitude and χ_m screens. Signed axial sampling at 625 K needs closer attention. At L = 8 independent 40,000 + 100,000 runs passed the axial checks at 625 K, while angular sampling at 300 K remained inadequate. These findings are conditional on observable, temperature, size and starts. No thermodynamic-limit Curie temperature is claimed.

[Decisions](../../results/M05/finite_size/decisions.csv) · [Results and figures](../../results/M05/README.md) · [Log](EXECUTION.log) · [Reproduction](../../simulations/M05_convergence/README.md)

## Physical assumptions and verification

Only [Nieves et al., Phys. Rev. B 96, 224411 (2017)](https://doi.org/10.1103/PhysRevB.96.224411) is eligible. The verified lattice is 2.755 × 2.755 × 3.473 Å per cell with effective moment 2.296 μB. The ordered shells carry J = (34.749, 20.926, 15.089, −7.456, 5.225) meV with multiplicities (4,2,4,8,8). Use the Section III default kᵤ = 0.248412061 meV/spin and kB = 0.08617333262 meV/K. Each cell carries a classical unit spin on a periodic L³ lattice with zero field and no dipoles.

$$H=-\tfrac12\sum_{ij}J_{ij}\mathbf{s}_i\cdot\mathbf{s}_j-k_u\sum_i s_{iz}^2.$$

The M00–M04 regression chain passed, including 216 matched decisions, 14 synthetic comparisons, normalization, bitwise restart and rejection of incompatible or corrupt checkpoints. Input and solver trees match the M04 validation revision. All three prior ZIPs were accessible and 740 file pairs were verified. The L = 6 comparison reuses 21 archived trajectories between 550 and 700 K. During development a synthetic test detected transposed labels for signed and absolute susceptibility. Explicit metric ordering fixed the error before reduction of study outputs. No sampling code changed.

## Protocol and inference

The [prospective protocol](../../simulations/M05_convergence/protocol.md) preceded all campaigns. The identical float64 sequential single-spin kernel selected sites with replacement. Only independent chains ran concurrently. No extra moves or forced reversals were used. Independent FM starts formed each scan triple. Random and A-AFM starts were also tested in triples at L = 8 and 300, 625 and 900 K. The 625 K longer runs used new seeds. S1–S5 discard and measure 2+5, 5+10, 10+20, 20+50 and 40+100 thousand sweeps. Shorter windows within one trajectory share samples and never increase the count of seeds.

Use e = H/N, m the magnitude of the normalized spin sum, z its signed easy-axis component. Reduced χ_X = N Var(X)/(kBT) has units meV⁻¹. The signed z response to a conjugate energy field requires equilibrium sampling. The absolute z and magnitude estimators describe finite-size amplitude fluctuations. Use Cᵥ = N Var(e)/(kBT²) in meV/spin/K and Binder statistic 1 − ⟨z⁴⟩/(3⟨z²⟩²).

Use the M04 initial positive pair estimate of integrated time τ and ESS = n/(2τ). Screen each constituent moment, requiring at least 100 effective samples per chain, block width at least 5τ and stable errors, running means, half comparisons and agreement across seeds and available starts. See the protocol for practical tolerances. Twenty contiguous blocks per chain are compared with forty, with four additional widths reported. Nonlinear errors use delete-block jackknife with equal seed weights and a between-seed SE floor. Resample seeds then complete blocks within each seed 1,500 times with RNG seed 5052026. Recompute all moments jointly, including the grid maximizer. Intervals are conditional percentile ranges. Nested resampling with three seeds can double count part of the within-chain noise, while unresolved correlation can underestimate errors.

## Length sensitivity and orientation

At L = 8 and 625 K, FM S4 yields m = 0.33292 ± 0.00223. Changing the discard from 2,000 to 20,000 with a fixed 50,000 measurements changes m by 0.00068. Holding discard at 20,000 and extending measurements through 5,000, 10,000, 20,000 and 50,000 gives minimum magnitude ESS of 37, 74, 146 and 387 respectively. At 900 K the S3 FM minimum exceeds 1,950.

At 300 K even S5 yields only about 5–28 effective signed samples and 13–28 absolute axial samples. Across nine chains m spans 0.8102–0.8120 while signed means range from −0.644 to +0.652. The average absolute direction cosine spans 0.592–0.808. Only zero to three sign changes per chain remain when restricting to absolute direction cosine above 0.5. Symmetry can explain opposite signs, but low unsigned ESS also reveals inadequate angular mixing. Signed susceptibility and Binder remain INCONCLUSIVE. At the observed worst τ of roughly 10,216 sweeps even S6 would yield only about ten effective samples if that estimate persists. S6 was not run.

At 625 K, L = 8, three independent longer FM chains yield m = 0.33061 ± 0.00166 and χ_m = 0.07438 ± 0.00158 meV⁻¹. Signed ESS across all nine S5 chains was 141–253. All three starts pass the 17 reported metrics at this point. The longer S5 subset is separate from the S4 grid.

## Finite size and temperature steps

The S4 FM grid initially contained 575, 600, 625, 650 and 675 K. A 25 K grid selects 625 K for χ_m at all three new sizes. Contiguous 10 K sections cover 575–655, 605–645 and 615–635 K for L = 8, 12 and 16 respectively. Contiguous 5 K sections cover 585–655 K for L = 8 and 600–650 K for L = 12. A review removed noncontiguous nodes from nominal uniform grids. All actual nodes remain in the combined results. Windows differ and share observations. No 2 K scan or local interpolation was justified given the observed sampling uncertainty.

| L | m at 625 K | Peak χ_m (meV⁻¹) | Combined-grid T* and conditional 95% interval (K) | Local step (K) |
|---:|---:|---:|---:|---:|
| 6, M04 | 0.37832 ± 0.00463 | 0.04367 ± 0.00242 | 625 [625,650] | 25 |
| 8 | 0.33292 ± 0.00223 | 0.07515 ± 0.00227 | 625 [620,640] | 5 |
| 12 | 0.27251 ± 0.00286 | 0.16360 ± 0.00820 | 635 [615,635] | 5 |
| 16 | 0.23192 ± 0.00362 | 0.29570 ± 0.03367 | 625 [625,635] | 10 |

The 10 and 5 K grids at L = 12 select 635 K. At 625 K the estimator is 0.16148 ± 0.00614, close to the maximum. These data do not resolve a monotonic size drift. At 625 K the minimum magnitude ESS falls from 387 to 157 to 122 for L = 8, 12 and 16. Energy per spin rises from −39.386 to −37.694 meV across this range. A/C/G magnitudes drop from 0.0694/0.0379/0.0237 to 0.0252/0.0136/0.0084. No bulk AFM order is inferred.

Combined-grid heat capacity maxima occur at 575 [550,600] K for L = 6, 615 [605,615] K for L = 12 and 615 [600,625] K for L = 16. The L = 8 candidate at 590 [585,610] K is inconclusive. Seed 50302 at neighboring 585 K had an energy SE ratio of 0.591 below the threshold of 0.60. Midpoints of the largest downward magnetization secants were 617.5 [587.5,642.5], 612.5 [602.5,642.5] and 620 [607.5,630] K for L = 8, 12 and 16. Their variability cautions against locating a transition from the slope alone. The L = 6 slope is inconclusive. Absolute axial maxima sit at lower boundaries, and reliable Binder crossings could not be established. The [peak table](../../results/M05/temperature_step/peaks.csv) flags boundaries and weak underlying channels.

## GNU Octave reference and costs

At L = 4 three independent S1 chains per solver and temperature were run using GNU Octave 9.4.0 executing the actual MATLAB batch files and the validated Numba code. Proprietary MATLAB was unavailable and is NOT RUN. The table gives one SE.

| T (K) | Octave m | Numba m | Octave χ_m | Numba χ_m |
|---:|---:|---:|---:|---:|
| 625 | 0.47326 ± 0.00515 | 0.46614 ± 0.00507 | 0.01797 ± 0.00087 | 0.01860 ± 0.00107 |
| 900 | 0.25639 ± 0.00211 | 0.25160 ± 0.00199 | 0.00805 ± 0.00020 | 0.00807 ± 0.00017 |

Independent magnitude differences were 0.99 and 1.65 combined SE respectively. Energy, magnitude, heat capacity and χ_m passed at both temperatures. Of 34 checks, 26 passed and eight axial checks at 625 K were inconclusive. This comparison screens for differences without proving equivalence.

156 new chains completed 14,215,296,000 attempts without incomplete or failed physical runs. The initial 2.56 million attempts resumed as part of seed 50000 and were counted once. Each batch was below two billion attempts.

| Backend | L | Chains | Attempts | Batch wall time (s) |
|---|---:|---:|---:|---:|
| Numba | 4 | 6 | 2,688,000 | 0.28 |
| Numba | 8 | 84 | 3,471,360,000 | 213.15 |
| Numba | 12 | 39 | 4,717,440,000 | 324.21 |
| Numba | 16 | 21 | 6,021,120,000 | 473.07 |
| GNU Octave | 4 | 6 | 2,688,000 | 155.72 |

Numba batch wall time was 1,010.71 s plus 19.09 s measured compilation. Sustained aggregate rates at L = 8, 12 and 16 were approximately 16.29, 14.55 and 12.73 million attempts/s. Worker totals were 0.41 s initialization, 1,872.86 s sampling, 50.11 s NPZ I/O, 7.58 s other checkpoint and validation overhead and 1.96 s immediate analysis. Octave spent 0.073 s initializing, 155.11 s sampling and 0.35 s writing trajectories. The two backends overlapped in time. Worker totals are not elapsed time. See [individual clocks](../../results/M05/statistics/times.csv) and the execution log for subsequent analysis.

Four separately distributed ZIPs contain all new trajectories. See [archive hashes](../../results/M05/SHA256SUMS) and [4,494 file entries](../../results/M05/statistics/manifest.csv). An isolated Git export reproduced the decision and peak tables and all 15 PNGs byte for byte. SVGs were parsed independently.

## Recommendations for M06

Prioritize 605–645 K with particular attention to 615–635 K and retain shoulders for heat capacity. Increase independent seeds and trial alternative starts at L = 12 and 16. Start with S4 at L = 8 for invariant observables. Test S5 near the feature at larger L before adding further resolution. [Conditional schedules](../../results/M05/finite_size/M06_candidates.csv) are planning estimates. On two CPU cores this study prioritized replication and resolution over L ≥ 20. Sampling intervals exclude grid, equilibration, finite-size and model uncertainty. No model retuning, new DFT, MnAlC, thermodynamic-limit fits or M06 work was performed.
