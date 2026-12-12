function time_octave()
% Đo khởi tạo, tám sweep, quan sát và lưu tệp riêng cho mỗi seed tại 650 K.
% Dùng cùng H và kích thước cho hai nhánh. Tốc độ tính theo 8L^3 / giây.
folder = fullfile('results','M04','performance');
file = fullfile(folder,'octave.csv');
assert(~exist(file,'file'),'Timing archive exists');
fid = fopen(file,'w');
cleanup = onCleanup(@() fclose(fid));
fprintf(fid,'kernel,L,seed,init,jit,sampling,analysis,io,rate\n');
[status,revision] = system('git rev-parse HEAD');
assert(status==0);
seed = 4400;
for L = [6 8 12 16]
    for rep = 1:2
        for batch = [false true]
            seed = seed+1;
            timer = tic;
            mat = load_material_data('data','nieves2017_tau_mnal');
            lat = build_lattice([L L L],mat);
            [nb,w] = build_neighbors(lat,mat);
            rng(seed,'twister');
            s = initialize_spins(lat,'fm',[0 0 1]);
            state = struct('spins',s,'H',total_energy(s,nb,w,mat.ku),'S',sum(s,1), ...
                'staggered',lat.signs.'*s,'attempted',0,'accepted',0,'batchDraws',batch);
            trace = struct('e',zeros(8,1),'m',zeros(8,3),'mAFM',zeros(8,3,3));
            init = toc(timer);
            timer = tic;
            for k=1:8
                state = metropolis_sweep(state,nb,w,lat,mat,650);
                trace.e(k) = state.H/lat.N;
                trace.m(k,:) = state.S/lat.N;
                trace.mAFM(k,:,:) = reshape(state.staggered.'/lat.N,1,3,3);
            end
            sampling = toc(timer);
            timer = tic;
            obs = calculate_observables(trace,lat.N,650,mat);
            analysis = toc(timer);
            timer = tic;
            names = {'reference','batch'};
            kernel = names{1+batch};
            record = struct('trace',trace,'kernel',kernel,'revision',strtrim(revision), ...
                'seed',seed,'T',650,'dataset',mat.datasetId,'L',L,'e',obs.e);
            output = fopen(fullfile(folder,sprintf('octave%d.json',seed)),'w');
            fprintf(output,'%s\n',jsonencode(record));
            fclose(output);
            io = toc(timer);
            fprintf(fid,'%s,%d,%d,%.12g,0,%.12g,%.12g,%.12g,%.12g\n', ...
                kernel,L,seed,init,sampling,analysis,io,8*lat.N/sampling);
        end
    end
end
end
