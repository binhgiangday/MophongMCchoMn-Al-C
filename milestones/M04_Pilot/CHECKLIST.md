# M04 · Phạm vi và trạng thái

PASS nghĩa là đã chạy đạt phép kiểm tra hoặc hoàn tất hạng mục. FAIL dùng cho kiểm tra sai kết quả. INCONCLUSIVE chỉ bằng chứng chưa đủ. NOT RUN ghi hạng mục chưa thực hiện. Một chuỗi được lưu đầy đủ vẫn có thể thiếu mẫu hiệu dụng.

| Hạng mục | Trạng thái | Bằng chứng |
|---|---|---|
| Nền M00–M03 và giới hạn M04 | PASS | Nhánh từ main 68c7089, chỉ sửa đoạn phạm vi trong AGENTS.md. Không sửa lưu trữ cũ |
| Đầu vào và hồi quy | PASS | Nieves2017 được xác minh, M00–M03 chạy trong Octave, bộ kiểm tra thống kê Python M03 |
| Hai lựa chọn Octave | PASS | Mặc định reference, tùy chọn batch, chữ ký và kiểm tra đổi kernel khi tiếp tục |
| Hình học, năng lượng, ΔE, phát lại, chuẩn hóa | PASS | [Hồ sơ kiểm định](BACKEND_VALIDATION.md) và [dữ liệu](../../results/M04/validation) |
| Kiểm thử độc lập A, B, một spin | PASS | 14/14 so sánh theo [quy tắc đặt trước](../../simulations/M04_pilot/protocol.md) |
| Lưu và khôi phục | PASS | Ngắt và tiếp tục đúng, từ chối cấu hình sai hoặc tệp hỏng trong phép thử |
| Đo hiệu năng | PASS | Hai lần ở mỗi L = 6, 8, 12, 16 cho cả ba đường chạy, đo riêng JIT |
| Cân bằng L = 6 | PASS theo kênh | 900 K cả bốn kênh, 650 K cho e, m, trị tuyệt đối dọc trục, 300 K cho e và m ở các lịch đề xuất |
| Lấy mẫu hướng từ | INCONCLUSIVE | 300 K cho cả hai kênh dọc trục, 650 K cho kênh có dấu ở lịch 4 |
| Quét thăm dò | PASS về thực thi | 50 điểm trên hai lưới và 3 điểm chạy dài riêng. Cờ chẩn đoán nằm trong các bảng checks |
| Độ tin cậy mọi đỉnh và đại lượng | INCONCLUSIVE | Phụ thuộc độ dài, lưới, kích thước, trạng thái đầu và lấy mẫu góc |
| Kiểm tra lưu trữ | PASS | 166 chuỗi hoàn tất, 0 chuỗi dở dang, 0 chuỗi lỗi thực thi. 574 phần trung gian và 166 phần cuối. Kiểm tra SHA-256 cho 740 cặp JSON/NPZ |
| Đồ thị và số liệu | PASS | 13 cặp PNG/SVG, dựng lại từ Git, đối chiếu 53 điểm và SE từ 3.320 khối của hai pha |
| Kiểm tra bắt buộc bị FAIL | Không có | Các phép thử từ chối đầu vào sai là kiểm tra có chủ đích. Giữ các điểm chưa đạt ESS |
| MATLAB thương mại, DFT, MnAlC, hội tụ chính thức, ngoại suy và M05 | NOT RUN | Chạy mã MATLAB bằng GNU Octave. Dừng ở M04 |

[Nhật ký](EXECUTION.log) · [Tái lập](../../simulations/M04_pilot/README.md) · [Báo cáo tiếng Việt](REPORT_VI.md) · [English report](REPORT_EN.md) · [Hướng dẫn mã](CODE_WALKTHROUGH_VI.md) · [25 câu hỏi](DEFENSE_QA.md) · [Bảng kết quả và hình](../../results/M04/README.md)
