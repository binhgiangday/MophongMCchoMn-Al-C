# Kiểm tra M07

| Phạm vi | Kết quả | Giới hạn |
|---|---|---|
| PR #7, main 1f1a8b2, giao thức a61343e | PASS | Chỉ cập nhật phạm vi M07 trong AGENTS |
| Hồi quy M00–M06, kiểm tra lại bộ giải và checkpoint | PASS | [Lệnh và đầu ra](EXECUTION.log) |
| M05 bốn ZIP, M06 một ZIP | PASS | Truy cập được cả năm tệp và khớp SHA-256 |
| Tham số, tích lũy zJ, 18 mô hình × 8 cấu hình | PASS | So với tổng năng lượng trực tiếp, mô hình D tách riêng |
| Phát lại EX01, chỉ số mặt, khôi phục, cờ đỉnh | PASS | 320.000 đề xuất kiểm thử, không đưa vào thống kê vật lý |
| L = 16, 630 K | PASS | m, m², m⁴, χₘ cho hai nhóm |
| L = 20, T* | INCONCLUSIVE | χₘ trôi tại 615 K |
| Giao điểm và Tc khối | INCONCLUSIVE | Một giao Qₘ sơ bộ, fit NOT RUN |
| Bộ giải EX05 | PASS | Chỉ e, m, χₘ, Cᵥ, Qₘ ở L = 4, 635 K nêu trong báo cáo |
| EX04 và B05 trong Octave | Theo đại lượng | [Đối chiếu](../../results/M07/backend_comparison/results.csv) |
| S₄, S₅ tại L = 8 | PASS | Đỉnh lưới cách 25 K |
| S₁–S₃, EX03 và biên pha nhiệt | INCONCLUSIVE | Giữ mọi cờ |
| 15 hình PNG và SVG, thống kê và ZIP | PASS | [Mục lục](../../results/M07/README.md) |
| MATLAB thương mại, L = 24 mới, L = 12 loại D, ±20%, DFT, MnAlC, M08 | NOT RUN | Ngoài ưu tiên hoặc phạm vi |

FAIL dành cho lỗi thực thi, dữ liệu hay mô hình đã xác định. Các chẩn đoán chưa đạt dùng INCONCLUSIVE.

Lần so tệp giai đoạn giữa với lần tổng hợp cuối cho bốn CSV khác hai cột low/high. Bộ phân tích M06 dùng chung luồng bootstrap trong từng mô hình. Thêm nhóm thay đổi thứ tự tiêu thụ số ngẫu nhiên. Không có thay đổi ở trung bình, SE, cờ, đỉnh, giao điểm hay hình. Dùng toàn bộ 627 chuỗi để tái lập các bảng cuối.
