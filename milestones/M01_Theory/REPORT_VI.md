# Milestone 1 — Cơ sở lý thuyết và thiết kế Monte Carlo cho τ-MnAl

## 1. Từ ô tinh thể đến mạng spin

Trong pha có trật tự hóa học L1₀ của τ-Mn₅₀Al₅₀, các lớp nguyên tử Mn và Al xen kẽ theo trục tinh thể z. Ô nguyên thủy tứ phương gồm một Mn và một Al, với $a=b=2.755$ Å và $c=3.473$ Å. Mô hình gán một spin hiệu dụng cho mỗi ô. Tọa độ ô $(x,y,z)$ là số nguyên, còn vectơ vị trí có đơn vị Å là $(ax,by,cz)$. Mômen hiệu dụng của ô là $2.352-0.056=2.296\,\mu_B$, tính cả mômen Al ngược chiều Mn. [Hồ sơ dữ liệu đã xác minh](../../docs/source_verification_nieves2017.md)

Mỗi spin Heisenberg cổ điển là vectơ ba thành phần thực $\mathbf s_i=(s_{ix},s_{iy},s_{iz})$ với $|\mathbf s_i|=1$. Mô hình Ising giới hạn spin ở hai hướng, chẳng hạn $\pm\hat z$, nên bỏ qua định hướng ngang và chuyển động quay liên tục. Mô hình Heisenberg giữ các bậc tự do này để mô tả chi phí quay spin và dao động ngang. Dị hướng thiên về trục z nhưng vẫn cho phép các góc trung gian.

| Lớp | Toàn bộ độ dời $(d_x,d_y,d_z)$ | Phối trí $z_n$ | Khoảng cách (Å) | $J_n$ (meV) |
| --- | --- | ---: | ---: | ---: |
| 1 | (1,0,0), (−1,0,0), (0,1,0), (0,−1,0) | 4 | 2.755000000 | 34.749 |
| 2 | (0,0,1), (0,0,−1) | 2 | 3.473000000 | 20.926 |
| 3 | (1,1,0), (1,−1,0), (−1,1,0), (−1,−1,0) | 4 | 3.896158364 | 15.089 |
| 4 | (1,0,1), (1,0,−1), (−1,0,1), (−1,0,−1), (0,1,1), (0,1,−1), (0,−1,1), (0,−1,−1) | 8 | 4.433029889 | −7.456 |
| 5 | (1,1,1), (1,1,−1), (1,−1,1), (1,−1,−1), (−1,1,1), (−1,1,−1), (−1,−1,1), (−1,−1,−1) | 8 | 5.219365766 | 5.225 |

Mỗi dấu độc lập ở một thành phần khác 0 nhân đôi số hướng. Lớp 4 gồm hai nhóm độ dời, mỗi nhóm có bốn cách chọn dấu. Mỗi độ dời có độ dời nghịch đảo với cùng $J$. Khoảng cách suy ra từ $r=\sqrt{(ad_x)^2+(bd_y)^2+(cd_z)^2}$. Ví dụ lớp 4 có $r=\sqrt{2.755^2+3.473^2}=4.433029889$ Å. $J>0$ ưu tiên song song vì $-J(1)<-J(-1)$. $J<0$ ưu tiên đối song, nên lớp 4 cạnh tranh với các lớp dương.

Dùng điều kiện biên tuần hoàn để nối các mặt đối diện và giữ cùng số láng giềng cho mọi ô. Thành phần tọa độ của láng giềng là $\operatorname{mod}(x+d_x,L_x)$ và tương tự cho y, z. Ví dụ ở $L_x=6$, ô $x=0$ dịch −1 đến ô 5. Đổi sang chỉ số MATLAB bằng cách cộng 1 sau phép modulo. Với phân mạng đổi dấu cách một ô, $(-1)^{x+L_x}=(-1)^x$ chỉ khi $L_x$ chẵn. A-AFM cần $L_z$ chẵn, C-AFM theo quy ước dưới đây cần $L_x,L_y$ chẵn, còn G-AFM cần cả ba chẵn. Mạng $6^3=216$ spin đáp ứng cả ba và tất cả 26 láng giềng có chỉ số khác nhau.

## 2. Hamiltonian và năng lượng của một cập nhật

$$
H=-\tfrac12\sum_{i,j}J_{ij}\,\mathbf{s}_i\cdot\mathbf{s}_j
-k_u\sum_i s_{i,z}^2,\qquad |\mathbf{s}_i|=1.
$$

