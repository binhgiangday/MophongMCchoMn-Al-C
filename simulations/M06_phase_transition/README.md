# Reproduction · M06

Use the Python 3.12.14 and GNU Octave 9.4.0 environment described in [M05](../M05_convergence/README.md). From the Git root, set

```bash
export OPENBLAS_NUM_THREADS=1
export PYTHONPATH="$PWD/python:$PWD/simulations/M03_validation:$PWD/simulations/M04_pilot:$PWD/simulations/M05_convergence:$PWD/simulations/M06_phase_transition"
python simulations/M06_phase_transition/test6.py
python simulations/M06_phase_transition/evidence.py
python simulations/M06_phase_transition/figures6.py
```

Use a disposable export for rendering and reductions. These last two commands recreate derived tables and figures from committed M06 blocks and checks. No simulated trajectories are overwritten. Synthetic Octave test commands, actual batch arguments and validation runs are recorded in [EXECUTION.log](../../milestones/M06_PhaseTransition/EXECUTION.log).

The historical inputs needed to repeat reduce6.py are M04 temperature_scan.zip and the M05 raw_L8, raw_L12 and raw_L16 archives. Check SHA-256 against their original manifests. Verify M06_raw.zip with sha256sum -c SHA256SUMS from results/M06. Extract archives at repository root in an isolated copy, preserving relative paths. Keep plans and timings. Use an empty M06 statistics directory for reduce6.py. The raw packaging step archive6.py uses exclusive creation. Only use it to package a fresh run without an existing M06 ZIP.

Sampling was committed at 5aff7ee. Use that revision and recorded runtime with an empty results/M06/raw for fresh replication. Create results/M06 and its raw subdirectory before calling run6.py. Supply batch name, L, T, M05 schedule number, base seed and comma-separated starts. Reissue the identical command with matching plan and prefix to resume unfinished Numba batches. Completed batches refuse replacement. Two fork workers run independent chains. The Octave reference6 function needs matlab and simulations/M06_phase_transition on the Octave path and fresh reference seed folders. Solver, material, code and seed signatures live in the plan and raw headers. GNU Octave uses the batch MATLAB-compatible kernel. No proprietary MATLAB runtime is required.
