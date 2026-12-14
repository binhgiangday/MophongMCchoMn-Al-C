# Báo cáo chỉnh sửa tổng quan Mn–Al–C

**Đã biên dịch và kiểm tra phạm vi. Chưa đạt toàn bộ yêu cầu hình chuyên biệt.** Bản thảo để giảng viên xem xét.

Bản PDF người dùng gửi trùng với bản 104 trang tại bab3805. Phần mở đầu khoa học trước đây trình bày chung vật liệu và phương pháp điện tử. Bản sửa dành hai chương để phân biệt số liệu đo trên mẫu thực, kết quả lý thuyết từ bài báo và đầu vào của mô hình spin. Tên đề tài, bìa, định dạng, các kết quả và kết luận được giữ nguyên.

| Vị trí theo số in | Nội dung và bằng chứng |
|---|---|
| 1–4 | Động cơ, pha cân bằng và pha giả bền, so nhiễu xạ của cùng dãy dải trước và sau ủ |
| 4–10 | tP2 và tP4, vị trí nguyên tử, biến thiên thể tích, chu kỳ từ, bản đồ nguyên tố, nguồn gốc lực kháng từ và giới hạn nhận dạng khuyết tật |
| 10–21 | Từ độ, đơn vị, từ nhiệt, đường trễ, lực kháng từ, trường và năng lượng dị hướng, C, đối chiếu điều kiện chế tạo |
| 22–29 | DFT, vòng tự hợp, phân cực spin, DOS, năng lượng tạo pha, mômen và đổi đơn vị dị hướng |
| 29–37 | Cặp spin, ánh xạ năng lượng, xoắn spin, LKAG, quy ước đếm cặp và bảng năm lớp Nieves, giới hạn nhận dạng tương tác từ siêu ô |
| Từ 38 | Phần nghiên cứu cũ, nay là chương 3–6 và phụ lục. Xem MC_INTEGRITY.md |

## Đọc kết quả tổng quan

* Hình 1.7 cho các điểm bão hòa riêng đọc gần đúng từ Pareti. Chú thích gốc và phần văn bản không thống nhất hoàn toàn về thành phần nền. Hình 1.8 là phép đo ở 1,4 T. Trường hữu hạn chưa bảo đảm bão hòa.
* Hình 1.9 là chu trình của bột nhị nguyên. Hình 1.10 chứa nhánh đo dải có C trong miền hiển thị của Pasko. Không phản chiếu dữ liệu để tạo vòng kín. Các hình 1.11–1.15 tách lực kháng từ, trường dị hướng, dị hướng bậc nhất, dị hướng tính toán và nhiệt độ trường trung bình.
* Hình 2.1 trình bày PDOS của A-AFM. Hai hình tiếp theo đối chiếu trật tự và năng lượng. Hình 2.4 cùng Bảng 2.7 cho thấy bội phối trí làm thay đổi vai trò của lớp xa. Hình 2.5 thiếu chỉ số cặp để tạo đầu vào MnAlC. Khảo sát J4/J5 vẫn là độ nhạy của mô hình MnAl.
* Bản tác giả của Kim được dẫn theo bài xuất bản. Vị trí bảng trong bản thảo được ghi riêng. Choi được ghi là bản thảo. Danh mục gồm cả nguồn phần mềm và kho mã.

## Kiểm tra kỹ thuật

| Hạng mục | Kết quả |
|---|---|
| XeTeX 0.999996, TeX Live 2025/dev/Debian, chạy make trong thesis | PASS, XeLaTeX, BibTeX rồi XeLaTeX hai lượt, mã ra 0 |
| Dung lượng | 130 trang PDF, 6 chương, 62 hình, 59 bảng, 30 mục tham khảo. Tổng quan 21 + 16 trang, 20 hình và 18 bảng |
| Sổ nguồn | PASS, 20 nhãn khớp tệp, số hình, số trang và dẫn chiếu trong văn bản. 12 hình trích trực tiếp theo CC BY, 4 đồ thị từ bảng và 4 từ điểm đọc xấp xỉ, kể cả một đồ thị kế thừa |
| Trình bày | Kiểm tra ảnh kết xuất phần đầu và tổng quan, vùng cắt và nhật ký. Không phát hiện trang trắng, dấu ??, tràn hộp, thiếu ký tự, tham chiếu chưa giải quyết hay cảnh báo BibTeX ở lượt cuối. Chưa kiểm tra bản in vật lý |
| Bảo toàn nghiên cứu | PASS, xem MC_INTEGRITY.md |
| Đủ toàn bộ ảnh chuyên biệt và đối chiếu toàn văn mọi tài liệu phương pháp | Chưa đạt, xem MISSING_REFERENCES.md |

Các đường dẫn trong figure_sources.csv tính từ gốc Git. Trong gói LaTeX, bỏ tiền tố thesis/ để tìm hình. points.csv lưu dãy điểm theo thứ tự cặp x và y. Giá trị số hóa không có độ chính xác vượt quá độ phân giải ảnh. Không phân phối toàn văn bài báo.

**Kiểm tra gói độc lập.** Từ thư mục trống, sau make còn cảnh báo nhãn thay đổi. Chạy thêm một lượt `xelatex -interaction=nonstopmode -halt-on-error main.tex` đã giải quyết cảnh báo. PDF 130 trang có nội dung trích bằng pdftotext trùng bản bàn giao (SHA-256 của dòng byte văn bản là 7b8e63ad46ebd9718363104efb655b1f7247e79a980ff8f9ca36bdbb3ac2af01).
