function estimate = find_critical_temperature(scan, method, opts)
% Estimate finite-size T* (K) from a peak or Binder crossing.
% Input: struct with vectors T/values or one size/cutoff/replicate of scan records.
% opts.other supplies the second curve for crossings; maxStepK flags coarse brackets.
% Chỉ nội suy ở miền trong, báo dữ liệu thiếu, đỉnh biên và nghiệm mơ hồ.
if nargin < 3
    opts = struct();
end
method = lower(char(method));
assert(any(strcmp(method,{'peak','crossing'})), 'Choose peak or crossing.');
if ~isfield(opts,'field')
    opts.field = 'chiAbs';
    if strcmp(method,'crossing')
        opts.field = 'binder';
    end
end
if ~isfield(opts,'maxStepK')
    opts.maxStepK = 25;
end
validateattributes(opts.maxStepK,{'numeric'},{'scalar','real','positive','finite'});
estimate = struct('kind','finite-size pseudocritical estimate','method',method, ...
    'temperatureK',NaN,'gridBracketK',[NaN NaN],'resolutionInsufficient',false, ...
    'status','missing_data','confidenceIntervalK',[NaN NaN]);
[t,y,ok] = read_curve(scan,opts);
if ~ok
    return
end
if numel(t) < 3
    estimate.status = 'insufficient_resolution';
    estimate.resolutionInsufficient = true;
    return
end
if strcmp(method,'peak')
    candidates = find(y == max(y));
    if numel(candidates) ~= 1
        estimate.status = 'ambiguous_peak';
        return
    end
    i = candidates(1);
    if i == 1 || i == numel(t)
        estimate.status = 'boundary_peak';
        return
    end
    rows = i-1:i+1;
    x = t(rows)-t(i);
    coefficients = polyfit(x,y(rows),2);
    vertex = -coefficients(2)/(2*coefficients(1));
    estimate.gridBracketK = t([i-1 i+1]).';
    estimate.resolutionInsufficient = max(diff(t(rows))) > opts.maxStepK;
    if coefficients(1) < 0 && vertex > x(1) && vertex < x(3)
        estimate.temperatureK = t(i)+vertex;
        estimate.status = 'interior_peak';
    else
        estimate.temperatureK = t(i);
        estimate.status = 'grid_peak_only';
        estimate.resolutionInsufficient = true;
    end
else
    assert(isfield(opts,'other'), 'Crossing requires a second curve in opts.other.');
    [otherT,otherY,ok] = read_curve(opts.other,opts);
    if ~ok
        return
    end
    if numel(otherT) < 3
        estimate.status = 'insufficient_resolution';
        estimate.resolutionInsufficient = true;
        return
    end
    lower = max(t(1),otherT(1));
    upper = min(t(end),otherT(end));
    grid = unique([t(t>=lower & t<=upper);otherT(otherT>=lower & otherT<=upper)]);
    if numel(grid) < 3
        estimate.status = 'insufficient_overlap';
        estimate.resolutionInsufficient = true;
        return
    end
    difference = interp1(t,y,grid)-interp1(otherT,otherY,grid);
    exact = find(difference==0);
    changed = find(sign(difference(1:end-1)).*sign(difference(2:end))<0);
    if numel(exact)+numel(changed) ~= 1
        estimate.status = 'no_crossing';
        if ~isempty(exact) || ~isempty(changed)
            estimate.status = 'ambiguous_crossing';
        end
        return
    end
    if ~isempty(exact)
        i = exact(1);
        if i == 1 || i == numel(grid)
            estimate.status = 'boundary_crossing';
            return
        end
        if sign(difference(i-1)) == sign(difference(i+1))
            estimate.status = 'touch_without_crossing';
            return
        end
        estimate.temperatureK = grid(i);
        bracket = [i-1 i+1];
    else
        i = changed(1);
        scale = -difference(i)/(difference(i+1)-difference(i));
        estimate.temperatureK = grid(i)+scale*(grid(i+1)-grid(i));
        bracket = [i i+1];
    end
    estimate.gridBracketK = grid(bracket).';
    % Use spacing from both original curves, not the finer merged grid.
    tSteps = diff(t);
    otherSteps = diff(otherT);
    anchor = estimate.temperatureK;
    resolution = [tSteps(t(1:end-1)<=anchor & t(2:end)>=anchor); ...
        otherSteps(otherT(1:end-1)<=anchor & otherT(2:end)>=anchor)];
    estimate.resolutionInsufficient = max(resolution) > opts.maxStepK;
    estimate.status = 'interior_crossing';
end
end

function [t,y,ok] = read_curve(curve,opts)
% Normalize ordered scalar measurements to sorted columns and flag missing values.
% Với kết quả quét, chỉ nhận một kích thước/cutoff/lần lặp mỗi đường cong.
if isscalar(curve) && isfield(curve,'values')
    t = curve.T(:);
    y = curve.values(:);
else
    assert(~isempty(curve) && isfield(curve,'observables'), 'No scan observations provided.');
    assert(size(unique([vertcat(curve.dims),[curve.cutoff].',[curve.replicate].'],'rows'),1)==1, ...
        'Choose one size, cutoff and replicate per curve.');
    t = [curve.T].';
    obs = [curve.observables];
    values = vertcat(obs.(opts.field));
    if isfield(opts,'channel')
        values = values(:,opts.channel);
    end
    assert(numel(values)==numel(t), 'Choose one scalar observation channel.');
    y = values(:);
end
ok = ~isempty(t) && numel(t)==numel(y) && isreal(t) && isreal(y) && ...
    all(isfinite(t)) && all(isfinite(y)) && all(t>0) && numel(unique(t))==numel(t);
if ok
    [t,order] = sort(t);
    y = y(order);
end
end
