# Đọc mã M04 từ một lượt thử đến đồ thị

Dùng [hướng dẫn thực thi](../../simulations/M04_pilot/README.md) để thiết lập môi trường. [Báo cáo](REPORT_VI.md) trình bày quyết định khoa học. Dưới đây là đường đi của dữ liệu và cách tự kiểm tra từng bước.

## 1. Phần nào tốn thời gian?

Một sweep (MCS) có N = L³ lượt chọn vị trí, có hoàn lại. Với L = 8 và 70.000 sweep, mỗi chuỗi cần 35.840.000 lần thử và 931.840.000 lượt đọc láng giềng. Tại mỗi lượt, Octave gốc gọi hàm chọn vị trí, sinh hướng, tính ΔE và có thể gọi thêm bộ sinh số. Chi phí gọi hàm, cấp phát mảng nhỏ và diễn giải vòng lặp lặp lại hàng triệu lần.

Trong [MATLAB](../../matlab), `main` đặt mặc định `kernel='reference'`. `run_temperature_scan` kiểm tra lựa chọn và truyền vào từng cấu hình. `run_temperature` đưa lựa chọn vào chữ ký điểm lưu và đặt `state.batchDraws`. Khi gọi trực tiếp theo giao diện cũ, trạng thái đã bật tạo số theo lô vẫn dùng được. Chọn `batch` để tạo cả mảng vị trí và hướng cho một sweep. Octave vẫn rút số chấp nhận khi cần. Cách này giảm số lần gọi hàm sinh số. Trình tự số thay đổi nên không thể dùng seed chung để xác nhận hai quỹ đạo giống hệt.

`metropolis_sweep` nhận thêm tùy chọn ma trận N × 5. Mỗi hàng chứa chỉ số từ 1, ba thành phần spin đề xuất và U. Chế độ này trả bảng ΔE, quyết định nhận hay bỏ. Cả ba đường chạy đều cập nhật ngay spin vừa nhận. Nếu hai vị trí kề nhau cùng đọc cấu hình cũ, tương tác giữa chúng có thể được tính sai. Vì thế M04 chỉ tạo trước các số ngẫu nhiên.

## 2. Từ bộ dữ liệu đến vòng lặp Numba

Trong [solver.py](../../python/solver.py), `digest` tính SHA-256 của byte tệp. `material` kiểm tra danh mục, DOI, thành phần, loại dữ liệu và hai mã băm đầu vào sau chuẩn hóa xuống dòng. Hàm lấy J từ CSV, kᵤ và kB từ JSON rồi đổi mômen trên thể tích ô thành Mₛ. Thay tệp hay mất tư cách sử dụng sẽ làm chương trình dừng.

`lattice` yêu cầu L chẵn từ 4 để các mẫu xen kẽ khớp biên. Hàm tạo tọa độ nguyên, 26 độ dời, bảng chỉ số tuần hoàn, trọng số J và ba cột dấu. Chỉ số từ 0 là i = x + Ly + L²z. Tại (0,0,0) trên lưới L = 6, dịch −x cho chỉ số 5 trong Python, 6 trong MATLAB. Ba cột dấu lần lượt là $(-1)^z$, $(-1)^{x+y}$ và $(-1)^{x+y+z}$.

`directions` nhận hai biến đều a, b trên [0,1), đặt u = 2a − 1 và φ = 2πb. Vectơ $(\sqrt{1-u^2}\cos\phi,\sqrt{1-u^2}\sin\phi,u)$ phân bố đều trên mặt cầu vì phần tử diện tích là dφ du. `draws` dùng bốn số PCG64 liên tiếp cho một lượt, lần lượt là vị trí, a, b, U. Không phụ thuộc việc lượt trước có cần U hay không. Điều này giữ thứ tự số khi tách đoạn.

`totals` tính trực tiếp H, tổng spin và ba tổng xen kẽ. Dùng hàm này lúc khởi tạo và đối chiếu sau từng đoạn. `evolve` được Numba biên dịch bằng `@njit` cho kiểu mảng và số đã truyền. Sau lần biên dịch, vòng lặp truy cập phần tử và thực hiện phép toán trong mã máy. Bộ giải giữ float64, không bật fast-math. Với $\mathbf h_i=\sum_j J_{ij}\mathbf s_j$,

$$\Delta E=-(\mathbf s'_i-\mathbf s_i)\cdot\mathbf h_i-k_u[(s'_{iz})^2-s_{iz}^2].$$

Hai nửa của tổng có hướng đóng góp như nhau khi đổi một spin, nên không còn 1/2 trong ΔE. Nhận nếu ΔE ≤ 0 hoặc $\log U<-\Delta E/(k_BT)$. Ví dụ đổi một spin FM z sang x khi mọi láng giềng dọc z tốn 223,356 + 0,248412 = 223,604412 meV. Ở 650 K, kBT ≈ 56,013 meV, xác suất nhận xấp xỉ 0,0185. Khi nhận, cộng ΔE và thay đổi spin có hoặc không có dấu xen kẽ vào các tổng.

