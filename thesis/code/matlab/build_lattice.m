function lattice = build_lattice(dims, material)
% Map integer coordinates (N-by-3) to MATLAB indices and periodic AFM signs.
% R = (a*x,b*y,c*z) in angstrom; the system volume is N times the cell volume.
% ndgrid đặt x chạy nhanh nhất; cờ chẵn xác định kênh so le tương thích.
validateattributes(dims, {'numeric'}, {'vector','numel',3,'integer','finite'});
assert(all(dims >= 3), 'Each lattice dimension must be >= 3.');
dims = reshape(double(dims), 1, 3);
[x, y, z] = ndgrid(0:dims(1)-1, 0:dims(2)-1, 0:dims(3)-1);
coordinates = [x(:), y(:), z(:)];
lattice.dims = dims;
lattice.N = prod(dims);
lattice.coordinates = coordinates;
lattice.positionsAngstrom = bsxfun(@times, coordinates, material.cellAngstrom);
lattice.volumeM3 = lattice.N * material.volumeM3;
even = mod(dims, 2) == 0;
lattice.periodicAFM = [even(3), all(even(1:2)), all(even)];
lattice.signs = (-1).^[coordinates(:,3), sum(coordinates(:,1:2),2), sum(coordinates,2)];
lattice.signs(:, ~lattice.periodicAFM) = 0;
end
