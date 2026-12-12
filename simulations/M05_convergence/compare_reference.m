function compare_reference()
% Measure e=H/N (meV/spin), vector sums/N and acceptance in GNU Octave.
% No arguments. Write separate burn-in and measurement CSVs and JSON metadata.
% Chạy ba seed độc lập mỗi T (K), kiểm tra H và chuẩn spin sau mỗi pha.
% Dùng kernel batch tuần tự của MATLAB. Đối chiếu bằng jackknife theo khối.
root = fullfile('results','M05','raw');
if ~exist(root,'dir'), mkdir(root); end
[status,rev] = system('git rev-parse HEAD');
assert(status==0);
fprintf('Octave batch, L=4, 2688000 attempts, estimate 84 s at 32000/s plus I/O\n');
for id = 0:5
    seed = 59000+id;
    T = 625+275*(id>=3);
    folder = fullfile(root,num2str(seed));
    assert(~exist(folder,'dir'),'Existing reference chain');
    mkdir(folder);
    tic;
    mat = load_material_data('data','nieves2017_tau_mnal');
    lat = build_lattice([4 4 4],mat);
    [nb,w] = build_neighbors(lat,mat);
    rng(seed,'twister');
    s = initialize_spins(lat,'fm',[0 0 1]);
    state = struct('spins',s,'H',total_energy(s,nb,w,mat.ku),'S',sum(s,1), ...
        'staggered',lat.signs.'*s,'attempted',0,'accepted',0,'batchDraws',true);
    init = toc;
    sampling = 0;
    io = 0;
    for n = [2000 5000]
        tic;
        trace = zeros(n,14);
        for i = 1:n
            accepted = state.accepted;
            state = metropolis_sweep(state,nb,w,lat,mat,T);
            trace(i,:) = [state.H state.S reshape(state.staggered.',1,9) ...
                state.accepted-accepted]/lat.N;
        end
        sampling = sampling+toc;
        assert(abs(state.H-total_energy(state.spins,nb,w,mat.ku))<1e-7);
        assert(max(abs(sum(state.spins.^2,2)-1))<1e-12);
        tic;
        dlmwrite(fullfile(folder,sprintf('phase%d.csv',n)),trace,'precision','%.17g');
        io = io+toc;
    end
    info = struct('backend','GNU Octave batch','version',version,'code',strtrim(rev), ...
        'seed',seed,'L',4,'T',T,'start','fm','equil',2000,'measure',5000, ...
        'attempts',state.attempted,'init',init,'sampling',sampling,'io',io, ...
        'dataset',mat.datasetId,'ku',mat.ku,'kB',mat.kB,'weights',w);
    fid = fopen(fullfile(folder,'reference.json'),'w');
    fprintf(fid,'%s\n',jsonencode(info));
    fclose(fid);
    fprintf('seed %d T %d sampling %.4f s\n',seed,T,sampling);
end
end