`evolve` ghi 14 cột mỗi sweep gồm e, ba thành phần m, chín thành phần A/C/G đã chia N và tỷ lệ chấp nhận. Hai mảng tùy chọn phục vụ đối chiếu từng lượt và đo mômen nhân tạo. `advance` kiểm tra nhiệt năng và số sweep, tạo đầu vào rồi gọi nhân cập nhật.

## 3. Tái lập và kiểm định

[simulation.py](../../python/simulation.py) có bốn hàm. `revision` đọc SHA của HEAD. `create` dựng đồ thị, bộ sinh số, spin ban đầu và các tổng. `read_segment` kiểm tra chữ ký, liên kết đến đoạn trước, SHA-256 của NPZ, kích thước và tính hữu hạn của chuỗi. `run` nạp tuần tự các đoạn cũ, khôi phục PCG64 và ghi tối đa 5.000 sweep tiếp theo mỗi đoạn. Bộ đệm đề xuất giới hạn 128 sweep. Trước khi đổi tên thư mục tạm, hàm so tổng với cách tính trực tiếp và kiểm tra chuẩn spin. Một đoạn `partial` vẫn là dữ liệu hợp lệ để tiếp tục. Chỉ dùng chuỗi có đoạn cuối `complete` để báo cáo.

* [run_m04_tests.m](../../tests/run_m04_tests.m) chạy hồi quy, xuất hình học, năng lượng, đề xuất và kết quả tham chiếu, kiểm tra khôi phục nhánh batch và hai chuỗi một spin. `export_csv` ghi 17 chữ số có nghĩa. Khi đã có dữ liệu, lần thử mới dùng thư mục tạm.
* [test_m04.py](../../tests/test_m04.py) dùng `load` đọc ma trận. `replay` trừ 1 ở cột vị trí, so từng quyết định, spin cuối, tổng, đại lượng quan sát và ACF. `checkpoint` so chạy liền với ngắt ở sweep 47 rồi cố đổi nhiệt độ và làm hỏng tệp thử. `synthetic` tách ba bài toán kiểm định, bỏ 200 sweep đầu và dùng tiêu chí đã định. Với một spin, $I_k=\int_{-1}^1u^k e^{2u^2}du$ cho $\langle u^k\rangle=I_k/I_0$. Hệ số 2 chỉ dùng làm kiểm thử.
* Trong [thư mục chạy](../../simulations/M04_pilot), `time_octave` và `benchmark` của `performance.py` tách các giai đoạn tính giờ. Lấy 8L³ chia thời gian lấy mẫu. `compile_time.py` tạo đúng chữ ký rồi gọi `evolve.compile` để đo riêng biên dịch.

## 4. Chọn độ dài chuỗi và tính sai số

Trong [observables.py](../../python/observables.py), `signals` tách e, độ lớn m, m_z và |m_z|. `moments` thêm bình phương, lũy thừa bốn, kênh xen kẽ và tỷ lệ nhận. `reduce_moments` biến trung bình mômen thành đại lượng vật lý. `estimate` lấy trung bình mẫu rồi gọi hàm này. Với $e=H/N$ và $m=|\sum_i\mathbf s_i|/N$,

$$P=\mu_0M_s\langle m\rangle,\quad C_v=\frac{N\,\mathrm{Var}(e)}{k_BT^2},\quad
\chi_X=\frac{N\,\mathrm{Var}(X)}{k_BT},\quad U_4=1-\frac{\langle m_z^4\rangle}{3\langle m_z^2\rangle^2}.$$

P tính bằng tesla, Cᵥ bằng meV/spin/K, χ bằng meV⁻¹ theo trường liên hợp có đơn vị năng lượng. Ví dụ m = 0,32982 cho P ≈ 0,335 T. X = m_z cho đáp ứng dọc trục khi lấy mẫu cân bằng. X = |m_z| hoặc m cho độ dao động biên độ. Thay m bằng vectơ xen kẽ A, C hoặc G cho ba họ `chi_A`, `chi_abs_A`, `chi_mag_A` và các cột tương tự. Không lấy trị tuyệt đối sau khi đã trung bình.

`acf` trừ trung bình, dùng FFT tính tự tương quan chuẩn hóa tại độ trễ 0. Cộng từng cặp ρ₀+ρ₁, ρ₂+ρ₃… đến trước cặp không dương đầu tiên, trừ 1/2 rồi chặn dưới tại 1/2. Chuỗi hằng, quá ngắn hay không có điểm cắt thích hợp trả về giá trị chưa xác định cho τ và ESS.

$$\tau_{\rm int}\simeq\tfrac12+\sum_{t\ge1}\rho_t,\qquad N_{\rm eff}\simeq n/(2\tau_{\rm int}).$$

Ví dụ seed 4900 tại 300 K có 50.000 mẫu. Với τ = 14,53 cho e, ESS ≈ 1.720. Với τ = 1.667,05 cho m_z, ESS ≈ 15. Ước tính sơ bộ cần khoảng 333.410 mẫu để đạt ESS 100 cho kênh sau nếu τ giữ nguyên. Đây là dự toán và τ có thể bị đánh giá thấp khi chuỗi ít đổi hướng.

