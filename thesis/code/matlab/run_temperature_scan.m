function scan = run_temperature_scan(cfg, material)
% Run independent canonical chains for each lattice, cutoff, T (K) and replicate.
% Distinct seeds equal baseSeed + (run index - 1); save one MAT and trace CSV per run.
% Tái dùng hình học theo kích thước/cutoff; mỗi nhiệt độ bắt đầu với seed riêng.
validateattributes(cfg.temperatures, {'numeric'}, {'vector','nonempty','real','finite','positive'});
validateattributes(cfg.dims, {'numeric'}, {'2d','nonempty','ncols',3,'integer','finite','>=',3});
validateattributes(cfg.cutoff, {'numeric'}, {'vector','nonempty','integer','>=',1,'<=',5});
validateattributes(cfg.replicates, {'numeric'}, {'scalar','integer','finite','positive'});
validateattributes(cfg.baseSeed, {'numeric'}, {'scalar','integer','nonnegative','<=',2^32-1});
if ~isfield(cfg,'kernel')
    cfg.kernel = 'reference';
end
assert(any(strcmp(cfg.kernel,{'reference','batch'})), 'Invalid kernel.');
temperatures = cfg.temperatures(:);
assert(numel(unique(temperatures)) == numel(temperatures) && ...
    size(unique(cfg.dims,'rows'),1) == size(cfg.dims,1) && ...
    numel(unique(cfg.cutoff)) == numel(cfg.cutoff), 'Scan axes must not contain duplicates.');
count = size(cfg.dims,1)*numel(cfg.cutoff)*numel(temperatures)*cfg.replicates;
assert(cfg.baseSeed+count-1 <= 2^32-1, 'Seed sequence exceeds the RNG seed limit.');

% Check the scan identity before reopening any individual checkpoint.
signature = rmfield(cfg, {'outputDir','resume','plots','checkpointEvery'});
manifestPath = fullfile(cfg.outputDir, 'scan-config.json');
if cfg.resume
    assert(isequaln(jsondecode(fileread(manifestPath)),jsondecode(jsonencode(signature))), ...
        'Scan configuration changed since the original run.');
else
    assert(~exist(cfg.outputDir,'dir') && ~exist(cfg.outputDir,'file'), ...
        'Output directory already exists. Choose a new directory or explicitly resume.');
    [ok,message] = mkdir(cfg.outputDir);
    assert(ok && isempty(message), 'Cannot create exclusive output directory: %s', message);
    write_text(manifestPath, [jsonencode(signature), sprintf('\n')]);
end

run = 0;
for shape = 1:size(cfg.dims,1)
    lattice = build_lattice(cfg.dims(shape,:), material);
    for cutoff = cfg.cutoff(:).'
        [neighbors, weights] = build_neighbors(lattice,material,cutoff);
        for t = 1:numel(temperatures)
            for replicate = 1:cfg.replicates
                run = run + 1;
                basename = sprintf('run-%03d',run);
                checkpointPath = fullfile(cfg.outputDir,[basename '-checkpoint.mat']);
                resultPath = fullfile(cfg.outputDir,[basename '.mat']);
                tracePath = fullfile(cfg.outputDir,[basename '-trace.csv']);
                thermal = struct('kernel',cfg.kernel,'T',temperatures(t),'nEquil',cfg.nEquil,'nMeasure',cfg.nMeasure, ...
                    'stride',cfg.stride,'seed',cfg.baseSeed+run-1,'initialization',cfg.initialization, ...
                    'axis',cfg.axis,'checkEvery',cfg.checkEvery,'checkpointEvery',cfg.checkpointEvery, ...
                    'checkpointPath',checkpointPath,'resume',cfg.resume && exist(checkpointPath,'file')==2, ...
                    'cutoff',cutoff,'codeRevision',cfg.codeRevision,'runId',basename, ...
                    'replicate',replicate,'stats',cfg.stats,'label',cfg.label);
                if cfg.resume && exist(resultPath,'file') && exist(tracePath,'file')
                    saved = load(resultPath,'snapshot');
                    expected = rmfield(thermal,{'checkpointPath','checkpointEvery','resume'});
                    expected.material = material;
                    expected.dims = lattice.dims;
                    expected.offsetWeights = weights;
                    expected.runtime = version;
                    assert(isequaln(saved.snapshot.result.configuration,expected) && ...
                        saved.snapshot.result.completed, 'Existing run does not match the scan.');
                    result = saved.snapshot.result;
                    if exist(checkpointPath,'file')
                        delete(checkpointPath);
                    end
                else
                    [result,state,trace] = run_temperature(thermal,lattice,neighbors,weights,material);
                    snapshot = struct('result',result,'state',state,'trace',trace);
                    % Publish the MAT completion marker only after the CSV is closed.
                    traceRows = [trace.sweep, trace.e, trace.m, reshape(trace.mAFM,numel(trace.e),9)];
                    write_csv(tracePath, ...
                        'sweep,e_meV_per_spin,mx,my,mz,A_x,A_y,A_z,C_x,C_y,C_z,G_x,G_y,G_z',traceRows);
                    save_checkpoint(resultPath,snapshot);
                    delete(checkpointPath);
                end
                scan(run) = struct('T',thermal.T,'dims',lattice.dims,'cutoff',cutoff, ...
                    'seed',thermal.seed,'replicate',replicate,'observables',result.observables, ...
                    'acceptanceRatio',result.acceptanceRatio,'elapsedSeconds',result.elapsedSeconds, ...
                    'attempted',result.attempted,'accepted',result.accepted, ...
                    'resultFile',[basename '.mat'],'traceFile',[basename '-trace.csv']);
            end
        end
    end
