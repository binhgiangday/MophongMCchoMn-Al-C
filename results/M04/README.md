# M04 pilot archive

Use [the reproduction guide](../../simulations/M04_pilot/README.md), [technical report](../../milestones/M04_Pilot/REPORT_EN.md) and [execution log](../../milestones/M04_Pilot/EXECUTION.log). All physical results here are preliminary finite-size measurements.

| Directory | Contents |
|---|---|
| [validation](validation) | Octave fixtures, explicit replay, [gate record](validation/gates.json) with material and code hashes, [synthetic comparison](validation/comparison.csv), M03 physical cross-check |
| [performance](performance) | Per-seed JSON and [Octave](performance/octave.csv) and [Numba](performance/numba.csv) timings in seconds and attempted updates/s |
| [equilibration](equilibration) | 63 chains. Each case has a plan and per-chain diagnostic table. The small NPZ contains e, m, mz for the first replicate of each plotted start and T, keyed by seed |
| [temperature_scan](temperature_scan) | [Coarse](temperature_scan/coarse_summary.csv), [combined grid](temperature_scan/final_summary.csv) and [independent longer subset](temperature_scan/extended_summary.csv) with matching checks and discrete peak tables. The prefix final identifies the refined grid only. Separate longer run tables live in [extended8](temperature_scan/extended8) |

For each group join runs, moments and segments by seed. Plans identify revisions and sweep counts. Each row in moments is a chronological block mean, 20 per chain. The suffix _se denotes a delete-one-block jackknife standard error. Consult checks before use. Standard errors may be too small for slow channels. The peak table gives the grid maximizer, conditional bootstrap percentiles and adjacent grid temperatures. A boundary has only one actual neighbor.

## Raw data delivered separately from Git

Every ZIP entry has a repository-relative path. Each part has a JSON manifest and compressed NumPy archive carrying spins, sums, PCG64 state and float64 trace. Columns are e in meV/spin, normalized vector components in x,y,z order for m, A, C and G, then the fraction accepted. One sweep per row including equilibration. Synthetic NPZ entries append three component second moments and the first–last spin dot product. The ZIPs are separate workspace files to keep Git compact. All reported figures and the scan jackknife audit work from Git alone.

| File | Chains | Parts | SHA-256 |
|---|---:|---:|---|
| equilibration.zip | 63 | 288 | `e491ffb75f92b8eb10ed3fa74af8d173b161df8930ded0fade734112fddc3292` |
| temperature_scan.zip | 94 | 326 | `64e814d1c6db9f2aa37c1e624140ea6487a6141f5af3becc74974cad62eea41c` |
| extended8.zip | 9 | 126 | `7fe1317d5cfb5437d8ebc30c485de62a95cf98aa2831a06a0158ac5a11bb7715` |

## Figure index

| No. | Topic | Raster | Vector |
|---|---|---|---|
| 1 | Prescribed energies | [PNG](figures/fig01.png) | [SVG](figures/fig01.svg) |
| 2 | Throughput | [PNG](figures/fig02.png) | [SVG](figures/fig02.svg) |
| 3 | Energy trajectories | [PNG](figures/fig03.png) | [SVG](figures/fig03.svg) |
| 4 | Magnitude trajectories | [PNG](figures/fig04.png) | [SVG](figures/fig04.svg) |
| 5 | Signed and absolute easy-axis trajectories | [PNG](figures/fig05.png) | [SVG](figures/fig05.svg) |
| 6 | Autocorrelation | [PNG](figures/fig06.png) | [SVG](figures/fig06.svg) |
| 7 | ESS and blocking | [PNG](figures/fig07.png) | [SVG](figures/fig07.svg) |
| 8 | Magnetization and polarization | [PNG](figures/fig08.png) | [SVG](figures/fig08.svg) |
| 9 | Energy per spin | [PNG](figures/fig09.png) | [SVG](figures/fig09.svg) |
| 10 | Fluctuation estimators | [PNG](figures/fig10.png) | [SVG](figures/fig10.svg) |
| 11 | Specific heat | [PNG](figures/fig11.png) | [SVG](figures/fig11.svg) |
| 12 | Easy-axis Binder cumulant | [PNG](figures/fig12.png) | [SVG](figures/fig12.svg) |
| 13 | Staggered order | [PNG](figures/fig13.png) | [SVG](figures/fig13.svg) |
