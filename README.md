# MophongMCchoMn-Al-C

**Nghiên cứu sự phụ thuộc nhiệt độ của tính chất từ trong vật liệu nam châm vĩnh cửu Mn–Al–C bằng phương pháp mô phỏng Monte Carlo**

*Temperature-dependent magnetic properties of Mn–Al–C permanent magnet materials investigated by Monte Carlo simulations*

The approximately 30-day research project aims to build an atomistic Monte Carlo model for τ-MnAl, establish numerical convergence, examine competing exchange interactions, and compute temperature-dependent magnetization, energy, susceptibility, specific heat, and critical temperature for comparison with literature. A MnAlC extension depends on validated composition-specific exchange data.

Milestone 0 standardizes input data and checks the analytic bulk energy. The Nieves τ-MnAl dataset is the sole simulation-eligible dataset. The research assistant independently verified it against the supervisor-supplied PDF. See the [source verification record](docs/source_verification_nieves2017.md).

From the repository root, run with GNU Octave:

```sh
octave --no-gui --quiet --eval "addpath('tests'); test_input_data"
```

With MATLAB R2016b or newer:

```sh
matlab -batch "addpath('tests'); test_input_data"
```

Older releases with `jsondecode` can run `addpath('tests'); test_input_data` in the MATLAB console. The batch option requires MATLAB R2019a or newer.

- [Báo cáo tiếng Việt](milestones/M00_Data/REPORT_VI.md)
- [English technical summary](milestones/M00_Data/REPORT_EN.md)
- [Milestone checklist](milestones/M00_Data/CHECKLIST.md)
- [Literature registry](data/source_registry.csv)
