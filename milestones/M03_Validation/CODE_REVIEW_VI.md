# Rà soát độc lập mã M02

Mốc đối chiếu là main aefa7f5 sau PR #3. Đọc đường đi dữ liệu từ JSON đến các tổng, đối chiếu bằng tổng H trực tiếp, nghiệm thống kê và bảng đã lưu. Những kiểm tra trong cùng mã nguồn có thể cùng chịu một lỗi quy ước. Vì vậy hai mô hình có nghiệm chính xác là đối chứng bổ sung.

| Hàm trong matlab/ | Kết quả và giới hạn |
| --- | --- |
| load_material_data | Có đối chiếu sổ nguồn, ID, DOI, lớp, đơn vị và cờ hợp lệ. M02 chỉ so chuỗi true nên một token sai của bộ tắt có thể lọt qua. Đã buộc cờ thuộc true/false và J là số thực hữu hạn. Việc so cột gốc và chuẩn vẫn cần hồi quy M00 để phát hiện cả hai cột cùng bị sửa. |
| build_lattice | Tọa độ từ 0 theo x nhanh nhất, chỉ số MATLAB từ 1. Tính chẵn theo đúng trục đổi dấu. Với kênh không tương thích, dấu nội bộ bằng 0, run_temperature ghi NaN. |
| build_neighbors | 26 hướng, khớp khoảng cách và cặp nghịch đảo, cấm cạnh dưới 3. Mạng lập phương tổng hợp dùng circshift riêng để tránh gán nhầm phối trí MnAl. |
| initialize_spins | Nhân dấu với trục đơn vị, từ chối AFM sai chu kỳ. Trạng thái ngẫu nhiên gọi bộ sinh hướng từng hàng. |
| random_unit_vector | Lấy đều cos góc cực và góc phương vị độc lập. Mẫu kiểm thử 12.000 hướng kiểm tra hai mômen. A kiểm tra lại sau nhiều bước lấy mẫu. |
| total_energy | Tổng cặp theo cột có hệ số 1/2, dị hướng chỉ cộng một lần. Ở B đối chiếu từng sweep với tích vô hướng trực tiếp của hai spin. |
| delta_energy | Trường cục bộ từ tất cả hướng, không có 1/2 vì hai chiều cùng đổi. Hợp lệ với danh sách đối xứng không tự nối. |
| metropolis_sweep | Mỗi lần thử đọc ma trận vừa cập nhật. Đề xuất đối xứng và tỷ số nhận hai chiều đúng Boltzmann. Nhánh mặc định giữ thứ tự RNG của M02. Nhánh batchDraws sinh N chỉ số, N giá trị u, N góc trước vòng lặp, rồi lấy số thử nhánh tăng năng lượng khi cần. Cùng seed giữa hai nhánh cho quỹ đạo khác. Test mới phát lại từng quyết định bằng H trực tiếp và exp, đối chiếu bộ đếm, H, S và cả ba tổng so le. |
| run_temperature | Tách cân bằng đúng theo stride, kiểm tra H, tổng từ độ và chuẩn. M02 chỉ trả trace đo. M03 lưu cả hai pha bằng trình điều khiển riêng gọi cùng hàm sweep, có cột measurement để lọc. Cấu hình tùy biến truyền trực tiếp cần giữ đúng trạng thái đầu và quy ước RNG. |
| calculate_observables | var(x,1) chia R, Cv có N và T², độ cảm giảm gọn dùng N/kBT. Binder trục z có mẫu số 3. A/C/G dùng dấu phù hợp. Khối thiếu bị bỏ khỏi jackknife, ước lượng điểm vẫn dùng toàn bộ mẫu. Ít khối và tương quan dài khiến sai số khối thiếu tin cậy. C dùng mômen độ lớn cho hệ đẳng hướng. |
| run_temperature_scan | Seed tăng theo thứ tự tổ hợp. Quét kiểm tra cấu hình, ghi CSV trước MAT. Khi tiếp tục, mã dựa vào sự tồn tại của CSV và cấu hình MAT, chưa xác minh nội dung CSV bị sửa ngoài chương trình. Mỗi thư mục chỉ nên có một tiến trình ghi. |
| save_checkpoint | Tệp tạm cùng thư mục, kiểm tra tên biến và đổi tên. Kiểm thử sau sweep 3 và 7 so đúng trạng thái và RNG. whos chỉ đọc danh mục biến, chưa chứng minh an toàn khi mất điện. |
| find_critical_temperature | Đỉnh nội miền hoặc giao có kẹp, có cờ biên và lưới thưa. Không có bootstrap cho khoảng tin cậy. Hệ đẳng hướng cần chọn đúng kênh. M03 không ước lượng Tc MnAl. |
| plot_results | Đường theo kích thước/cutoff/seed. Octave thiếu toolkit. M03 vẽ từ trace bằng Matplotlib để sử dụng được trong môi trường này. |
| main | Kiểm tra đầu vào, phiên bản Git và mã/dữ liệu đã commit. Khi Git SHA thay đổi kể cả chỉ tài liệu, tiếp tục có thể bị từ chối. Cần đúng checkout và runtime. Khối catch đồ họa có thể gom lỗi lập trình chung với lỗi backend. |

