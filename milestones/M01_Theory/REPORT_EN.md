# Milestone 1 — Theory and algorithm design

M01 specifies a future MATLAB-compatible Metropolis sampler for ideal equiatomic τ-MnAl. The model places one classical unit spin per primitive two-atom L1₀ cell and uses the five verified Nieves pair-exchange shells on a periodic tetragonal lattice. It uses a directed pair sum with a factor of one half, a z-axis anisotropy of 0.248412061 meV/spin, zero applied field and no dipolar interactions. Both directions of each incident bond change during a one-spin move, so the local energy change uses the full weighted neighbor-spin sum. Exchange is already defined for unit spins. The effective moment is used to convert normalized magnetization to A/m and magnetic polarization to T.

The design mixes single-site Metropolis kernels by choosing sites uniformly with replacement. The trial direction is uniform on the sphere, sampled using uniform azimuth and uniform cosine of the polar angle. A sweep comprises N attempts. The measurement protocol separates equilibration from sampling, records signed and magnitude-based FM and A/C/G-AFM observables, and distinguishes fluctuation-response susceptibilities from absolute-order-parameter peak estimators. The future convergence study evaluates lattice size, simulation length, temperature grid, exchange cutoff, independent replicates and correlated sampling error.

| Analytic check on the periodic 6³ lattice | Result |
| --- | ---: |
| Neighbors per spin | 26 |
| Coordination-weighted exchange sum (meV) | 223.356 |
| FM z energy (meV/spin) | −111.926412061 |
| FM x energy (meV/spin) | −111.678000000 |
| A-AFM z energy (meV/spin) | −87.922412061 |
| C-AFM z energy (meV/spin) | −32.578412061 |
| G-AFM z energy (meV/spin) | 110.721587939 |
| A-AFM minus FM, shells 1–5 (meV/spin) | +24.004 |
| A-AFM minus FM, shells 1–4 (meV/spin) | −17.796 |
| One spin rotated from z to x in FM z background (meV) | +223.604412061 |

C-AFM alternates in x and y and is aligned along z. The four-shell calculation is a deliberate range comparison. The results verify energies of prescribed collinear configurations. A ground-state determination, convergence and transition-temperature estimation remain open.

**PASS** in GNU Octave 9.4.0 for `test_analytic_configurations` and the M00 `test_input_data` regression, both with exit status 0. **NOT RUN** in MATLAB because its executable was unavailable. No Monte Carlo sampling was run. [Execution log](EXECUTION.log)

Nieves et al. (2017), *Physical Review B* 96, 224411, supplies the material inputs from Sections II and III, Table I and Eq. (3). The research assistant verified the material source using the supervisor-supplied PDF in M00. The Metropolis et al. (1953) article in *Journal of Chemical Physics* 21, 1087–1092 is cited using the supplied bibliographic details. Full text was inaccessible through both DOI routes in M01 due to proxy rejection. [Nieves DOI](https://doi.org/10.1103/PhysRevB.96.224411) · [Metropolis DOI](https://doi.org/10.1063/1.1699114) · [M00 verification](../../docs/source_verification_nieves2017.md)

[Vietnamese report](REPORT_VI.md) · [Algorithm](../../docs/algorithm_pseudocode.md) · [MATLAB specifications](../../docs/matlab_function_specification.md) · [Convergence plan](../../docs/convergence_plan.md)
