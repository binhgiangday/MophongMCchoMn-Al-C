function reference9()
% Ba chuỗi đối chiếu MATLAB-compatible, H theo meV và C không thứ nguyên.
% Không đầu vào. Ghi nhật ký spin trung bình n x 14 sau mỗi sweep và
% n/25 x 9 phép đo trực tiếp, seed và trạng thái cuối cho L=4, 625 K.
% Kiểm độc lập năng lượng cập nhật ở mỗi lần đo. Một chuỗi là một lô nhỏ.
mat=load_material_data('data','nieves2017_tau_mnal');
lat=build_lattice([4 4 4],mat);
[nb,w,off,id]=build_neighbors(lat,mat);
folder='results/M09/backend_comparison';
[ok,rev]=system('git rev-parse HEAD');
assert(ok==0);
fprintf('GNU Octave %s, 3 x 64 x (2000+5000), 1344000 attempts, estimate 64 s at 21k/s, 7 MB\n',version);
for seed=94001:94003
    file=fullfile(folder,sprintf('oct%d.json',seed));
    if exist(file,'file'), continue; end
    rng(seed,'twister');
    tic;
    s=initialize_spins(lat,'fm',[0 0 1]);
    state=struct('spins',s,'H',total_energy(s,nb,w,mat.ku),'S',sum(s,1), ...
        'staggered',lat.signs.'*s,'attempted',0,'accepted',0,'batchDraws',true);
    x=zeros(7000,14); y=zeros(280,9);
    for t=1:7000
        before=state.accepted;
        state=metropolis_sweep(state,nb,w,lat,mat,625);
        x(t,:)=[state.H state.S reshape(state.staggered.',1,9) state.accepted-before]/lat.N;
        if mod(t,25)==0
            [C,en,ea,e,S]=shell9(state.spins,lat,nb,off,id,mat,[0 0 pi]);
            assert(abs(e-state.H/lat.N)<1e-8);
            y(t/25,:)=[C ea sum(en) state.H/lat.N S];
        end
    end
    seconds=toc;
    save(fullfile(folder,sprintf('oct%d.mat',seed)),'x','y','state','-v7');
    info=struct('backend','Octave','version',version,'L',4,'T',625,'model','EX05', ...
        'start','fm','equil',2000,'measure',5000,'seed',seed,'code',strtrim(rev), ...
        'seconds',seconds,'attempts',state.attempted,'J',mat.J,'ku',mat.ku);
    fid=fopen(file,'w'); fprintf(fid,'%s\n',jsonencode(info)); fclose(fid);
    fprintf('%d seconds %.5f total meV/spin %.8f\n',seed,seconds,x(end,1));
end
end
