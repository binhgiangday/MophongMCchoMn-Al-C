function [gap, beta0, sensitivity] = exchange7(J, alpha, beta, peaks)
% Compare A vs FM (meV/spin) and return dimensionless boundary and response.
% J is the five published couplings in meV. alpha and beta are scalar factors.
% peaks = [Tminus Tparent Tplus] in K, pre-screened, NaN if unresolved.
% Chỉ các liên kết đổi lớp đổi dấu. Tính chênh năng lượng từ bội số 2,8,8.
% Kiểm tra bằng total_energy trên mạng chẵn, kiểm thử độ nhạy bằng bộ ba giả.
validateattributes(J,{'numeric'},{'real','finite','numel',5});
assert(J(5)~=0 && numel(peaks)==3);
gap = 2*J(2)+8*alpha*J(4)+8*beta*J(5);
beta0 = -(2*J(2)+8*alpha*J(4))/(8*J(5));
sensitivity = NaN;
if all(isfinite(peaks)) && all(peaks>0)
    sensitivity = (peaks(3)-peaks(1))/(0.2*peaks(2));
end
end