end
rows = zeros(numel(scan),27);
for i = 1:numel(scan)
    current = scan(i);
    obs = current.observables;
    rows(i,:) = [current.T,current.dims,current.cutoff,current.seed,current.replicate, ...
        obs.mVector,obs.mMagnitude,obs.mzAbs,obs.e,obs.chiZ,obs.chiAbs,obs.Cv,obs.binder, ...
        obs.afmMagnitude,obs.afmZAbs,current.acceptanceRatio,current.elapsedSeconds, ...
        current.attempted,current.accepted];
end
header = ['T_K,Lx,Ly,Lz,cutoff,seed,replicate,mx,my,mz,m_magnitude,mz_abs,e_meV_per_spin,' ...
    'chi_z_per_meV,chi_abs_per_meV,Cv_meV_per_spin_K,binder,A_mag,C_mag,G_mag,' ...
    'A_z_abs,C_z_abs,G_z_abs,acceptance,seconds,attempted,accepted'];
% Keep all numeric columns, including acceptance counters.
write_csv(fullfile(cfg.outputDir,'summary.csv'),header,rows);
records = struct('label',cfg.label,'datasetId',material.datasetId,'DOI',material.DOI, ...
    'configuration',signature,'runtime',version,'runs',scan);
write_text(fullfile(cfg.outputDir,'summary.json'),[jsonencode(records),sprintf('\n')]);
end

function write_csv(path, header, data)
% Export rows with round-trip precision using column-major fprintf.
% Chuyển vị để fprintf in lần lượt từng hàng, rồi đóng tệp trước khi lưu MAT.
[fid,message] = fopen(path,'w');
assert(fid >= 0, 'Cannot open CSV: %s', message);
closeFile = onCleanup(@() fclose(fid));
assert(fprintf(fid,'%s\n',header) > 0, 'Could not write CSV header.');
format = [repmat('%.17g,',1,size(data,2)-1),'%.17g\n'];
assert(fprintf(fid,format,data.') > 0, 'Could not write CSV data.');
assert(isempty(ferror(fid)), 'CSV write failed.');
clear closeFile
end

function write_text(path, content)
% Write a JSON document and close the file before continuing.
% Ghi văn bản cấu hình/kết quả và kiểm tra lỗi ghi.
[fid,message] = fopen(path,'w','n','UTF-8');
assert(fid >= 0, 'Cannot open JSON: %s', message);
closeFile = onCleanup(@() fclose(fid));
assert(fprintf(fid,'%s',content) > 0 && isempty(ferror(fid)), 'JSON write failed.');
clear closeFile
end
