function run_m03_tests()
% Check both production paths against an independent full-energy replay.
% Tái tạo trước các số ngẫu nhiên rồi tính H mới ở mỗi lần thử.
run_m02_tests();
root = fileparts(fileparts(mfilename('fullpath')));
mat = load_material_data(fullfile(root,'data'),'nieves2017_tau_mnal');
lat = build_lattice([4 4 4],mat);
[nb,w] = build_neighbors(lat,mat);
rng(77,'twister');
s = initialize_spins(lat,'random',[0 0 1]);
H = total_energy(s,nb,w,mat.ku);
state = struct('spins',s,'H',H,'S',sum(s,1),'staggered',lat.signs.'*s, ...
    'attempted',0,'accepted',0,'batchDraws',true);
saved = rng;
actual = metropolis_sweep(state,nb,w,lat,mat,650);
rng(saved);
sites = randi(lat.N,lat.N,1);
u = 2*rand(lat.N,1)-1;
phi = 2*pi*rand(lat.N,1);
accepted = 0;
for k = 1:lat.N
    trial = s;
    trial(sites(k),:) = [sqrt(1-u(k)^2)*[cos(phi(k)),sin(phi(k))],u(k)];
    newH = total_energy(trial,nb,w,mat.ku);
    if newH<=H || rand < exp((H-newH)/(650*mat.kB))
        s = trial;
        H = newH;
        accepted = accepted+1;
    end
end
assert(actual.accepted==accepted && accepted>0 && accepted<lat.N);
assert(max(abs(actual.spins(:)-s(:)))<1e-12 && abs(actual.H-H)<1e-8);
assert(norm(actual.S-sum(s,1))<1e-10 && norm(actual.staggered-lat.signs.'*s)<1e-10);
fprintf('PASS: sequential batch-draw replay with full H and direct Boltzmann probability\n');
end
