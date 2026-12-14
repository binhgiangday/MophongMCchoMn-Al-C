function check9()
% Bộ thử chung cho shell9, N=6^3. Tạo trạng thái đúng và một mẫu MC.
% Không có đầu vào. Ghi 5 cấu hình N x 3 và các đại lượng vào CSV.
% Metropolis 650 K, 12 sweep chỉ để đối chiếu, không suy ra cân bằng.
% Kiểm H tăng dần theo meV so với H trực tiếp và 4 dấu trật tự.
folder='results/M09/backend_comparison';
mat=load_material_data('data','nieves2017_tau_mnal');
lat=build_lattice([6 6 6],mat);
[nb,w,off,id]=build_neighbors(lat,mat);
q=pi*[0 0 0;0 0 1;1 1 0;1 1 1;0 0 1/3];
rng(90100,'twister');
names={'fm','a-afm','c-afm','g-afm','random'};
allspins=[]; values=[];
for i=1:5
    s=initialize_spins(lat,names{i},[0 0 1]);
    if i==5
        state=struct('spins',s,'H',total_energy(s,nb,w,mat.ku),'S',sum(s,1), ...
          'staggered',lat.signs.'*s,'attempted',0,'accepted',0,'batchDraws',true);
        for t=1:12
            state=metropolis_sweep(state,nb,w,lat,mat,650);
        end
        s=state.spins;
        assert(abs(state.H-total_energy(s,nb,w,mat.ku))/lat.N<1e-8);
    end
    [C,en,ea,e,S,Jq]=shell9(s,lat,nb,off,id,mat,q);
    if i<=4, assert(abs(S(i)-lat.N)<1e-8); end
    allspins=[allspins;s];
    values=[values; C en ea e S.' Jq.'];
end
dlmwrite(fullfile(folder,'spins.csv'),allspins,'precision','%.17g');
dlmwrite(fullfile(folder,'reference.csv'),values,'precision','%.17g');
fprintf('PASS Octave %s, 4 collinear states and 2592 sequential MC test attempts, seed 90100\n',version);
end
