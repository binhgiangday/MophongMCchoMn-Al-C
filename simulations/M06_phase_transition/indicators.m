function [peak,U,Q,fit] = indicators(T,chi,z2,z4,m2,m4,L,tstar,nu)
% Diagnostic grid maximum (K), dimensionless axial Binder and vector ratio.
% T strictly increasing, moments dimensionless. Optional L in cells and T* in K.
% Chỉ nhận đỉnh trong miền, trả NaN nếu biên hoặc đồng hạng. Kiểm tra bằng mẫu tổng hợp.
% Khớp T*=Tc+A L^(-1/nu) khi có ít nhất bốn cỡ đã sàng lọc, trả [Tc; A].
assert(numel(T)==numel(chi) && all(diff(T)>0));
peak = NaN;
[high,j] = max(chi);
if all(isfinite(chi)) && sum(chi==high)==1 && j>1 && j<numel(T)
    peak = T(j);
end
U = 1-z4./(3*z2.^2);
Q = m4./m2.^2;
U(z2<=0) = NaN;
Q(m2<=0) = NaN;
fit = [NaN;NaN];
if nargin==9 && numel(unique(L))>=4 && all(L>0) && all(isfinite(tstar)) && nu>0
    fit = [ones(numel(L),1),L(:).^(-1/nu)]\tstar(:);
end
end
