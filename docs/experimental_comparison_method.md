# Từ bài báo đến phép đối chiếu có giới hạn

## 1. Nhận dạng mẫu trước khi tính

Dùng [hồ sơ kiểm chứng](../milestones/M08_Comparison/SOURCE_VERIFICATION.md) để tìm nguồn, bảng và phương pháp. Giữ nguyên nhãn trong bài, sau đó mới tính $x_i=100N_i/\sum_jN_j$. Với Mn104Al96C2 có 104+96+2=202 nguyên tử. Mn chiếm 51,4851%, Al 47,5248% và C 0,9901% theo số nguyên tử. Với Mn54Al44C2 tổng bằng 100 nên C chiếm 2%. Với wt.% phải chia từng khối lượng cho khối lượng mol trước khi tính tỉ lệ số mol. Không đổi ngầm tỉ lệ khối lượng thành tỉ lệ nguyên tử.

Mẫu lý tưởng được lặp tuần hoàn, kích thước hình học $La\times La\times Lc$. Với L=20 đó là 5,510 × 5,510 × 6,946 nm. Dải băng dày khoảng 25 µm có mặt ngoài và hạt. Hàm lượng Mn thừa, C, tỉ phần τ, ứng suất, nhiệt luyện, trường ngoài và hiệu chỉnh khử từ đều có thể làm phép đo khác mô hình. Tách các yếu tố trước khi giải thích độ lệch.

## 2. Định nghĩa trục và đơn vị

MC cổ điển tính $m=|\sum_i\mathbf s_i|/N$. Lấy trung bình sau khi tính độ lớn. Mốc 0 K của trạng thái song song bằng 1 theo định nghĩa. Một hộp nhỏ vẫn có m dương ở nhiệt độ cao do dao động. Phép đo tại trường hữu hạn có thể định hướng các miền từ. Phải phân biệt từ độ dọc trường, độ lớn, từ độ bão hòa và từ dư.

- $M_0=\mu_{eff}/(a^2c)$ với 2,296 μB trong ô 26,360156825 Å³. Dùng 1 Å³ = 10⁻³⁰ m³ và các hằng số của solver. $M=M_0\langle m\rangle$ theo A/m. Đặt $J_s=\mu_0M$ theo T, khác hằng số trao đổi theo meV. Trong mô hình, đây là thang phân cực của một miền trật tự, không phải phép đo vòng từ trễ.
- 1 emu/g = 1 A m²/kg. Muốn ra A/m cần $M=\rho\sigma$ với ρ đúng mẫu theo kg/m³. 1 kA/m = 1000 A/m, 1 kOe = $10^6/(4\pi)$ A/m. 1 MJ/m³ = 10⁶ J/m³. Khi tác giả báo lực kháng từ theo T, ghi rõ μ₀Hc.
- Đọc từng nhánh theo [các mốc pixel](../data/digitized/README.md). Ví dụ trục x Nieves cho 800×(442−140,5)/(945−140,5) ≈ 299,8 K. Độ rộng đọc ±4 pixel cho khoảng ±4 K. Không dùng tọa độ ngoài đường có thật. Chuẩn hóa theo đúng chú thích. Không lấy điểm đầu tự chia lại hay dịch đường cho khớp.

## 3. Quyết định so sánh

[Ma trận](../results/M08/experimental_comparison/comparability.csv) dùng direct cho cùng định nghĩa, vật liệu, trường và kích thước, limited khi cùng đại lượng nhưng còn sai khác mô hình, context khi khác mẫu hoặc giao thức và incompatible khi đại lượng khác bản chất hoặc thiếu đổi đơn vị. Chỉ tính sai khác tại nhiệt độ trùng và biết thang đo. Không có cặp đường nào đảm bảo cùng đại lượng, chế độ nhiệt từ, độ phân giải và dữ liệu sai số để báo RMSE vật lý. Các đường nối chỉ dẫn mắt.

Trường trung bình ở phía sắt từ có $J^2\propto T_c-T$. Phía thuận từ dùng $\chi=C/(T-T_p)$, ở trường cố định nhỏ thì $1/J\propto T-T_p$. Giao trục của hai phép khớp có thể khác vì phạm vi khớp, trường, dao động và tương tác cạnh tranh. Pasko dùng 1,4 T, nên giữ tên từng mốc. Chuyển ε→τ làm đổi pha vật chất, không lấy làm mất trật tự spin trong pha τ.

## 4. Sai số và quyết định nhiệt độ

Kiểm ESS, khối và trôi theo [quy trình M05](../milestones/M05_Convergence/CONVERGENCE_DECISIONS.md). Mỗi chuỗi S6 có 20 khối đo. Trung bình ba seed với trọng số bằng nhau. SE là số lớn hơn giữa jackknife bỏ khối và sai số từ phân tán các chuỗi. Bootstrap chọn lại seed rồi khối, giữ quan hệ các mômen. Phân vị 2,5 và 97,5% chỉ phản ánh lấy mẫu. Với J=cm và c cố định, SE(J)=c SE(m). Khoảng của hiệu J−Jref trừ cùng hằng số vào hai đầu. Nếu chưa biết bất định của Jref, không diễn giải như kiểm định khác biệt hai nguồn.

Chọn cực đại của $\chi_m=N(\langle m^2\rangle-\langle m\rangle^2)/(k_BT)$ trên lưới. Kiểm cả hai nút kề, tính lại vị trí mỗi lượt bootstrap. Kiểm $Q_m=\langle m^4\rangle/\langle m^2\rangle^2$ và Binder theo z trên đoạn chung có mômen đạt. Giao sơ bộ cần một nghiệm của hiệu và ít nhất 80% lượt có đúng một nghiệm. Không biết nút ngoài miền, bước 5 hay 10 K và sai số mô hình bằng bootstrap. Giới hạn vô hạn đòi hỏi thêm bằng chứng ổn định theo cỡ, xem [M06](../milestones/M06_PhaseTransition/TC_DETERMINATION.md).

## 5. Minh họa suy ra từ m

Dùng $K_u(T)=K_0 m^n$, $K_0=1,51$ MJ/m³ của Nieves và giả thiết n=3 theo Javaid mục 2 tr. 2 (xấp xỉ). Đây là hậu xử lý minh họa cho mô hình lý tưởng. Không thay dị hướng dùng khi chạy, không đo trực tiếp năng lượng tự do dị hướng và không tạo bộ tham số lai để mô phỏng. Trong mô hình đơn trục $H_A=2K_u/(\mu_0M)$ A/m, $\mu_0H_A=2K_u/M$ T. Không đồng nhất hai đại lượng này với lực kháng từ.

Giả sử đường từ trễ chữ nhật, từ dư $B_r=\mu_0M$, đường khử từ $B=B_r+\mu_0H$ chưa gãy tới $|H|=B_r/(2\mu_0)$ và lực kháng từ đủ lớn để đạt điểm đó. Cực đại của $-HB$ bằng $B_r^2/(4\mu_0)$ J/m³. Đây là giới hạn lý tưởng theo các giả thiết, khác hệ số 0,7 trong ước lượng Javaid. Khởi tạo miền đảo, ghim vách và thời gian đo quyết định lực kháng từ thật. MC cân bằng không cho các quá trình đó.
