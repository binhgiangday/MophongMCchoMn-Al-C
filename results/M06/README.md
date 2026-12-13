# M06 numerical evidence

Read the [Vietnamese report](../../milestones/M06_PhaseTransition/REPORT_VI.md), [decision record](../../milestones/M06_PhaseTransition/TC_DETERMINATION.md), [protocol](../../simulations/M06_phase_transition/protocol.md) and [reproduction guide](../../simulations/M06_phase_transition/README.md).

| Folder | Evidence |
|---|---|
| [mcs](mcs) | M05 driver format. Each plan has solver, revision, material, runtime, seeds and SHA-256. Timings give wall and worker costs. |
| [statistics](statistics) | [Seed records](statistics/chains.csv), [20 ordered blocks per seed](statistics/blocks.csv), [diagnostics](statistics/checks.csv), [independent schedule comparisons](statistics/confirmation.csv), [raw file manifest](statistics/manifest.csv) |
| [critical_scan](critical_scan) | [All estimates and flags](critical_scan/decisions.csv), including longer checks and Octave |
| [finite_size](finite_size) | [FM grid](finite_size/scan.csv) and [transition evidence](finite_size/evidence.csv) |
| [peak_analysis](peak_analysis) | [Grid candidates](peak_analysis/peaks.csv) include boundary extrema, conditional bootstrap limits and actual nodes |
| [binder](binder) | [Crossing diagnostics](binder/crossings.csv) give unique, multiple and absent roots. Missing includes draws without a testable interval |
| [scaling](scaling) | [Fit eligibility](scaling/sensitivity.csv). NA means no supported fit |
| [magnetic_order](magnetic_order) | [Polarization and structure factors](magnetic_order/derived.csv). S_m is S(0), followed by S_A, S_C, S_G. Staggered fluctuations are chi_A, chi_C, chi_G in decisions |
| [backend_comparison](backend_comparison) | [Independent 635 K comparison](backend_comparison/results.csv) using GNU Octave and Numba on L=4 |
| [figures](figures) | Raster and vector graphics reconstructed from tracked tables |

Numba-M04 and Numba-M05 identify historical outputs. Plain Numba and Octave identify new chains. The mixed group combines equal-length independent chains with distinct starts. Look up actual_start by seed. Energies are meV/spin, T in K, reduced fluctuations in inverse meV, heat capacity in meV/spin/K, polarization in T. Times are seconds. Acceptance and the normalized magnetic orders are dimensionless. The suffix 2 or 4 on signal names means a raw moment. Flags, SE, worst τ and minimum ESS retain the [M05 definitions](../../milestones/M05_Convergence/CONVERGENCE_DECISIONS.md).

The separate M06_raw.zip contains all new trajectories with repository-relative paths. [SHA256SUMS](SHA256SUMS) authenticates the downloaded bytes against the recorded digest. Numba part headers identify the 14 trace columns, phase limits, SHA and previous header. Octave phase CSVs have the same order, e then the x,y,z components of m,A,C,G then acceptance. Schedules are in sweeps, one row per sweep. Historical ZIPs are separate.

| Figure | Subject | PNG | SVG |
|---|---|---|---|
| 1 | Magnetization | [PNG](figures/fig01.png) | [SVG](figures/fig01.svg) |
| 2 | Energy | [PNG](figures/fig02.png) | [SVG](figures/fig02.svg) |
| 3 | Magnitude fluctuations | [PNG](figures/fig03.png) | [SVG](figures/fig03.svg) |
| 4 | Axial estimators | [PNG](figures/fig04.png) | [SVG](figures/fig04.svg) |
| 5 | Heat capacity | [PNG](figures/fig05.png) | [SVG](figures/fig05.svg) |
| 6 | Axial Binder | [PNG](figures/fig06.png) | [SVG](figures/fig06.svg) |
| 7 | Vector ratio | [PNG](figures/fig07.png) | [SVG](figures/fig07.svg) |
| 8 | Crossings | [PNG](figures/fig08.png) | [SVG](figures/fig08.svg) |
| 9 | Finite-size indicators | [PNG](figures/fig09.png) | [SVG](figures/fig09.svg) |
| 10 | Scaling | NOT AVAILABLE | insufficient sizes |
| 11 | Magnetic order | [PNG](figures/fig11.png) | [SVG](figures/fig11.svg) |
| 12 | ESS and uncertainty | [PNG](figures/fig12.png) | [SVG](figures/fig12.svg) |
| 13 | Peak extraction | [PNG](figures/fig13.png) | [SVG](figures/fig13.svg) |
| 14 | Solver comparison | [PNG](figures/fig14.png) | [SVG](figures/fig14.svg) |
| 15 | Published reference context | [PNG](figures/fig15.png) | [SVG](figures/fig15.svg) |
