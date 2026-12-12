function figures = plot_results(scan, estimates, opts)
% Save spin observables vs T (K), with one curve per size/cutoff/replicate.
% Put normalized m, e (meV/spin), chi (1/meV) and Cv in separate panels.
% Nếu có sai số khối, vẽ thanh sai số; chỉ dùng T* hữu hạn khi được cung cấp.
if exist('OCTAVE_VERSION','builtin') && isempty(available_graphics_toolkits())
    error('M02:NoGraphics','This Octave runtime has no graphics toolkit.');
end
[groupKeys,~,groups] = unique([vertcat(scan.dims),[scan.cutoff].',[scan.replicate].'],'rows');
metrics = {'mMagnitude','mzAbs','e','chiZ','chiAbs','Cv','binder','afmMagnitude'};
titles = {'Mean |m|','Mean |m_z|','Energy / spin (meV)','Signed chi_z (1/meV)', ...
    'Absolute chi_z (1/meV)','C_v (meV/spin/K)','Binder U_4','A/C/G staggered |m|'};
fig = figure('visible','off','position',[100 100 1080 840]);
closeFigure = onCleanup(@() close(fig));
for panel = 1:numel(metrics)
    subplot(4,2,panel);
    hold on
    metric = metrics{panel};
    for g = 1:size(groupKeys,1)
        subset = scan(groups==g);
        [temperature, order] = sort([subset.T]);
        obs = [subset(order).observables];
        values = vertcat(obs.(metric));
        group = groupKeys(g,:);
        nSeries = size(values,2);
        for channel = 1:nSeries
            name = sprintf('%dx%dx%d / %d shells / r%d',group);
            if nSeries > 1
                phases = 'ACG';
                name = [phases(channel) ' ' name];
            end
            v = values(:,channel);
            errors = [obs.blockErrors];
            uncertainty = vertcat(errors.(metric));
            u = uncertainty(:,channel);
            curve = plot(temperature, v, '-o','DisplayName',name);
            valid = isfinite(u);
            if any(valid)
                errorbar(temperature(valid),v(valid),u(valid),'linestyle','none', ...
                    'color',get(curve,'Color'),'HandleVisibility','off');
            end
        end
    end
    if ~isempty(estimates) && isfinite(estimates.temperatureK)
        yRange = ylim;
        line(repmat(estimates.temperatureK,1,2),yRange,'linestyle','--','color',[.4 .4 .4], ...
            'displayname','finite-size T*');
    end
    title(titles{panel});
    xlabel('Temperature (K)');
    grid on
    if panel == 1 || panel == numel(metrics)
        legend('show','location','best');
    end
    if panel == 1
        title({opts.label,titles{panel}},'Interpreter','none');
    end
end
figures = {fullfile(opts.outputDir,'observables.png')};
print(fig,figures{1},'-dpng','-r135');
end
