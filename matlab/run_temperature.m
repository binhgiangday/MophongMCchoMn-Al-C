function [result, state, trace] = run_temperature(cfg, lattice, neighbors, weights, material, state)
% Sample canonical spins at one T (K), one row per measurement after equilibration.
% H is in meV and trace.e is H/N. A checkpoint includes trace and the exact RNG state.
% Tiếp tục từ sweep kế tiếp; dùng cùng lưới ghi mẫu và kiểm tra tổng lũy kế.
started = tic;
if nargin < 6
    state = [];
end
validateattributes(cfg.T, {'numeric'}, {'scalar','real','finite','positive'});
validateattributes(cfg.nEquil, {'numeric'}, {'scalar','integer','finite','nonnegative'});
validateattributes(cfg.nMeasure, {'numeric'}, {'scalar','integer','finite','positive'});
validateattributes(cfg.stride, {'numeric'}, {'scalar','integer','positive','<=',cfg.nMeasure});
validateattributes(cfg.seed, {'numeric'}, {'scalar','integer','nonnegative','<=',2^32-1});
validateattributes(cfg.checkEvery, {'numeric'}, {'scalar','integer','finite','positive'});
validateattributes(cfg.checkpointEvery, {'numeric'}, {'scalar','integer','finite','nonnegative'});
assert(~cfg.resume || ~isempty(cfg.checkpointPath), 'Resume needs a checkpoint path.');
assert(cfg.checkpointEvery == 0 || ~isempty(cfg.checkpointPath), ...
    'Periodic checkpointing needs a checkpoint path.');
if ~isfield(cfg,'kernel')
    cfg.kernel = 'reference';
    if isstruct(state) && isfield(state,'batchDraws') && state.batchDraws
        cfg.kernel = 'batch';
    end
end
assert(any(strcmp(cfg.kernel,{'reference','batch'})), 'Invalid kernel.');
total = cfg.nEquil + cfg.nMeasure;
last = total;
if isfield(cfg,'stopAfterSweep')
    validateattributes(cfg.stopAfterSweep, {'numeric'}, {'scalar','integer','>=',0,'<=',total});
    last = cfg.stopAfterSweep;
end
assert(last == total || ~isempty(cfg.checkpointPath), 'Stopping early needs a checkpoint path.');

% The fingerprint excludes only operational checkpoint controls.
signature = rmfield(cfg, intersect(fieldnames(cfg), ...
    {'checkpointEvery','checkpointPath','resume','stopAfterSweep'}));
signature.material = material;
signature.dims = lattice.dims;
signature.offsetWeights = weights;
signature.runtime = version;
recorded = 0;
elapsed = 0;
completed = 0;
trace.sweep = zeros(floor(cfg.nMeasure/cfg.stride),1);
trace.e = trace.sweep;
trace.m = zeros(numel(trace.sweep),3);
trace.mAFM = nan(numel(trace.sweep),3,3);
if cfg.resume
    assert(isempty(state), 'Cannot supply an initial state when resuming.');
    loaded = load(cfg.checkpointPath, 'snapshot');
    checkpoint = loaded.snapshot;
    assert(checkpoint.schema == 1 && isequaln(checkpoint.signature,signature), ...
        'Checkpoint is incompatible with this runtime, model or run configuration.');
    state = checkpoint.state;
    assert(state.batchDraws == strcmp(cfg.kernel,'batch'), 'Checkpoint kernel mismatch.');
    completed = checkpoint.completed;
    recorded = checkpoint.recorded;
    elapsed = checkpoint.elapsedSeconds;
    assert(completed <= last && recorded == floor(max(0,completed-cfg.nEquil)/cfg.stride) && ...
        state.attempted == completed*lattice.N && state.accepted <= state.attempted, ...
        'Checkpoint counters disagree with requested sweep or trace.');
    trace = checkpoint.trace;
    indices = cfg.nEquil + (1:recorded)'*cfg.stride;
    assert(isequal(trace.sweep(1:recorded),indices), 'Checkpoint sample indices do not match.');
    validate_state(state, lattice, neighbors, weights, material.ku);
    initialRng = checkpoint.initialRng;
    rng(checkpoint.rngState);
