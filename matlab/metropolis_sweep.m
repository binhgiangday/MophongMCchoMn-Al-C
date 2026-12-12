function [state, replay] = metropolis_sweep(state, neighbors, weights, lattice, material, T, draws)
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
% Replay columns: one-based site, proposed xyz and uniform acceptance variate.
explicit = nargin == 7;
replay = [];
if explicit
    assert(isequal(size(draws),[lattice.N 5]), 'Invalid replay matrix.');
    batch = true;
    sites = draws(:,1);
    proposals = draws(:,2:4);
    replay = zeros(lattice.N,2);
elseif batch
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
    if explicit
        take = dE <= 0 || log(draws(attempt,5)) < -dE/thermalEnergy;
        replay(attempt,:) = [dE,take];
    else
        take = dE <= 0 || log(rand) < -dE/thermalEnergy;
    end
    if take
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
