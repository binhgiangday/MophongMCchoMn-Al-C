# M07 prospective protocol

Branch from merged M06 (1f1a8b2). Run regression, hash, archive and eligibility checks first. Preserve M00 files, five-shell geometry, classical unit spins, zero field, no dipoles, periodic boxes, kᵤ from Section III and sequential random-site Metropolis. Use unchanged M04 Numba kernel and MATLAB batch reference under GNU Octave. Independent chains only. No fitting to literature, carbon, DFT or production use of hypothetical parameters.

## A before B

1. At 630 K, L=16 run S5 (40k burn + 100k measured), three FM and three random seeds separately. Replace 620 and 630 FM nodes in the M06 grid with S5, keep S4 elsewhere, check 625 separately against mixed S5. Never pool old failures with replacements.
2. At L=20 use S5 FM triples at 615,625,635 K. Review ESS, endpoints and uncertainty before any additions. Reserve about six billion attempts for B. No L=24 if even one additional S5 triple would exhaust this reserve.
3. Compare independent FM triples in Octave and Numba at L=4, 635 K using S3 (10k+20k). Follow M06 joint.compare (both pass, absolute difference within both tolerances and ≤4 combined SE).
4. Preserve M06 fit gate (four comparable, locally screened interior maxima L≥8, resolved shifts, stable fixed ν=0.63002 and 0.7112 vs constant and dropping smallest). Withhold intercept if inadequate. Check axial Binder and Q separately under M06 root rules.

## B

Freeze separate D models with original and scaled J, checksums and purpose. Before sampling each, compare exact Fourier corners and direct spin sums for FM/A/C/G. EX01–05 first, then isolated ±10% (4,5,1,2,3), then selected (α,β)=(1,.5),(1.25,1),(1.5,1) with EX04 and EX05 reused once. Priority within budget to EX04, EX05 and competition points. No dense grid. Representative L=4 Octave and Numba checks also on EX04 and a D point. L=8 coarse triples S2 (5k+10k) or longer, inspect data before refining. Test independent starts near competition. For EX01 track layer magnitudes. Choose χ_m for FM, χ_A for A and layer fluctuations for EX01. Do not infer a phase from one channel or extrapolate a sampled map. Compare m,e,Cv,FM,A,C,G on common temperature nodes. For S_i use identical L, seed count and grid, recompute ± and parent argmax in each independent bootstrap draw. Exclude changes of order, endpoint peaks and unreliable brackets. Flag resolution even for passed grid maxima. Optional L=12, ±20% only after review.

## Gates and costs

Reuse M05 and M06 protocols and code for all common channels including component moments, ESS ≥100, width ≥5τ, SE ratio, running/half stability, pair and start gates. Apply m tolerances to layer magnitude. Require ≥3 independent seeds per group, 20 chronological blocks, stratified jackknife with between-seed floor, 1500 joint seed/block draws and 2.5/97.5 percentiles. Require peak plus both adjacent nodes PASS. Preserve inconclusive channels, distributions and multiple roots. No interpolation of phase boundaries. Ranges exclude grid, size and model bias.

Target ~20 billion new updates with 2 CPU. Stage A Numba batches using M05 campaign with M07 output path, 12M/s measured M06 aggregate (6M/s single), 220 bytes/sweep plus reserve, resume via checked 5k segments and stop limits ≤2 billion per batch. Octave estimate 21k/s, 400 bytes/sweep. Record timings separately for overlapping work. Archive raw outside Git with hashes.

## Follow-up after 561 chains

The S2 screening grid fails local χ tests, notably the EX05 control. Preserve all pilot results. Spend 22 S4 triples on J4hi 550–625, J4lo 625–700, J5hi 600–700, J5lo 550–650 and EX04 550–625 at 25 K spacing around pilot features. Replace exactly those S2 triples in a second analysis regardless of outcome. Use the archived independent L8 EX05 S4 FM triples at 575 through 675 K on that grid. Retain S2 outside replacement windows. No pooling. Only report a J4/J5 response with three screened brackets entirely S4 and consistent FM order, using the original seven-node matched grids. Keep the S2-only comparison for all shells. Withhold J1–3 responses where S2 is insufficient. EX04 χ_A remains a separate indicator. 2,365,440,000 extra attempts, total 19,958,016,000 production attempts excluding test fixtures.