else
    rng(cfg.seed, 'twister');
    initialRng = rng;
    if isempty(state)
        state = struct('spins',initialize_spins(lattice,cfg.initialization,cfg.axis));
    end
    assert(isequal(size(state.spins),[lattice.N 3]) && ...
        all(abs(sum(state.spins.^2,2)-1) < 1e-12), 'Invalid initial spins.');
    state.batchDraws = strcmp(cfg.kernel,'batch');
    state.H = total_energy(state.spins, neighbors, weights, material.ku);
    state.S = sum(state.spins,1);
    state.staggered = lattice.signs.'*state.spins;
    state.attempted = 0;
    state.accepted = 0;
end

for sweep = completed+1:last
    state = metropolis_sweep(state, neighbors, weights, lattice, material, cfg.T);
    if mod(sweep,cfg.checkEvery) == 0 || sweep == total
        validate_state(state, lattice, neighbors, weights, material.ku);
    end
    if sweep > cfg.nEquil && mod(sweep-cfg.nEquil,cfg.stride) == 0
        recorded = recorded + 1;
        trace.sweep(recorded) = sweep;
        trace.e(recorded) = state.H/lattice.N;
        trace.m(recorded,:) = state.S/lattice.N;
        trace.mAFM(recorded,:,:) = reshape(state.staggered.'/lattice.N,1,3,3);
        trace.mAFM(recorded,:,~lattice.periodicAFM) = NaN;
    end
    periodic = cfg.checkpointEvery > 0 && mod(sweep,cfg.checkpointEvery) == 0;
    if ~isempty(cfg.checkpointPath) && (periodic || sweep == last)
        checkpoint = struct('schema',1,'signature',signature,'state',state, ...
            'completed',sweep,'recorded',recorded,'trace',trace,'rngState',rng, ...
            'initialRng',initialRng,'elapsedSeconds',elapsed+toc(started));
        save_checkpoint(cfg.checkpointPath,checkpoint);
    end
end
if last == 0 && ~cfg.resume
    checkpoint = struct('schema',1,'signature',signature,'state',state, ...
        'completed',0,'recorded',0,'trace',trace,'rngState',rng, ...
        'initialRng',initialRng,'elapsedSeconds',elapsed+toc(started));
    save_checkpoint(cfg.checkpointPath,checkpoint);
end
trace.sweep = trace.sweep(1:recorded);
trace.e = trace.e(1:recorded);
trace.m = trace.m(1:recorded,:);
trace.mAFM = trace.mAFM(1:recorded,:,:);
result = struct('configuration',signature,'completed',last == total, ...
    'elapsedSeconds',elapsed+toc(started),'finalRng',rng,'initialRng',initialRng, ...
    'attempted',state.attempted,'accepted',state.accepted, ...
    'acceptanceRatio',state.accepted/state.attempted);
result.observables = calculate_observables(trace,lattice.N,cfg.T,material,cfg.stats);
end

function validate_state(state, lattice, neighbors, weights, ku)
% Recompute the conserved bookkeeping from spin geometry; leave stored values intact.
% Sai số tính theo mỗi spin để ngưỡng tăng tỷ lệ với kích thước mạng.
H = total_energy(state.spins,neighbors,weights,ku);
S = sum(state.spins,1);
afm = lattice.signs.'*state.spins;
assert(all(abs(sum(state.spins.^2,2)-1) < 1e-12) && ...
    abs(state.H-H) <= 1e-9*lattice.N && ...
    max(abs(state.S-S)) <= 1e-10*lattice.N && ...
    max(abs(state.staggered(:)-afm(:))) <= 1e-10*lattice.N, ...
    'Incremental energy, magnetization or spin norms failed direct recomputation.');
end
