# Xác định nhiệt độ chuyển trật tự · M06

**Tc của hệ vô hạn chưa xác định được (INCONCLUSIVE).** Các cực đại hữu hạn quanh 625 K cho biết nên tập trung khảo sát ở đâu. Không có cơ sở gán độ chính xác vài kelvin cho nhiệt độ Curie của vật liệu khối.

## Chuỗi suy luận

1. **Chọn đại lượng.** Với N = L³ và $m=|\sum_i\mathbf s_i|/N$, chỉ báo chính là $\chi_m=N(\langle m^2\rangle-\langle m\rangle^2)/(k_BT)$. Đây là độ dao động biên độ. Đáp ứng cân bằng với trường năng lượng liên hợp theo trục dễ dùng phương sai m_z có dấu. Hai đại lượng có thể cho đỉnh khác nhau.
2. **Sàng lọc.** Đọc [các quyết định theo kênh](../../results/M06/critical_scan/decisions.csv). Dùng cùng M05, kiểm tra cả mômen. Các điểm chưa đạt vẫn được báo cáo. Lịch 20.000 + 50.000 ở L = 8, 12 và 16 được giữ làm chuẩn đối chiếu giữa cỡ. Xem [ảnh hưởng khi thay riêng dữ liệu 620 K](../../results/M06/peak_analysis/longer620.csv). Những chuỗi dài hơn ở 625 K chỉ dùng đối chiếu độc lập.
3. **Khoanh đỉnh.** Đọc [bảng cực đại](../../results/M06/peak_analysis/peaks.csv). Cột candidate ghi cả giá trị lớn nhất không được kẹp. previous và following là hai vị trí kề. Với slope, các vị trí là trung điểm sai phân. candidate_se là độ lệch chuẩn bootstrap của độ cao tại nút chọn ban đầu, còn low và high là phân vị vị trí sau khi chọn lại nút trong từng lượt. Khoảng thu về một nút vẫn chịu giới hạn lưới. Không khớp parabol vì nhiều điểm kề có độ lệch cùng cỡ sai số, thay cửa sổ có thể đổi kết quả. Không chạy lưới 2 K.
4. **Kiểm tra chéo.** [Giao điểm](../../results/M06/binder/crossings.csv) dùng hiệu hai đường trên các đoạn có đủ mômen. Trường hợp không có đoạn đủ điều kiện được tính là thiếu, không phải bằng chứng hai đường không cắt nhau về mặt vật lý. Khoảng tính trên các lượt tìm được đúng một nghiệm. Không có dãy giao điểm đáng tin cậy để đánh giá trôi tiệm cận.
5. **Chọn cỡ.** Hộp có tỉ lệ cạnh a:b:c cố định. L = 6 có lịch ngắn và chỉ là mốc kiểm tra từ M04. L = 20 và 24 chỉ thử một nhiệt độ. Ngay cả khi chấp nhận đủ ba cỡ 8, 12, 16 trên lưới thưa, vẫn thiếu cỡ thứ tư theo [giao thức](../../simulations/M06_phase_transition/protocol.md). Ở L = 20, ba điểm × ba seed × 140.000 sweep × 8.000 spin cần 10,08 tỷ lần thử bổ sung, vượt ngân sách M06. Không dùng các điểm thăm dò như đỉnh.
6. **Quyết định ngoại suy.** Mô hình $T^*(L)=T_c+A L^{-1/\nu}$ cần nhiều cỡ tin cậy với sự dịch đỉnh phân giải được. [Bảng độ nhạy](../../results/M06/scaling/sensitivity.csv) ghi NOT RUN cho mô hình hằng và hai ν cố định, cả khi bỏ cỡ nhỏ nhất. Không có phần dư, hệ số, khoảng fit hay hình ngoại suy thực nghiệm hợp lệ. Không dùng fit tự do nhiều tham số.

## Phân biệt các bất định

| Nguồn | M05–M06 kiểm tra được gì? |
|---|---|
| Thống kê | Jackknife theo khối và bootstrap hai tầng. Ba seed vẫn cho ước lượng độ phân tán giữa chuỗi kém ổn định. |
| Cân bằng | So hai nửa, trung bình chạy và nhóm xuất phát khác. Mỗi trạng thái chỉ một seed mới ở các kiểm tra hỗn hợp L = 12 và 16. |
| Bước nhiệt | Lưới 25 K, 10 K và 5 K có các điểm dùng chung và miền khác nhau. Nửa bước là thang độ phân giải, chưa phải khoảng tin cậy. |
| Kích thước | Cỡ lớn làm giảm ESS. Chưa lượng hóa hiệu chỉnh bậc cao hay trôi do bỏ mạng nhỏ. |
| Lớp phổ quát | Dị hướng yếu cho phép chuyển tiếp giữa hành vi gần Heisenberg và Ising. Chưa xác nhận miền tiệm cận. |
| Mô hình | Spin cổ điển, một mômen hiệu dụng, tinh thể lý tưởng, năm lớp và bỏ lưỡng cực. Chưa ước lượng sai số từ mô tả này. |

## Tài liệu và đối chiếu

* [Nieves và cộng sự, PRB 96, 224411 (2017)](https://doi.org/10.1103/PhysRevB.96.224411). Theo [hồ sơ M00](../../docs/source_verification_nieves2017.md), mục III trang 224411-5, 660 K là kết quả động lực học spin nguyên tử (ASD) trên mạng 40³, còn 653 K là thực nghiệm dẫn lại. Dùng đúng hồ sơ xác minh sẵn có. Chưa có Tc khối từ Monte Carlo nên không tính sai lệch số so với hai mốc này.
* [Binder, PRL 47, 693 (1981)](https://doi.org/10.1103/PhysRevLett.47.693) cung cấp bối cảnh về phân tích kích thước hữu hạn và tỉ số mômen.
* [Hasenbusch, PRB 82, 174433 (2010)](https://doi.org/10.1103/PhysRevB.82.174433) cho ν tham chiếu Ising 3D 0,63002(10). [Campostrini và cộng sự, PRB 65, 144520 (2002)](https://doi.org/10.1103/PhysRevB.65.144520) cho ν Heisenberg 3D 0,7112(5). Các số tham chiếu phương pháp theo đề bài, chưa đo cho MnAl.

Khác biệt giữa chỉ báo hữu hạn với tài liệu có thể liên quan đến thuật toán và lấy mẫu, định nghĩa nhiệt độ chuyển, kích thước, dạng mô hình, thành phần và vi cấu trúc. Chưa kiểm định nguyên nhân nào. Không chọn ν hoặc sửa tham số để tiến gần nhiệt độ công bố.
