# M06 · Ordering transition in ideal τ-MnAl

**Bulk Curie temperature INCONCLUSIVE.** Finite-size magnitude fluctuations concentrate in the vicinity of 615–635 K. This is a working temperature region, not a confidence interval for infinite-volume Tc. There is no resolved monotonic drift across enough comparable sizes. [Numerical evidence](../../results/M06/README.md) · [Decision record](TC_DETERMINATION.md) · [Reproduction](../../simulations/M06_phase_transition/README.md).

## Model and checks

Only the verified [Nieves et al. (2017)](https://doi.org/10.1103/PhysRevB.96.224411) dataset was used. Cell dimensions are 2.755 × 2.755 × 3.473 Å, moment 2.296 μB, exchange constants (34.749, 20.926, 15.089, −7.456, 5.225) meV with multiplicities (4,2,4,8,8), Section III kᵤ = 0.248412061 meV/spin and kB = 0.08617333262 meV/K. Each periodic cell carries one classical unit spin.

$$H=-\tfrac12\sum_{ij}J_{ij}\mathbf s_i\cdot\mathbf s_j-k_u\sum_i s_{iz}^2.$$

Zero field, no dipoles, sequential float64 random-site Metropolis. Only independent chains ran concurrently. No collective moves, retuning, DFT or MnAlC. M00–M05 tests passed, including input conventions, replay, independent synthetic benchmarks, restart checks and statistical routines. All four M05 raw ZIPs were available and verified. Reading raw trajectories allowed fourth powers and staggered second moments to be formed before averaging. The M05 bridge checks 833 shared results against archived means, SE, ESS and status. Synthetic M06 tests cover ratios, missing and multiple intersections, endpoint peaks and a MATLAB-compatible regression helper.

## Design and uncertainty

Commit 5aff7ee recorded the [protocol](../../simulations/M06_phase_transition/protocol.md) before sampling. Main FM scans at L = 8,12,16 used 20,000 + 50,000 sweeps from M05 with fresh points at 620 and 630 K for L = 16. L = 6 uses shorter M04 trajectories for context. Long checks use 40,000 + 100,000 sweeps at 625 K, reusing M05 at L = 8 and adding one independent seed per FM, random and A-AFM start at both L = 12 and 16. Start and seed effects are confounded in these new triples. A separate FM triple at L = 16 tested the longer schedule at 620 K because one short seed gave magnitude ESS 93.4. No repeated windows were pooled.

M05 rules screen every constituent moment using minimum ESS 100, block width at least five integrated correlation times, block SE stability, running and half means and practical and statistical tolerances. Apply the Binder tolerance to Q_m = ⟨m⁴⟩/⟨m²⟩². Recompute nonlinear estimates jointly, with 20 chronological blocks per chain. Use the larger of stratified jackknife and between-seed SE. Nested resampling of seeds and blocks with 1,500 draws propagates uncertainty to grid maxima and intersections. Reuse shared temperature draws. Three seeds limit precision. Nested sampling may be conservative, whereas unresolved slow modes can understate uncertainty.

## Magnetic order

Mean normalized magnitude falls from 0.475 to 0.213, 0.455 to 0.130 and 0.448 to 0.084 between 575 and 675 K for L = 8, 12 and 16 respectively. At 625 K polarization magnitudes are about 0.338, 0.277 and 0.235 T. For reciprocal vectors (000), (001), (110), (111) in units of π/a, π/b, π/c, S(q) is N times the mean squared FM, A, C or G amplitude. Across these sizes S(0) rises from 60.8 to 236.2 while S(A), S(C), S(G) remain near 3, 0.9 and 0.34. This supports loss of FM ordering with heating. No evidence for macroscopic AFM order appears at these three wavevectors. Other ordering vectors remain untested.

Long checks at 625 K give magnitude ESS 333–446 at L = 12 and 270–316 at L = 16. Signed axial ESS remains 90–112 and 40–62 respectively. Even moments alone cannot rule out poor angular exploration. The known 300 K axial problem was left unresolved. The three 625 K pilots at L = 20 used 20,000 + 50,000 sweeps and yielded magnitude ESS 56–109. At L = 24 a short cost probe with 5,000 + 10,000 yielded 13–20. Neither provides a bracket. A three-point, three-seed L = 20 campaign at 140,000 sweeps would require another 10.08 billion attempts, beyond the predeclared budget.

## Reference solver

GNU Octave ran the actual MATLAB-compatible batch solver, with three new seeds per engine at 635 K and L = 4 using 2,000 + 5,000 sweeps. Commercial MATLAB was NOT RUN. Octave and Numba gave χ_m = 0.01967 ± 0.00091 and 0.01887 ± 0.00080 meV⁻¹ respectively. Heat capacity and Q_m also passed. Magnitudes 0.4354 ± 0.0057 and 0.4585 ± 0.0078 and energies −42.957 ± 0.277 and −43.802 ± 0.366 meV/spin exceed practical difference limits. These comparisons are inconclusive despite differences below four combined SE. See [the separate checks](../../results/M06/backend_comparison/results.csv).

## Interpretation

Only fully sampled signed z fluctuations measure longitudinal equilibrium response in reduced units. Magnitude and absolute z variances are amplitude indicators. Specific heat samples energy variance. Distinct finite-volume maxima can result. Discrete and negative-secant estimates are reported with their own nodes. Sampling ranges exclude temperature discretization, burn-in bias, finite-size corrections and physical-model error. No stable quadratic interpolation or 2 K precision was justified.

The [scaling table](../../results/M06/scaling/sensitivity.csv) documents why the constant and fixed-exponent fits, including omission of the smallest size, were withheld. At most three comparable bracketed sizes remain. The box aspect ratio a:b:c is fixed. Weak anisotropy can allow a Heisenberg-like to Ising-like crossover. Reference values ν = 0.7112 and 0.63002 describe universality classes and have not been measured here. No residuals, fit errors or Fig. 10 can be justified. See the decision record for Binder, Hasenbusch and Campostrini references.

The [M00 provenance record](../../docs/source_verification_nieves2017.md) distinguishes the 660 K ASD result from the 653 K experiment cited by Nieves. No numerical discrepancy with a bulk MC estimate is computed. Different methods, definitions, finite sizes, classical assumptions and sample composition or structure could matter. None is established as a cause. M07 should preserve this unchanged baseline and use matched sizes, seed counts and reliability gates for any separately authorized sensitivity study. No M07 work was performed.

## Numerical findings and cost

The [grid maxima](../../results/M06/peak_analysis/peaks.csv) of χ_m in K were 625 [620–635] at L = 8 and 635 [615–635] at L = 12. Brackets denote 2.5th and 97.5th percentiles of the resampled node. The shorter L = 6 baseline gave 625 [625–650]. L = 16 gave 625 [625–635] on the three-node 10 K grid. The finer grid gave 625 [620–630], inconclusive even after extending 620 K because the 630 K seed spread exceeded the four-SE gate. Heat capacity peaked at 615 [605–615] and 620 [615–620] for L = 12 and 16. The L = 8 candidate failed screening.

No eligible axial Binder segments survived. The [Q_m intersections](../../results/M06/binder/crossings.csv) for 8/12 and 12/16 were 625.85 and 623.03 K. Conditional ranges of 622.69–628.22 and 619.16–635.75 K exclude 361 and 572 multiple-root draws respectively. Only 1,139 and 928 of 1,500 draws had unique roots, both below 1,200. Larger pairs shared one temperature each.

We analyzed 147 historical chains and 27 fresh chains. New attempts totaled 8,191,488,000. The 24 Numba runs took 686.45 s wall time plus 8.61 s compilation. Three Octave runs took 63.63 s with overlapping execution. Reduction, evidence extraction and plotting took 21.67, 2.05 and 5.42 s. The [index](../../results/M06/README.md) links 14 PNG/SVG pairs and the tables. M06_raw.zip is supplied separately with a [verified SHA-256](../../results/M06/SHA256SUMS).
