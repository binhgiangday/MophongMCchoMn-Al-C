# M06 · Từ một chuỗi spin đến bằng chứng chuyển pha

## 1. Chọn câu hỏi vật lý

Ở nhiệt độ thấp, các spin có thể cùng hướng trên khoảng cách lớn. Khi nhiệt độ tăng, entropy làm các cấu hình kém trật tự trở nên phổ biến. Mất trật tự sắt từ gắn với nhiệt độ Curie. Nếu hai phân mạng đối nhau cùng mất trật tự phản sắt từ, ta xét nhiệt độ Néel. Trong hộp tuần hoàn hữu hạn không có điểm kỳ dị nhiệt động lực học thực sự. Đỉnh rời rạc T*(L) phụ thuộc kích thước và đại lượng đo.

Đọc [giao thức](../../simulations/M06_phase_transition/protocol.md) trước. Trong [mã M06](../../simulations/M06_phase_transition), `run6.py` chuyển thư mục đầu ra của trình chạy M05 sang M06, lập danh sách seed độc lập, dự toán lượt thử, thời gian và dung lượng. `campaign.batch` biên dịch một lần, chia các chuỗi độc lập cho hai tiến trình và kiểm tra chữ ký khi tiếp tục. Với S5 và L = 16, ba chuỗi cần $3\times16^3\times140000=1.720.320.000$ lần thử. Mỗi lần thay một spin, chấp nhận nếu ΔE ≤ 0 hoặc log U < −ΔE/(kBT). Không thay đổi cơ chế lấy mẫu.

`reference6.m` gọi trực tiếp bộ giải MATLAB trong Octave, đọc vật liệu, dựng bảng 26 láng giềng, dùng ba seed và ghi riêng phần cân bằng, phần đo và siêu dữ liệu. Mỗi sweep tính lại các tổng bằng thay đổi của spin được nhận. Kiểm tra năng lượng trực tiếp cuối pha. `indicators.m` nhận T, χ, các mômen, tùy chọn L, T* và ν. Hàm trả cực đại duy nhất nằm trong miền, U, Q và hệ số hồi quy nếu đủ cỡ. Trường hợp biên hoặc thiếu điều kiện trả NaN. Phép thử fit dùng số tổng hợp.

## 2. Tái tạo mômen

`sources` trong `reduce6.py` đọc từng đoạn đã kiểm tra bằng `pilot.load`, đối chiếu mã và vật liệu, đọc cả CSV Octave. `reduce_all` bỏ đúng số sweep cân bằng, dùng `stats` và `diagnose` của M05 trên từng seed. Trường `actual_start` phân biệt các trạng thái đầu trong nhóm xác nhận hỗn hợp. Một seed mỗi trạng thái chưa tách được ảnh hưởng seed và khởi tạo.

```python
y["m4"] = y["m"]**4
for k in "ACG":
    y[k+"2"] = y[k]**2
```

Phải tính các lũy thừa ở từng sweep. Nếu hai mẫu m là 0,2 và 0,4 thì ⟨m²⟩ = 0,10 và ⟨m⁴⟩ = 0,0136, suy ra Q_m = 1,36. Bình phương trung bình m² sẽ cho 0,01 và làm Q_m sai thành 1.

Với $\mathbf m=N^{-1}\sum_j\mathbf s_j$, $m=|\mathbf m|$, $z=m_z$, $e=H/N$, đặt $f=N/(k_BT)$. `estimates` trong `joint.py` tính đồng thời

$$\chi_X=f(\langle X^2\rangle-\langle X\rangle^2),\quad C_v=f(\langle e^2\rangle-\langle e\rangle^2)/T,$$
$$U_{4,z}=1-\langle z^4\rangle/(3\langle z^2\rangle^2),\quad Q_m=\langle m^4\rangle/\langle m^2\rangle^2.$$

χ có đơn vị meV⁻¹ theo trường năng lượng liên hợp. X = z cho đáp ứng dọc trục nếu lấy mẫu cân bằng. X = m, |z| hay biên độ xen kẽ chỉ đo dao động. Gần vùng chuyển, nhiều mức trật tự có xác suất đáng kể làm phân bố rộng và có thể sinh cực đại. Độ rộng năng lượng quyết định nhiệt dung, đơn vị meV/spin/K. Hai cực đại không bắt buộc trùng nhau.

## 3. Tự tương quan và sai số

Thời gian tích phân $\tau=1/2+\sum_{t>0}\rho(t)$ dùng quy tắc cắt tổng cặp dương M05. ESS ≈ n/(2τ). Với n = 100.000 và τ = 1.250, chỉ có khoảng 40 mẫu hiệu dụng. Kiểm tra riêng m², m⁴ và z², z⁴. Hai hướng đối dấu có thể tương đương, nhưng sai phân bố góc nghiêng vẫn làm sai mômen chẵn.

