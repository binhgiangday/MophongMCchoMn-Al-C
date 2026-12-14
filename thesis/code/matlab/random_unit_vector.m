function s = random_unit_vector()
% Uniform solid-angle proposal on S^2 using two independent RNG draws.
% Output is a dimensionless 1-by-3 row. Lấy đều cos(theta) và góc phương vị.
u = 2*rand - 1;
phi = 2*pi*rand;
radius = sqrt(1-u^2);
s = [radius*cos(phi), radius*sin(phi), u];
end