## Cách đọc mã mới

1. [run_m03_tests](../../tests/run_m03_tests.m) không nhận đối số, chạy toàn bộ hồi quy rồi tạo mạng 4³ ở 650 K. Lưu rng trước sweep, phục hồi để lấy cùng chỉ số và hướng. Với mỗi đề xuất tính H mới theo meV. Kiểm tra sai số tuyệt đối H dưới 10⁻⁸ meV và chuẩn sai lệch tổng spin dưới 10⁻¹⁰.
2. [validate_cases](../../simulations/M03_validation/validate_cases.m) nhận tên nhóm A, B, C, D hoặc P. Đọc plan.json, dựng danh sách ca, gieo seed rồi tạo ma trận spin N × 3 và bảng láng giềng N × K. Với A/B chỉ một hướng trên mỗi hàng, với C có 6 và D/P có 26. Mỗi hàng trace ứng với một sweep. Cột e lưu H/N theo meV/spin, các cột m và A/C/G là chuẩn của tổng chia N, cột accept là số lần nhận trong sweep chia N. Cột pair chỉ có nghĩa với B. A/B dùng dấu so le giả toàn 0 để tương thích cấu trúc, nên bỏ qua các cột A/C/G của hai nhóm đó. Kiểm tra H và S cuối, ghi CSV và cấu hình JSON riêng từng seed. Nhóm P đo thời gian ghi MAT tạm rồi xóa bản đo tốc độ. A/B/C có tham số nhân tạo loại D, không đăng ký vật liệu. Hình học đơn vị ở C chỉ phục vụ đánh số.
3. [profile_solver](../../simulations/M03_validation/profile_solver.m) không nhận đối số. Chạy đường quét tham chiếu 216 spin, 2+6 sweep ở 650 K, checkpoint mỗi 4 sweep. Ghi số lần gọi và thời gian riêng từng hàm từ bộ profiler Octave. So với đồng hồ quanh sweep của P để tránh đồng nhất chi phí profiler với hiệu năng thực.
4. [statistics_mc.py](../../simulations/M03_validation/statistics_mc.py) tính ACF, khối, khoảng Student, jackknife và chênh lệch hai chuỗi. [analyze.py](../../simulations/M03_validation/analyze.py) đọc CSV, kiểm tra số sweep và bộ đếm rồi tổng hợp. Các đồ thị dùng dữ liệu đã ghi. Mã MATLAB được kiểm thử trên GNU Octave. MATLAB độc quyền và bộ profiler của MATLAB chưa được chạy.
