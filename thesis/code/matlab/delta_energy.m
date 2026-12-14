function dE = delta_energy(i, proposed, spins, neighbors, weights, ku)
% Local change in total energy (meV), using one site and a 1-by-3 proposal.
% dE = -(sNew-sOld)*sum_j(Jij*sj)' - ku*(sNew_z^2-sOld_z^2).
% Hai hướng của liên kết cùng đổi, nên không dùng hệ số 1/2.
old = spins(i,:);
field = weights(:).' * spins(neighbors(i,:),:);
dE = -dot(proposed-old, field) - ku*(proposed(3)^2-old(3)^2);
end
