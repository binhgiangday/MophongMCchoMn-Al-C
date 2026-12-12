# Reproducing the M04 pilot

Work at the repository root with full Git history. Recorded environment was GNU Octave 9.4.0 and Python 3.12.14. The pinned Python packages are in this directory. Use a fresh virtual environment.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r simulations/M04_pilot/requirements.txt
export OPENBLAS_NUM_THREADS=1
export PYTHONPATH="$PWD/python:$PWD/simulations/M03_validation:$PWD/simulations/M04_pilot"
octave-cli -qf --no-history --eval "addpath('tests','matlab','simulations/M03_validation'); run_m04_tests"
python simulations/M03_validation/statistics_mc.py
python tests/test_m04.py
python simulations/M04_pilot/verify.py
```

On a checkout with published fixtures the Octave test exports to a temporary directory. The Python test compares against the archived reference and reruns the synthetic tests without replacing prior outputs. Use a separate clean copy without the M04 outputs and with the five M04 output directories created to generate new fixtures, first Octave then Python. Never run tests under Python optimization that disables assertions.

* Regenerate the 13 figure pairs with `python simulations/M04_pilot/figures.py` in a disposable copy. This renders into the figures directory and uses the committed representative traces.
* With the three separate ZIPs in `results/M04`, add `--raw` to the verification command. Extraction is unnecessary for verification. To reanalyse all sweeps, extract the ZIPs at repository root in an isolated copy with no existing seed directories, retaining the plans. Call `summary.collect("final")` then `summary.summarize(data)` from Python for in-memory results. Other selectors are `coarse` and `extended`. Summary and archive CLIs use exclusive creation and expect new output paths.
* See [the transcript](../../milestones/M04_Pilot/EXECUTION.log) for every batch, seed base, cost estimate and command. Arguments after `pilot.py` are stage, unique batch name, schedule number, L, comma-separated temperatures, independent chains per start and first seed. Each MCS attempts L³ updates. The [protocol](protocol.md) defines the comparison rules. The validated core is at `7f61f5d`, timers at `c764116` and actual D/E plans at `082b9ce`. Changes to tracked solver or input files invalidate the pilot guard.
* To resume an interrupted batch, use its original clean revision, identical Python environment, validation record and plans together with the complete prefix of segments. Reissue the same logged command. The signature includes HEAD, so later report commits cannot resume earlier jobs. A fresh replication at a new revision needs a separate output location or copy and new plans. Preserve old files. Completed segments are loaded, never replaced.
* Octave JSON configurations can set `"kernel": "batch"` or `"kernel": "reference"` (default). For new timings in an empty performance directory use `addpath('matlab','simulations/M04_pilot'); time_octave` in Octave, then `python simulations/M04_pilot/performance.py` and `python simulations/M04_pilot/compile_time.py`. The sampling benchmark includes proposal generation and per-sweep recording.
