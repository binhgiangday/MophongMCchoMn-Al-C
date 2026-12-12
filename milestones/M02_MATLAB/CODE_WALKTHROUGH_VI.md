# Đọc mã bộ giải MATLAB/Octave từ đầu

Mỗi lần chạy mô phỏng một spin cổ điển đơn vị trên mỗi ô τ-MnAl. Chương trình tạo hình học, giữ bảng láng giềng cố định, thay đổi spin theo Metropolis và ghi số đo sau cân bằng. Các công thức gốc và quy ước A/C/G có trong [báo cáo M01](../M01_Theory/REPORT_VI.md). Các chữ ký vị trí giữ theo [đặc tả M01](../../docs/matlab_function_specification.md). Phần tùy chọn được truyền qua các trường cấu trúc.

## Các thao tác MATLAB cần biết

- Một hàm có dạng `function [out1,out2] = f(in1,in2)`. Gọi hàm bằng chính thứ tự đối số đó. Dùng `[neighbors,weights] = build_neighbors(...)` để lấy hai đầu ra đầu tiên. Tên tệp khớp tên hàm chính.
- Một ma trận spin `spins` có N hàng và ba cột. Ví dụ `spins(2,:)` lấy cả ba thành phần của spin số 2. `spins(:,3)` lấy thành phần z của tất cả spin. `.^2` bình phương từng phần tử, còn `A*B` là nhân ma trận. Với hàng `[1 0 0]` và `[0 0 1]`, `dot` trả 0. Với `[0 0 1]` và chính nó, `dot` trả 1.
- Tọa độ vật lý tính từ 0, chỉ số mảng từ 1. Với `Lx=6`, nếu đang ở `x=0` và dịch −1 thì `mod(-1,6)=5`. Thêm 1 để lấy chỉ số x bằng 6. `mod` xử lý vòng biên theo số dương.
- `for` lặp hữu hạn, chẳng hạn `for sweep=1:4` chạy bốn lần. Nhánh `if` chỉ chạy khi điều kiện đúng. `||` ngắt sớm: nếu dE không dương thì bước đó không tiêu thụ số ngẫu nhiên kiểm tra Boltzmann.
- `rand` sinh số đều trong khoảng (0,1), `randi(N)` sinh số nguyên đều 1…N và `rng(seed,'twister')` đặt trạng thái ban đầu. Cùng runtime và cùng thứ tự gọi là điều kiện tái lập. Khi tiếp tục từ giữa chuỗi, khôi phục cấu trúc `rng` đầy đủ.
- `struct` có trường đặt tên. Ví dụ `material.ku` lấy năng lượng dị hướng, `state.spins(i,:)` lấy một hàng spin. `jsondecode(fileread(path))` chuyển tệp chữ JSON thành cấu trúc. `fopen` và `fprintf` ghi văn bản, còn `save` và `load` giữ cả cấu trúc và mảng trong MAT. CSV lưu dấu chấm thập phân, cột có tên và thứ tự mẫu. JSON biểu diễn giá trị thiếu bằng `null`, MAT/CSV giữ `NaN`.

Ký hiệu N là số spin, K là số hướng trao đổi, R là số mẫu đo và Q là số nhiệt độ. Đơn vị là meV, Å, K, A/m hoặc T theo từng mục.

## 1. `load_material_data`

**Chữ ký** `material = load_material_data(dataDir,datasetId)`. Hai đầu vào là thư mục dữ liệu và ID. Kết quả chứa ô mạng 1 × 3 (Å), thể tích ô (m³), mômen hiệu dụng (μB và A·m²), J và số phối trí 5 × 1, độ dời đại diện 5 × 3, $k_u$ (meV/spin), $k_B$ (meV/K) và JSON nguồn.

1. Chỉ chấp nhận ID Nieves. Đọc sổ nguồn, yêu cầu đúng một bộ được bật; đối chiếu thành phần, DOI và trạng thái xác minh với bản ghi vật liệu. Kiểm tra giả thiết spin đơn vị và trường bằng 0.
2. Hàm cục bộ `read_csv` trả các cột dạng cell ký tự. Ví dụ trường `NA` thành NaN khi qua `str2double`, nên kiểm tra hữu hạn dừng thay vì thay J bằng 0. Đối chiếu J chuẩn với cột gốc và siêu dữ liệu từng hàng.
3. Tính $V=\prod (a,b,c)10^{-30}$ m³, $k_u=E_u/c_E$ với hệ số J/meV lấy từ JSON. Tính mômen A·m² bằng giá trị μB của ô nhân hằng số Bohr.

