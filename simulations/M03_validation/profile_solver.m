function profile_solver()
% Profile the end-to-end reference path with periodic MAT writes.
% Đo thời gian riêng từng hàm trên 6^3, 8 sweep và checkpoint mỗi 4 sweep.
folder = fullfile('results','M03','profile');
mkdir(folder);
[ok,revision] = system('git rev-parse HEAD');
assert(ok==0);
cfg = struct('temperatures',650,'dims',[6 6 6],'cutoff',5,'baseSeed',3601, ...
    'replicates',1,'nEquil',2,'nMeasure',6,'stride',1,'axis',[0 0 1], ...
    'initialization','fm','checkEvery',4,'checkpointEvery',4,'outputDir',fullfile(folder,'scan'), ...
    'resume',false,'plots',false,'codeRevision',strtrim(revision),'stats',struct(),'label','M03 profile');
profile on
material = load_material_data('data','nieves2017_tau_mnal');
run_temperature_scan(cfg,material);
profile off
info = profile('info');
[~,order] = sort([info.FunctionTable.TotalTime],'descend');
fid = fopen(fullfile(folder,'timing.csv'),'w');
fprintf(fid,'function,exclusive_seconds,calls\n');
for index = order(:)'
    entry = info.FunctionTable(index);
    fprintf(fid,'"%s",%.9g,%d\n',entry.FunctionName,entry.TotalTime,entry.NumCalls);
end
fclose(fid);
end
