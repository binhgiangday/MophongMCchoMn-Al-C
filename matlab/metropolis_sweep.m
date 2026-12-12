function state = metropolis_sweep(state, neighbors, weights, lattice, material, T)
% Attempt exactly N updates with replacement at T (K). Track H (meV) and spin sums.
% Accept downhill or when log(U) < -dE/(kB*T).
% Cập nhật ngay spin được nhận để lần thử tiếp theo thấy cấu hình mới nhất.
validateattributes(T, {'numeric'}, {'scalar','real','finite','positive'});
thermalEnergy = material.kB*T;
assert(isfinite(thermalEnergy) && thermalEnergy > 0, 'Invalid thermal energy.');
spins = state.spins;
accepted = 0;
for attempt = 1:lattice.N
    i = randi(lattice.N);
    proposed = random_unit_vector();
    dE = delta_energy(i, proposed, spins, neighbors, weights, material.ku);
    if dE <= 0 || log(rand) < -dE/thermalEnergy
        change = proposed - spins(i,:);
        spins(i,:) = proposed;
        state.H = state.H + dE;
        state.S = state.S + change;
        state.staggered = state.staggered + lattice.signs(i,:).' * change;
        accepted = accepted + 1;
    end
end
state.spins = spins;
state.attempted = state.attempted + lattice.N;
state.accepted = state.accepted + accepted;
end
