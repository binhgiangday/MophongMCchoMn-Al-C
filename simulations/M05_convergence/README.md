# Reproducing M05

Start at the repository root with full Git history. The M04 [package versions](../M04_pilot/requirements.txt) plus pandas 2.2.3 were used with Python 3.12.14, GNU Octave 9.4.0 and Linux. Do not disable Python assertions.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r simulations/M04_pilot/requirements.txt pandas==2.2.3
export OPENBLAS_NUM_THREADS=1
export PYTHONPATH="$PWD/python:$PWD/simulations/M03_validation:$PWD/simulations/M04_pilot:$PWD/simulations/M05_convergence"
octave-cli -qf --no-history --eval "addpath('tests','matlab','simulations/M03_validation'); run_m04_tests"
python simulations/M03_validation/statistics_mc.py
python tests/test_m04.py
python tests/test_m05.py
python simulations/M05_convergence/audit.py
```

The audit reads only tracked records. It reconstructs the published decision table, comparison and grid estimates including their resampling intervals. Run `python simulations/M05_convergence/plots.py` in an isolated copy to recreate the 15 figure pairs. This replaces rendered figures in that copy. Raw archives are unnecessary for those two commands.

## Full trajectories

Place the separately distributed raw_L*.zip files in results/M05. From that directory run `sha256sum -c SHA256SUMS`. Entries have repository-relative names. In a fresh export without seed directories, extract at repository root with overwrite disabled. For M04 small-lattice chains, extract M04 temperature_scan.zip at root too. The M04 audit with --raw additionally requires both other M04 ZIPs.

For new reductions use a separate output tree with existing plans, timing files, execution log and raw data but without derived CSVs. Keep the directory layout of results/M05. Run the following scripts in simulations/M05_convergence in order from the root using the Python environment above.

1. measure.py reads M04 and M05 trajectories. It emits chronological tables for the two phases, per-chain summaries, dynamics and diagnostics.
2. subsets.py compares matched windows. inference.py writes decisions, grid maxima and Octave comparisons. recommend.py provides trial schedules.
3. time_report.py summarizes measured clocks from the archived execution log and timing metadata. audit.py verifies numerical tables. package_raw.py is only needed to create new archives in a directory without existing ZIPs or manifests. plots.py renders from tracked data.

## Sampling and exact resume

Read [the prospective rules](protocol.md) first. Every actual command, including temperature lists, is in [the execution transcript](../../milestones/M05_Convergence/EXECUTION.log). The campaign CLI takes a unique batch name, L, case number, base seed, comma-separated temperatures, comma-separated starts, replicate count and optional stopping sweep. Seeds increment first by replicate, then by start, then by temperature. The first profile and first completed chain deliberately share seed 50000. All other new physical chains have distinct seeds. Screening uses screen.py followed by batch names.

The plans record exact revisions. Use the original revision and environment with matching prefix data and plan to resume an interrupted job. Do not combine partial records from different revisions. The writer rejects a changed plan and writes a timing record only for a successful batch. Completed batches cannot be relaunched in place. For independent replication use a separate work area with empty M05 outputs. Restore the committed protocol and corresponding sampling revision. Create the seven output subdirectories listed in the result index. Two independent workers share the machine, using the Linux fork start method. No individual chain uses simultaneous updates.

Run the separate reference experiment using `octave-cli -qf --no-history --eval "addpath('matlab','simulations/M05_convergence'); compare_reference"` only with empty reference seed folders. Its S1 runs are small independent jobs. Incomplete Octave jobs have no reference.json completion record. The long Numba runs are checkpointed. New runtime measurements depend on machine and contention.

All scientific inputs are frozen at the validated M04 hashes. The prospective M05 protocol was committed at ea165fb. The Numba driver was committed at 72970a2 and the Octave driver at e16fbb6. Use the latter for the second set of Numba batches. The historical driver and model can be checked with Git even after analysis commits.
