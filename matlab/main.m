function summary = main(configPath)
% Load one JSON configuration and sample exp(-H/(kB*T)) for its specified scan.
% Output is a struct of paths, records and plot status; energies are internal meV.
% Đọc tệp, lấy phiên bản mã, chạy từng nhiệt độ rồi xuất bảng và đồ thị.
root = fileparts(fileparts(mfilename('fullpath')));
cfg = jsondecode(fileread(configPath));
defaults = struct('kernel','reference','cutoff',5,'replicates',1,'checkEvery',50, ...
    'checkpointEvery',0,'resume',false,'plots',true,'stats',struct());
fields = fieldnames(defaults);
for i = 1:numel(fields)
    field = fields{i};
    if ~isfield(cfg,field)
        cfg.(field) = defaults.(field);
    end
end
required = {'datasetId','temperatures','dims','baseSeed','initialization','axis', ...
    'nEquil','nMeasure','stride','outputDir','label'};
assert(all(isfield(cfg,required)), 'Configuration is missing a required field.');
assert(all(ismember(fieldnames(cfg),[required(:); fields])), 'Unknown configuration field.');
assert(islogical(cfg.resume) && isscalar(cfg.resume) && islogical(cfg.plots) && ...
    isscalar(cfg.plots), 'resume and plots must be JSON booleans.');
validateattributes(cfg.axis,{'numeric'},{'vector','numel',3,'real','finite'});
cfg.axis = reshape(double(cfg.axis),1,3);
assert(abs(norm(cfg.axis)-1) < 1e-12, 'Initialization axis must be unit length.');
assert(any(strcmpi(cfg.initialization,{'fm','random','a-afm','c-afm','g-afm'})), ...
    'Unknown initialization.');
cfg.cutoff = cfg.cutoff(:);
cfg.temperatures = cfg.temperatures(:);
% jsondecode returns a column for a flat dimensions array.
if isvector(cfg.dims)
    cfg.dims = cfg.dims(:).';
end
assert(ischar(cfg.outputDir) && ~isempty(cfg.outputDir) && ...
    ischar(cfg.label) && ~isempty(cfg.label), 'Output path and run label must be nonempty text.');
if isempty(regexp(cfg.outputDir,'^(/|[A-Za-z]:[\\/]|\\\\)','once'))
    cfg.outputDir = fullfile(root,cfg.outputDir);
end
assert(isempty(regexp(root,'["\r\n$%]','once')) && ~any(root==char(96)), ...
    'Repository path contains shell metacharacters unsupported by the Git provenance check.');
[status,revision] = system(sprintf('git -C "%s" rev-parse HEAD',root));
assert(status == 0, 'A Git checkout is required to record the code revision.');
[status,workingTree] = system(sprintf('git -C "%s" status --porcelain -- matlab data',root));
assert(status == 0 && isempty(strtrim(workingTree)), ...
    'Commit changes to solver and data files before recording a reproducible main run.');
cfg.codeRevision = strtrim(revision);
material = load_material_data(fullfile(root,'data'),cfg.datasetId);
summary = struct('outputDir',cfg.outputDir,'label',cfg.label,'plotStatus','NOT REQUESTED');
summary.scan = run_temperature_scan(cfg,material);
if cfg.plots
    try
        summary.figures = plot_results(summary.scan,[], ...
            struct('outputDir',cfg.outputDir,'label',cfg.label));
        summary.plotStatus = 'PASS';
    catch exception
        summary.plotStatus = ['NOT AVAILABLE: ',exception.message];
        fprintf('%s\n', summary.plotStatus);
    end
end
fprintf('%s\n',cfg.label);
fprintf('%d runs, %d attempted updates, %.3f summed run seconds\n', ...
    numel(summary.scan),sum([summary.scan.attempted]),sum([summary.scan.elapsedSeconds]));
end