Trong `pilot.py`, `plan` tạo lịch và seed. `execute` kiểm tra kiểm định, mã, đầu vào, chi phí và kế hoạch cũ trước khi gọi `run`. `write` chỉ tạo bảng mới. `load` đọc và nối chuỗi hoàn chỉnh. `diagnostic` so 20 khối với 40 khối, hai nửa, trung bình chạy và ESS. `diagnose` thêm độ lệch lớn nhất giữa hai chuỗi tính theo SE kết hợp. Chọn phần bỏ đầu bằng cách xem giai đoạn trôi và so nhiều trạng thái đầu. Kéo dài phần đo khi τ lớn, tỷ số SE chưa ổn định hoặc các seed còn lệch. Tăng phần bỏ đầu riêng lẻ không giải quyết được số mẫu độc lập quá ít.

Trong `summary.py`, `collect` nhóm chuỗi cùng L và T, tách đợt chạy dài. `summarize` lấy 20 khối mỗi chuỗi và tính lại hàm của các mômen sau khi bỏ lần lượt từng khối. Với B khối, $SE^2=(B-1)\sum_b(\theta_{-b}-\bar\theta)^2/B$. Lấy lại nguyên khối có hoàn lại, cùng chỉ số cho mọi mômen, để ước tính độ dao động vị trí đỉnh. Sai số có thể quá nhỏ nếu một khối vẫn ngắn hơn thời gian tương quan.

`archive.py` dùng `archive` đóng gói dữ liệu và tạo bảng đoạn, khối và chuỗi. `compare_octave` ghép M03 với lịch 3 theo T và trạng thái đầu. Trong `verify.py`, `rows` đọc CSV và `verify` kiểm tra kế hoạch, tính đủ của chuỗi và tính lại SE bằng cách bỏ trực tiếp từng khối. Tùy chọn `--raw` kiểm tra cả hai mã băm của từng đoạn.

## 5. Đọc 13 hình

[Danh mục PNG và SVG](../../results/M04/README.md). Trong `figures.py`, `table` đọc CSV, `finish` đặt tiêu đề và lưu hai định dạng, `validation` dựng hình 1–2, `equilibration` dựng hình 3–7, `curves` dựng hình 8–13.

| Hình | Cách đọc |
|---|---|
| 1 | Dấu chéo và vòng tròn trùng nhau ở năm cấu hình. Độ lệch FM x và z nhỏ nên xem thêm bảng năng lượng để kiểm tra kᵤ. |
| 2 | Trục đứng logarit biểu diễn lượt thử mỗi giây. Thanh là khoảng hai lần đo, không dùng để suy ra thời gian hội tụ. |
| 3 | Theo dõi e qua ba trạng thái đầu. Đường mảnh là trung bình khối 140, 30, 14 sweep tương ứng 300, 650, 900 K. Đường đậm là trung bình chạy, đặt lại tại vạch kết thúc phần bỏ đầu. |
| 4 | Độ lớn m phản ánh trật tự tổng thể. Nhiều hướng từ hóa có thể cho cùng độ lớn. |
| 5 | So m_z và trị tuyệt đối. Đảo cả hệ giữ nguyên H. Khác dấu có thể do đối xứng, còn trôi chậm của trị tuyệt đối cần kiểm tra thêm. |
| 6 | ACF giảm chậm biểu thị ký ức kéo dài. Hình dùng chuỗi FM đầu tiên và chỉ vẽ một phần năm số độ trễ. Hình 3–5 cũng chỉ minh họa seed đầu mỗi kiểu. |
| 7 | Mỗi nhiệt độ có chín chuỗi. Xem đường ESS 100 và dải tỷ số SE 0,6–1,6 cùng nhau. |
| 8 | So độ lớn, hình chiếu tuyệt đối và phân cực. m còn dương ở T cao do hệ hữu hạn. |
| 9 | e tăng dần khi trật tự suy yếu. Không suy ra nhiệt độ tới hạn chỉ từ độ dốc bằng mắt. |
| 10 | Ba phép đo dao động có ý nghĩa khác nhau. χ_z rất nhạy với hai miền dấu. Kiểm tra riêng χ_m quanh 600–650 K. |
| 11 | Cᵥ đo dao động năng lượng. Cực đại rộng và có thể lệch so với cực đại χ_m. |
| 12 | Binder phụ thuộc mômen bậc bốn của m_z. Hai kích thước và lấy mẫu hướng hạn chế chưa đủ để kết luận từ giao điểm. |
| 13 | Độ lớn A/C/G còn dương trong hệ hữu hạn. Cần xem phụ thuộc kích thước và bảng dao động trước khi nhận diện pha. |

Trong hình 8–13, vòng rỗng báo ít nhất một chuỗi chưa đạt tiêu chí nội chuỗi cho tín hiệu liên quan. Điểm đặc có thanh một SE. Dấu × đen biểu diễn đợt dài riêng ở hình 8, 10, 11. Cờ dựa trên tín hiệu gốc, nên một điểm đặc chưa bảo đảm mọi mômen phi tuyến đã hội tụ.
