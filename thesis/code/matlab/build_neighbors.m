function [neighbors, weights, offsets, shellId] = build_neighbors(lattice, material, maxShell)
% Construct N-by-K directed neighbor indices from K-by-3 integer offsets.
% Wrap r+d with mod; pair weights (K-by-1) are given in meV.
% Kiểm tra khoảng cách, số hướng, ghép nghịch đảo và quấn biên.
if nargin < 3
    maxShell = 5;
end
validateattributes(maxShell, {'numeric'}, {'scalar','integer','finite'});
assert(maxShell >= 1 && maxShell <= 5, 'Exchange cutoff must be >= 1 and <= 5.');
dims = lattice.dims;
assert(all(dims >= 3), 'Each lattice dimension must be at least three.');
offsets = [
    1 0 0; -1 0 0; 0 1 0; 0 -1 0
    0 0 1; 0 0 -1
    1 1 0; 1 -1 0; -1 1 0; -1 -1 0
    1 0 1; 1 0 -1; -1 0 1; -1 0 -1
    0 1 1; 0 1 -1; 0 -1 1; 0 -1 -1
    1 1 1; 1 1 -1; 1 -1 1; 1 -1 -1
    -1 1 1; -1 1 -1; -1 -1 1; -1 -1 -1
];
shellId = [ones(4,1); 2*ones(2,1); 3*ones(4,1); 4*ones(8,1); 5*ones(8,1)];
assert(isequal(accumarray(shellId, 1), material.coordination), 'Shell counts disagree with data.');
distance = sqrt(sum(bsxfun(@times, offsets, material.cellAngstrom).^2, 2));
assert(all(abs(distance - material.distanceAngstrom(shellId)) < 1e-8), ...
    'Shell distances disagree with data.');
[found, representative] = ismember(material.representatives, offsets, 'rows');
assert(all(found) && isequal(shellId(representative), (1:5)'), 'Invalid shell representatives.');
keep = shellId <= maxShell;
offsets = offsets(keep,:);
shellId = shellId(keep);
weights = material.J(shellId);
[hasReverse, reverse] = ismember(-offsets, offsets, 'rows');
assert(all(hasReverse) && isequal(shellId, shellId(reverse)), 'Missing reciprocal offsets.');
neighbors = zeros(lattice.N, numel(weights));
for k = 1:numel(weights)
    wrapped = bsxfun(@mod, bsxfun(@plus, lattice.coordinates, offsets(k,:)), dims);
    neighbors(:,k) = sub2ind(dims, wrapped(:,1)+1, wrapped(:,2)+1, wrapped(:,3)+1);
end
sites = (1:lattice.N)';
assert(~any(any(bsxfun(@eq, neighbors, sites))) && ...
    all(all(diff(sort(neighbors,2),1,2) > 0)), 'Self or duplicate neighbors.');
for k = 1:numel(weights)
    assert(isequal(neighbors(neighbors(:,k),reverse(k)), sites), 'Nonreciprocal neighbors.');
end
end
