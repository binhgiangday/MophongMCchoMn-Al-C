# M07 · Exchange competition in ideal τ-MnAl

**At L = 8, the finite-grid responses to scaling J₄ and J₅ have opposite signs.** Bulk Tc and a thermal phase boundary remain unresolved. See [tables and plots](../../results/M07/README.md), [protocol](../../simulations/M07_exchange/protocol.md) and [discussion of prior work](SCIENTIFIC_NOVELTY.md).

## Design

The validated [Nieves et al. dataset](https://doi.org/10.1103/PhysRevB.96.224411) supplies the parent J in meV (34.749, 20.926, 15.089, −7.456, 5.225), coordination (4, 2, 4, 8, 8), cell 2.755 × 2.755 × 3.473 Å, 2.296 μB and Section III anisotropy 0.248412061 meV/spin. Use classical unit spins, periodic boundaries, directed exchange with −1/2 prefactor, negative easy-axis squared energy, zero field, no dipoles and sequential Metropolis. No production files changed. All departures from EX05 are separate hypothetical D models. No carbon or DFT inference.

The M05–06 screens apply to individual moments, drift, autocorrelation, block size, starts and independent chains. Require three seeds per group, ESS ≥100, 20 chronological blocks and a screened maximum with screened neighbors. Use the larger of stratified block jackknife and between-chain SE. Ranges are 2.5th and 97.5th percentiles from 1,500 nested seed and block draws. They omit grid, size, model and residual equilibration errors.

## A · Confirmation

At 630 K, L = 16, two triples with 40k discarded and 100k retained sweeps per seed gave m = 0.20514 ± 0.00236 (FM) and 0.20576 ± 0.00264 (random). Magnitude fluctuation estimates 0.29125 ± 0.00792 and 0.28787 ± 0.00857 per meV passed, as did the second and fourth moments. Replacing only the 620 and 630 K FM nodes with longer runs gave 625 [620–630] K on a 5 K grid. Previous L = 8 and 12 estimates were 625 [620–635] and 635 [615–635] K.

At L = 20, the same long schedule with three FM seeds per temperature yielded χₘ of 0.3046, 0.4069 and 0.3916 per meV at 615, 625 and 635 K. The first point failed drift, leaving the 625 K candidate inconclusive. The 16/20 Qₘ intersection was provisionally 627.22 [618.63–631.34] K with 1,459 unique roots in 1,500 resamples. Neither smaller pair reached 80%. No usable signed axial Binder sequence. Fewer than four comparable sizes and unresolved drift preclude constant, fixed Ising and Heisenberg fits and window tests. No bulk comparison to 660 K ASD or the cited 653 K experiment is warranted.

Independent L = 4 EX05 triples with 10k + 20k sweeps at 635 K gave e = −43.478 ± 0.196 and −43.415 ± 0.139 meV/spin, m = 0.4531 ± 0.0043 and 0.4485 ± 0.0026 for GNU Octave and Numba respectively. Both pass, as do χₘ, heat capacity and Qₘ. Short checks at 550 K on EX04 and 500 K on B05 were mixed. EX04 energy missed the 0.5 tolerance by 0.028. B05 magnitude differed by 0.0256 against 0.015. No general equivalence claim. Commercial MATLAB was not run.

## B · Exchange

Direct spin energies agree with all eight corners of the multiaffine Fourier exchange polynomial. Cumulative sums are 138.996, 180.848, 241.204, 181.556 and 223.356 meV. J₁ dominates the uniform sum but leaves planes decoupled. EX01 layer fluctuations peak at 375 [325–375] K. EX02 peaks at 525 [500–525] K, EX03 at an unresolved 725 K. EX04 has an A-type indicator at 600 [575–600] K. EX05 has a uniform indicator at 625 K. At 500 K, S(A) and S(0) are 162.86 and 2.71 for EX04, 1.95 and 192.15 for EX05. The interlayer AFM cutoff was already reported by Nieves, Sec. III, p. 224411-5 and Fig. 8.

All ±10% changes were screened on the same seven 25 K nodes at L = 8. The 5k + 10k pilots were insufficient. We prospectively selected 22 fresh 20k + 50k triples after screening, retaining every old result separately. Every accepted local bracket in the follow-up uses the longer schedule, including archived controls. Scaling J₄ by 0.9 and 1.1 gave 650 and 600 K, S₄ = −0.4 [−0.8, −0.4]. J₅ gave 600 and 650 K, S₅ = 0.4 [0.4, 0.4]. One grid step corresponds to 0.2 response units in the numerator. A collapsed interval reflects coarse grid selection. J₁–J₃ remain inconclusive.

The zero-temperature A minus FM gap equals 41.852 − 59.648α + 41.800β meV/spin. FM is favored for EX05, B05 and A125, A for EX04 and A150. At B05, 200 K, the minimum magnitude ESS per start was only 3.9–10.5. All nine chains retained m above A during measurement, but start dependence and slow relaxation preclude equilibrium inference. The sampled map describes channel dominance only. No first-order or thermodynamic boundary is established.

## Accounting

627 fresh chains, 19,958,016,000 attempts, including 618 Numba chains (5,929.74 s batch wall excluding compilation) and nine Octave chains (3,116.79 s sampling, overlapping). Prior regression suites and all five earlier ZIP checks passed. The external M07_raw.zip contains 6,060 verified members. [Digest](../../results/M07/SHA256SUMS). Future priorities are longer L = 20 sampling at 615 K, matched 5–10 K grids at L = 8 and 12, and independent long starts near competition. No M08 work.
