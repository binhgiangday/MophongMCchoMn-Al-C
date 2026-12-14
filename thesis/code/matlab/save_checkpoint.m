function save_checkpoint(path, snapshot)
% Commit a MAT snapshot containing spins, RNG, sweep counters and trace.
% Ghi tệp tạm cùng thư mục, rồi đổi tên để giữ nguyên checkpoint khi đang ghi.
folder = fileparts(path);
if isempty(folder)
    folder = '.';
end
temporary = [tempname(folder), '.mat'];
try
    save(temporary, 'snapshot', '-v7');
    entries = whos('-file', temporary);
    assert(numel(entries) == 1 && strcmp(entries.name, 'snapshot'), 'Invalid MAT snapshot.');
    [ok, message] = movefile(temporary, path, 'f');
    assert(ok, 'Unable to commit snapshot: %s', message);
catch exception
    if exist(temporary,'file')
        delete(temporary);
    end
    rethrow(exception)
end
end
