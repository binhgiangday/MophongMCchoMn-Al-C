function test_analytic_configurations()
% Verify directed-bond and single-spin energies of prescribed tau-MnAl states.
% H = -0.5*sum_ij(Jij*dot(si,sj)) - ku*sum_i(si_z^2), with unit spins.
% No inputs, outputs, toolboxes, or sampling. Failure raises an assertion.
% Build the 6^3 periodic graph, sum bonds in meV, and compare meV/spin
% against independent constants from the shell-parity derivation in the report.
% Dựng mạng tuần hoàn, gán cấu hình cố định và đối chiếu năng lượng giải tích.

root = fileparts(fileparts(mfilename('fullpath')));
data = fullfile(root, 'data', 'standardized');
material = jsondecode(fileread(fullfile(data, 'nieves2017_material.json')));
assert(material.simulation_eligible && strcmp(material.verification_status, 'verified'), ...
    'Expected a verified and eligible material.');
lines = regexp(strtrim(fileread(fullfile(data, material.exchange.file))), '\r?\n', 'split');
headers = regexp(lines{1}, ',', 'split');
shell_column = strcmp(headers, 'shell');
exchange_column = strcmp(headers, 'J_standard_meV');
assert(numel(lines) == 6 && nnz(shell_column) == 1 && nnz(exchange_column) == 1, ...
    'Expected five exchange rows and required CSV columns.');
J = zeros(5, 1);
for shell = 1:5
    row = regexp(lines{shell + 1}, ',', 'split');
    assert(numel(row) == numel(headers) && str2double(row{shell_column}) == shell, ...
        'Expected exchange rows in shell order.');
    J(shell) = str2double(row{exchange_column});
end
assert(all(isfinite(J)), 'Exchange values must be finite and present.');
ku = material.anisotropy.(material.anisotropy.default_key).standard_value;

offsets = [
     1  0  0; -1  0  0;  0  1  0;  0 -1  0
     0  0  1;  0  0 -1
     1  1  0;  1 -1  0; -1  1  0; -1 -1  0
     1  0  1;  1  0 -1; -1  0  1; -1  0 -1
     0  1  1;  0  1 -1;  0 -1  1;  0 -1 -1
     1  1  1;  1  1 -1;  1 -1  1;  1 -1 -1
    -1  1  1; -1  1 -1; -1 -1  1; -1 -1 -1
];
shell_id = [ones(4, 1); 2*ones(2, 1); 3*ones(4, 1); 4*ones(8, 1); 5*ones(8, 1)];
reverse = [2 1 4 3 6 5 10 9 8 7 14 13 12 11 18 17 16 15 26 25 24 23 22 21 20 19];
assert(isequal(accumarray(shell_id, 1), [4; 2; 4; 8; 8]), 'Incorrect multiplicities.');
assert(size(unique(offsets, 'rows'), 1) == 26 && isequal(offsets(reverse, :), -offsets), ...
    'Expected all 26 unique displacements and their inverses.');
assert(isequal(shell_id(reverse), shell_id), 'Inverse displacement must have the same coupling.');

L = 6;
[x, y, z] = ndgrid(0:L-1);
coordinates = [x(:), y(:), z(:)];
N = size(coordinates, 1);
neighbors = zeros(N, 26);
for bond = 1:26
    wrapped = mod(bsxfun(@plus, coordinates, offsets(bond, :)), L);
    neighbors(:, bond) = sub2ind([L L L], wrapped(:, 1)+1, wrapped(:, 2)+1, wrapped(:, 3)+1);
end
sites = (1:N)';
assert(all(all(diff(sort(neighbors, 2), 1, 2) ~= 0)) && ...
    ~any(any(bsxfun(@eq, neighbors, sites))), 'Unexpected duplicate or self neighbor.');
for bond = 1:26
    assert(isequal(neighbors(neighbors(:, bond), reverse(bond)), sites), ...
        'Periodic neighbor graph must be reciprocal.');
end
weights = J(shell_id);
assert(abs(sum(weights) - 223.356) < 1e-9, 'Incorrect weighted exchange sum.');
fprintf('PASS: 6 x 6 x 6 periodic lattice, 26 reciprocal neighbors per site\n');
fprintf('PASS: weighted exchange sum %.3f meV\n', sum(weights));

zero = zeros(N, 1);
one = ones(N, 1);
a_order = (-1).^coordinates(:, 3);
c_order = (-1).^sum(coordinates(:, 1:2), 2);
g_order = (-1).^sum(coordinates, 2);
configurations = {[zero zero one], [one zero zero], [zero zero a_order], ...
    [zero zero c_order], [zero zero g_order]};
labels = {'FM z', 'FM x', 'A-AFM z', 'C-AFM z', 'G-AFM z'};
expected = [-111.926412061, -111.678, -87.922412061, -32.578412061, 110.721587939];
energies = zeros(1, numel(labels));
for state = 1:numel(labels)
    energies(state) = configuration_energy(configurations{state}, neighbors, weights, ku) / N;
    assert(abs(energies(state) - expected(state)) < 1e-8, ...
        'Unexpected analytic energy for %s.', labels{state});
    fprintf('PASS: %s %.9f meV/spin\n', labels{state}, energies(state));
end

gap = energies(3) - energies(1);
assert(abs(gap - 24.004) < 1e-8, 'Unexpected five-shell A-AFM minus FM gap.');
fprintf('PASS: A-AFM minus FM, shells 1-5, %.3f meV/spin\n', gap);

keep = shell_id <= 4;
fm_short = configuration_energy(configurations{1}, neighbors(:, keep), weights(keep), ku);
a_short = configuration_energy(configurations{3}, neighbors(:, keep), weights(keep), ku);
short_gap = (a_short - fm_short) / N;
assert(abs(short_gap - (-17.796)) < 1e-8, 'Unexpected four-shell A-AFM minus FM gap.');
fprintf('PASS: A-AFM minus FM, shells 1-4, %.3f meV/spin\n', short_gap);

old = configurations{1};
new = old;
new(1, :) = [1 0 0];
local_field = weights.' * old(neighbors(1, :), :);
delta = -dot(new(1, :) - old(1, :), local_field) - ku*(new(1, 3)^2 - old(1, 3)^2);
global_delta = configuration_energy(new, neighbors, weights, ku) - ...
    configuration_energy(old, neighbors, weights, ku);
assert(abs(delta - global_delta) < 1e-8 && abs(delta - 223.604412061) < 1e-8, ...
    'Local update must reproduce the total energy change.');
fprintf('PASS: single-spin z-to-x energy change %.9f meV\n', delta);
fprintf('PASS: all M01 analytic configuration checks completed\n');
end

function energy = configuration_energy(spins, neighbors, weights, ku)
% Sum prescribed spins (N-by-3) over directed bonds (N-by-K).
% Weights (K-by-1) and ku are in meV. Halve the pair sum to count each bond once.
% The FM and AFM reference cases check the returned total energy in meV.
% Cộng tích vô hướng cho từng cột láng giềng rồi trừ năng lượng dị hướng.
pair_sum = 0;
for bond = 1:numel(weights)
    pair_sum = pair_sum + weights(bond)*sum(sum(spins .* spins(neighbors(:, bond), :), 2));
end
energy = -0.5*pair_sum - ku*sum(spins(:, 3).^2);
end
