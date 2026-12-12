# Đặc tả hàm MATLAB/Octave cho bộ giải tương lai

## Quy ước dữ liệu

- $N=L_xL_yL_z$ là số ô, K là số hướng trao đổi (26 cho năm lớp), R là số lần đo, Q là số điểm nhiệt. Dùng N × 3 cho tọa độ và spin, N × K cho bảng láng giềng, K × 1 cho J theo cột. Tọa độ nguyên bắt đầu từ 0, chỉ số MATLAB từ 1. Chỉ số tuyến tính tăng nhanh nhất theo x.
- Cấu trúc `material` gồm định danh, thành phần, dữ liệu nguồn, kích thước ô 1 × 3 (Å), thể tích ô (m³), mômen (μB và A·m²), $k_u$ (meV/spin), $k_B$ (meV/K) và bảng trao đổi. `lattice` chứa kích thước 1 × 3, tọa độ N × 3 và dấu phân mạng N × 3 nếu yêu cầu.
- `state` gồm spin N × 3, tổng năng lượng H (meV), tổng vectơ S (1 × 3), ba tổng phân mạng (3 × 3, hàng là A/C/G) và bộ đếm. `trace` gồm mẫu R × 1 cho e (meV/spin), R × 3 cho m và R × 3 × 3 cho m theo thành phần và kênh phân mạng. Từ độ và trật tự so le chuẩn hóa không thứ nguyên. Cấu trúc `cfg` lưu thông số chạy, các trị vô hướng và lịch nhiệt K. Các hàm dưới đây là đặc tả. [Mã giả đầy đủ](algorithm_pseudocode.md)

## 1. load_material_data.m

- **Chữ ký** `material = load_material_data(dataDir, datasetId)`, hai đường dẫn/định danh dạng chuỗi. Trả một cấu trúc có $a,b,c$, năm hàng trao đổi, giá trị dị hướng và trường siêu dữ liệu theo quy ước trên.
- **Mục đích và phương trình** chuẩn hóa $V=abc\times10^{-30}$ m³, $k_u=E_u/c_E$ với $c_E$ theo J/meV. Trao đổi đầu vào meV cho spin đơn vị.
- **Mã giả** đọc registry, yêu cầu đúng một mục đã xác minh và được bật; đối chiếu ID, DOI, thành phần, số lớp, đơn vị và quy ước; từ chối thiếu J; đọc dị hướng mặc định theo hồ sơ; trả vật liệu và thông tin nguồn để lưu vết.
- **Kiểm chứng** chạy kiểm thử M00, kiểm tra trong bản sao thử rằng cờ chưa xác minh hoặc J trống gây lỗi. Bước này bảo đảm dữ liệu số và nguồn được ghép đúng trước khi dựng mạng.

## 2. build_lattice.m

- **Chữ ký** `lattice = build_lattice(dims, material)` với `dims` là 1 × 3 số nguyên. Trả tọa độ N × 3, thể tích hệ $NV_{\rm cell}$ (m³), ánh xạ và dấu phân mạng có hỗ trợ tuần hoàn.
- **Mục đích và phương trình** biểu diễn $\mathbf R=(ax,by,cz)$ theo Å và $i=1+x+L_xy+L_xL_yz$.
- **Mã giả** dùng lưới nguyên 0 đến L−1 cho từng chiều; dàn theo thứ tự tuyến tính; đánh dấu kênh phân mạng hợp lệ theo tính chẵn; tính dấu ở kênh hợp lệ.
- **Kiểm chứng** xác nhận mạng 6³ có 216 ô, kiểm tra chỉ số hai góc và quấn vòng tại biên. Các trục lẻ vẫn có thể dùng cho FM nếu thỏa điều kiện xây láng giềng.

## 3. build_neighbors.m