Tổng trao đổi đi qua cả $i\to j$ và $j\to i$, nên hệ số $1/2$ đưa mỗi cặp về một lần. $H$ có đơn vị meV. Mô hình khối đặt trường ngoài bằng 0, bỏ tương tác lưỡng cực và dùng năm lớp trao đổi. $J_{ij}$ đã là năng lượng cho spin đơn vị. Mômen hiệu dụng chỉ tham gia khi quy đổi đại lượng từ hoặc khi định nghĩa trường dò cho đáp ứng tuyến tính.

Với $k_u>0$, spin theo $\pm z$ có năng lượng dị hướng $-k_u$, còn spin trong mặt $xy$ có năng lượng dị hướng 0. Giữ nguyên giá trị mặc định Mục III $39.8\times10^{-24}$ J/spin. Chia cho $1.602176634\times10^{-22}$ J/meV được $k_u=0.248412061$ meV/spin. Bảng I cho $39\times10^{-24}$ J/spin, còn $K_uabc$ cho $39.80383680575\times10^{-24}$ J/spin với $K_u=1.51\times10^6$ J/m³. [Dữ liệu gốc và quy đổi](../../data/standardized/nieves2017_material.json)

Trong một bước thay spin i, đặt $\delta\mathbf s=\mathbf s_{\mathrm{new}}-\mathbf s_{\mathrm{old}}$. Chỉ các hạng chứa i thay đổi. Nhóm thứ nhất là $-\frac12\sum_j J_{ij}\delta\mathbf s\cdot\mathbf s_j$. Nhóm thứ hai là $-\frac12\sum_j J_{ji}\mathbf s_j\cdot\delta\mathbf s$. Hai nhóm bằng nhau do láng giềng đối xứng và $J_{ij}=J_{ji}$. Cộng với phần dị hướng tại i thu được

$$
\Delta E=-\delta\mathbf s\cdot\sum_j J_{ij}\mathbf s_j
-k_u(s_{\mathrm{new},z}^2-s_{\mathrm{old},z}^2).
$$

Hệ số $1/2$ đã triệt tiêu. $\Delta E$ là biến thiên của **toàn hệ** theo meV, dùng trực tiếp trong phép chấp nhận. Ví dụ trong nền FM z, trường trao đổi cục bộ là $223.356\,\hat z$ meV. Khi quay một spin sang x, $\Delta E=223.356+k_u=223.604412061$ meV. Quay đồng loạt mọi spin từ z sang x chỉ đổi phần dị hướng, vì các tích vô hướng của cặp vẫn bằng một.

## 3. Tập hợp chính tắc và lấy mẫu Metropolis

Hệ có số spin cố định, tiếp xúc với nguồn nhiệt ở $T>0$. Viết $\mathbf S=(\mathbf s_1,\ldots,\mathbf s_N)$, $d\mu=\prod_i d\Omega_i/(4\pi)$, $\beta=1/(k_BT)$ và $k_B=0.08617333262$ meV/K. Với $\Omega$ là góc khối, xác suất của một miền cấu hình là tích phân của mật độ Boltzmann $\pi(\mathbf S)=e^{-\beta H(\mathbf S)}/Z$ trên miền đó. Hàm phân hoạch $Z=\int e^{-\beta H}\,d\mu$ chuẩn hóa xác suất. Giá trị trung bình của một đại lượng $A$ là $\langle A\rangle=Z^{-1}\int A e^{-\beta H}\,d\mu$.

