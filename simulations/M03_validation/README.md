# Reproduce M03

Run from the repository root with GNU Octave 9.4.0. The archived output directories are protected against replacement. For fresh runs use a clean checkout of the benchmark code at 41aff37 with an empty results/M03 directory. The final tests and Python analysis are in the M03 PR. Each seed CSV has one row per sweep, measurement=0 for equilibration and 1 for retained samples. JSON files specify the exact code revision, runtime, parameter values, timing and seed. Synthetic systems A/B/C use the production sweep directly. D and P load the verified dataset. All scans are exploratory.

~~~sh
octave-cli -qf --no-history --eval "addpath('tests','matlab','simulations/M03_validation'); run_m03_tests"
octave-cli -qf --no-history --eval "addpath('matlab','simulations/M03_validation'); validate_cases('A')"
~~~

Repeat the second command for B, D, C and P. For the end-to-end profile substitute profile_solver for validate_cases('A'). Use Python with NumPy, SciPy and Matplotlib to test statistics and regenerate summaries and plots from the archived CSVs.

~~~sh
python3 simulations/M03_validation/statistics_mc.py
python3 simulations/M03_validation/analyze.py A B C D P
~~~

[Plan](plan.json) · [Criteria](criteria.md) · [Results and interpretation](../../milestones/M03_Validation/REPORT_VI.md)
