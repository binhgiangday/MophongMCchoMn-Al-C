# Kế hoạch khảo sát hội tụ và độ bất định

Kế hoạch áp dụng cho Hamiltonian τ-MnAl năm lớp. Các mức dưới đây là **điểm khởi đầu thiết kế**, cần điều chỉnh theo dữ liệu thí điểm. Nhiệt độ 660 K (ASD công bố) và 653 K (thực nghiệm được Nieves trích) chỉ cung cấp bối cảnh khi chọn vùng khảo sát. Giữ các J đã xác minh. [Hồ sơ M00](source_verification_nieves2017.md)

| Yếu tố | Mức thử ban đầu | Cách đánh giá |
| --- | --- | --- |
| Kích thước | Mạng 6³ để kiểm tra, thí điểm 12³, 18³, 24³ theo số ô | Giữ tỷ lệ cạnh theo số ô và cho biết kích thước vật lý $L_xa,L_yb,L_zc$. So sánh $e$, trật tự, đỉnh và Binder giữa các kích thước |
| Cân bằng | Thử 2.000 rồi 4.000 sweep, xét tăng tiếp gần vùng có thời gian tương quan dài | So chuỗi chạy từ FM, AFM cạnh tranh và hướng ngẫu nhiên. Kiểm tra trôi, độ nhạy với đoạn bỏ và sai khác giữa điểm xuất phát |
| Đo | Thử 5.000 rồi 10.000 sweep sau cân bằng, ghi mỗi sweep trong thí điểm nếu đủ bộ nhớ | So kết quả khi tăng độ dài, đánh giá số mẫu hiệu dụng, kiểm tra sai số khối đạt vùng ổn định |
| Bước nhiệt | Quét thô 300–900 K, bước 25 K. Thử 5 K rồi 2 K vùng đỉnh đã khoanh | Mở miền nếu đỉnh nằm ở biên. Kiểm tra vị trí đỉnh, độ phân giải nhiệt và độ nhạy với cửa sổ khớp |
| Cutoff | Đối chiếu lớp 1–5 với mô hình chủ đích chỉ giữ lớp 1–4 | Đánh giá riêng độ nhạy mô hình, trật tự FM/AFM và sai số từng mô hình. Không suy diễn hội tụ theo cutoff ngoài dữ liệu đã xác minh |
| Seed | Thử 4 bản lặp riêng và tăng đến 8 hoặc hơn khi độ bất định giữa các bản lặp còn lớn | Lưu seed, thuật toán rng và cấu hình. Ước lượng sai số giữa các bản lặp và kiểm tra kết quả có bị chi phối bởi một seed |
| Tự tương quan | Ước lượng riêng cho $e,m_z,|m_z|,m_z^2$ và các kênh so le | Chọn cửa sổ độ trễ có kiểm soát nhiễu, thay đổi độ dài khối. Công bố $\tau_{\rm int}$, số mẫu hiệu dụng và số khối |

## Trình tự đánh giá

1. Kiểm tra đúng năng lượng và xử lý biên trước khi tính đại lượng nhiệt. Thí điểm ở vài T, gồm thấp, gần vùng chuyển dự kiến và cao. Đặt trước độ chính xác cần đạt ứng với câu hỏi nghiên cứu và ngân sách tính toán. Ghi thống nhất tiêu chí trước khi so chuỗi.
2. Tăng riêng cân bằng và thời gian đo. Đối chiếu phần đầu/cuối của đoạn đo và dấu hiệu chuyển giữa các miền $m_z$. Hai khởi tạo chưa gặp nhau hoặc chuỗi hiếm khi đổi dấu là bằng chứng cần xem lại việc lấy mẫu. Gần chuyển pha, tương quan không gian dài lên, trong khi cập nhật cục bộ thay đổi từng spin. Chậm tới hạn làm giảm số mẫu hiệu dụng dù số sweep lớn.
3. Chia chuỗi sau cân bằng thành khối liên tiếp có bề dài lớn hơn thang tự tương quan. Theo dõi vùng ổn định của sai số khi tăng kích thước khối và cần đủ số khối để ước lượng. Dùng jackknife theo khối cho phương sai, nhiệt dung, Binder và bootstrap theo bản lặp hoặc theo khối cho đỉnh. Tính lại toàn bộ phép xác định đỉnh trong mỗi bản tái lấy mẫu. Nếu đo nhiều T từ một chuỗi kế thừa, tái lấy mẫu cả chuỗi theo seed để giữ tương quan qua T.
4. Sau khi kiểm tra lấy mẫu, tăng kích thước và làm mịn lưới T. So sánh độ lệch với khoảng bất định và độ phân giải mong muốn. Với cách ước lượng đỉnh rời rạc, báo rõ bước T. Nếu nội suy cục bộ, kiểm tra đỉnh nằm giữa miền dữ liệu, độ cong phù hợp và độ nhạy với cửa sổ. Ghi các cờ khi còn trôi, thiếu số lần đổi dấu hoặc đỉnh ở biên.
5. Ghi mọi tiêu chí đạt/chưa đạt, khoảng bất định, số bản lặp, cấu hình, seed, code và dữ liệu. Một phép quét duy nhất chỉ cho ước lượng hữu hạn, có thể cần thêm kích thước để tách sai số thống kê khỏi độ dịch do kích thước.

## Phân tích kích thước hữu hạn tùy chọn

Vẽ $U_{4,z}(T,L)$ với thanh sai số cho các kích thước và lấy giao điểm theo từng cặp. Nếu kênh so le là trật tự chính, dùng Binder của $m_{p,z}$ tương ứng. Giá trị giao điểm có thể trôi theo L do hiệu chỉnh kích thước hữu hạn. Khi có đủ kích thước và độ phân giải T, thử khớp $T^*(L)=T_c+aL^{-1/\nu}$ ở tỷ lệ hình dạng cố định. Kiểm tra độ nhạy khi bỏ các mạng nhỏ, thêm hiệu chỉnh và thay đổi ước lượng $T^*$. Báo giả định về lớp phổ quát và khả năng đổi miền hành vi do dị hướng yếu. Nếu dữ liệu hữu hạn chỉ phân giải một vùng chuyển tiếp, báo vùng và các giới hạn suy luận.
