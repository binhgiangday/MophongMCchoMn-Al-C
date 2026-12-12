function obs = calculate_observables(trace, N, T, material, statsCfg)
% Reduce ordered e (R-by-1), m (R-by-3), and mAFM (R-by-3-by-3) measurements.
% chi=N*Var(mz)/(kB*T); Cv=N*Var(e)/(kB*T^2); U4=1-<mz^4>/(3*<mz^2>^2).
% Dùng phương sai tổng thể; nếu chỉ có một mẫu thì chỉ báo trung bình.
if nargin < 5
    statsCfg = struct();
end
validateattributes(N, {'numeric'}, {'scalar','integer','positive','finite'});
validateattributes(T, {'numeric'}, {'scalar','real','positive','finite'});
R = numel(trace.e);
assert(isequal(size(trace.e),[R 1]) && isequal(size(trace.m),[R 3]) && ...
    isequal(size(trace.mAFM),[R 3 3]), 'Unexpected measurement trace dimensions.');
obs = summarize(trace, N, T, material);
obs.sampleCount = R;
obs.units = struct('e','meV/spin','m','dimensionless','chi','1/meV', ...
    'Cv','meV/(spin*K)','M','A/m','polarization','T','binder','dimensionless');
obs.blockErrors = struct('blockSize',NaN,'blockCount',0,'e',NaN,'mMagnitude',NaN, ...
    'mzAbs',NaN,'chiZ',NaN,'chiAbs',NaN,'Cv',NaN,'binder',NaN,'afmMagnitude',nan(1,3), ...
    'chiAFM',nan(1,3),'chiAFMAbs',nan(1,3),'binderAFM',nan(1,3));
obs.diagnostic = 'No correlation-aware uncertainties estimated; retain the ordered trace.';
if R < 2
    obs.diagnostic = 'Need at least two measurements for fluctuation estimators.';
end
if isfield(statsCfg, 'blockSize')
    validateattributes(statsCfg.blockSize, {'numeric'}, {'scalar','integer','>=',2,'finite'});
    b = statsCfg.blockSize;
    blocks = floor(R/b);
    obs.blockErrors.blockSize = b;
    obs.blockErrors.blockCount = blocks;
    if blocks >= 3
        fields = fieldnames(obs.blockErrors);
        fields = fields(3:end);
        estimates = struct();
        for i = 1:numel(fields)
            name = fields{i};
            estimates.(name) = nan(blocks, numel(obs.blockErrors.(name)));
        end
        for j = 1:blocks
            keep = (1:b*blocks) <= (j-1)*b | (1:b*blocks) > j*b;
            sample = struct('e',trace.e(keep), 'm',trace.m(keep,:), 'mAFM',trace.mAFM(keep,:,:));
            reduced = summarize(sample, N, T, material);
            for i = 1:numel(fields)
                name = fields{i};
                estimates.(name)(j,:) = reduced.(name);
            end
        end
        for i = 1:numel(fields)
            name = fields{i};
            values = estimates.(name);
            obs.blockErrors.(name) = sqrt((blocks-1)*sum((values-mean(values,1)).^2,1)/blocks);
        end
        obs.diagnostic = 'Delete-one-block jackknife; validate block size against autocorrelation.';
    else
        obs.diagnostic = 'Need at least three complete blocks for jackknife errors.';
    end
end
end

function obs = summarize(trace, N, T, material)
% Calculate per-sample moments before means, using population variance.
% Tính độ lớn tức thời trước khi lấy trung bình và đổi đơn vị cho từ độ.
e = trace.e;
m = trace.m;
mz = m(:,3);
R = size(m,1);
obs.e = mean(e);
obs.mVector = mean(m,1);
obs.mMagnitude = mean(sqrt(sum(m.^2,2)));
obs.mz = mean(mz);
obs.mzAbs = mean(abs(mz));
Ms = material.momentAm2/material.volumeM3;
obs.MVector = Ms*obs.mVector;
obs.MMagnitude = Ms*obs.mMagnitude;
obs.Mz = Ms*obs.mz;
obs.MzAbs = Ms*obs.mzAbs;
obs.polarizationVector = material.mu0*obs.MVector;
obs.polarizationMagnitude = material.mu0*obs.MMagnitude;
obs.polarizationZ = material.mu0*obs.Mz;
obs.polarizationZAbs = material.mu0*obs.MzAbs;
obs.afmVector = reshape(mean(trace.mAFM,1),3,3).';
obs.afmMagnitude = reshape(mean(sqrt(sum(trace.mAFM.^2,2)),1),1,3);
afmZ = reshape(trace.mAFM(:,3,:),R,3);
obs.afmZ = mean(afmZ,1);
obs.afmZAbs = mean(abs(afmZ),1);
obs.chiZ = NaN;
obs.chiAbs = NaN;
obs.Cv = NaN;
obs.binder = NaN;
obs.chiAFM = nan(1,3);
obs.chiAFMAbs = nan(1,3);
obs.binderAFM = nan(1,3);
if R < 2
    return
end
scale = N/(material.kB*T);
obs.Cv = scale*var(e,1)/T;
obs.chiZ = scale*var(mz,1);
obs.chiAbs = scale*var(abs(mz),1);
obs.chiAFM = scale*var(afmZ,1,1);
obs.chiAFMAbs = scale*var(abs(afmZ),1,1);
z = [mz, afmZ];
secondMoment = mean(z.^2,1);
binder = nan(1,4);
valid = secondMoment > 0;
binder(valid) = 1 - mean(z(:,valid).^4,1)./(3*secondMoment(valid).^2);
obs.binder = binder(1);
obs.binderAFM = binder(2:4);
end