- **Chữ ký** `[neighbors, weights, offsets, shellId] = build_neighbors(lattice, material, maxShell)`. Trả N × K chỉ số, K × 1 trọng số meV, K × 3 độ dời nguyên, K × 1 số lớp.
- **Mục đích và phương trình** tìm $j(i,k)$ từ $(\mathbf r_i+\mathbf d_k)\bmod\mathbf L$. Khoảng cách xác minh theo $r=\sqrt{(ad_x)^2+(bd_y)^2+(cd_z)^2}$ Å.
- **Mã giả** liệt kê hướng theo lớp; lọc đến `maxShell` với cutoff năm lớp mặc định; bọc biên rồi đổi chỉ số; kiểm tra cặp nghịch đảo và trọng số tương ứng. Từ chối cạnh bé hơn 3 trong thiết kế này.
- **Kiểm chứng** xác nhận 4, 2, 4, 8, 8 hướng đầy đủ, không tự nối hay trùng chỉ số ở 6³, đúng láng giềng nghịch đảo. Ghi cutoff trong cấu hình vì đổi cutoff đổi Hamiltonian.

## 4. initialize_spins.m

- **Chữ ký** `spins = initialize_spins(lattice, mode, axis)`. Trả N × 3 spin đơn vị, `axis` là vectơ 1 × 3 đơn vị cho khởi tạo thẳng hàng.
- **Mục đích và phương trình** khởi tạo $\mathbf s_i=\eta_i\hat{\mathbf n}$, với $\eta_i=1$ cho FM, hoặc pha A/C/G; chọn hướng ngẫu nhiên đều cho `random`.
- **Mã giả** kiểm tra mode, chuẩn trục và tính chẵn trên trục đổi dấu; trải dấu theo hàng của trục hoặc gọi bộ sinh hướng N lần với rng đã cài.
- **Kiểm chứng** kiểm tra chuẩn từng hàng, tổng m FM có độ lớn 1 và kênh AFM tương ứng có độ lớn 1. Trạng thái đầu là cấu hình thử cân bằng.

## 5. random_unit_vector.m

- **Chữ ký** `s = random_unit_vector()`, một hàng 1 × 3 không thứ nguyên, dùng rng hiện tại.
- **Mục đích và phương trình** đề xuất đều trên cầu với $u=2U-1,\phi=2\pi V$ và $s=(\sqrt{1-u^2}\cos\phi,\sqrt{1-u^2}\sin\phi,u)$.
- **Mã giả** lấy hai biến đều độc lập; tính bán kính ngang và ba thành phần; trả hàng. Giữ quy ước số lần gọi rng ổn định.
- **Kiểm chứng** kiểm tra chuẩn, thử trung bình từng trục xấp xỉ 0, mômen bậc hai xấp xỉ $1/3$, và histogram $s_z$ phẳng trong sai số mẫu.

## 6. total_energy.m

- **Chữ ký** `H = total_energy(spins, neighbors, weights, ku)`. Đầu vào N × 3, N × K, K × 1 và $k_u$ vô hướng (meV/spin). Trả H vô hướng theo meV.
- **Mục đích và phương trình** $H=-\tfrac12\sum_{i,k}J_k\mathbf s_i\cdot\mathbf s_{j(i,k)}-k_u\sum_i s_{i,z}^2$.
- **Mã giả** cộng theo cột láng giềng và hàng spin; áp hệ số 1/2; cộng dị hướng của mọi hàng.
- **Kiểm chứng** đối chiếu cả năm cấu hình M01 và hai cutoff. Chia cho N ở chỗ tính quan sát năng lượng mỗi spin.

## 7. delta_energy.m

- **Chữ ký** `dE = delta_energy(i, proposed, spins, neighbors, weights, ku)`. `i` là chỉ số 1 đến N, `proposed` là 1 × 3; đầu vào còn lại giống hàm tổng năng lượng. Trả $\Delta E$ theo meV.
- **Mục đích và phương trình** $\Delta E=-(\mathbf s'-\mathbf s_i)\cdot\sum_kJ_k\mathbf s_{j(i,k)}-k_u(s_z'^2-s_{i,z}^2)$.
- **Mã giả** lấy một hàng láng giềng; nhân trọng số rồi cộng thành vectơ 1 × 3; tính chênh lệch dị hướng.
- **Kiểm chứng** so với $H_{\rm mới}-H_{\rm cũ}$ khi thay từng spin, ở nhiều cấu hình và ô biên. M01 có ví dụ z sang x đạt 223.604412061 meV.

## 8. metropolis_sweep.m

