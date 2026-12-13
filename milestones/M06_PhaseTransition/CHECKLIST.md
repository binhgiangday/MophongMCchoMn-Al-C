# Kiểm tra M06

| Hạng mục | Trạng thái | Bằng chứng hoặc giới hạn |
|---|---|---|
| Nền M00–M05 | PASS | main af1a1c1 đã merge PR #6. Giữ nguyên dữ liệu và mã bộ giải |
| Giao thức trước chiến dịch | PASS | 5aff7ee, chỉ thay phạm vi M06 của AGENTS.md |
| Hồi quy Octave và Python | PASS | [Nhật ký](EXECUTION.log), gồm kiểm tra checkpoint, M04 và M05 |
| Dữ liệu gốc M05 | PASS | Bốn ZIP khớp SHA-256. Tính lại mômen từ quỹ đạo |
| Kiểm thử phân tích mới | PASS | Tỷ số, đỉnh biên, giao điểm, hàm fit trên dữ liệu tổng hợp |
| So sánh GNU Octave và Numba | Theo đại lượng | [Bảng độc lập](../../results/M06/backend_comparison/results.csv) |
| MATLAB thương mại | NOT RUN | Không có runtime thương mại |
| Cân bằng và tự tương quan | Theo từng chuỗi | [Cờ](../../results/M06/statistics/checks.csv), giữ cả chuỗi thiếu mẫu |
| Đỉnh lưới và khoảng bootstrap | Theo từng đại lượng | [Bảng đỉnh](../../results/M06/peak_analysis/peaks.csv), [kiểm tra 620 K](../../results/M06/peak_analysis/longer620.csv) |
| Giao Binder dọc trục | INCONCLUSIVE | Thiếu đoạn đủ tin cậy. Q_m được xét riêng |
| L = 20, 24 | INCONCLUSIVE | Thăm dò một nhiệt độ, không xác định đỉnh |
| Ngoại suy Tc | INCONCLUSIVE | Ít hơn bốn cỡ tương đương. Fit vật lý NOT RUN, hình 10 NOT AVAILABLE |
| L = 32, bước 2 K, tương quan ở q nhỏ nhất | NOT RUN | Ưu tiên phép xác nhận và khảo sát vùng đỉnh |
| DFT, MnAlC, sửa J, thuật toán mới, M07 | NOT RUN | Ngoài phạm vi |

PASS chỉ áp dụng cho kiểm tra nêu trong từng dòng. FAIL biểu thị lỗi kiểm tra đã xác định. INCONCLUSIVE biểu thị thiếu bằng chứng để ra kết luận. Các mã băm và kết quả đã lưu có trong [danh mục](../../results/M06/README.md).
