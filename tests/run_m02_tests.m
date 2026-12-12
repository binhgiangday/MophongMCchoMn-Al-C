function run_m02_tests()
% Exercise the production solver, synthetic observables and checkpoint behavior.
% Chạy hồi quy M00/M01 trước khi kiểm tra các hàm M02; không dùng bộ dữ liệu tổng hợp để mô phỏng.
root = fileparts(fileparts(mfilename('fullpath')));
addpath(fullfile(root,'matlab'));
test_input_data();
test_analytic_configurations();
material = load_material_data(fullfile(root,'data'),'nieves2017_tau_mnal');
expect_error(@() load_material_data(fullfile(root,'data'),'javaid2025_exchange'), ...
    'Only the verified Nieves');
lattice = build_lattice([6 6 6],material);
[neighbors,weights,offsets,shell] = build_neighbors(lattice,material);
test_geometry(material,lattice,neighbors,weights,offsets,shell);
test_spins(material,lattice);
test_energies(material,lattice,neighbors,weights);
test_sweep(material);
test_observables(material);
test_analysis();
test_integration(material);
fprintf('PASS: complete M02 test suite\n');
end

function test_geometry(material,lattice,neighbors,weights,offsets,shell)
% Kiểm tra hình học mạng, khoảng cách Å và chỉ số quấn ở góc.
assert(isequal(size(neighbors),[216 26]));
assert(isequal(accumarray(shell,1),[4;2;4;8;8]));
assert(numel(unique(neighbors(1,:))) == 26 && all(neighbors(1,:) ~= 1));
[found,reverse] = ismember(-offsets,offsets,'rows');
assert(all(found) && isequal(weights,weights(reverse)));
for k = 1:26
    assert(isequal(neighbors(neighbors(:,k),reverse(k)),(1:216)'));
end
minus = find(all(bsxfun(@eq,offsets,[-1 0 0]),2));
assert(neighbors(1,minus)==6 && isequal(lattice.coordinates(6,:),[5 0 0]));
assert(~any(any(bsxfun(@eq,neighbors,(1:216)'))));
assert(all(all(diff(sort(neighbors,2),1,2)>0)));
distances = sqrt(sum(bsxfun(@times,offsets,[2.755 2.755 3.473]).^2,2));
reference = [2.755;3.473;3.896158364;4.433029889;5.219365766];
assert(max(abs(distances-reference(shell)))<1e-8);
expect_error(@() build_lattice([2 6 6],material), '>= 3');
expect_error(@() build_neighbors(lattice,material,6), '<= 5');
fprintf('PASS: lattice, distances, 26 reciprocal unique neighbors, wrapping and invalid dimensions\n');
end

function test_spins(material,lattice)
% Kiểm tra mẫu FM/AFM và mômen phân bố đều trên mặt cầu.
fm = initialize_spins(lattice,'fm',[0 0 1]);
assert(norm(mean(fm,1))==1);
modes = {'A-AFM','C-AFM','G-AFM'};
for channel = 1:3
    spins = initialize_spins(lattice,modes{channel},[0 0 1]);
    order = lattice.signs.'*spins/lattice.N;
    assert(norm(order(channel,:))==1 && norm(mean(spins,1))==0);
    assert(all(sum(spins.^2,2)==1));
end
odd = build_lattice([3 4 4],material);
assert(isequal(odd.periodicAFM,[true false false]));
initialize_spins(odd,'A-AFM',[0 0 1]);
expect_error(@() initialize_spins(odd,'C-AFM',[0 0 1]), 'even dimensions');
rng(321,'twister');
spins = initialize_spins(lattice,'random',[0 0 1]);
assert(max(abs(sum(spins.^2,2)-1))<1e-12);
sample = zeros(12000,3);
for i = 1:size(sample,1)
    sample(i,:) = random_unit_vector();
end
assert(max(abs(sum(sample.^2,2)-1))<1e-12);
assert(max(abs(mean(sample,1)))<0.022 && max(abs(mean(sample.^2,1)-1/3))<0.012);
fprintf('PASS: initialization, AFM parity, random unit-vector means and second moments\n');
end

function test_energies(material,lattice,neighbors,weights)
% Đối chiếu năng lượng toàn phần và thay một spin ở 120 vị trí/cấu hình.
modes = {'fm','fm','a-afm','c-afm','g-afm'};
axes = [0 0 1;1 0 0;0 0 1;0 0 1;0 0 1];
expected = [-111.926412061, -111.678, -87.922412061, -32.578412061, 110.721587939];
states = cell(1,5);
energies = zeros(1,5);
for i = 1:5
    states{i} = initialize_spins(lattice,modes{i},axes(i,:));
    energies(i) = total_energy(states{i},neighbors,weights,material.ku)/lattice.N;
end
assert(max(abs(energies-expected))<1e-8 && abs(energies(3)-energies(1)-24.004)<1e-8);
[n4,w4] = build_neighbors(lattice,material,4);
gap = (total_energy(states{3},n4,w4,material.ku) - ...
    total_energy(states{1},n4,w4,material.ku))/lattice.N;
assert(abs(gap+17.796)<1e-8);
assert(abs(delta_energy(1,[1 0 0],states{1},neighbors,weights,material.ku)-223.604412061)<1e-8);
rng(171,'twister');
states{6} = initialize_spins(lattice,'random',[0 0 1]);
boundary = find(any(lattice.coordinates==0 | lattice.coordinates==5,2));
maxError = 0;
for i = 1:120
    original = states{mod(i-1,6)+1};
    site = randi(lattice.N);
    if mod(i,2)==0
        site = boundary(randi(numel(boundary)));
    end
    proposal = random_unit_vector();
    changed = original;
    changed(site,:) = proposal;
    reference = total_energy(changed,neighbors,weights,material.ku) - ...
        total_energy(original,neighbors,weights,material.ku);
    errorInDelta = abs(delta_energy(site,proposal,original,neighbors,weights,material.ku)-reference);
    maxError = max(maxError,errorInDelta);
end
assert(maxError<1e-8);
fprintf('PASS: five reference energies, both cutoff gaps, 120 local updates (max error %.3g meV)\n',maxError);
end

function test_sweep(material)
% Đối chiếu từng quyết định của sweep với tổng năng lượng tính lại độc lập.
lattice = build_lattice([3 4 4],material);
[neighbors,weights] = build_neighbors(lattice,material);
spins = initialize_spins(lattice,'fm',[0 0 1]);
H = total_energy(spins,neighbors,weights,material.ku);
initial = struct('spins',spins,'H',H,'S',sum(spins,1), ...
    'staggered',lattice.signs.'*spins,'attempted',0,'accepted',0);
T = 600;
rng(55,'twister');
actual = metropolis_sweep(initial,neighbors,weights,lattice,material,T);
rng(55,'twister');
again = metropolis_sweep(initial,neighbors,weights,lattice,material,T);
assert(isequal(actual,again));
rng(55,'twister');
accepted = 0;
for attempt = 1:lattice.N
    i = randi(lattice.N);
    candidate = spins;
    candidate(i,:) = random_unit_vector();
    newH = total_energy(candidate,neighbors,weights,material.ku);
    dE = newH-H;
    if dE <= 0 || log(rand)<-dE/(material.kB*T)
        H = newH;
        spins = candidate;
        accepted = accepted+1;
    end
end
assert(actual.attempted==lattice.N && actual.accepted==accepted && ...
    accepted>0 && accepted<lattice.N);
assert(isequal(actual.spins,spins) && max(abs(sum(spins.^2,2)-1))<1e-12);
assert(abs(actual.H-H)<1e-8 && max(abs(actual.S-sum(spins,1)))<1e-10);
assert(max(max(abs(actual.staggered-lattice.signs.'*spins)))<1e-10);
expect_error(@() metropolis_sweep(initial,neighbors,weights,lattice,material,0), 'positive');
fprintf('PASS: Metropolis replay, normalization, counters (%d/%d accepted) and incremental sums\n', ...
    accepted,lattice.N);
end

function test_observables(material)
% Dãy tổng hợp ±1 và năng lượng hằng để kiểm tra chuẩn hóa thống kê.
trace.e = repmat(-5,6,1);
trace.m = [zeros(6,2), repmat([1;-1],3,1)];
trace.mAFM = zeros(6,3,3);
trace.mAFM(:,3,1) = trace.m(:,3);
obs = calculate_observables(trace,6,100,material,struct('blockSize',2));
assert(obs.Cv==0 && abs(obs.binder-2/3)<1e-12 && obs.mz==0 && obs.mzAbs==1);
assert(abs(obs.chiZ-6/(material.kB*100))<1e-12 && obs.chiAbs==0);
assert(obs.afmZAbs(1)==1 && obs.chiAFM(1)==obs.chiZ && obs.chiAFMAbs(1)==0);
assert(obs.blockErrors.Cv==0 && obs.blockErrors.blockCount==3);
assert(abs(obs.MMagnitude-8.08e5)<1e3 && abs(obs.polarizationMagnitude-1.015)<0.002);
one = struct('e',trace.e(1),'m',trace.m(1,:),'mAFM',trace.mAFM(1,:,:));
few = calculate_observables(one,6,100,material);
assert(isnan(few.Cv) && isnan(few.binder) && isnan(few.chiZ));
fprintf('PASS: synthetic observable moments, reduced estimators, SI conversion and insufficient data\n');
end

function test_analysis()
% Đường cong tổng hợp có đỉnh và giao điểm biết trước, gồm trường hợp lỗi.
t = (10:5:30)';
curve = struct('T',t,'values',100-(t-21).^2);
peak = find_critical_temperature(curve,'peak',struct('maxStepK',4));
assert(strcmp(peak.status,'interior_peak') && abs(peak.temperatureK-21)<1e-10 && ...
    peak.resolutionInsufficient && isnan(peak.confidenceIntervalK(1)));
a = struct('T',t,'values',t/50);
b = struct('T',t,'values',0.88-t/50);
cross = find_critical_temperature(a,'crossing',struct('other',b));
assert(strcmp(cross.status,'interior_crossing') && abs(cross.temperatureK-22)<1e-10);
boundary = find_critical_temperature(a,'peak');
assert(strcmp(boundary.status,'boundary_peak') && isnan(boundary.temperatureK));
a.values(3) = NaN;
missing = find_critical_temperature(a,'peak');
assert(strcmp(missing.status,'missing_data'));
short = find_critical_temperature(struct('T',[10;20],'values',[1;2]),'peak');
assert(strcmp(short.status,'insufficient_resolution') && short.resolutionInsufficient);
fprintf('PASS: synthetic interior peak, Binder crossing, boundary, missing data and resolution flags\n');
end

function test_integration(material)
% Chạy quét nhỏ, xác minh xuất tệp và khôi phục ở hai pha.
folder = tempname;
assert(mkdir(folder));
cleanup = onCleanup(@() rmdir(folder,'s'));
cfg = struct('temperatures',[300;650],'dims',[4 4 4],'cutoff',5,'baseSeed',99, ...
    'replicates',1,'nEquil',3,'nMeasure',8,'stride',2,'axis',[0 0 1], ...
    'initialization','fm','checkEvery',2,'checkpointEvery',2,'outputDir',fullfile(folder,'scan'), ...
    'resume',false,'plots',false,'codeRevision','test-fixture','stats',struct(),'label','test only');
scan = run_temperature_scan(cfg,material);
assert(numel(scan)==2 && isequal([scan.seed],[99 100]));
assert(exist(fullfile(cfg.outputDir,'summary.csv'),'file')==2);
saved = load(fullfile(cfg.outputDir,scan(1).resultFile),'snapshot');
assert(exist(fullfile(cfg.outputDir,scan(1).traceFile),'file')==2);
assert(isequal(saved.snapshot.trace.sweep,[5;7;9;11]));
assert(saved.snapshot.result.configuration.material.source.simulation_eligible);
assert(saved.snapshot.result.attempted==11*64);
cfg.resume = true;
reopened = run_temperature_scan(cfg,material);
assert(isequaln(scan,reopened));

lattice = build_lattice(cfg.dims,material);
[neighbors,weights] = build_neighbors(lattice,material);
run = struct('T',300,'nEquil',cfg.nEquil,'nMeasure',cfg.nMeasure,'stride',cfg.stride, ...
    'seed',99,'initialization','fm','axis',[0 0 1],'checkEvery',2,'checkpointEvery',0, ...
    'checkpointPath','','resume',false,'stats',struct(),'codeRevision','test-fixture');
[reference,initial,trace] = run_temperature(run,lattice,neighbors,weights,material);
[~,repeated,repeatedTrace] = run_temperature(run,lattice,neighbors,weights,material);
assert(isequaln(initial,repeated) && isequaln(trace,repeatedTrace));
for stop = [3 7]
    partial = run;
    partial.checkpointPath = fullfile(folder,sprintf('checkpoint-%d.mat',stop));
    partial.stopAfterSweep = stop;
    incomplete = run_temperature(partial,lattice,neighbors,weights,material);
    assert(~incomplete.completed);
    resume = rmfield(partial,'stopAfterSweep');
    resume.resume = true;
    wrong = resume;
    wrong.T = 301;
    expect_error(@() run_temperature(wrong,lattice,neighbors,weights,material), 'incompatible');
    [continued,completed,continuedTrace] = run_temperature(resume,lattice,neighbors,weights,material);
    assert(continued.completed && isequaln(initial,completed) && isequaln(trace,continuedTrace));
    assert(isequaln(reference.finalRng,continued.finalRng));
end
fprintf('PASS: end-to-end files, equilibration/stride, fixed seed and exact restart at sweeps 3 and 7\n');
end

function expect_error(action,fragment)
% Kiểm tra rằng dữ liệu không hợp lệ tạo đúng chẩn đoán.
try
    action();
catch exception
    assert(~isempty(strfind(exception.message,fragment)), ...
        'Unexpected diagnostic: %s',exception.message);
    return
end
error('Expected an error containing "%s".',fragment);
end
