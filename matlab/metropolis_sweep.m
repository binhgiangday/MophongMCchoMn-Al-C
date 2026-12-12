function state = metropolis_sweep(state, neighbors, weights, lattice, material, T)
% Attempt exactly N updates with replacement at T (K). Track H (meV) and spin sums.
% Accept downhill or when log(U) < -dE/(kB*T).
% Cập nhật ngay spin được nhận để lần thử tiếp theo thấy cấu hình mới nhất.
validateattributes(T, {'numeric'}, {'scalar','real','finite','positive'});
thermalEnergy = material.kB*T;
assert(isfinite(thermalEnergy) && thermalEnergy > 0, 'Invalid thermal energy.');
spins = state.spins;
accepted = 0;
% Optional pre-draw changes RNG order only. Energy decisions remain sequential.
batch = isfield(state,'batchDraws') && state.batchDraws;
if batch
    sites = randi(lattice.N,lattice.N,1);
    u = 2*rand(lattice.N,1)-1;
    phi = 2*pi*rand(lattice.N,1);
    radius = sqrt(1-u.^2);
    proposals = [radius.*cos(phi), radius.*sin(phi), u];
end
for attempt = 1:lattice.N
    if batch
        i = sites(attempt);
        proposed = proposals(attempt,:);
    else
        i = randi(lattice.N);
        proposed = random_unit_vector();
    end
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
