# Đánh giá trước công bố

**Chọn phương án 1** — *Finite-temperature magnetic ordering and exchange-interaction sensitivity in τ-MnAl: An atomistic Monte Carlo study.*

Đủ căn cứ cho một câu hỏi bài báo và phần kết quả đồ án. **Chưa nên gửi phản biện.** Phương án 1 phản ánh phép thử định lượng có lặp theo cỡ. Phương án 2 dễ gợi kết luận rộng về độ bền pha. Phương án 3 phù hợp nếu mở rộng khảo sát lớp cho nhiều cỡ tại cùng nhiệt độ. Ứng viên đóng góp là giải thích dấu dịch đỉnh bằng khe giữa mặt phẳng, tương quan ghép cặp và năng lượng với kiểm soát sai số. Không tuyên bố đầu tiên. [Tra cứu](NOVELTY_MATRIX.md) cho thấy vai trò cắt lớp và cạnh tranh từ đã có tiền lệ.

| Phản biện dự kiến | Hiện có | Bổ sung trước khi gửi |
|---|---|---|
| Đỉnh rời rạc có bị chọn theo cửa sổ? | Lưới 10 K cân xứng theo từng cửa sổ, 5 K cục bộ, bootstrap chọn lại đỉnh | Quét rộng hơn với bước 5 K độc lập ở L12, thêm nút ngoài với biên hay thắng, lặp lựa chọn cửa sổ trong phân tích bất định |
| Hiệu ứng phụ thuộc cỡ? | Hai cỡ cùng dấu, khoảng hiệu chứa 0 | Thêm cỡ thứ ba tương thích mục tiêu, ví dụ L18 cho sáu ô, xác định trước tiêu chí và kinh phí. Không cần báo Tc khối để trả lời về độ nhạy hữu hạn |
| Cân bằng đủ chưa? | Đối chiếu cấu hình, đo năng lượng độc lập, khối thời gian, nhiều seed, thử đầu L8 | Lặp đầu khác ở mô hình D và L lớn. Đo lâu hơn hoặc kiểm chứng bộ lấy mẫu cân bằng có đổi hướng tốt hơn, không ép đảo dấu |
| FM có đại diện mẫu thực? | Phổ J(q), S(q) và đối chiếu neutron | Nêu rõ giả định spin cố định. Khảo sát rộng q và kiểm mô hình có sai vị trí bằng bằng chứng được xác minh nếu mở rộng phạm vi |
| Mới hơn Nieves ở đâu? | Bảng đáp ứng, độ bất định, C₄−C₅, eₙ thay đổi theo nhiệt độ | Rà soát thêm nghiên cứu độ nhạy, trích dẫn và toàn văn bị hạn chế. Phân biệt cơ chế phù hợp và nhân quả thực nghiệm |
| Có thể tái lập? | Khối, mã, hạt giống, bản ghi lần hỏng, SHA-256, hai ZIP ngoài Git | Lưu trữ lâu dài bộ dữ liệu với định danh ổn định, kiểm lại từ môi trường độc lập và rà quyền phân phối trước công bố |

## Dàn ý giới hạn ở 11 mục

1. **Introduction** — câu hỏi đối nghịch giữa hai lớp và bối cảnh AFM thực.
2. **Physical model and material parameters** — bảng 1, quy ước đơn vị, EX05 và D.
3. **Computational methodology** — lịch lấy mẫu, dạng đỉnh và sai phân.
4. **Numerical verification and convergence** — hai mã, hình 19, các cờ chưa đạt.
5. **Finite-size magnetic ordering** — hình 3–4, giới hạn ngoại suy.
6. **Exchange-interaction sensitivity** — hình 6–10, khoảng hiệu và ảnh hưởng lưới.
7. **Shell-resolved correlations and energy contributions** — hình 11–14, kiểm đóng.
8. **Physical interpretation** — hình 15–17, khe và phổ.
9. **Comparison with previous studies** — Nieves, Edström, Anand, Sato. C chỉ làm bối cảnh.
10. **Limitations** — định hướng chậm, cửa sổ, cỡ, trật tự hóa học và mômen cố định.
11. **Conclusions** — hai dấu đáp ứng hữu hạn, các điều kiện chưa đủ cho khẳng định rộng hơn.

Đây là đánh giá mức sẵn sàng. Chưa viết bản thảo đầy đủ, không dự đoán khả năng được nhận.
