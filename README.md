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

## Milestone 1

M01 develops the theoretical basis, algorithm and MATLAB function specifications for the future τ-MnAl solver. The independent analytic test checks the periodic six-cell lattice in each direction, collinear FM and AFM configurations, a four-shell range comparison and the local energy change.

```sh
octave --no-gui --quiet --eval "addpath('tests'); test_analytic_configurations; test_input_data"
```

- [Báo cáo lý thuyết tiếng Việt](milestones/M01_Theory/REPORT_VI.md)
- [English technical summary](milestones/M01_Theory/REPORT_EN.md)
- [Checklist](milestones/M01_Theory/CHECKLIST.md), [câu hỏi bảo vệ](milestones/M01_Theory/DEFENSE_QA.md) and [execution log](milestones/M01_Theory/EXECUTION.log)
- [Theory](docs/theory_monte_carlo.md), [algorithm pseudocode](docs/algorithm_pseudocode.md), [MATLAB specifications](docs/matlab_function_specification.md) and [convergence plan](docs/convergence_plan.md)

## Milestone 2

M02 implements the reproducible τ-MnAl Metropolis solver. Run the M00/M01 regressions and M02 tests together from the repository root.

~~~sh
octave --no-gui --quiet --eval "addpath('tests'); run_m02_tests"
~~~

- [Cách chạy và mục lục 15 hàm](matlab/README.md) · [Hướng dẫn đọc mã tiếng Việt](milestones/M02_MATLAB/CODE_WALKTHROUGH_VI.md)
- [Báo cáo tiếng Việt](milestones/M02_MATLAB/REPORT_VI.md) · [English technical summary](milestones/M02_MATLAB/REPORT_EN.md) · [Câu hỏi bảo vệ](milestones/M02_MATLAB/DEFENSE_QA.md)
- [Cấu hình smoke test](simulations/M02_smoke_test/config.json) · [Kết quả sơ bộ, chưa hội tụ](results/M02/README.md) · [Nhật ký kiểm thử](milestones/M02_MATLAB/EXECUTION.log)
