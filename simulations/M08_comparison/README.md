# Reproducing M08

Linux, project root, Python 3.12.14, NumPy 2.3.5, Numba 0.68.1, pandas 2.2.3, Matplotlib 3.10.8. Optional extraction uses PyMuPDF 1.26.6, SciPy 1.17.0 and Pillow 13.0.0. GNU Octave 9.4.0 ran the MATLAB-compatible suites. See [log](../../milestones/M08_Comparison/EXECUTION.log) and [walkthrough](../../milestones/M08_Comparison/CODE_WALKTHROUGH_VI.md).

## Table-based analysis on a clean checkout

Use the project Python environment. The default analysis reads committed blocks, checks and readings, including those inherited from earlier milestones. It regenerates the grid, fits, comparisons and plots without articles, ZIPs or a new simulation.

```bash
export PYTHONPATH="$PWD/python:$PWD/simulations/M03_validation:$PWD/simulations/M04_pilot:$PWD/simulations/M05_convergence:$PWD/simulations/M06_phase_transition:$PWD/simulations/M07_exchange:$PWD/simulations/M08_comparison"
export OPENBLAS_NUM_THREADS=1
d=simulations/M08_comparison
python "$d/baseline8.py"
python "$d/compare8.py"
python "$d/plots8.py"
python "$d/test8.py"
sha256sum -c results/M08/analysis.sha256
```

The checksums cover the 51 selected tables and plots in this environment. Fonts, renderer and package versions can affect figure bytes. With access to the same literature copies, place them outside the checkout using [the aliases and hashes](../../results/M08/literature_verification/sources.csv). Run `python "$d/catalog8.py" "$SOURCE_DIR"`, `python "$d/qualify8.py"` and `python "$d/digitize8.py" "$SOURCE_DIR"` before the comparison step. Catalog entries and some marker locations are manual transcriptions. Independent source verification still requires reading the papers.

## Archive and simulation paths

Check external archives with `(cd results/M08 && sha256sum -c SHA256SUMS)` and equivalent M05–07 commands. With the M04 ZIPs available, `python "$d/audit8.py"` also checks M04 digests and M07 conclusions. For raw reduction, extract M08_raw.zip at the repository root in a fresh copy and run `python "$d/baseline8.py" --raw`. The --archive option creates a new ZIP only if none exists.

For a **new** simulation use a separate clean checkout at 73699762d987e45207b580258a0b967dac94a101, the prospective run revision. Set the paths above from that root, create results/M08/baseline_completion and run `python "$d/run8.py"`. Reissue at the same revision after interruption. Requires two Linux worker slots and room for raw checkpoints and the ZIP. The historical M05 guard compares the entire data tree with the validated version. The later reference catalog intentionally changes that tree. Do not weaken the guard. Use the final M08 analysis scripts on the newly generated raw tree, plan and wave logs in an isolated copy in place of the original campaign outputs. Timings and ZIP metadata are run specific.

For the Octave suite use `octave-cli -qf --no-history --eval "addpath('tests','matlab','simulations/M03_validation'); run_m04_tests"`. The log's run_octave is a wrapper for this path setup and evaluation.
