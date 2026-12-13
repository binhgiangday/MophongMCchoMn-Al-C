# Reproduce M07

Use the repository root, the M04 Python dependencies plus pandas, scipy, matplotlib, and GNU Octave with matlab/ on its path. Python 3.12 was used. The original plans and timings are immutable. Run new simulations in an empty M07 output tree in a separate checkout. Never overwrite historical plans or mix revisions on resume.

```bash
export OPENBLAS_NUM_THREADS=1
export PYTHONPATH="$PWD/python:$PWD/simulations/M03_validation:$PWD/simulations/M04_pilot:$PWD/simulations/M05_convergence:$PWD/simulations/M06_phase_transition:$PWD/simulations/M07_exchange"
D=simulations/M07_exchange
python "$D/test7.py"
python "$D/plots7.py"
```

For independent analysis in a scratch copy use the tracked tables, then run baseline7.py, summary7.py, follow7.py and plots7.py in that order. For a raw rebuild first check SHA256SUMS from results/M07 and extract M07_raw.zip at repository root. Run reduce7.py before these analyses. The historical control blocks, membership and flags come from results/M06. The new ZIP includes only M07 chains. audit() in archive7.py checks accounting without rewriting the archive. Creating a fresh archive requires an absent target.

For a fresh campaign, create the result subdirectories listed in results/M07/README.md and raw. Review protocol.md and the regressions in the log first. base7.py runs A, reference7('EX05') runs the independent reference. Confirm results with reduce7.py and baseline7.py. Run models7.py and test7.py before B. design7.py accepts the batch name and the measured aggregate proposals/s used for forecasting. The historical order was cut, refine, j45, j123, competition, long4, long5. Inspect preview7.py cut, preview7.py j45 j123 and preview7.py competition at the corresponding stages. Use reference7('EX04') and reference7('B05') in their respective stages. Use reduce7.py and summary7.py before the final two batches. Review the evidence before selecting any further runs. No new work is implied by this replay guide.

See [actual commands, versions and timings](../../milestones/M07_Exchange/EXECUTION.log). The first Octave driver ran from working files whose hashes are recorded before their commit c7b9556. Its JSON identifies the solver HEAD b0db351. The two paths use independent generators. A byte-identical ZIP across systems is not expected.