- **Chữ ký** `state = metropolis_sweep(state, neighbors, weights, lattice, material, T)`. T là K, `state` trả spin, H, các tổng và đếm lũy kế. Các bảng N × K và K × 1 giữ nguyên trong sweep.
- **Mục đích và phương trình** thực hiện $N$ lần thử với $p=\min(1,e^{-\Delta E/(k_BT)})$.
- **Mã giả** chọn vị trí, sinh đề xuất và tính dE; kiểm tra log của số đều ở nhánh tăng năng lượng; khi nhận, cập nhật ngay hàng spin và các tổng, rồi thử vị trí tiếp theo.
- **Kiểm chứng** dùng rng cố định đối chiếu thứ tự thử, bộ đếm, và tổng năng lượng/vectơ với tính lại trực tiếp. Thử cả nhánh chấp nhận và từ chối.

## 9. run_temperature.m

- **Chữ ký** `[result, state, trace] = run_temperature(cfg, lattice, neighbors, weights, material, state)`. `cfg` gồm T (K), số sweep, bước đo, lịch checkpoint và thông tin rng. Trả kết quả tại một nhiệt độ, trạng thái cuối và R mẫu.
- **Mục đích và phương trình** bỏ thời đoạn cân bằng, ước lượng $\langle A\rangle$ bằng $R^{-1}\sum_t A_t$ trên các mẫu đo.
- **Mã giả** khởi tạo hoặc khôi phục trạng thái, chạy pha cân bằng; chuyển sang pha đo, ghi m, e và m so le mỗi bước định trước; lưu checkpoint và gọi hàm quan sát.
- **Kiểm chứng** kiểm tra số mẫu $\lfloor n_{\rm measure}/\mathrm{stride}\rfloor$, không lẫn mẫu cân bằng, và chạy nối tiếp có kết quả giống chạy liền mạch khi cố định rng/runtime.

## 10. calculate_observables.m

- **Chữ ký** `obs = calculate_observables(trace, N, T, material, statsCfg)`. Đầu vào R mẫu có thứ tự theo quy ước, N vô hướng nguyên và T theo K. Trả cấu trúc trung bình, đơn vị, sai số và cờ chẩn đoán.
- **Mục đích và phương trình** tính $N\beta\operatorname{Var}(m_z)$, $N\beta\operatorname{Var}(|m_z|)$, $N\operatorname{Var}(e)/(k_BT^2)$, và $U_4=1-\langle m_z^4\rangle/(3\langle m_z^2\rangle^2)$; tính m, e, A/C/G và mômen tương ứng theo bảng observables.
- **Mã giả** tính mômen theo từng mẫu trước khi gộp; chuyển từ độ sang A/m và T; giữ đơn vị của $\chi^*$ là meV⁻¹, $c_V$ là meV/(spin·K); báo thiếu nếu mẫu quá ít hoặc Binder có mẫu số 0; dùng các khối theo thứ tự để tính sai số.
- **Kiểm chứng** dùng chuỗi nhân tạo dấu ±1 và chuỗi hằng, đối chiếu kết quả giải tích gồm Binder $2/3$, heat capacity 0 cho e hằng và hai độ cảm khác nhau ở chuỗi đảo dấu.

## 11. run_temperature_scan.m

- **Chữ ký** `scan = run_temperature_scan(cfg, material)`. Cấu hình chứa T (Q × 1 K), tập kích thước và seed. Trả một bản ghi cho từng tổ hợp kích thước, cutoff, nhiệt độ và lần lặp, cùng đường dẫn dữ liệu.
- **Mục đích và phương trình** áp dụng phép ước lượng $\langle A\rangle_{T,L}$ tại mỗi T và L. Nếu tổng hợp các bản lặp, dùng mômen mẫu và giữ thông tin phụ thuộc theo chuỗi khi tính khoảng sai số.
- **Mã giả** dựng mạng một lần cho mỗi L và cutoff; ánh xạ seed với ID; khởi tạo độc lập hoặc truyền trạng thái trong chuỗi cùng seed; chạy từng T và lưu kết quả riêng.
- **Kiểm chứng** với lịch nhỏ, kiểm tra số bản ghi, seed, provenance và khả năng lập lại thứ tự quét. Chạy nóng lên và nguội xuống là chẩn đoán cho lịch kế thừa.

