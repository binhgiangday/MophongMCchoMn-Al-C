function spins = initialize_spins(lattice, mode, axis)
% Return dimensionless N-by-3 unit spins, s_i = eta_i*axis or random S^2.
% Dùng dấu A/C/G và chỉ khởi tạo AFM khi chu kỳ hai ô khớp biên.
mode = lower(char(mode));
if strcmp(mode, 'random')
    spins = zeros(lattice.N,3);
    for i = 1:lattice.N
        spins(i,:) = random_unit_vector();
    end
    return
end
validateattributes(axis, {'numeric'}, {'vector','numel',3,'real','finite'});
axis = reshape(double(axis),1,3);
assert(abs(norm(axis)-1) < 1e-12, 'Collinear initialization axis must be a unit vector.');
if strcmp(mode, 'fm')
    spins = repmat(axis, lattice.N, 1);
else
    channel = find(strcmp(mode, {'a-afm','c-afm','g-afm'}));
    assert(isscalar(channel), 'Unknown spin initialization mode.');
    assert(lattice.periodicAFM(channel), 'AFM alternation requires even dimensions on its axes.');
    spins = lattice.signs(:,channel) * axis;
end
end
