function test_input_data()
% Validate the M00 input tables and analytic bulk energy in MATLAB/Octave.
% Lengths are in angstrom, exchange in meV, and anisotropy in meV/spin.
% This check reads the data relative to this file and takes no arguments.

root = fileparts(fileparts(mfilename('fullpath')));
data = fullfile(root, 'data');
standardized = fullfile(data, 'standardized');
exchange = read_plain_csv(fullfile(standardized, 'nieves2017_exchange.csv'));
registry = read_plain_csv(fullfile(data, 'source_registry.csv'));
material = jsondecode(fileread(fullfile(standardized, 'nieves2017_material.json')));

shell = str2double(exchange.shell);
coordination = str2double(exchange.coordination_number);
J = str2double(exchange.J_standard_meV);
assert(isequal(shell, (1:5)'), 'Expected five shells in ascending order.');
assert(isequal(coordination, [4; 2; 4; 8; 8]), 'Incorrect shell coordination.');
assert(sum(coordination) == 26, 'Incorrect total coordination.');
assert(isequal(J, [34.749; 20.926; 15.089; -7.456; 5.225]), ...
    'Standardized exchange differs from the supplied Table I values.');
assert(isequal(J, str2double(exchange.J_original)), 'Original exchange differs.');
assert(all(strcmp(exchange.original_unit, 'meV')), 'Incorrect exchange unit.');
assert(J(4) < 0, 'Shell 4 must be antiferromagnetic.');
fprintf('PASS: five shells; coordination 26; Table I values and J4 sign\n');

lattice = [material.lattice.a.standard_value, material.lattice.b.standard_value, ...
    material.lattice.c.standard_value];
assert(isequal(lattice, [2.755, 2.755, 3.473]), 'Incorrect lattice parameters.');
volume = prod(lattice);
assert_close(volume, 26.360156825, 1e-9, 'Primitive volume');
assert_close(material.primitive_volume.standard_value, volume, 1e-9, 'Stored volume');
assert_close(material.reported_primitive_volume.standard_value, 26.358, 1e-9, ...
    'Published primitive volume');
displacements = [str2double(exchange.dx), str2double(exchange.dy), str2double(exchange.dz)];
assert(isequal(displacements, [1 0 0; 0 0 1; 1 1 0; 1 0 1; 1 1 1]), ...
    'Incorrect representative displacement.');
distances = sqrt(sum(bsxfun(@times, displacements, lattice).^2, 2));
assert_close(str2double(exchange.distance_angstrom), distances, 1e-8, 'Distances');
assert(all(strcmp(exchange.distance_provenance_type, 'C')), 'Distance provenance missing.');
fprintf('PASS: cell volume %.9f angstrom^3; derived shell distances\n', volume);

weighted_exchange = sum(coordination .* J);
assert_close(weighted_exchange, 223.356, 1e-9, 'Weighted exchange sum');
joule_per_meV = material.constants.joule_per_meV;
assert(joule_per_meV == 1.602176634e-22 && material.constants.metre_per_angstrom == 1e-10 ...
    && material.constants.kB_meV_per_K == 0.08617333262, 'Incorrect unit constants.');
anisotropy = material.anisotropy;
assert(strcmp(anisotropy.default_key, 'section_III'), 'Use Section III as default.');
assert(anisotropy.table_I.original_value == 39e-24 && ...
    anisotropy.section_III.original_value == 39.8e-24, 'Incorrect published anisotropy.');
ku = anisotropy.section_III.original_value / joule_per_meV;
assert_close(ku, 0.248412061, 1e-9, 'Default anisotropy');
assert_close(ku, anisotropy.section_III.standard_value, 1e-12, 'Stored default anisotropy');
ku_volume = anisotropy.Ku.standard_value * volume * material.constants.metre_per_angstrom^3;
assert_close(ku_volume, anisotropy.from_Ku_volume.original_value, 1e-30, 'Ku times volume');
assert_close(ku_volume / joule_per_meV, anisotropy.from_Ku_volume.standard_value, ...
    1e-12, 'Converted Ku times volume');
assert(material.Hamiltonian.spin_norm == 1 && material.Hamiltonian.directed_exchange ...
    && material.Hamiltonian.exchange_prefactor == 0.5 ...
    && material.Hamiltonian.external_field_T == 0 ...
    && ~material.Hamiltonian.include_dipole_dipole ...
    && material.effective_spins_per_cell.standard_value == 1, 'Incorrect bulk convention.');
assert(strcmp(anisotropy.easy_axis.standard_value, 'z'), 'Expected the z easy axis.');
fm_energy = -0.5 * weighted_exchange - ku;
assert_close(fm_energy, -111.926412061, 1e-9, 'Aligned FM energy');
fprintf('PASS: weighted exchange %.3f meV\n', weighted_exchange);
fprintf('PASS: default anisotropy %.9f meV/spin\n', ku);
fprintf('PASS: aligned FM energy %.9f meV/spin\n', fm_energy);

assert(numel(unique(registry.dataset_id)) == numel(registry.dataset_id), 'Duplicate dataset ID.');
assert(all(ismember(registry.simulation_eligible, {'true', 'false'})), 'Invalid eligibility flag.');
for index = 1:numel(registry.dataset_id)
    identifier = registry.DOI_or_article_id{index};
    assert(~isempty(regexp(identifier, '^(10\.[0-9]+/\S+|S[0-9]{16})$', 'once')), ...
        'Invalid DOI or article identifier.');
    assert(has_value(registry.dataset_id{index}) && has_value(registry.composition{index}) ...
        && has_value(registry.source_location{index}), 'Missing registry metadata.');
    if strcmp(registry.simulation_eligible{index}, 'true')
        assert(strcmp(registry.verification_status{index}, 'verified') ...
            && strcmp(registry.dataset_type{index}, 'pair_exchange'), ...
            'Only verified pair-exchange datasets can be enabled.');
    end
end
primary = strcmp(registry.dataset_id, material.dataset_id);
assert(sum(primary) == 1 && all(strcmp(exchange.dataset_id, material.dataset_id)), ...
    'Inconsistent primary dataset ID.');
assert(all(strcmp(exchange.DOI, material.DOI)) && strcmp(registry.DOI_or_article_id{primary}, material.DOI), ...
    'Inconsistent primary DOI.');
assert(all(strcmp(exchange.composition, material.composition)) && ...
    strcmp(registry.composition{primary}, material.composition), 'Inconsistent primary composition.');
assert(all(strcmp(exchange.verification_status, material.verification_status)) && ...
    strcmp(registry.verification_status{primary}, material.verification_status) && ...
    strcmp(registry.simulation_eligible{primary}, logical_text(material.simulation_eligible)), ...
    'Inconsistent primary verification or eligibility.');
assert(all(strcmp(exchange.source_location, material.exchange.source_location)) ...
    && all(strcmp(exchange.provenance_type, 'A')), 'Inconsistent exchange provenance.');
enabled = strcmp(registry.simulation_eligible, 'true');
assert(isequal(enabled, primary), 'M00 requires Nieves as the sole enabled dataset.');
fprintf('PASS: registry and eligibility metadata (%d enabled datasets)\n', ...
    sum(strcmp(registry.simulation_eligible, 'true')));
fprintf('PASS: all M00 input-data checks completed\n');
end

function assert_close(actual, expected, tolerance, label)
assert(all(abs(actual(:) - expected(:)) <= tolerance), '%s mismatch.', label);
end

function present = has_value(value)
present = ~isempty(strtrim(value)) && ~strcmp(value, 'NA');
end

function value = logical_text(flag)
if flag
    value = 'true';
else
    value = 'false';
end
end

function columns = read_plain_csv(filename)
% The M00 input tables use unquoted fields without embedded commas.
lines = regexp(strtrim(fileread(filename)), '\r?\n', 'split');
headers = regexp(lines{1}, ',', 'split');
cells = cell(numel(lines) - 1, numel(headers));
for index = 2:numel(lines)
    assert(isempty(strfind(lines{index}, '"')), 'Quoted fields unsupported in %s.', filename);
    row = regexp(lines{index}, ',', 'split');
    assert(numel(row) == numel(headers), 'Wrong column count at line %d of %s.', index, filename);
    cells(index - 1, :) = row;
end
columns = cell2struct(num2cell(cells, 1), headers, 2);
end