## 12. save_checkpoint.m

- **Chữ ký** `save_checkpoint(path, snapshot)`. `snapshot` chứa N × 3 spin, H theo meV, tổng S, bộ đếm sweep, lịch T theo K, rng, và các mẫu hoặc mốc đã ghi.
- **Mục đích và phương trình** duy trì tính liên tục của Markov chain khi khôi phục đầy đủ trạng thái ở sweep t. Phép chuyển tiếp phải dùng $S_{t+1}\sim P_T(S_t,\cdot)$ với đúng rng và thông số đã lưu.
- **Mã giả** bổ sung ID, thông số, nguồn dữ liệu, phiên bản và checksum; ghi tệp tạm, kiểm tra rồi chuyển tên trong cùng thư mục; trình gọi khôi phục và xác nhận khớp cấu hình.
- **Kiểm chứng** mô phỏng ngắt ở ranh giới sweep và khi ghi dở; so bản chạy liền mạch và tiếp tục, đồng thời kiểm tra không có mẫu trùng hoặc lệch pha đo.

## 13. find_critical_temperature.m

- **Chữ ký** `estimate = find_critical_temperature(scan, method, opts)`. Nhận chuỗi theo Q nhiệt độ và nhiều L/seed; trả ước lượng theo K, khoảng sai số, phương pháp, kích thước và cờ phân giải.
- **Mục đích và phương trình** tìm $T^*(L)=\arg\max_T\chi(T,L)$ hoặc nghiệm $U_4(T,L_1)=U_4(T,L_2)$, chọn kênh FM hoặc phân mạng phù hợp.
- **Mã giả** kiểm tra phạm vi, chặn suy đoán nếu đỉnh ở biên; nội suy cục bộ nếu đủ điểm hoặc trả đỉnh trên lưới; lấy lại mẫu các bản lặp để tìm khoảng bất định; chỉ ngoại suy khi đủ kích thước và kiểm tra phù hợp.
- **Kiểm chứng** dùng đường cong thử với đỉnh hoặc giao điểm biết trước, kể cả dữ liệu không có đỉnh nội miền. T hữu hạn là ước lượng phụ thuộc kích thước và phương pháp.

## 14. plot_results.m

- **Chữ ký** `figures = plot_results(scan, estimates, opts)`. Trả danh sách handle hoặc đường dẫn, dùng dữ liệu Q nhiệt độ (K) và các sai số cùng đơn vị với quan sát.
- **Mục đích và phương trình** biểu diễn $A(T)$ cùng khoảng bất định, gồm phân cực $J_{\rm pol}(T)=\mu_0M(T)$ khi yêu cầu. Mỗi đường thể hiện L, cutoff và kênh tương ứng.
- **Mã giả** sắp xếp T, dựng đồ thị m, e, độ cảm, nhiệt dung, Binder và kênh so le; ghi đơn vị và nguồn. Nếu hiện giá trị công bố, dùng chú giải riêng cho tham chiếu.
- **Kiểm chứng** kiểm tra trục, thứ tự T, ghi chú trạng thái nhiệt, số điểm và ánh xạ sai số sang đúng chuỗi.

## 15. main.m

- **Chữ ký** `summary = main(configPath)`. Nhận đường dẫn cấu hình, trả cấu trúc tóm tắt và các đường dẫn kết quả; các mảng thành phần theo quy ước trên.
- **Mục đích và phương trình** điều phối lấy mẫu theo $\pi_T(S)\propto e^{-H/(k_BT)}$ cho tập L, T và các seed được yêu cầu.
- **Mã giả** kiểm tra cấu hình; đọc và khóa dữ liệu nguồn; tạo ID chạy và hồ sơ môi trường; gọi quét, phân tích và vẽ; lưu phiên bản mã, seed, thông số và kết quả.
- **Kiểm chứng** chỉ sau khi xây bộ giải, dùng cấu hình nhỏ kiểm tra luồng từ đọc dữ liệu đến tệp kết quả và tái lập. Cấu hình sản xuất cần được yêu cầu và kiểm tra hội tụ riêng.
