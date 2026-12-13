function reference7(model)
% Measure e=H/N (meV/spin), vector sums/N and acceptance in GNU Octave.
% Input model EX05, EX04 or B05. Write separate burn-in and measurement CSVs and JSON metadata.
% Chạy ba seed độc lập mỗi T (K), kiểm tra H và chuẩn spin sau mỗi pha.
% Dùng kernel batch tuần tự của MATLAB. Đối chiếu bằng jackknife theo khối.
root = fullfile('results','M07','raw');
if ~exist(root,'dir'), mkdir(root); end
[status,rev] = system('git rev-parse HEAD');
assert(status==0);
switch model
    case 'EX05', base=72000; T=635; eq=10000; count=20000; beta=1;
    case 'EX04', base=72010; T=550; eq=2000; count=5000; beta=0;
    case 'B05', base=72020; T=500; eq=2000; count=5000; beta=0.5;
    otherwise, error('Unknown model');
end
fprintf('%s Octave L=4 attempts %d estimated seconds %.1f bytes %d\n', ...
    model,192*(eq+count),192*(eq+count)/21000,1200*(eq+count));
for id = 0:2
    seed = base+id;
    folder = fullfile(root,num2str(seed));
    assert(~exist(folder,'dir'),'Existing reference chain');
    mkdir(folder);
    tic;
    mat = load_material_data('data','nieves2017_tau_mnal');
    [gap,~,~] = exchange7(mat.J,1,beta,[NaN NaN NaN]);
    mat.J(5) = beta*mat.J(5);
    lat = build_lattice([4 4 4],mat);
    [nb,w] = build_neighbors(lat,mat);
    rng(seed,'twister');
    s = initialize_spins(lat,'fm',[0 0 1]);
    a = s;
    a(:,3) = lat.signs(:,1);
    assert(abs((total_energy(a,nb,w,mat.ku)-total_energy(s,nb,w,mat.ku))/lat.N-gap)<1e-9);
    state = struct('spins',s,'H',total_energy(s,nb,w,mat.ku),'S',sum(s,1), ...
        'staggered',lat.signs.'*s,'attempted',0,'accepted',0,'batchDraws',true);
    init = toc;
    sampling = 0;
    io = 0;
    for n = [eq count]
        tic;
        trace = zeros(n,14);
        for i = 1:n
            accepted = state.accepted;
            a = s;
    a(:,3) = lat.signs(:,1);
    assert(abs((total_energy(a,nb,w,mat.ku)-total_energy(s,nb,w,mat.ku))/lat.N-gap)<1e-9);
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
        'seed',seed,'L',4,'T',T,'start','fm','equil',eq,'measure',count,'model',model, ...
        'attempts',state.attempted,'init',init,'sampling',sampling,'io',io, ...
        'dataset',mat.datasetId,'ku',mat.ku,'kB',mat.kB,'weights',w);
    fid = fopen(fullfile(folder,'reference.json'),'w');
    fprintf(fid,'%s\n',jsonencode(info));
    fclose(fid);
    fprintf('seed %d T %d sampling %.4f s\n',seed,T,sampling);
end
end
