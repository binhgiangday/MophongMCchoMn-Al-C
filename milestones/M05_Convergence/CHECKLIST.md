# M05 · Checklist

Mỗi kết luận áp dụng cho phép kiểm tra đã nêu. PASS của kiểm thử phần mềm không chứng minh hội tụ vật lý. FAIL là lỗi xác định được. INCONCLUSIVE biểu thị bằng chứng chưa đủ. NOT RUN dành cho công việc chưa thực hiện.

| Hạng mục | Trạng thái | Hồ sơ |
|---|---|---|
| Nhánh mới từ main đã merge PR #5 | PASS | Nền e1dc805. Chỉ sửa phạm vi M05 trong AGENTS.md |
| Bộ vật liệu duy nhất, mã tham chiếu và Numba | PASS | Không đổi mã nguồn đã kiểm định hoặc đầu vào. SHA-256 trong nhật ký và kế hoạch |
| Hồi quy M00–M04, kiểm tra tiếp tục và từ chối tệp hỏng | PASS | [Nhật ký](EXECUTION.log) |
| Ba ZIP M04 | PASS | Có thể truy cập trong workspace. Đã đối chiếu 740 cặp tệp và 166 chuỗi |
| Giao thức được ghi trước mô phỏng | PASS | [Giao thức](../../simulations/M05_convergence/protocol.md), commit ea165fb |
| Kiểm thử M05 | FAIL ban đầu, PASS sau sửa | Thử nghiệm tổng hợp phát hiện đảo thứ tự hai cột χ. Sửa theo tên trước khi tính kết quả lưu trữ. Chi tiết trong nhật ký |
| So sánh trạng thái đầu, phần bỏ đầu và phần đo | PASS về thực hiện | [Chẩn đoán](../../results/M05/mcs/diagnostics.csv), [cửa sổ cùng quỹ đạo](../../results/M05/mcs/windows.csv) |
| Lấy mẫu hướng ở 300 K | INCONCLUSIVE | Chuỗi S5 vẫn thiếu ESS, không ép đảo dấu |
| Kích thước và nhiệt độ | PASS về thực hiện | L = 6 từ M04. M05 chạy L = 8, 12, 16 và đối chứng L = 4. [Bảng theo đại lượng](../../results/M05/finite_size/decisions.csv) |
| Phép tính bằng tệp MATLAB | PASS trong GNU Octave | [So sánh độc lập](../../results/M05/backend_comparison/comparison.csv) |
| MATLAB thương mại | NOT RUN | Không có chương trình MATLAB trong môi trường |
| Đỉnh χ_abs và giao Binder đáng tin cậy | INCONCLUSIVE | Thiếu mẫu dọc trục hoặc thiếu một phía của cực đại. Giữ đầy đủ cờ |
| S6, lưới 2 K, L ≥ 20 | NOT RUN | Ưu tiên lặp lại và làm mịn vùng đỉnh trong ngân sách hai CPU. Phần đo S6 dự kiến vẫn thiếu mẫu dọc trục ở 300 K |
| Ngoại suy giới hạn, DFT, MnAlC và M06 | NOT RUN | Ngoài phạm vi yêu cầu |

[Báo cáo tiếng Việt](REPORT_VI.md) · [English report](REPORT_EN.md) · [Quyết định](CONVERGENCE_DECISIONS.md) · [Mã và hình](CODE_WALKTHROUGH_VI.md) · [28 câu hỏi](DEFENSE_QA.md) · [Tái lập](../../simulations/M05_convergence/README.md)
