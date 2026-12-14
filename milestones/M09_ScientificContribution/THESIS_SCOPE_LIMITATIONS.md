# Phạm vi đồ án và khung đề xuất

Tên đang dùng theo đề bài là **Nghiên cứu sự phụ thuộc nhiệt độ của tính chất từ trong vật liệu nam châm vĩnh cửu Mn–Al–C bằng phương pháp mô phỏng Monte Carlo**. Không tự đổi tên. Ngay sau mục tiêu nên giới hạn bằng câu sau.

> Đồ án mô phỏng trực tiếp pha nền τ-MnAl lý tưởng bằng mô hình spin hiệu dụng. Ảnh hưởng của cacbon trong hệ Mn–Al–C được phân tích từ kết quả lý thuyết và thực nghiệm đã công bố. Thay đổi riêng J₄, J₅ chỉ dùng để kiểm tra độ nhạy của mô hình.

Tên thay thế **chỉ để thảo luận** với sinh viên và giảng viên hướng dẫn là “Nghiên cứu tính chất từ và ảnh hưởng của tương tác trao đổi trong pha τ-MnAl bằng phương pháp Monte Carlo, định hướng ứng dụng cho nam châm Mn–Al–C”. Tiếng Anh đề xuất “Monte Carlo investigation of magnetic properties and exchange interactions in τ-MnAl for Mn–Al–C permanent magnet applications”. Việc phê duyệt tên thuộc về sinh viên và giảng viên.

## Bố cục theo tài liệu cung cấp

Đã kiểm phần chữ của “Mẫu ĐATN_2025.docx”, Đại học Bách khoa Hà Nội, bìa minh họa 6/2025. Đây là mẫu chung, chưa xác nhận quy định riêng của ngành. Dùng thứ tự bìa trước, phiếu đề tài có chữ ký giảng viên hướng dẫn, trang lời cảm ơn nếu có và tóm tắt tối đa 300 chữ có chữ ký sinh viên, mục lục, danh mục hình, danh mục bảng, các chương, phụ lục nếu có, tài liệu tham khảo và bìa cuối. Mẫu hướng dẫn giấy A4, tiêu đề chương viết hoa ở trang mới, đánh số tự động và trích dẫn IEEE. Không sao chép đề tài ví dụ của mẫu.

## Đề cương nội dung nghiên cứu

| Chương | Câu hỏi và trình tự trình bày | Bằng chứng nên dùng |
|---|---|---|
| 1. Tổng quan | Vì sao chọn nam châm không đất hiếm? L1₀ và chuyển ε→τ, hạt, biên phản pha, sai vị trí Mn, C xen kẽ. Tách Ms, Mr, Hc, Ku, H_A, đường trễ và tích năng lượng. So sánh DFT, ASD, MFA, MC và nhiễu xạ | M00, M08, bảng 1 và 7, Sato |
| 2. Cơ sở và phương pháp | Spin cổ điển, Boltzmann, Hamiltonian, dấu và bội J, biên tuần hoàn, Metropolis, cân bằng và đo, χₘ, Cv, Binder, S(q), Cₙ, eₙ, đỉnh hữu hạn, tự tương quan và sai số | M01 và giao thức M05–09 |
| 3. Phát triển và kiểm chứng chương trình | Sơ đồ nạp vật liệu → mạng → láng giềng → khởi tạo → H, ΔE → sweep → đại lượng → lưu và chạy tiếp. Giải thích từng tệp .m theo M02 và shell9. Phân biệt kiểm khớp từng bước và đối chiếu thống kê với Numba | M02–04, M09 backend_comparison, bảng 2 |
| 4. Kết quả và thảo luận | Cân bằng và số sweep → cỡ, lưới nhiệt và chỉ báo chuyển trật tự → cắt lớp → độ nhạy giả định → tương quan và phân rã năng lượng → cạnh tranh FM–AFM → đối chiếu MnAl, MnAlC và giới hạn mô hình | M05–09, bảng 3–8 và chỉ mục hình. Dùng cờ từng đại lượng |
| 5. Kết luận và hướng phát triển | Phân tách kết quả tái hiện, đóng góp tính toán, vấn đề chưa giải quyết. Nêu phép kiểm để thu hẹp bất định hữu hạn và phạm vi áp dụng mô hình | Ma trận chứng cứ và kết luận M09 |

Phụ lục có thể chứa mã, phiên bản, cách tái lập và điều kiện từng chuỗi. Lựa chọn hình chính theo [chỉ mục hình](THESIS_FIGURE_INDEX.md) và [chỉ mục bảng](THESIS_TABLE_INDEX.md). Đây là đề cương, chưa triển khai M10.

## Giới hạn bắt buộc

* τ-MnAl ở đây là một Hamiltonian cụ thể. Mỗi ô chỉ có một vectơ spin độ dài cố định. Không mô tả đồng thời phân mạng sai vị trí, phụ thuộc độ lớn mômen vào môi trường, hạt thật và sóng mật độ spin biến điệu biên độ.
* Các đỉnh theo lưới phụ thuộc L, cách định nghĩa và bước nhiệt. Tỉ số mômen theo trục có thể chưa cân bằng ngay khi độ lớn đã ổn định.
* Đường trễ và lực kháng từ chỉ dùng số liệu thực nghiệm có nguồn. Trường bằng không và MC cân bằng không mô tả quá trình tạo mầm, ghim vách hoặc thời gian đảo từ. Không thay Hc bằng trường dị hướng.
* Thành phần C trong tài liệu có mẫu số và lịch nhiệt khác nhau. Không nội suy ma trận trao đổi theo C. Phạm vi này hoàn chỉnh mà không cần yêu cầu dữ liệu từ bất kỳ tác giả nào.
