# M04 · Backend validation record

**PASS for pilot use.** The MATLAB implementation executed by GNU Octave remains the reference. See the [prospective protocol](../../simulations/M04_pilot/protocol.md), [transcript](EXECUTION.log), [fixtures](../../results/M04/validation) and [all 14 comparisons](../../results/M04/validation/comparison.csv). The tests and protocol were committed at `7f61f5d` before using the accelerated code for τ-MnAl pilots. A tolerance screen can detect discrepancies of relevant size. It cannot establish formal statistical equivalence.

## Deterministic gates

| Check | Required | Observed |
|---|---|---|
| Geometry, L = 6 | Exact arrays | PASS for coordinates, all 26 ordered offsets and weights, and 216 × 26 indices after subtracting one from Octave indices |
| Total energy and local differences | Absolute error ≤ 10⁻⁸ meV | PASS for all five states and 216 proposals. Largest replay ΔE difference 0 in float64 |
| Easy-axis energy | Error ≤ 10⁻¹¹ meV/spin | PASS for (Hₓ − H_z)/216 = 0.24841206116 |
| Metropolis decisions | Every proposal identical | PASS, 134 accepted out of 216 at 650 K |
| End state | Spin components and normalized magnetization within 10⁻¹¹, H and summed spin within 10⁻⁸ | PASS |
| Observable scaling | Absolute 10⁻¹¹ plus relative 10⁻¹⁰ | PASS for 18 entries, including normalized e, m, axial moments, polarization in T, reduced fluctuations, heat capacity, Binder and staggered quantities |
| Correlation | M03 direct comparison | PASS for e and all three m components on the eight-row fixture |
| Restart | Identical continuation, reject incompatible input | PASS in both runtimes |

| Pattern | FM z | A z | C z | G z | FM x |
|---|---:|---:|---:|---:|---:|
| Both engines, meV/spin | −111.926412061 | −87.922412061 | −32.578412061 | 110.721587939 | −111.678000000 |

The Octave exporter uses seed 4101 and writes the starting array and explicit [one-based site, proposed x, y, z, acceptance U] with 17 significant digits. Both kernels read the current state after each decision. No assumption about shared random streams is needed. Seed 4102 supplies the separate short measurement fixture. The M02–03 tests also check direct H recomputation and the batch path. The new magnitude variance channels use the same moment formula as axial fluctuations with a different input signal. They are covered by the block reconstruction audit, outside the 18-entry Octave comparison.

A batch restart at sweep 6 reproduced state and trace and rejected a kernel switch. Seed 4200 in Python gave bitwise identical traces, sums, spins and PCG64 state when interrupted at sweep 47 of 160. Changing T or damaging the NPZ in a temporary directory caused rejection. Runtime, revision, configuration, input hashes and predecessor metadata must be consistent on resume. Earlier checkpoints lacking the kernel field must remain with their original code.

## Independent canonical tests

All parameters in this section are **synthetic**. The Python fixtures use thermal energy 1 in arbitrary consistent units. Each chain discards 200 sweeps. Use 100-sweep blocks and at least 20 complete blocks per comparison per engine. Require width ≥ 5 maximum estimated integrated correlation times. Require each mean within four block SE of its exact target and absolute independent difference divided by the quadrature sum of SEs ≤ 4. The largest between-engine score was 1.934. The largest estimated τ was 2.441 sweeps. Bounds are diagnostic, with no multiple-testing inference. Independent Octave A and B data come unchanged from M03. The new uniaxial test uses fresh independent chains in both engines.

* **A · PASS.** Two chains of 2,000 retained sweeps for 16 independent spins with zero exchange and anisotropy. Seeds 4300–4301. All moves accepted, E and heat capacity zero. Component means target zero and one-spin component second moments target 1/3. Mean squared magnetization 0.06173 ± 0.00100 against 1/16, Octave 0.06334 ± 0.00100.
* **B · PASS.** Three chains of 4,000 retained sweeps at each x = J/(kBT), seeds 4302–4316 in increasing x. For C = s₁·s₂, H = −JC and ⟨C⟩ = coth(x) − 1/x with limit zero. Compare at matching x since the absolute energy scale can differ. The energy identity was checked every sweep.

| x | Exact | Numba ± SE | Octave ± SE |
|---:|---:|---:|---:|
| −2 | −0.53731 | −0.53474 ± 0.00594 | −0.53691 ± 0.00547 |
| −1 | −0.31304 | −0.32160 ± 0.00599 | −0.32097 ± 0.00561 |
| 0 | 0 | 0.00092 ± 0.00502 | −0.00337 ± 0.00558 |
| 1 | 0.31304 | 0.30930 ± 0.00590 | 0.31897 ± 0.00561 |
| 2 | 0.53731 | 0.55121 ± 0.00587 | 0.53523 ± 0.00582 |

* **Uniaxial · PASS.** For one spin with H = −2u² and u = s_z, the solid-angle measure is uniform in u on [−1,1]. Evaluate Iₖ = ∫ uᵏ exp(2u²) du numerically on that interval, then divide by I₀. Use two chains of 4,000 retained sweeps, Python 4317–4318 and Octave 4111–4112. Both engines check H directly.

| Moment | Quadrature | Numba ± SE | Octave ± SE |
|---|---:|---:|---:|
| u² | 0.531265 | 0.546505 ± 0.006683 | 0.539802 ± 0.006718 |
| u⁴ | 0.382816 | 0.399290 ± 0.007525 | 0.392490 ± 0.007278 |

## Physical cross-check and workload

[M03 Octave versus case 3](../../results/M04/validation/mnal_check.csv) retains all three starts, temperatures and four channels, including Octave reliability flags. For FM starts the respective mean magnitudes at 300, 650 and 900 K are approximately 0.817/0.813, 0.334/0.329 and 0.141/0.142. These different schedules with weak axial sampling give a descriptive check only. Axial equilibrium at 300 K is INCONCLUSIVE.

Budget correction to the prospective note, retained for audit. The 209,664 timed attempts cover both Octave paths. Including the third path gives 3 × 2 × 8 × (216 + 512 + 1728 + 4096) = 314,496, plus 216 discarded warm-up attempts. Both the validation and timing batches were below five million attempts. Timing results and limitations are in [REPORT_EN](REPORT_EN.md).
