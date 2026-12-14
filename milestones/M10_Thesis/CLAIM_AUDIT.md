# Kiểm toán luận điểm

Các đường dẫn tương đối từ results/M09. H và B là mã hình và bảng M09, xem hai chỉ mục để tìm số in. Các dòng về cùng một đỉnh thuộc cùng phép đo.

|Chương, nội dung|Nguồn|Hình, bảng gốc|Trạng thái|Bất định|Giới hạn|
|---|---|---|---|---|---|
|3 · Đóng năng lượng trên toàn bộ cấu hình được ghi|statistics/chains.csv|B6|PASS|<4.85e-11 meV/spin|không kiểm tính đúng của vật liệu|
|4 · Các đỉnh χm quan sát nằm tại 625 hoặc 635 K|baseline_completion/bootstrap.csv|H3–4 B3|PASS|95% theo cỡ B3 và nửa bước 2.5–5 K|L hữu hạn và lưới hữu hạn|
|4 · 645 K khép biên nóng L20 cho χm|baseline_completion/grid.csv|H3–4|PASS|0.24065 ± 0.00573 /meV|FM ba seed và chỉ báo độ lớn|
|4 · Tc khối chưa xác định|baseline_completion/fits.csv|H5|INCONCLUSIVE|giao trục Heisenberg 627.3 xuống 613.4 K khi bỏ L8|số cỡ và trục chậm|
|4 · Tăng độ lớn J4 hạ đỉnh hữu hạn|exchange_sensitivity/response.csv|H6–7 H10 B4|PASS|L8 [-0.72 đến -0.40] và L12 [-0.650 đến -0.394] lưới 10 K|biến thể D|
|4 · Tăng J5 nâng đỉnh hữu hạn|exchange_sensitivity/response.csv|H8–10 B4|PASS|L8 [0.24 đến 0.56] và L12 [0.244 đến 0.488] lưới 10 K|biến thể D|
|4 · Chưa xếp hạng độ nhạy hoặc phân biệt hai cỡ|exchange_sensitivity/contrasts.csv|H10|INCONCLUSIVE|cả bốn khoảng chứa 0|hai cỡ và sai phân 20%|
|4 · EX05 có C4 dương dù J4 âm ở 625 K L8 FM|shell_correlations/diagnostics.csv|H11 B5|PASS|0.15988 ± 0.00105|chuỗi mới độc lập|
|4 · Lớp 4 làm tăng năng lượng trung bình ở 625 K L8 FM|shell_energies/diagnostics.csv|H12–13 B6|PASS|4.7683 ± 0.0312 meV/spin|không phải năng lượng tự do|
|4 · Bỏ J5 đảo dấu khe A trừ FM|magnetic_order/gaps.csv|H14 H17|PASS|+24.004 sang −17.796 meV/spin chính xác theo đầu vào|hệ lý tưởng|
|4 · Tín hiệu FM lớn hơn hài sáu ô ở J4hi L12 595 K|magnetic_order/structure.csv|H16|PASS|S/N 0.07118 ± 0.00139 và 0.00790 ± 0.00010|giới hạn q và mômen cố định|
|4 · Chỉ phân loại ưu thế tại từng điểm M07|magnetic_order/map_M07.csv|H18|INCONCLUSIVE|cờ theo từng điểm|thiếu quét pha|
|4 · Chưa hội tụ mz ở ba khởi tạo L8 625 K|statistics/starts.csv|H19|INCONCLUSIVE|ESS nhỏ nhất 68–93|mode định hướng|
|4 · Xu hướng giảm nhiệt độ khi thêm C trong các dãy đã công bố|mnalc_discussion/published.csv|H20 B7|tổng hợp|không có sai số chung|khác nền và phương pháp|
|4 · Không có kết quả mô phỏng vật lý MnAlC hay Hc dự đoán|literature/verification.csv|B7|NOT RUN|NA|thiếu bậc tự do và vi cấu trúc|

Chương 1 dùng các vị trí trong LITERATURE_PROVENANCE.csv, riêng Wei lấy Bảng IV và ghi xung đột với thân bài. Chương 2 lấy Nieves I và III, quy ước M01, không gán sai số mô hình cho phép đổi đơn vị. Chương 3 dùng M02–M04 cùng backend_comparison/sampling.csv, 11/41 chưa kết luận. Chương 5 chỉ tổng hợp các nhận định trên.
