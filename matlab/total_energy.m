function H = total_energy(spins, neighbors, weights, ku)
% Total H in meV for N-by-3 spins and N-by-K directed neighbors.
% H = -sum_ij(Jij*dot(si,sj))/2 - ku*sum(sz^2).
% Cộng từng cột láng giềng để tránh mảng tạm N-by-K-by-3.
pairSum = 0;
for k = 1:numel(weights)
    pairSum = pairSum + weights(k)*sum(sum(spins.*spins(neighbors(:,k),:),2));
end
H = -0.5*pairSum - ku*sum(spins(:,3).^2);
end
