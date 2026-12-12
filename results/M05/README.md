# M05 · Convergence archive

All L are cell counts on each axis. T is in K. A sweep has L³ attempts. Data sources are in the backend column or the linked chain/plan. All physical inputs are the verified Nieves2017 five-shell model. Use [the report](../../milestones/M05_Convergence/REPORT_VI.md), [decision guide](../../milestones/M05_Convergence/CONVERGENCE_DECISIONS.md) and [reproduction instructions](../../simulations/M05_convergence/README.md). All temperatures selected here are finite-size diagnostics.

| Folder | Reading order |
|---|---|
| [mcs](mcs) | Each batch has plan.json with seeds, exact configuration, backend revision, runtime and input hashes, plus timings.json. [Diagnostics](mcs/diagnostics.csv) are per seed and channel. [Window comparisons](mcs/windows.csv) are correlated within a seed. |
| [equilibration](equilibration) | [Burn-in blocks](equilibration/blocks.csv) are separate from measured blocks. [Trajectories](equilibration/traces.csv) show consecutive 100-sweep averages, including burn-in, keyed by seed and endpoint. |
| [statistics](statistics) | [Chain index](statistics/chains.csv), [measurement blocks](statistics/blocks.csv), [selected ACF lags](statistics/acf.csv), [timing categories](statistics/times.csv) and [per-file SHA-256 manifest](statistics/manifest.csv). |
| [finite_size](finite_size) | [Decisions](finite_size/decisions.csv) include mean, one SE, jackknife SE, between-seed SE, bootstrap percentiles, worst τ and ESS, block width, seed IDs, start, schedule and flags. [M06 trial lengths](finite_size/M06_candidates.csv) are conditional planning estimates. |
| [temperature_step](temperature_step) | [Extrema](temperature_step/peaks.csv) by size, estimator and actual nodes. A candidate at a boundary is unresolved. Bootstrap limits exclude model, grid, size and drift uncertainty. |
| [backend_comparison](backend_comparison) | [Reference timing and parameter records](backend_comparison/octave.csv) and [independent backend checks](backend_comparison/comparison.csv). Only the GNU Octave records come from MATLAB-compatible .m execution. |
| [figures](figures) | Recreated directly from tracked tables by plots.py. Each figure names its backend. |

## Column conventions

e = H/N in meV/spin. m is the normalized magnitude, mz is signed, abs_z is its absolute value. orient is the mean absolute direction cosine. Squared and fourth-power columns contain raw moments before subtraction. A/C/G are normalized staggered magnitudes. Acceptance is a fraction. The reversal proxy counts changes of sign between retained samples with absolute direction cosine greater than 0.5. The blocks in each phase are chronological, numbered 1 through 20 independently per seed.

Reduced chi_m, chi_abs and chi_z are in inverse meV. Cv is in meV/spin/K. Only the signed estimator represents a longitudinal response under adequate canonical sampling. Point estimates flagged INCONCLUSIVE remain visible for audit. The column passed_channels counts seed-by-moment checks. The value se uses the larger of the stratified jackknife and the between-seed SE. The bounds low and high use 1,500 hierarchical bootstrap draws. Prefixes, overlapping grids and longer diagnostic campaigns are kept distinct.

## Raw archives

The separately delivered raw_L*.zip files contain all new trajectories, including checkpoints. See [SHA256SUMS](SHA256SUMS). The paths in each archive start at repository root. Each phase has separate files. For Numba each part contains a JSON header and a compressed NPZ with trace, spins, sums and PCG64 state. Octave stores two phase CSVs and a JSON header per seed. Trace columns are e, mx, my, mz, Ax, Ay, Az, Cx, Cy, Cz, Gx, Gy, Gz, acceptance. The earlier L = 6 chains remain in the M04 archive. They are excluded from M05 costs.

## Figures

| No. | Quantity | Raster | Vector |
|---|---|---|---|
| 1 | Energy relaxation | [PNG](figures/fig01.png) | [SVG](figures/fig01.svg) |
| 2 | Magnetization relaxation | [PNG](figures/fig02.png) | [SVG](figures/fig02.svg) |
| 3 | Running means | [PNG](figures/fig03.png) | [SVG](figures/fig03.svg) |
| 4 | Autocorrelation | [PNG](figures/fig04.png) | [SVG](figures/fig04.svg) |
| 5 | Effective samples | [PNG](figures/fig05.png) | [SVG](figures/fig05.svg) |
| 6 | Block standard errors | [PNG](figures/fig06.png) | [SVG](figures/fig06.svg) |
| 7 | Magnetization | [PNG](figures/fig07.png) | [SVG](figures/fig07.svg) |
| 8 | Energy | [PNG](figures/fig08.png) | [SVG](figures/fig08.svg) |
| 9 | Susceptibility estimators | [PNG](figures/fig09.png) | [SVG](figures/fig09.svg) |
| 10 | Specific heat | [PNG](figures/fig10.png) | [SVG](figures/fig10.svg) |
| 11 | Binder statistic | [PNG](figures/fig11.png) | [SVG](figures/fig11.svg) |
| 12 | Staggered order | [PNG](figures/fig12.png) | [SVG](figures/fig12.svg) |
| 13 | Finite-size candidates | [PNG](figures/fig13.png) | [SVG](figures/fig13.svg) |
| 14 | Temperature resolution | [PNG](figures/fig14.png) | [SVG](figures/fig14.svg) |
| 15 | GNU Octave and Numba | [PNG](figures/fig15.png) | [SVG](figures/fig15.svg) |
