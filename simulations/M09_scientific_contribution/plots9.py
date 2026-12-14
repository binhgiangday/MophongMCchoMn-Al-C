"""Draw only measured nodes. Open symbols preserve inconclusive diagnostics."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.colors import ListedColormap
import pandas as pd
import numpy as np
from tables9 import TAB,BASE,ST,OUT,PREV,SENS,MAG,OLD,ROOT

FIG=OUT/'figures'
PAL=['#075c87','#c24920','#178169','#79559d','#ad7300','#637687']
plt.rcParams.update({'svg.hashsalt':'m090','font.size':10,'axes.spines.top':False,'axes.spines.right':False,
    'axes.titleweight':'bold','axes.labelcolor':'#213e54','text.color':'#183247','axes.grid':True,
    'grid.alpha':.2,'axes.axisbelow':True,'lines.markersize':5,'legend.fontsize':9,'legend.frameon':False,
    'axes.prop_cycle':plt.cycler(color=PAL)})


def canvas(title,source,n=1,h=5):
    f,axes=plt.subplots(1,n,figsize=(10,h),layout='constrained')
    f.suptitle(title,fontsize=15,fontweight='bold')
    f.supxlabel(source,fontsize=9,color='#435e72')
    return f,axes


def save(f,name):
    f.savefig(FIG/(name+'.png'),dpi=300,metadata={'Software':'M09'})
    p=FIG/(name+'.svg')
    f.savefig(p,metadata={'Date':None})
    p.write_text('\n'.join(x.rstrip() for x in p.read_text().splitlines())+'\n')
    plt.close(f)


def series(ax,g,label,color=0,metric='mean',se='se',mark='o'):
    g=g.sort_values('T')
    x=g['T'].to_numpy()
    y=g[metric].to_numpy()
    ax.errorbar(x,y,yerr=g[se],fmt=mark+'-',lw=1.25,ms=4,capsize=2,label=label,color=PAL[color])
    bad=g.status.to_numpy()!='PASS'
    ax.plot(x[bad],y[bad],mark,mfc='white',mec=PAL[color],ms=5)


def axes_T(ax,y,legend=True):
    ax.set(xlabel='Nhiệt độ (K)',ylabel=y)
    if legend:
        ax.legend()


def baseplots(g):
    pilot=pd.read_csv(ROOT/'results/M04/temperature_scan/final_summary.csv')
    for field,unit,title,file in [('m','⟨|Σs|⟩ / N','Độ lớn từ độ','01_m'),('e','Năng lượng (meV/spin)','Năng lượng mỗi spin','02_energy')]:
        f,(a,b)=canvas('τ-MnAl   /   '+title,'Numba • EX05, trường bằng 0 • trái M04 thăm dò • phải M05–09, ±1 SE • rỗng ở phải khi chưa đạt',2)
        for L,v in pilot.groupby('L'):
            a.plot(v['T'],v[field],'o-',mfc='white',label=f'L = {L}',lw=1)
        for i,(L,v) in enumerate(g[g.metric==field].groupby('L')):
            series(b,v,f'L = {L}',i)
        a.set_title('Miền nhiệt độ rộng')
        b.set_title('Vùng chuyển trật tự')
        for ax in (a,b):
            axes_T(ax,unit)
        save(f,file)
    f,(a,b)=canvas('τ-MnAl   /   Dao động độ lớn từ độ','Numba • M08 và nút mới M09 • ±1 SE • đường nối hướng dẫn đọc',2)
    v=g[g.metric=='chi_m']
    for i,(L,u) in enumerate(v.groupby('L')):
        series(a,u,f'L = {L}',i)
    series(b,v[v.L==20],'L = 20',3)
    b.axvline(645,color=PAL[1],ls=':',label='Biên mới 645 K')
    b.set_xticks([615,625,635,645])
    b.margins(x=.15)
    for ax in (a,b):
        axes_T(ax,'χₘ (meV⁻¹)')
    save(f,'03_chi')
    p=pd.read_csv(TAB/'03_peaks.csv')
    f,(a,b)=canvas('Cực đại hữu hạn và ảnh hưởng của biên lưới',
        'EX05 • Numba • khoảng 95% chọn lại nút, 1.500 lượt • ký hiệu rỗng khi chưa đạt • L20 chỉ đổi biên trên',2)
    for i,(k,z) in enumerate(p.groupby('metric')):
        for j,r in enumerate(z.itertuples()):
            a.errorbar(r.L+.18*(2*i-1),r.candidate,yerr=[[r.candidate-r.low],[r.high-r.candidate]],fmt='so'[i],
                       mfc=PAL[i] if r.status=='PASS' else 'white',capsize=4,color=PAL[i],label=['Cv','χₘ'][i] if j==0 else None)
    a.set(xlabel='L (ô)',ylabel='Nhiệt độ cực đại (K)',xticks=[8,12,16,20])
    a.legend()
    for i,(path,label) in enumerate([(PREV/'statistics/bootstrap_nodes.csv','M08'),(BASE/'bootstrap.csv','M09')]):
        vals=pd.read_csv(path)['20']
        ticks=sorted(v[v.L==20]['T'].unique())
        if i==0:
            ticks=ticks[:-1]
        b.bar(np.array(ticks)+3*i-1.5,[100*(vals==x).mean() for x in ticks],width=3,color=PAL[i],label=label)
    b.set(xlabel='Nút được chọn, L = 20 (K)',ylabel='Số lượt (%)',xticks=[615,625,635,645],ylim=(0,85),xlim=(610,650))
    b.legend()
    save(f,'04_peaks')
    fits=pd.read_csv(BASE/'fits.csv')
    if (fits.status=='exploratory').all():
        f,ax=canvas('Độ nhạy của giao trục khi đổi miền kích thước',
            'EX05 • Numba • 95% bootstrap lấy mẫu • hồi quy thăm dò, chưa xác định Tc khối')
        for i,(sizes,z) in enumerate(fits.groupby('sizes',sort=False)):
            for j,r in enumerate(z.itertuples()):
                ax.errorbar(r.intercept,j+.12*(2*i-1),xerr=[[r.intercept-r.low],[r.high-r.intercept]],capsize=5,
                            fmt=['o','s'][i],color=PAL[i],label=f'L = {sizes}' if j==0 else None)
        ax.set_yticks(range(3),['Hằng','Ising  ν = 0,63002','Heisenberg  ν = 0,7112'])
        ax.set_xlabel('Giao trục thử (K)')
        ax.margins(y=.3)
        ax.legend(ncol=2,loc='upper left')
        save(f,'05_fit')


def perturbations():
    t=pd.read_csv(SENS/'grid.csv')
    t=t[t.metric=='chi_m']
    for n,(k,L) in enumerate([(4,8),(4,12),(5,8),(5,12)],6):
        f,ax=canvas(f'Đáp ứng của χₘ khi thay J{k}   /   L = {L}',
            'Numba • FM, 3–5 seed mỗi nút • ±1 SE • rỗng khi chưa đạt • biến thể D chỉ là giả định')
        for i,(model,label) in enumerate([('EX05','Nieves'),(f'J{k}lo',f'0,9 × J{k}'),(f'J{k}hi',f'1,1 × J{k}')]):
            d=t[(t.model==model)&(t.L==L)]
            series(ax,d[(d['T']-625)%10==0],label,i,mark='os^'[i])
            if L==8:
                z=d[(d['T']-625)%10!=0]
                ax.errorbar(z['T'],z['mean'],yerr=z.se,fmt='x',capsize=2,color=PAL[i],label='Bổ sung 5 K' if i==0 else None)
        axes_T(ax,'χₘ (meV⁻¹)')
        save(f,f'{n:02d}_J{k}_L{L}')
    s=pd.read_csv(SENS/'response.csv')
    if (s.status=='PASS').any():
        f,ax=canvas('Độ nhạy tương đối của nhiệt độ đỉnh',
            'Numba • mô hình D • thanh đậm 95% bootstrap • thanh mảnh lệch xuống cho kịch bản ±nửa bước')
        labels=[]
        for i,r in enumerate(s.itertuples()):
            labels.append(f'J{r.shell}    L = {r.L}    {r.step} K')
            if r.status!='PASS':
                ax.text(.02,i,'Chưa đủ bằng chứng',va='center',color=PAL[5])
                continue
            col=PAL[r.shell-4]
            ax.hlines(i,r.low,r.high,lw=4,color=col)
            ax.scatter(r.S,i,s=48,color=col,edgecolor='white',zorder=3)
            ax.errorbar(r.S,i-.17,xerr=[[r.S-r.grid_lo],[r.grid_hi-r.S]],fmt='|',color=col,capsize=4,lw=1)
        ax.axvline(0,lw=1,color=PAL[5])
        ax.set_yticks(range(len(labels)),labels)
        ax.set_xlabel('Sᵢ  (không thứ nguyên)')
        ax.set_xlim(-.95,.95)
        ax.margins(y=.14)
        ax.legend(handles=[Line2D([],[],color=PAL[i],label=f'J{i+4}') for i in range(2)],loc='upper left',ncol=2)
        save(f,'10_response')


def decomposition(t):
    m=t[(t.L==8)&(t.backend=='Numba')]
    ref=m[(m.model=='EX05')&(m.start=='fm')]
    note='Numba • L = 8, 3–5 seed • ±1 SE • rỗng khi chưa đạt • lấy mẫu trực tiếp mỗi 25 sweep'
    f,(a,b)=canvas('Tương quan spin theo lớp láng giềng',note,2)
    for k in range(1,6):
        series(a,ref[ref.metric==f'corr{k}'],f'C{k}',k-1)
    a.set_title('Nieves • EX05')
    for i,name in enumerate(['J4lo','J4hi','J5lo','J5hi']):
        series(b,m[(m.metric=='C4minus5')&(m.model==name)].sort_values('measure').drop_duplicates('T',keep='last'),name,i)
    b.set_title('Chênh lệch trong mô hình D')
    b.axhline(0,color=PAL[5],lw=.8)
    axes_T(a,'Cₙ (không thứ nguyên)')
    axes_T(b,'C₄ − C₅')
    save(f,'11_correlations')
    f,ax=canvas('Năng lượng trao đổi của từng lớp   /   EX05',note)
    for i in range(5):
        series(ax,ref[ref.metric==f'en{i+1}'],f'e{i+1}',i)
    ax.axhline(0,color=PAL[5],lw=.8)
    axes_T(ax,'Năng lượng (meV/spin)')
    save(f,'12_shell_energy')
    f,(a,b)=canvas('Kiểm tổng năng lượng   /   EX05',note,2)
    for i,(q,label) in enumerate([('et','Tổng trực tiếp'),('ex','Tổng trao đổi')]):
        series(a,ref[ref.metric==q],label,i,mark=['o','x'][i])
    series(b,ref[ref.metric=='ea'],'Dị hướng',2)
    a.set_title('Hai đường gần trùng nhau')
    b.set_title('Thành phần dị hướng')
    for ax in (a,b):
        axes_T(ax,'Năng lượng (meV/spin)')
    save(f,'13_total')
    f,(a,b)=canvas('Bỏ lớp thứ năm   /   So sánh EX04 và EX05',
                    'Numba • L = 8 • EX04 bắt đầu A-AFM, EX05 bắt đầu FM • ±1 SE • rỗng khi chưa đạt',2)
    for i,(name,g) in enumerate([('EX05',ref),('EX04',m[m.model=='EX04'])]):
        for ax,k in zip([a,b],['corr4','corr5']):
            series(ax,g[g.metric==k],name,i)
            ax.axhline(0,color=PAL[5],lw=.8)
    axes_T(a,'C₄')
    axes_T(b,'C₅ hình học (EX04 có J₅ = 0)')
    save(f,'14_cutoff')
    f,axes=canvas('Biên độ trật tự của bốn cấu hình',
        'Numba • L = 8 • ±1 SE • rỗng khi chưa đạt • các điểm rời rạc, không suy đường biên pha',2)
    for ax,(name,u) in zip(axes,[('EX05',ref),('EX04',m[m.model=='EX04'])]):
        for i,k in enumerate(['m','A','C','G']):
            series(ax,u[u.metric==k],['FM','A','C','G'][i],i,mark='os^D'[i])
        ax.set_title(name)
        axes_T(ax,'Độ lớn (spin đơn vị)')
        ax.set_ylim(-.035,1.07)
    save(f,'15_order')
    sf=pd.read_csv(MAG/'structure.csv')
    f,axes=canvas('Cường độ từ ở các vectơ sóng được phép',
        'Numba • L = 12 • ±1 SE • rỗng khi chưa đạt • k = 2 dọc c cho chu kỳ 6 ô',2)
    for ax,name in zip(axes,['J4hi','J5hi']):
        for i,k in enumerate(['FM','A','C','G','axial k=2']):
            g=sf[(sf.L==12)&(sf.model==name)&(sf.q==k)]
            series(ax,g,k,i,metric='S_mean',se='S_se',mark='os^Dv'[i])
        ax.set_title(name+'  •  D')
        ax.set_yscale('log')
        ax.set_ylim(top=1200)
        ax.legend(loc='upper center',ncol=3,fontsize=8)
        axes_T(ax,'S(q) (thang log)',False)
    save(f,'16_structure')


def mechanism(t):
    bnd=pd.read_csv(MAG/'boundary.csv')
    gaps=pd.read_csv(MAG/'gaps.csv')
    modes=pd.read_csv(MAG/'fourier.csv')
    f,(a,b)=canvas('Cạnh tranh giữa các mặt phẳng   /   Hai cấu hình lý tưởng',
        'Đại số từ tham số Nieves • năng lượng ở 0 K • không có sai số lấy mẫu • đường suy biến chỉ so FM và A',2)
    a.plot(bnd.alpha,bnd.beta,label='Δe = 0')
    for i,r in enumerate(gaps.itertuples()):
        a.scatter(r.alpha,r.beta,s=38,color=PAL[i],label=r.model)
    a.text(.65,.82,'FM thấp hơn',color=PAL[0])
    a.text(1.39,.35,'A thấp hơn',color=PAL[1])
    a.set(xlabel='α = J₄′ / J₄',ylabel='β = J₅′ / J₅',xlim=(.5,1.75),ylim=(-.08,1.65))
    a.legend(ncol=2,loc='upper left',fontsize=8)
    for i,k in enumerate(['EX04','EX05']):
        u=modes[(modes.qx==0)&(modes.qy==0)&(modes.model==k)].sort_values('qz')
        b.plot(u.qz/np.pi,u.Jq_meV,'o-',label=k,color=PAL[i])
    b.axvline(1/3,ls=':',color=PAL[3],label='Chu kỳ 6 ô')
    b.set(xlabel='qz / π (qx = qy = 0)',ylabel='J(q) (meV)')
    b.legend(loc='upper center',ncol=3,fontsize=8)
    b.set_ylim(top=235)
    save(f,'17_boundary')
    u=pd.read_csv(MAG/'map_M07.csv')
    names=['EX04','A150','B05','A125','EX05']
    names=[k for k in names if k in set(u.model)]
    f,ax=canvas('Chỉ báo trật tự hữu hạn   /   Các điểm M07',
        'Numba M07 • L = 8 • phân loại theo cờ và sai số của M07 • để trống khi chưa đo • thăm dò')
    for label,marker,col,desc in [('m','o',0,'FM'),('A','s',1,'A-AFM'),('unclear','x',5,'Chưa rõ')]:
        v=u[u.model.isin(names)&(u.evidence==label)]
        ax.scatter(v['T'],[names.index(a) for a in v.model],color=PAL[col],s=55,marker=marker,label=desc)
    ax.set_yticks(range(len(names)),names)
    ax.set_xlabel('Nhiệt độ (K)')
    ax.set_ylim(-.5,len(names))
    ax.legend(loc='upper right',ncol=3)
    save(f,'18_map')
    f,(a,b)=canvas('Chẩn đoán hội tụ   /   Sự phụ thuộc vào đại lượng',
        'Numba • L = 8, 625 K, EX05 • ba seed mỗi kiểu khởi tạo • ±1 SE • rỗng khi chưa đạt',2)
    u=t[(t.L==8)&(t.model=='EX05')&(t['T']==625)]
    for i,(name,g) in enumerate(u.groupby('start')):
        data=g.set_index('metric')
        for j,k in enumerate(['m','abs_z','mz']):
            r=data.loc[k]
            a.errorbar(j+.15*(i-1),r['mean'],yerr=r.se,fmt='o',capsize=4,color=PAL[i],
                       mfc='white' if r.status!='PASS' else PAL[i],label=name if j==0 else None)
        b.bar(np.arange(5)+.24*(i-1),data.loc[['m','abs_z','mz','corr4','corr5'],'ess_min'],width=.23,label=name)
    a.set_xticks(range(3),['m','|mz|','mz'])
    a.set_ylabel('Trung bình (không thứ nguyên)')
    a.margins(x=.19,y=.35)
    a.legend(loc='upper center',ncol=3)
    b.set_xticks(range(5),['m','|mz|','mz','C₄','C₅'])
    b.axhline(100,ls='--',lw=1,color=PAL[5],label='Ngưỡng 100')
    b.set_yscale('log')
    b.set_ylabel('ESS nhỏ nhất (thang log)')
    b.legend(ncol=2,loc='upper left')
    b.set_ylim(top=b.get_ylim()[1]*4)
    save(f,'19_diagnostics')


def literature():
    t=pd.read_csv(TAB/'07_literature.csv')
    f,(a,b)=canvas('Đối chiếu công bố   /   Phân cực và nhiệt độ từ',
        'M05 L8 Numba, Javaid Bảng 1, Kim Bảng 3, Pasko Hình 5 • khác phương pháp và thành phần • chưa biết sai số nguồn',2,5.2)
    j=t[(t.source=='Javaid 2025')&(t.property=='μ0Ms')&(t.temperature_K=='300')]
    derived=pd.read_csv(PREV/'theoretical_comparison/derived.csv')
    v=derived.iloc[1].J_T
    a.barh(['MC Mn50Al50',*j.composition],[v,*j.value],color=[PAL[0]]+[PAL[2]]*3)
    a.errorbar(v,0,xerr=[[v-derived.iloc[2].J_T],[derived.iloc[3].J_T-v]],fmt='none',capsize=4,color='black',label='95% MC')
    a.bar_label(a.containers[0],fmt='%.3f',padding=5)
    a.set(xlabel='Phân cực ở 300 K (T)',xlim=(0,1.07))
    a.invert_yaxis()
    a.legend(loc='lower right')
    for i,(name,method,k) in enumerate([('Kim 2022','MFA','Tc'),('Javaid 2025','MC','Tc'),('Pasko 2013','VSM','Tc'),('Pasko 2013','VSM','Tp')]):
        u=t[(t.source==name)&(t.property==k)]
        b.scatter(u.carbon_at_pct,u.value,s=42,marker='os^D'[i],color=PAL[i],label=f'{name} {method} {k}')
    b.set(xlabel='Cacbon (at.%)',ylabel='Nhiệt độ theo công bố (K)',ylim=(555,730))
    b.legend(loc='upper right',fontsize=8)
    save(f,'20_literature')


if __name__=='__main__':
    t=pd.read_csv(ST/'decisions.csv')
    baseplots(pd.read_csv(BASE/'grid.csv'))
    perturbations()
    decomposition(t)
    mechanism(t)
    literature()
    print('Figure pairs',len(list(FIG.glob('*.svg'))))
