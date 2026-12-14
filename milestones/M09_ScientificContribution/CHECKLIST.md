# Nghiệm thu M09

Trạng thái đánh giá đúng phạm vi từng phép kiểm. Các kết quả chưa đạt vẫn lưu trong [sổ quyết định](../../results/M09/statistics/decisions.csv).

| Mục | Trạng thái | Căn cứ và giới hạn |
|---|---|---|
| 1. Hồi quy | PASS | M00–08, mười ZIP, phép thử M09. So chuỗi hai mã 30 PASS và 11 INCONCLUSIVE |
| 2. Bảo toàn tham số | PASS | Dữ liệu gốc và hai bộ giải cũ không đổi, mô hình D riêng |
| 3. Biên nóng L20 | PASS | 645 K, ba seed S5, không lượt bootstrap chọn biên nóng |
| 4. Chuyển pha nền | PASS hữu hạn, INCONCLUSIVE khối | Bảng 3, chưa có Binder đáng tin và ngoại suy thiếu ổn định |
| 5. J₄ | PASS | Hai cỡ bước 10 K và L8 bước 5 K, dấu âm |
| 6. J₅ | PASS có điều kiện | Dấu dương, lần 5 K đầu INCONCLUSIVE, thay nguyên nút 600 K, bảng 4 |
| 7. Phụ thuộc cỡ | INCONCLUSIVE | Đã so L8 và L12, khoảng hiệu chứa 0 |
| 8. Tương quan lớp | PASS phương pháp | Bốn cấu hình đúng, một ảnh MC, hai mã |
| 9. Năng lượng lớp | PASS phương pháp | Tổng trực tiếp, theo lớp và cập nhật, bảng 6 |
| 10. Đo ở T hữu hạn | PASS đại diện | 307/310 C đạt. Ba C ở EX04 600 K và một số ea INCONCLUSIVE |
| 11. Cạnh tranh | PASS khe, INCONCLUSIVE giản đồ | Phổ, điểm M07, hình 14–18 |
| 12. Tính mới | PASS rà soát, INCONCLUSIVE ưu tiên | Ma trận nguồn, giới hạn toàn văn và chỉ mục |
| 13. MnAlC | PASS tổng hợp | Javaid, Kim, Pasko. Mô phỏng vật lý NOT RUN |
| 14. Giới hạn | PASS | THESIS_SCOPE_LIMITATIONS và kết luận nhóm E |
| 15. Ma trận luận điểm | PASS | Bảng 8 và NOVELTY_MATRIX |
| 16. Giải thích mã | PASS | CODE_WALKTHROUGH_VI, hai ngôn ngữ và 20 chú giải |
| 17. Bảo vệ | PASS | 44 câu có đáp án |
| 18. Cấu trúc | PASS | Đề cương năm chương và hai chỉ mục, chưa đổi tên |
| 19. Bảo quản | PASS trong môi trường | Khối, lệnh, seed, SHA-256, kho đầy đủ tạm thời và bản đo gọn ngoài Git. Chưa có nơi lưu trữ công khai dài hạn |
| 20. Pull request | Theo trạng thái GitHub | [Nhánh M09 vào main](https://github.com/binhgiangday/MophongMCchoMn-Al-C/pulls?q=is%3Apr+head%3Amilestone-09-scientific-contribution), không tự hợp nhất |

FAIL kỹ thuật lịch sử gồm thiếu đoạn cuối ba chuỗi kiểm thử và xuất bảng kiểu hỗn hợp. Đã sửa và kiểm lại, giữ nhật ký. NOT RUN gồm MATLAB thương mại, mở rộng L24+, tinh chỉnh mới J₁–J₃, DFT, MC vật lý MnAlC và M10. Không gửi yêu cầu dữ liệu.
