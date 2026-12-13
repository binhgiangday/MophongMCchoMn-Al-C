# M08 · Experimental comparison and MnAlC feasibility

**The L = 20 magnitude fluctuation peak at 625 K passes the local screening rule. The bulk Curie temperature remains inconclusive.** No additional exchange dataset is ready for physical simulation. The evidence supports comparisons at specified temperatures and compositions, with particularly important differences between the two carbon-bearing reference systems.

[Results and plots](../../results/M08/README.md) · [Reference values](../../data/reference_values.csv) · [Source audit](SOURCE_VERIFICATION.md) · [Eligibility and unsent request](MNALC_FEASIBILITY.md) · [Reproduction](../../simulations/M08_comparison/README.md)

## Targeted completion

We checked the M07 archives and tables. They contain 627 new chains and 19,958,016,000 attempts, with screened magnitude peaks at 625, 635 and 625 K for L = 8, 12 and 16. The L = 20 candidate failed because of drift at 615 K. The single provisional Qm crossing was 627.22 K. On the L = 8 grid with 25 K spacing, the 0.9/1.1 multipliers gave 650/600 K for J4 and 600/650 K for J5. These hypothetical perturbations describe sensitivity only. Nieves already reported interplane antiferromagnetism for the four-shell truncation.

The only new calculation used the validated float64 Numba kernel, periodic zero-field Nieves model, FM initialization and three independent seeds 81001–81003 at L = 20, 615 K. We used 80,000 equilibration and 200,000 measurement sweeps per seed, replacing the old triple without pooling. The four bounded waves took 1,241.18 s for 6.72 billion attempted updates, about 5.41 million/s. The entire command took 1,246.92 s while source research proceeded concurrently. The campaign was capped at one triple. No numerical overall CPU allocation was specified, so a precise percentage of available resources cannot be established.

The first-half and full estimates of χm were 0.280121 and 0.282658 meV⁻¹. The shift of 0.002537 is below the 0.042399 allowance, compared with the old shift near 0.060. SE was 0.015911, minimum underlying ESS 312.48 and maximum pairwise z 1.432. All m and m² channels passed. The m, m² and m⁴ SE ratios for 20 versus 40 blocks ranged from 0.756 to 1.174. The Binder statistic along z remains unreliable with minimum ESS 18.53. No additional random-start check was run at S6.

| L | Magnitude peak (K) | Central 95% grid selections (K) | Heat capacity candidate (K) |
|---:|---:|---|---|
| 8 | 625 | 620–635 | 590 unresolved |
| 12 | 635 | 615–635 | 615 |
| 16 | 625 | 620–630 | 620 |
| 20 | 625 | 625–635 | 615 boundary |

The primary maximum is bracketed. Its L = 20 grid is only three points wide, spaced by 10 K instead of 5 K locally at smaller sizes. Of 1,500 nested bootstrap selections, 1,052 chose 625 K and 448 chose 635 K at the upper edge. No extra point was needed for the local rule. Heat capacity remains unbracketed. The 16–20 Qm crossing at 627.22 K remained provisional, with 1,491 unique roots and a conditional 619.13–631.56 K interval. Smaller pairs had 1,149 and 1,042 unique roots, both below the required 1,200. No Binder interval qualified.

[Fixed-exponent checks](../../results/M08/baseline_completion/fits.csv) gave trial intercepts 627.46 K (Ising, ν=0.63002) and 627.30 K (Heisenberg, ν=0.7112). The constant model gave 627.50 K. All three had RMS residuals near 4.33 K. Dropping L = 8 changed the fixed-exponent intercepts to 614.99 and 613.36 K and left just one residual degree of freedom. The grid does not resolve a systematic shift. We therefore report no thermodynamic-limit estimate or bulk percentage error.

## Comparisons

We inspected 13 full articles and the Javaid supplement. For Koch we could check only metadata and the abstract. The [source table](../../results/M08/literature_verification/sources.csv) identifies local copies by hash. The 107 reference entries and 486 graphical readings are separate. The latter include repeated detail views and unresolved groups.

- Nieves reports 660 K for 40³ ASD and cites 653 K from Koch. The exact experimental sample for that number is unverified. Figure 8 separately uses Kuo and Pareti. At roughly 302 K the plotted ideal ASD ratio is 0.801 with a graphical allowance of 0.008. The Mn55Al45 series at 0.8 T reads about 0.937 near 300 K. Normalization follows the published axes. Different fields, samples and estimators preclude a pooled curve error.
- Our L = 8 M05 estimate at 300 K is 0.81071 ± 0.00030 SE. The effective moment and cell volume give 1.01508 T aligned and 0.82294 T at 300 K. The difference from Javaid's equiatomic 0.81 T is +12.94 mT, with a sampling-only 95% range of 12.24–13.70 mT holding the reference fixed. This excludes rounding and model uncertainty. Illustrative cubic Callen–Callen scaling gives 0.805 MJ/m³, an anisotropy field of 1.955 MA/m or 2.457 T after multiplication by μ₀. Perfect remanence and a rectangular loop with sufficient coercivity through 327.4 kA/m would give an ideal 134.73 kJ/m³. Javaid uses a 0.7 magnetization factor. Equilibrium sampling does not establish coercivity.
- Javaid Table 1 gives MC temperatures 600, 630 and 610 K for Mn100Al100, Mn104Al96 and Mn104Al96C2. Room-temperature polarizations are 0.81, 0.80 and 0.78 T. The last composition contains 0.9901 at.% C. The drop of 20 K on adding C to the Mn-rich host is specific to that pair of cells. The supplement lists signed moments of 2.37, −3.01 and −2.02 μB for normal, antisite and C-neighbor environments. These signs describe orientation.
- Kim Table 3 uses a 50:50 metal host. Mean-field Tc falls from 685 to 572 K between 0 and 3.03 at.% C. Modeled 300 K specific magnetization drops from 137.96 to 126.42 emu/g and anisotropy from 1.11 to 1.01 MJ/m³. No density conversion was assumed.
- Pasko's Mn54Al44C2 ribbon was cycled at 1.4 T and 5 K/min. Heating reveals structural conversion near 786 K. On cooling the ferromagnetic extrapolation gives 592 K and the paramagnetic Curie–Weiss intercept 610 K. Reported coercivities are 0.19 T at 300 K and 0.23 T at 100 K. The four-page copy ends at Figure 5. We extracted 118 main markers per branch and kept 79 inset readings separate. Crew, Kohmoto and Jian provide additional processing-specific measurements, documented in [samples](../../data/experimental/samples.csv).

## Eligibility and next research decision

Only the original Nieves model satisfies [all ten criteria](../../results/M08/exchange_dataset_qualification/gates.csv). Javaid S2 yields three visible centers for the ideal system and six and ten regions for the two defect systems. Neither pair identities nor multiplicities follow from these projections. The TB2J 0.7.6 exporter and VAMPIRE 6.0 implementation establish default software behavior. The authors' conversion, cutoff, indexed interactions, relaxed structures, moment assignments and site anisotropy remain unverified. Edström, Anand and Adhikary also have unresolved transfer details. Choi gives an aggregate. Kim and Pasko are property references.

No new DFT, exchange tuning, MnAlC implementation, pilot, scan, Figure 14 or outgoing email. Commercial MATLAB was **NOT RUN**. GNU Octave and Python regressions ran, with Python analysis and Numba production. Nine earlier ZIPs and all 336 members of the new external archive were checked. The next research priorities are to request the indexed files, verify the original Koch experiment and resolve the upper grid edge and slow directional modes before scaling further. M09 has not started.
