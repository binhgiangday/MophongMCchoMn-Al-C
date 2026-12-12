function run_m04_tests()
% Xuất một sweep 216 đề xuất dùng chung và kiểm tra khôi phục nhánh batch.
% Cột năng lượng theo meV, m và spin không thứ nguyên. Chạy từ gốc kho.
run_m03_tests();
folder = fullfile('results','M04','validation');
if exist(fullfile(folder,'draws.csv'),'file')
    folder = tempname;
    cleanup = onCleanup(@() rmdir(folder,'s'));
end
if ~exist(folder,'dir')
    mkdir(folder);
end
mat = load_material_data('data','nieves2017_tau_mnal');
lat = build_lattice([6 6 6],mat);
[nb,w,offsets] = build_neighbors(lat,mat);
export_csv(folder,'geometry',[lat.coordinates,nb-1]);
export_csv(folder,'offsets',[offsets,w]);
energies = zeros(1,5);
modes = {'fm','a-afm','c-afm','g-afm','fm'};
for i = 1:5
    spins = initialize_spins(lat,modes{i},[i==5 0 i~=5]);
    energies(i) = total_energy(spins,nb,w,mat.ku);
end
export_csv(folder,'energy',energies);
rng(4101,'twister');
s = initialize_spins(lat,'random',[]);
proposed = initialize_spins(lat,'random',[]);
draws = [randi(lat.N,lat.N,1), proposed, rand(lat.N,1)];
export_csv(folder,'initial',s);
export_csv(folder,'draws',draws);
state = struct('spins',s,'H',total_energy(s,nb,w,mat.ku),'S',sum(s,1), ...
    'staggered',lat.signs.'*s,'attempted',0,'accepted',0);
[state, replay] = metropolis_sweep(state,nb,w,lat,mat,650,draws);
export_csv(folder,'decisions',replay);
export_csv(folder,'final',state.spins);
export_csv(folder,'totals',[state.H state.S]);
cfg = struct('T',650,'seed',4102,'kernel','batch','nEquil',3,'nMeasure',8, ...
    'stride',1,'axis',[0 0 1],'initialization','fm','checkEvery',2,'stats',struct(), ...
    'checkpointEvery',0,'checkpointPath','','resume',false);
[r,final,trace] = run_temperature(cfg,lat,nb,w,mat);
o = r.observables;
export_csv(folder,'trace',[trace.e,trace.m,reshape(trace.mAFM,8,9)]);
export_csv(folder,'observables',[o.e o.mMagnitude o.mz o.mzAbs o.polarizationMagnitude ...
    o.chiZ o.chiAbs o.Cv o.binder o.afmMagnitude o.chiAFM o.chiAFMAbs]);
cfg.checkpointPath = [tempname '.mat'];
cfg.stopAfterSweep = 6;
run_temperature(cfg,lat,nb,w,mat);
cfg = rmfield(cfg,'stopAfterSweep');
cfg.resume = true;
[~,again,continued] = run_temperature(cfg,lat,nb,w,mat);
assert(isequaln(final,again) && isequaln(trace,continued));
cfg.kernel = 'reference';
rejected = false;
try
    run_temperature(cfg,lat,nb,w,mat);
catch exception
    rejected = ~isempty(strfind(exception.message,'incompatible'));
end
delete(cfg.checkpointPath);
assert(rejected);
fprintf('PASS: batch resume and rejection of changed kernel\n');
% Synthetic one-spin energy -ku*sz^2, ku/(kB*T)=2. No material dataset.
single = struct('N',1,'signs',zeros(1,3));
fixture = struct('ku',2,'kB',1);
for seed = 4111:4112
    rng(seed,'twister');
    spin = struct('spins',[0 0 1],'H',-2,'S',[0 0 1],'staggered',zeros(3), ...
        'attempted',0,'accepted',0);
    values = zeros(4200,1);
    for step = 1:4200
        spin = metropolis_sweep(spin,1,0,single,fixture,1);
        values(step) = spin.spins(3);
        assert(abs(spin.H+2*values(step)^2)<1e-10);
    end
    export_csv(folder,sprintf('uniaxial%d',seed),values);
end
fprintf('PASS: synthetic one-spin energy for both Octave chains\n');
end

function export_csv(folder,name,values)
% Lưu ma trận theo hàng với 17 chữ số để Python đọc lại chính xác.
dlmwrite(fullfile(folder,[name '.csv']),values,'precision','%.17g');
end
