% From repo root: addpath('milestones/M10_Thesis/demo'); online_single
% Short teaching run without Git metadata. Does not modify inputs.
addpath('matlab');
cfg = jsondecode(fileread('milestones/M10_Thesis/demo/config.json'));
cfg.T = 625;
cfg.seed = 10032;
cfg.axis = cfg.axis(:).';
cfg.checkpointPath = '';
cfg.checkpointEvery = 0;
cfg.stats = struct();
mat = load_material_data(fullfile(pwd,'data'),cfg.datasetId);
lat = build_lattice(cfg.dims,mat);
[nbr,w] = build_neighbors(lat,mat,cfg.cutoff);
[result,state,trace] = run_temperature(cfg,lat,nbr,w,mat);
mNorm = sqrt(sum(trace.m.^2,2));
disp([result.attempted, mean(mNorm), mean(trace.e)]);
assert(result.completed && numel(trace.e)==300);