Mỗi bước MCMC phụ thuộc cấu hình hiện tại. Ma trận chuyển xác suất thỏa cân bằng chi tiết khi $\pi(S)P(S,S')=\pi(S')P(S',S)$, bảo đảm tính dừng của $\pi$. Với đề xuất đối xứng $q(S,S')=q(S',S)$, tỷ số xác suất đích là $e^{-\beta\Delta E}$. Chọn

$$
P_{\rm accept}=\min(1,e^{-\beta\Delta E})
$$

cho đề xuất khác cấu hình hiện tại. Thật vậy, tích $\pi(S)q(S,S')P_{\rm accept}$ bằng $q(S,S')\min(\pi(S),\pi(S'))$ ở cả hai chiều. Nếu từ chối, giữ cấu hình cũ. Dùng chọn vị trí ngẫu nhiên đều có hoàn lại và đề xuất một hướng đều độc lập trên mặt cầu. Ở $T>0$, mọi lân cận hướng có độ đo dương đều tiếp cận được qua chuỗi cập nhật từng spin. Bước giữ nguyên do từ chối tại các trạng thái có đề xuất tăng năng lượng hỗ trợ tính phi chu kỳ. Đây là tính ergodic của thiết kế tại $T>0$, không phải bằng chứng rằng một lần chạy hữu hạn đã trộn đủ. Ở 600 K, ví dụ quay một spin nói trên có $k_BT=51.704$ meV và xác suất chấp nhận khoảng 0.0133.

Với hai số ngẫu nhiên đều độc lập, lấy $u=2\,\mathrm{rand}-1$, $\phi=2\pi\,\mathrm{rand}$, rồi đặt
$$
s_x=\sqrt{1-u^2}\cos\phi,\qquad
s_y=\sqrt{1-u^2}\sin\phi,\qquad s_z=u.
$$
Do $u=\cos\theta$, phần tử diện tích $\sin\theta\,d\theta\,d\phi$ có độ lớn $du\,d\phi$. Lấy đều $\theta$ sẽ cho quá nhiều mẫu gần các cực so với diện tích ở đó. Một đề xuất đối xứng khác có thể dùng chỏm cầu có góc mở cố định quanh hướng hiện tại vì điều kiện $\mathbf s\cdot\mathbf s'\ge\cos\theta_{\max}$ đối xứng và diện tích chỏm không đổi. Cần khóa góc mở trước giai đoạn đo và giữ một đường đi khả thi giữa mọi hướng.

Một sweep là $N$ lần **thử** cập nhật, kể cả lần từ chối. Chọn vị trí có hoàn lại nên một ô có thể được thử nhiều lần trong một sweep. Sau khởi tạo, chạy các sweep cân bằng, bỏ chúng khỏi trung bình, rồi thu số đo định kỳ. Duyệt các nhiệt độ và seed độc lập, ghi lịch sử nhiệt nếu dùng trạng thái nhiệt độ trước. Checkpoint lưu spin, trạng thái bộ sinh ngẫu nhiên, giai đoạn, bộ tích lũy và cấu hình chạy để tiếp tục đúng chuỗi. Sweep đếm công việc lấy mẫu, không cho đơn vị giây vì luật cập nhật được xây dựng để lấy mẫu phân bố tĩnh. [Mã giả chi tiết](../../docs/algorithm_pseudocode.md)

## 4. Đại lượng theo nhiệt độ

Ở mỗi mẫu, tích lũy tổng spin $\mathbf S_{\rm tot}$, tổng năng lượng $H$ (meV) và các tổng phân mạng. Đặt $\mathbf m=\mathbf S_{\rm tot}/N$, $e=H/N$, $\beta=1/(k_BT)$. Dấu ngoặc $\langle\cdot\rangle$ chỉ trung bình sau cân bằng. Tính từng mômen trên từng mẫu **trước** khi lấy trung bình.

| Đại lượng | Công thức | Đơn vị và cách tích lũy |
| --- | --- | --- |
| Từ độ vectơ | $\langle\mathbf m\rangle$ | Không thứ nguyên, lưu ba thành phần |
| Độ lớn từ độ | $\langle\lVert\mathbf m\rVert\rangle$ | Không thứ nguyên, lấy chuẩn trước khi lấy trung bình |
| Từ độ trục dễ | $\langle m_z\rangle$ | Có dấu, không thứ nguyên |
| Từ độ tuyệt đối trục dễ | $\langle\lvert m_z\rvert\rangle$ | Không thứ nguyên, theo dõi độ lớn trật tự khi chuỗi đổi dấu |
| Năng lượng trung bình | $\langle e\rangle$ | meV/spin |
| Độ cảm dọc | $\chi_z^*=N\beta(\langle m_z^2\rangle-\langle m_z\rangle^2)$ | meV⁻¹, đáp ứng $m_z$ với trường liên hợp năng lượng trên spin |
| Ước lượng đỉnh theo giá trị tuyệt đối | $\chi_{\mathrm{abs},z}^*=N\beta(\langle m_z^2\rangle-\langle\lvert m_z\rvert\rangle^2)$ | meV⁻¹, chỉ báo hữu hạn để xác định vùng đỉnh |
| Nhiệt dung trên spin | $c_V=N(\langle e^2\rangle-\langle e\rangle^2)/(k_BT^2)$ | meV/(spin·K), chia cho $k_B$ để biểu diễn theo $k_B$/spin |
| Binder trục dễ | $U_{4,z}=1-\langle m_z^4\rangle/(3\langle m_z^2\rangle^2)$ | Không thứ nguyên, cần $\langle m_z^2\rangle>0$ |

Để suy ra $\chi_z^*$, thêm trường dò $h$ theo $H_h=H-hNm_z$, trong đó h có đơn vị meV. Lấy đạo hàm $\langle m_z\rangle_h$ theo h. Đạo hàm tử số cho $N\beta\langle m_z^2\rangle$, đạo hàm mẫu $Z_h$ trừ $N\beta\langle m_z\rangle^2$. Độ cảm nhiệt động là đáp ứng của từ độ có dấu tại $h=0$. Nếu dùng $|m_z|$ để giảm ảnh hưởng đảo dấu trong hệ hữu hạn, phương sai dùng $\langle\lvert m_z\rvert\rangle^2$, cho một ước lượng đỉnh khác. Tương tự, $-\partial_\beta\langle H\rangle=\langle H^2\rangle-\langle H\rangle^2$. Do $d\beta/dT=-1/(k_BT^2)$, suy ra $c_V=N^{-1}d\langle H\rangle/dT=\operatorname{Var}(H)/(Nk_BT^2)$. Thay $H=Ne$ thu được công thức trong bảng.

Đặt $\mu=2.296\,\mu_B\simeq2.1293\times10^{-23}$ A·m², $V_{\rm cell}=abc\times10^{-30}$ m³ và $M_s=\mu/V_{\rm cell}$. Khi đó $\mathbf M=M_s\langle\mathbf m\rangle$ theo A/m và $\mathbf J_{\rm pol}=\mu_0\mathbf M$ theo T. Với mọi spin cùng hướng, $M_s\simeq8.08\times10^5$ A/m và $\mu_0 M_s\simeq1.015$ T từ các đầu vào đã làm tròn. $\mathbf J_{\rm pol}$ là phân cực từ. Với trường dò $B_{\rm ext}$ tính theo tesla, $h=\mu B_{\rm ext}/c_E$, trong đó $c_E=1.602176634\times10^{-22}$ J/meV. Vậy $\partial M_z/\partial B_{\rm ext}=M_s\mu\chi_z^*/c_E$ theo (A/m)/T. Nếu đặt $B_{\rm ext}=\mu_0 H_{\rm ext}$ trong quy ước trường dò, độ cảm theo $H_{\rm ext}$ nhân thêm $\mu_0$ và không thứ nguyên.

## 5. Trật tự phản sắt từ và phép kiểm tra giải tích

Đặt $\mathbf m_p=N^{-1}\sum_i\eta_p(i)\mathbf s_i$, với $\eta_A=(-1)^z$ (mặt $xy$ cùng hướng, xen kẽ theo z), $\eta_C=(-1)^{x+y}$ (chuỗi theo z, xen kẽ trong mặt) và $\eta_G=(-1)^{x+y+z}$ (xen kẽ theo cả ba trục). Theo dõi $\langle\|\mathbf m_p\|\rangle$, $\langle |m_{p,z}|\rangle$ và các mômen bậc hai, bậc bốn của $m_{p,z}$. Một cấu hình A-AFM hoàn hảo có tổng từ độ 0, nhưng $|m_{A,z}|=1$. Hệ FM ở cân bằng hữu hạn cũng có thể có $\langle m_z\rangle=0$ nếu chuỗi đảo dấu. Vì vậy cần xem độ lớn, trật tự so le và xu thế theo kích thước. Đỉnh phương sai của $m_{p,z}$ hoặc $|m_{p,z}|$, nhân $N\beta$, có thể xác định vùng nhiệt độ trật tự của kênh p. Các trật tự so le không thứ nguyên và các hệ số dao động có đơn vị meV⁻¹ theo quy ước trường dò năng lượng. Chỉ kênh có dấu tương ứng với đạo hàm theo trường **so le** liên hợp. So sánh đỉnh theo kích thước và Binder so le để phân biệt chuyển pha với tín hiệu hữu hạn.

Với cấu hình thẳng hàng theo z, $\mathbf s_i=\eta_i\hat z$ nên tích của cặp chỉ phụ thuộc vào độ dời. Chẳng hạn A-AFM cho $\eta_i\eta_{i+\mathbf d}=(-1)^{d_z}$, do đó $+1$ ở lớp 1 và 3, $-1$ ở lớp 2, 4, 5. Tính tổng $Q_p=\sum_n J_n\sum_{\mathbf d\in n}\eta_i\eta_{i+\mathbf d}$ rồi dùng $e_p=-Q_p/2-k_u$. FM x bỏ phần $-k_u$.

| Cấu hình | Dấu cặp ở lớp 1–5 | $Q_p$ (meV) | $e$ (meV/spin) |
| --- | --- | ---: | ---: |
| FM z | + + + + + | 223.356 | −111.926412061 |
| FM x | + + + + + | 223.356 | −111.678000000 |
| A-AFM z | + − + − − | 175.348 | −87.922412061 |
| C-AFM z | − + + − + | 64.660 | −32.578412061 |
| G-AFM z | − − + + − | −221.940 | 110.721587939 |

Chênh lệch $e_{\rm A}-e_{\rm FM}=(2J_2+8J_4+8J_5)=41.852-59.648+41.800=24.004$ meV/spin với năm lớp. Cắt tương tác sau lớp 4 có chủ đích cho $41.852-59.648=-17.796$ meV/spin. Chênh lệch đổi dấu do bỏ đóng góp $8J_5$ khỏi Hamiltonian rút gọn. Dữ liệu $J_5=5.225$ meV vẫn được giữ. Thứ tự năng lượng chỉ áp dụng cho các cấu hình đã xét. Bài toán trạng thái cơ bản còn cần khảo sát nghiệm không thẳng hàng và các chu kỳ khác.

Hàm kiểm thử tính trực tiếp tổng cặp có hướng trên mạng $6^3$ và đối chiếu với các giá trị giải tích từ dấu cặp. GNU Octave 9.4.0 chạy **PASS** cả kiểm thử M01 và hồi quy M00 (mã thoát 0). MATLAB **NOT RUN** vì không có trình thực thi. [Mã kiểm thử](../../tests/test_analytic_configurations.m) · [Nhật ký thực tế](EXECUTION.log)

## 6. Chuyển pha, hội tụ và độ bất định

Ở nhiệt độ thấp, trao đổi và dị hướng ưu tiên các trạng thái trật tự. Khi tăng nhiệt độ, entropy của nhiều cấu hình kém trật tự tăng vai trò. Chuyển pha nhiệt động được xác định trong giới hạn kích thước vô hạn. Một mạng hữu hạn thường cho một vùng chuyển tiếp trơn và đỉnh dao động có vị trí phụ thuộc kích thước. Với thuật toán cập nhật cục bộ, vùng tương quan gần chuyển pha lớn lên và thời gian mất tương quan dài hơn. Đó là chậm tới hạn. Đếm số sweep như số mẫu độc lập sẽ đánh giá thiếu độ bất định.

Kế hoạch tương lai thay đổi kích thước mạng, thời gian cân bằng, độ dài đo, bước nhiệt, số lớp, số seed và cách lấy mẫu lỗi. Chạy từ hai cấu hình rất khác nhau để kiểm tra còn nhớ trạng thái đầu hay không. Dùng phân tích tự tương quan, chia khối và so sánh giữa các seed. Sau khảo sát sơ bộ, có thể dùng giao điểm Binder và phân tích kích thước hữu hạn. M01 chỉ thiết kế các phép khảo sát này. Các cấu hình giải tích và lịch chạy thử chưa xác lập hội tụ hay $T_c$. [Kế hoạch hội tụ](../../docs/convergence_plan.md)

## 7. Tài liệu và phạm vi xác minh

- P. Nieves, S. Arapan, T. Schrefl và S. Cuesta-Lopez (2017), *Atomistic spin dynamics simulations of the MnAl τ-phase and its antiphase boundary*, Physical Review B **96**, 224411. Dùng Mục II.A, Bảng I, Mục III và phương trình (3) theo hồ sơ M00. Trợ lý nghiên cứu đã đối chiếu PDF do giảng viên cung cấp trong M00. [DOI](https://doi.org/10.1103/PhysRevB.96.224411) · [Hồ sơ xác minh](../../docs/source_verification_nieves2017.md)
- N. Metropolis, A. W. Rosenbluth, M. N. Rosenbluth, A. H. Teller và E. Teller (1953), *Equation of State Calculations by Fast Computing Machines*, Journal of Chemical Physics **21**, 1087–1092. Dùng định danh thư mục từ đề bài. [DOI](https://doi.org/10.1063/1.1699114)

Trong M01 proxy từ chối cả hai truy cập DOI (CONNECT 403), nên không kiểm tra toàn văn độc lập. Các suy dẫn thống kê trong báo cáo đi từ phân bố chính tắc và điều kiện cân bằng chi tiết. Các nguồn trao đổi khác, gồm bộ MnAlC, vẫn chờ xác minh theo M00. [Sổ nguồn](../../data/source_registry.csv)

[Cơ sở tính toán bổ sung](../../docs/theory_monte_carlo.md) · [Đặc tả MATLAB](../../docs/matlab_function_specification.md) · [Câu hỏi bảo vệ](DEFENSE_QA.md)
