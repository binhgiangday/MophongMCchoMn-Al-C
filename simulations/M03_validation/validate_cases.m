function validate_cases(group)
% M03 only. Mathematical fixtures A/B/C never enter the material loader.
% Mỗi hàng là một sweep, E/N theo meV, các vectơ chuẩn hóa không thứ nguyên.
root = fileparts(fileparts(fileparts(mfilename('fullpath'))));
out = fullfile(root,'results','M03',group);
assert(~exist(out,'dir'),'Output exists. Use a fresh checkout/output path.');
mkdir(out);
[status,rev] = system('git rev-parse HEAD');
assert(status==0);
plan = jsondecode(fileread(fullfile(root,'simulations','M03_validation','plan.json')));
p = plan.(group);
kb = 0.08617333262;
jobs = {};
switch group
    case 'A'
        for seed = p.seeds(:)'
            jobs(end+1,:) = {p.N,p.T,0,'random',seed};
        end
    case 'B'
        for x = p.x(:)'
            for rep = 1:p.replicates
                jobs(end+1,:) = {2,p.T,x*kb*p.T,'random',p.firstSeed+size(jobs,1)};
            end
        end
    case 'C'
        for L = p.L(:)'
            for theta = p.theta(:)'
                for rep = 1:p.replicates
                    jobs(end+1,:) = {L,theta*p.J/kb,p.J,'fm',p.firstSeed+size(jobs,1)};
                end
            end
        end
    case {'D','P'}
        physical = load_material_data(fullfile(root,'data'),'nieves2017_tau_mnal');
        if group=='P'
            p.starts = {'reference','batch'};
            p.equil = 0;
            p.measure = p.sweeps;
        end
        for L = p.L(:)'
            for T = p.T(:)'
                for start = p.starts(:)'
                    jobs(end+1,:) = {L,T,physical.J,start{1},p.firstSeed+size(jobs,1)};
                end
            end
        end
end
for id = 1:size(jobs,1)
    [L,T,J,mode,seed] = jobs{id,:};
    rng(seed,'twister');
    mat = struct('kB',kb,'ku',0);
    if group=='A' || group=='B'
        % Reciprocal pairs; zero-weight bonds isolate all spins in A.
        lat = struct('N',L,'signs',zeros(L,3));
        nb = (L:-1:1)';
        w = J;
    elseif group=='C'
        % Explicit simple cubic nearest neighbors independent of MnAl shell tables.
        mat.cellAngstrom = [1 1 1];
        mat.volumeM3 = 1e-30;
        lat = build_lattice([L L L],mat);
        grid = reshape(1:L^3,[L L L]);
        nb = zeros(L^3,6);
        for axis = 1:3
            nb(:,2*axis-1) = reshape(circshift(grid,1,axis),[],1);
            nb(:,2*axis) = reshape(circshift(grid,-1,axis),[],1);
        end
        w = J*ones(6,1);
    else
        mat = physical;
        lat = build_lattice([L L L],mat);
        [nb,w] = build_neighbors(lat,mat);
    end
    batch = ~strcmp(mode,'reference');
    if group=='P'
        mode = 'fm';
    end
    spins = initialize_spins(lat,mode,[0 0 1]);
    state = struct('spins',spins,'H',total_energy(spins,nb,w,mat.ku), ...
        'S',sum(spins,1),'staggered',lat.signs.'*spins,'accepted',0,'attempted',0,'batchDraws',batch);
    N = lat.N;
    count = p.equil+p.measure;
    tag = fullfile(out,sprintf('seed%d',seed));
    cfg = struct('group',group,'N',N,'T',T,'J',J,'kB',mat.kB,'ku',mat.ku,'mode',mode, ...
        'seed',seed,'equil',p.equil,'measure',p.measure,'batch',batch,'runtime',version,'revision',strtrim(rev));
    if ismember(group,'DP')
        cfg.source = mat.source;
    end
    fprintf('%s seed %d planned %d attempts, %.2f s at 9220/s\n',group,seed,N*count,N*count/9220);
    trace = nan(count,15);
    kernel = 0;
    started = tic;
    for step = 1:count
        before = state.accepted;
        timer = tic;
        state = metropolis_sweep(state,nb,w,lat,mat,T);
        kernel = kernel+toc(timer);
        m = state.S/N;
        afm = sqrt(sum(state.staggered.^2,2))'/N;
        if group=='B'
            trace(step,15) = dot(state.spins(1,:),state.spins(2,:));
        end
        trace(step,1:14) = [step,step>p.equil,state.H/N,m,norm(m),afm, ...
            (state.accepted-before)/N,mean(state.spins.^2,1)];
    end
    assert(abs(total_energy(state.spins,nb,w,mat.ku)-state.H)<1e-9*N);
    assert(norm(sum(state.spins,1)-state.S)<1e-10*N);
    cfg.kernelSeconds = kernel;
    cfg.elapsedSeconds = toc(started);
    cfg.attempted = state.attempted;
    cfg.accepted = state.accepted;
    timer = tic;
    fid = fopen([tag '.csv'],'w');
    fprintf(fid,'sweep,measurement,e,mx,my,mz,m,A,C,G,accept,sx2,sy2,sz2,pair\n');
    fprintf(fid,[repmat('%.17g,',1,14) '%.17g\n'],trace.');
    assert(fclose(fid)==0);
    cfg.csvSeconds = toc(timer);
    if group=='P'
        timer = tic;
        save_checkpoint([tag '.mat'],struct('state',state,'rng',rng,'cfg',cfg));
        cfg.checkpointSeconds = toc(timer);
        delete([tag '.mat']);
    end
    fid = fopen([tag '.json'],'w');
    fprintf(fid,'%s\n',jsonencode(cfg));
    assert(fclose(fid)==0);
    fprintf('saved %s, %d attempts, kernel %.4f s\n',tag,state.attempted,kernel);
end
end