`tolerance` đặt dung sai theo đại lượng. `difference` chia chênh hai trung bình độc lập cho căn tổng bình phương SE. `jackknife` bỏ một khối trong một seed và giữ các seed có trọng số bằng nhau, tính lại toàn bộ mômen. Dùng SE lớn hơn giữa jackknife phân tầng và SE giữa seed. `bootstrap` lấy lại seed rồi chọn khối trong seed với hoàn lại. Dùng cùng chỉ số cho mọi mômen giữ hiệp phương sai. `analyze` áp dụng bộ tiêu chí cho từng kênh, so nửa đầu, từng cặp seed và các trạng thái đầu khi có nhóm riêng. `compare` áp dụng cùng ngưỡng cho Octave và Numba. Khi SE còn thiếu tin cậy, bảng giữ số và cờ.

## 4. Xác định ứng viên

`extrema` tìm cực đại χ_m, χ_abs, χ_z, Cᵥ trên từng lưới. Với m dùng độ dốc âm giữa hai điểm gán cho trung điểm. Ví dụ m từ 0,30 xuống 0,26 trong 10 K cho độ dốc âm 0,004 K⁻¹. Tìm lại cực đại ở từng mẫu bootstrap. Bước lưới và độ dịch khi thay cửa sổ là nguồn sai số khác với phân vị lấy mẫu. Chỉ gọi là ứng viên trong miền khi hai phía đều được đo và đủ tin cậy.

`roots` trong `evidence.py` xét hiệu D giữa hai cỡ. Khi D đổi dấu, nghiệm tuyến tính là $T_a-D_a(T_b-T_a)/(D_b-D_a)$. Nút bằng 0 chỉ tính một lần. `crossings` xét nút chung, loại cả đoạn nếu có điểm không đạt nằm trong đó, đếm riêng 0, 1 và nhiều nghiệm. Khoảng phân vị chỉ trên mẫu có nghiệm duy nhất. Không suy ra trôi theo kích thước từ một giao điểm. `main` chia sẻ cùng mẫu bootstrap cho các phép tính. `derived` nhân m với μ₀Mₛ để ra tesla và nhân mômen bậc hai với N để có S(q). Với đơn vị thành phần π/a, π/b, π/c, FM, A, C, G tương ứng (000), (001), (110), (111). Pha Fourier ở bốn vectơ này bằng đúng dấu đã ghi. Không suy rộng cho mọi q.

## 5. Đọc ngoại suy và hình

`report` trong `limits.py` đếm số cỡ tương đương có đỉnh đủ điều kiện trước khi cho phép xét $T^*(L)=T_c+A L^{-1/\nu}$. Nếu được phép, trục ngang là $L^{-1/\nu}$, tung độ gốc là ước lượng Tc và phần dư cho thấy độ lệch với giả thuyết. Cần so mô hình hằng và bỏ mạng nhỏ nhất. Dị hướng trục dễ yếu có thể tạo hành vi giống Heisenberg ở thang ngắn và Ising ở thang dài. Không coi ν tham chiếu là số đo MnAl. Không suy ra Tc khi thiếu cỡ phù hợp.

`archive` trong `archive6.py` ghi mỗi chuỗi mới một lần, đọc lại từng thành viên ZIP và so SHA-256. `figures6.py` dùng `curves` để vẽ các kênh từ CSV và `save` để xuất PNG/SVG. Đọc hình 1–5 theo sự giảm m, tăng e và độ rộng dao động. Hình 6–8 so độ tin cậy của U và Q trước khi đọc giao. Hình 9 và 13 so các chỉ báo và bước lưới. Hình 10 chỉ hợp lệ nếu đủ cỡ ngoại suy. Hình 11 đối chiếu FM và các kênh xen kẽ. Hình 12 đặt ESS cạnh SE để thấy tác động của lấy mẫu. Hình 14 so hai bộ giải độc lập. Hình 15 đặt kết quả hữu hạn cạnh tài liệu để tham khảo. Vòng rỗng cảnh báo thiếu bằng chứng, không được đọc đường nối như đường khớp.

## 6. Kiểm tra tính nhất quán

Hàm `audit` trong `audit6.py` đối chiếu nhận dạng seed, 20 khối, mã băm bộ giải và các dòng thống kê chung với M05. Khi kiểm tra lịch S4 và S5 ở 625 K, hàm chỉ chọn nhóm FM ở S4 và nhóm xác nhận độc lập ở S5. Không coi lịch dài là phần nối tiếp của seed cũ. Các dòng L = 4 được so riêng theo bộ giải, tránh ghép nhầm hai nguồn có cùng T và L.
