function [C,en,ea,e,S,Jq] = shell9(spins,lat,nb,offsets,id,mat,q)
% Đo tương quan Cn, năng lượng và phổ từ trên cùng cấu hình.
% spins N x 3 đơn vị, lat chứa tọa độ nguyên, nb N x 26 (chỉ số từ 1).
% offsets 26 x 3, id 26 x 1, mat.J và ku tính bằng meV, q K x 3 rad/ô.
% C và en là hàng 1 x 5. ea, e vô hướng meV/spin. S và Jq là cột K x 1.
% Duyệt danh sách có hướng, chỉ chia đôi khi tính e_n=-z_n J_n C_n/2.
% Kiểm bằng trạng thái giải tích, total_energy và đối chiếu Numba trong check9.
N = lat.N;
assert(isequal(size(spins),[N,3]) && max(abs(sum(spins.^2,2)-1))<1e-11);
assert(all(all(abs(q.*repmat(lat.dims,size(q,1),1)/(2*pi) - ...
    round(q.*repmat(lat.dims,size(q,1),1)/(2*pi)))<1e-10)), 'Incompatible q');
z = accumarray(id,1);
assert(isequal(z,mat.coordination));
pair = zeros(5,1);
for k=1:length(id)
    pair(id(k)) = pair(id(k)) + sum(sum(spins.*spins(nb(:,k),:),2));
end
C = (pair./(N*z)).';
assert(max(abs(C))<=1+1e-11);
en = -0.5*(z.*mat.J).'.*C;
ea = -mat.ku*mean(spins(:,3).^2);
e = sum(en)+ea;
w = mat.J(id);
assert(abs(e-total_energy(spins,nb,w,mat.ku)/N)<1e-8);
S = sum(abs(exp(1i*q*lat.coordinates.')*spins).^2,2)/N;
Jq = cos(q*offsets.')*w;
end