Nhầm đơn vị gốc của dị hướng sẽ gây sai hệ số rất lớn. Hồi quy M00 và kiểm thử từ chối ID Javaid kiểm tra đường đọc và quy tắc nguồn. Giá trị μB và $\mu_0$ dùng cho SI theo CODATA 2022. [NIST Reference on Constants, Units, and Uncertainty](https://physics.nist.gov/cuu/Constants/)

## 2. `build_lattice`

**Chữ ký** `lattice = build_lattice(dims,material)`. Nhận ba số nguyên ≥3. Trả N × 3 tọa độ nguyên, N × 3 tọa độ Å, N × 3 dấu A/C/G, N và thể tích $NV$ (m³).

1. `ndgrid` liệt kê x, y, z rồi `(:)` dàn thành cột. Ánh xạ là $i=1+x+L_x y+L_xL_y z$. Với mạng 6³, $(5,0,0)$ có i=6, còn $(0,1,0)$ có i=7.
2. Nhân mỗi cột với chiều dài theo trục. Tính dấu $(-1)^z,(-1)^{x+y},(-1)^{x+y+z}$ và đánh dấu kênh hợp lệ theo tính chẵn. Dấu của kênh bất tương thích được đặt 0 trong bộ tích lũy. Trace xuất NaN ở kênh đó.

Dùng nhầm tỷ lệ Å khi lập chỉ số có thể nối sai ô. Test kiểm tra kích thước, biên và đúng mặt phẳng AFM trên mạng có một chiều lẻ.

## 3. `build_neighbors`

**Chữ ký** `[neighbors,weights,offsets,shellId] = build_neighbors(lattice,material,maxShell)`. Trả bảng chỉ số N × K, trọng số K × 1 (meV), độ dời K × 3 (số ô) và số lớp K × 1. Mặc định K=26 với năm lớp.

1. Liệt kê độ dời một lần. Đối chiếu số phối trí và khoảng cách $\sqrt{(ad_x)^2+(bd_y)^2+(cd_z)^2}$ với CSV. Cắt các cột sau `maxShell` khi có yêu cầu rõ ràng.
2. `ismember` ghép từng độ dời với độ dời nghịch đảo cùng lớp. Theo từng cột, cộng độ dời vào mọi tọa độ, lấy `mod` theo vectơ kích thước, cộng 1 rồi `sub2ind`.
3. Kiểm tra tự nối, trùng và $j(j(i,d),-d)=i$. Ví dụ láng giềng $(-1,0,0)$ của ô gốc trong 6³ là i=6.

Nếu cạnh bằng 2, +1 và −1 trùng một chỉ số, nên chương trình yêu cầu mỗi cạnh ≥3. Test kiểm tra khoảng cách với sai số $10^{-8}$ Å, đủ 26 hướng, lớp, nghịch đảo và cutoff không hợp lệ.

## 4. `initialize_spins`

**Chữ ký** `spins = initialize_spins(lattice,mode,axis)`. Nhận mạng, chế độ và trục đơn vị 1 × 3. Trả N × 3 spin không thứ nguyên. Với FM, `repmat` lặp trục. AFM nhân cột dấu với hàng trục, cho $\mathbf s_i=\eta_i\hat{\mathbf n}$. Với ngẫu nhiên, lặp N lần lấy hướng mới.

Hàm kiểm tra độ dài trục và tính chẵn theo kênh. A-AFM trên 3 × 4 × 4 hợp lệ vì chỉ đổi dấu dọc z. C-AFM trên mạng đó bị từ chối vì x lẻ. Test đối chiếu chuẩn spin, tổng FM bằng 1 và chuẩn trật tự so le của mẫu tương ứng bằng 1.

## 5. `random_unit_vector`

**Chữ ký** `s = random_unit_vector()`. Trả một hàng 1 × 3, không thứ nguyên. Lấy $u=2U-1$ và $\phi=2\pi V$, rồi tính $(\sqrt{1-u^2}\cos\phi,\sqrt{1-u^2}\sin\phi,u)$. Khi $u=0,\phi=\pi/2$, hướng là y. Lấy cos góc cực đều để phần tử diện tích $du\,d\phi$ được lấy mẫu đều.

Sai lầm phổ biến là lấy góc cực đều, làm lệch mật độ về hai cực. Test seed cố định với 12.000 hướng, chuẩn sai số $10^{-12}$, trung bình từng trục trong 0.022 và mômen bậc hai cách $1/3$ dưới 0.012. Hai ngưỡng cuối áp dụng cho mẫu hữu hạn.

## 6. `total_energy`

**Chữ ký** `H = total_energy(spins,neighbors,weights,ku)`. Nhận N × 3 spin, N × K chỉ số, K × 1 J (meV), dị hướng meV/spin. Trả H toàn hệ (meV).

Cộng $\sum_{i,k}J_k\,\mathbf s_i\cdot\mathbf s_{j(i,k)}$ theo từng cột k. Dòng `sum(sum(...,2))` cộng ba thành phần để lấy tích vô hướng từng hàng, rồi cộng các hàng. Nhân −1/2 và trừ $k_u\sum_i s_{iz}^2$. Mọi spin dọc x cho dị hướng 0. Thiếu 1/2 sẽ đếm mỗi liên kết hai lần. Test đưa năm cấu hình M01 qua các hàm sản xuất và so với tham chiếu giải tích ở mức $10^{-8}$ meV/spin.

## 7. `delta_energy`

**Chữ ký** `dE = delta_energy(i,proposed,spins,neighbors,weights,ku)`. Nhận chỉ số i, spin đề xuất 1 × 3 và các đầu vào năng lượng toàn hệ. Trả $\Delta E$ (meV toàn hệ).

Lấy hàng láng giềng i, nhân hàng trọng số 1 × K với bảng spin K × 3 để được trường trao đổi cục bộ 1 × 3. Dùng $-(\mathbf s'-\mathbf s_i)\cdot\mathbf b_i-k_u(s_z'^2-s_{iz}^2)$. Hệ số 1/2 mất vì hai hướng của mỗi liên kết tới i cùng đổi. Kiểm thử quay một spin từ z sang x trên nền FM và 120 đề xuất ngẫu nhiên, gồm cả điểm biên, so với tính lại H. Ngưỡng $10^{-8}$ meV bao gồm sai số khi trừ hai tổng lớn.

## 8. `metropolis_sweep`

**Chữ ký** `state = metropolis_sweep(state,neighbors,weights,lattice,material,T)`. T theo K. `state` chứa spin N × 3, H (meV), S 1 × 3, ba tổng so le 3 × 3 và hai bộ đếm.

1. Tính $k_BT$. Lặp N lần, mỗi lần chọn i bằng `randi` và lấy hướng mới.
2. Tính dE với spin mới nhất. Chấp nhận nếu dE ≤0 hoặc $\log U<-\Delta E/k_BT$. Ví dụ nếu $\Delta E=k_BT$, xác suất chấp nhận khoảng 0.368.
3. Khi nhận, cộng dE vào H, cộng $\mathbf s'-\mathbf s_i$ vào S và cộng hiệu có dấu vào các tổng AFM. Từ chối giữ nguyên các biến vật lý. Tăng bộ đếm thử đúng N, kể cả nếu không có cập nhật nào được nhận.

Thay nhiều spin cùng lúc sẽ thay đổi kernel. Test phát lại cùng chuỗi rng bằng cách tính lại H mỗi đề xuất, kiểm tra cả hai nhánh, đếm nhận và tính lại mọi tổng.

## 9. `run_temperature`

**Chữ ký** `[result,state,trace] = run_temperature(cfg,lattice,neighbors,weights,material,state)`. `state` đầu là tùy chọn và cung cấp spin ban đầu. `cfg` chứa T (K), số sweep, seed, lịch kiểm tra, thông tin checkpoint và thống kê. Kết quả có thông số, runtime, thời gian, trạng thái rng và các đại lượng trung bình. Trace lưu sweep R × 1, e R × 1 (meV/spin), m R × 3 và mAFM R × 3 × 3 (mẫu × thành phần × kênh).

1. Kiểm tra T, số sweep/stride, seed và lịch lưu. Khởi tạo chuỗi mới hoặc so cấu hình hiện tại với checkpoint lưu trước. Phục hồi bộ sinh đúng trạng thái.
2. Chạy đến sweep đã yêu cầu. Chỉ ghi khi `sweep > nEquil` và hiệu `sweep-nEquil` chia hết cho stride. Ví dụ cân bằng 3, đo 8, stride 2 thì ghi 5, 7, 9, 11.
3. Hàm con `validate_state` tính lại H, S, các tổng so le và chuẩn spin theo lịch. Giới hạn sai khác tương ứng là $10^{-9}N$ meV, $10^{-10}N$ cho tổng vectơ và $10^{-12}$ cho bình phương chuẩn. Kiểm tra giữ nguyên các tổng lũy kế để đoạn khôi phục trùng đường đi của chuỗi liên tục.
4. Checkpoint lưu trạng thái ở ranh giới sweep, cùng số mẫu đã ghi và mảng trace đã cấp trước. `stopAfterSweep` cho phép tạo quãng dừng kiểm thử. Khi tiếp tục, ghi từ sweep kế tiếp và chỉ số mẫu kế tiếp.

Lỗi điển hình là gieo lại seed khi khôi phục hoặc đưa mẫu cân bằng vào trung bình. Test tiếp tục sau sweep 3 và 7, so spin, trace và rng chính xác, đồng thời từ chối khi T thay đổi.

## 10. `calculate_observables`

**Chữ ký** `obs = calculate_observables(trace,N,T,material,statsCfg)`. Nhận trace theo bố cục trên, T (K), N, vật liệu và kích thước khối tùy chọn. Trả cấu trúc đại lượng, đơn vị, số mẫu và chẩn đoán.

1. `summarize` lấy chuẩn từng hàng trước khi lấy trung bình. Lấy $M_s=\mu/V$ để đổi m sang A/m và nhân $\mu_0$ để ra T.
2. `var(x,1)` tính phương sai tổng thể với mẫu số R, tương đương $\langle x^2\rangle-\langle x\rangle^2$ nhưng ổn định hơn với giá trị lớn gần nhau. Dùng hệ số $N/(k_BT)$ cho $m_z$, trị tuyệt đối và các cột AFM, rồi chia thêm T cho phương sai e để ra nhiệt dung. Binder dùng mômen bậc 2 và bậc 4. Một mẫu chỉ đủ cho trung bình. Binder có mômen bậc hai bằng 0 trả NaN.
3. Với `statsCfg.blockSize`, bỏ lần lượt từng khối liên tiếp rồi tính lại công thức. Nếu có B khối, sai số jackknife là $\sqrt{(B-1)\sum(\theta_j-\bar\theta)^2/B}$. Bỏ phần dư khỏi jackknife, giữ mọi mẫu cho ước lượng điểm. Cần ít nhất ba khối và vẫn phải kiểm tra thang tự tương quan.

Test dùng dãy tổng hợp e hằng, $m_z=\pm1$ và đủ/thiếu mẫu. Trường hợp đó $C_V=0$, $U_4=2/3$, $\chi_{|z|}=0$ và $\chi_z=N/(k_BT)$. Đơn vị của hai $\chi$ là meV⁻¹.

## 11. `run_temperature_scan`

**Chữ ký** `scan = run_temperature_scan(cfg,material)`. `cfg` chứa danh sách T (K), các hàng kích thước N xây theo tích ba cạnh, danh sách cutoff, số lần lặp và cấu hình một nhiệt độ. Trả một bản ghi mỗi tổ hợp, có đại lượng, seed, thời gian và tên tệp.

Dùng thứ tự kích thước → cutoff → nhiệt độ → lần lặp. Seed $=\mathrm{baseSeed}+\mathrm{runIndex}-1$, nên smoke test dùng 42 đến 46. Dựng bảng láng giềng một lần cho mỗi hình học. Các nhiệt độ khởi tạo độc lập. Ghi bản cấu hình JSON khi tạo thư mục. Khi tiếp tục, so cấu hình quét, dùng checkpoint cho lần chưa xong và đọc kết quả MAT đã hoàn tất. Ghi trace CSV trước MAT để MAT là dấu hoàn tất cho lần chạy. Các hàm `write_csv` và `write_text` lo định dạng, đóng tệp và báo lỗi ghi. CSV dùng 17 chữ số có nghĩa để đọc lại số double.

Đường ra cần một tiến trình ghi. Nếu hai tiến trình cùng tiếp tục một thư mục, có thể giành quyền ghi tệp. Test tích hợp tạo hai kết quả trong thư mục tạm, đọc lại MAT/CSV và mở lại kết quả hoàn tất.

## 12. `save_checkpoint`

**Chữ ký** `save_checkpoint(path,snapshot)`. Đầu vào là đường dẫn và cấu trúc lưu trạng thái ở sweep t. Cấu trúc mang kích thước spin N × 3, H (meV), rng, giai đoạn suy ra từ chỉ số sweep, các đại lượng và trace. Phép chuyển $S_{t+1}\sim P_T(S_t,\cdot)$ tái lập được khi các thông tin này khớp.

Ghi MAT v7 vào tệp tạm cùng thư mục, kiểm tra bảng tên biến bằng `whos`, rồi `movefile` thay tệp đích. Khối `catch` dọn tệp tạm khi lỗi. Một lần lưu chưa đến bước đổi tên giữ bản cũ. Thử nghiệm tiếp tục hai pha và thử sai T kiểm tra khôi phục; kiểm thử chưa mô phỏng mất điện hoặc lỗi hệ tệp.

## 13. `find_critical_temperature`

**Chữ ký** `estimate = find_critical_temperature(scan,method,opts)`. Đường cong Q điểm gồm T theo K và một đại lượng vô hướng. Có thể truyền bộ `T/values` tổng hợp hoặc một nhóm kích thước, cutoff, lần lặp. `opts.other` cung cấp đường Binder thứ hai. Trả trạng thái, $T^*$ (K), khoảng kẹp trên lưới và cờ phân giải.

Hàm con `read_curve` kiểm tra dữ liệu hữu hạn, không trùng T và sắp theo T. Phương án đỉnh khớp parabol địa phương ở ba điểm, chỉ nhận đỉnh nằm trong khoảng kẹp và có độ cong âm. Phương án giao tìm đổi dấu của chênh lệch Binder bằng nội suy tuyến tính trên miền chung, xử lý riêng đúng một điểm bằng 0 và phát hiện tiếp xúc không cắt. Báo đỉnh biên, nhiều nghiệm, lưới thưa và mẫu thiếu. Khoảng kẹp là khoảng lưới, khác khoảng tin cậy. M02 chưa bootstrap qua seed; trường khoảng tin cậy mang NaN. Test dùng đường tổng hợp với đỉnh 21 K, giao điểm 22 K và các ca lỗi. Các giá trị này chỉ dùng kiểm thử.

## 14. `plot_results`

**Chữ ký** `figures = plot_results(scan,estimates,opts)`. Đọc Q điểm T (K) theo nhóm, đại lượng có đơn vị đã ghi và sai số khối nếu có. Trả đường dẫn PNG. Dùng `subplot` tạo ô, sắp T, hiện mỗi đường theo kích thước/cutoff/lần lặp. Nếu có một $T^*$ hữu hạn được cung cấp, dùng vạch đánh dấu. Hàm đóng hình qua `onCleanup`.

Octave trong môi trường chạy chưa có bộ công cụ đồ họa. Hàm báo chẩn đoán và giữ nguyên dữ liệu xuất. PNG của smoke test được vẽ từ CSV thật bằng Matplotlib. Không có thanh sai số cho smoke test vì chưa định lượng tự tương quan. [Mã tạo hình dự phòng](../../simulations/M02_smoke_test/plot_csv.py)

## 15. `main`

**Chữ ký** `summary = main(configPath)`. Nhận cấu hình JSON để lấy mẫu $e^{-H/(k_BT)}$. Trả danh sách các kết quả, đường ra và tình trạng vẽ. Trộn trường mặc định, kiểm tra nhãn/trục/chế độ, lấy Git SHA và yêu cầu mã, dữ liệu đang dùng đã được commit. Gọi loader, quét và vẽ theo tùy chọn. Lỗi đồ họa được ghi sau khi dữ liệu đã xuất.

Đường dẫn đầu ra tương đối tính từ gốc kho mã. Bản đã chạy đi qua `main` với JSON smoke test sau khi toàn bộ kiểm thử đạt. Lệnh và thời gian trong [nhật ký thực thi](EXECUTION.log).

## Đọc bộ kiểm thử

| Hàm | Dữ liệu và điều kiện đạt |
| --- | --- |
| `run_m02_tests` | Thêm mã MATLAB vào đường dẫn, chạy M00/M01 rồi gọi từng nhóm kiểm tra M02 |
| `test_geometry` | So 216 × 26 chỉ số với quy tắc nghịch đảo và modulo, tính lại khoảng cách từ Å |
| `test_spins` | So chuẩn từng spin và trật tự A/C/G với 1, kiểm tra hướng ngẫu nhiên từ seed cố định |
| `test_energies` | So H/N với nghiệm M01, kiểm tra dE bằng hai lần tính H với 120 đề xuất |
| `test_sweep` | Phát lại một sweep bằng H toàn hệ, đếm đúng N lần thử và so các tổng lũy kế |
| `test_observables` | Kiểm tra dãy tổng hợp e hằng, m đổi dấu và trường hợp thiếu mẫu |
| `test_analysis` | Hai đường tổng hợp có đỉnh/giao biết trước, cùng dữ liệu cạnh biên và thiếu |
| `test_integration` | Chạy chuỗi nhỏ và kiểm tra tệp, bỏ cân bằng, số mẫu và restart đúng từng giá trị |
| `expect_error` | Nhận một hàm không đối số và chuỗi chẩn đoán, chỉ đạt nếu thao tác bị từ chối với lý do dự kiến |
