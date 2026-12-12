# M05 · 28 câu hỏi bảo vệ về hội tụ Monte Carlo

### Mô hình và phép đo

1. **Hội tụ có nghĩa gì trong đồ án này?** Với một L, T và đại lượng cụ thể, kết quả phải ổn định khi thay thời gian bỏ đầu, tăng phần đo và đổi seed trong sai số đã đặt trước. Việc đạt các kiểm tra đó ở một mạng hữu hạn vẫn để ngỏ sai số do kích thước và mô hình.
2. **Vì sao giữ năm lớp trao đổi?** Bộ Nieves2017 đã được xác minh cho mô hình này với 26 láng giềng. Thay cutoff đồng thời với thay số sweep sẽ trộn ảnh hưởng mô hình vào khảo sát sai số tính toán.
3. **Vì sao không nhân J với bình phương mômen?** J công bố đã dùng cho vectơ spin đơn vị. Mômen hiệu dụng đi vào phép đổi đơn vị từ độ. Nhân thêm mômen sẽ đổi thang năng lượng.
4. **Vì sao có 1/2 trong Hamiltonian?** Mỗi liên kết xuất hiện theo hai chiều trong danh sách láng giềng. Khi đổi một spin, hai đóng góp bằng nhau nên hệ số biến mất trong ΔE cục bộ.
5. **Một MCS có phải một đơn vị thời gian vật lý?** Một sweep gồm N lần chọn vị trí có hoàn lại. Có vị trí được chọn nhiều lần, có vị trí không được chọn. Không có ánh xạ đã kiểm định từ sweep sang giây động lực học spin.
6. **Tại sao dùng L chẵn?** Dấu xen kẽ A, C, G cần khớp qua biên tuần hoàn. Chẳng hạn đổi z thêm L phải giữ nguyên $(-1)^z$. L chẵn đáp ứng điều này.
7. **Hai mã có cần cùng quỹ đạo với cùng seed?** Không. Octave và NumPy dùng cách rút số khác nhau. M04 kiểm tra quyết định bằng đầu vào tường minh. M05 so kỳ vọng của các mẫu độc lập kèm sai số.

### Cân bằng và tương quan

8. **Bỏ đầu để làm gì?** Khởi tạo FM có m = 1 và năng lượng thấp. Những cấu hình đầu còn nhớ điều kiện này. Bỏ đầu giảm thiên lệch nếu thời gian thư giãn đủ ngắn, nhưng làm giảm số mẫu còn lại ở ngân sách cố định.
9. **Tại sao thử FM, ngẫu nhiên và A-AFM?** Ba điểm xuất phát có trật tự ban đầu khác nhau. Nếu các đại lượng bất biến vẫn lệch nhau sau khi bỏ đầu, cần xem lại thời gian thư giãn hoặc số cấu hình độc lập.
10. **Vì sao không xem hai nửa cùng chuỗi là hai seed?** Điểm cuối nửa đầu tạo ra điểm đầu nửa sau. Hai đoạn có thể tương quan. Chúng là kiểm tra trôi nội chuỗi, còn các seed độc lập mới đo độ tái lập giữa chuỗi.
11. **Tăng phần bỏ đầu và tăng phần đo khác gì nhau?** Thử nhiều mốc bắt đầu với cùng số mẫu giúp khảo sát độ nhạy với mốc cắt. Giữ mốc cắt và tăng số mẫu cho biết SE và ESS tiến triển thế nào. Dùng chung quỹ đạo tạo ra tương quan giữa các kết quả.
12. **Tại sao công thức ESS có số 2?** Theo quy ước $\tau=1/2+\sum_{t>0}\rho(t)$, phương sai trung bình xấp xỉ $2\tau\sigma^2/n$. Với mẫu độc lập τ bằng 1/2 và ESS bằng n.
13. **Khi nào τ có thể bị đánh giá thấp?** Nếu thời gian mô phỏng ngắn hơn thời gian thoát một miền, ACF chỉ thấy dao động nội miền. Cần so trạng thái đầu, nhiều seed và quan sát hướng từ hóa trực tiếp.
14. **Vì sao xét cả độ dài và số lượng khối?** Khối ngắn giữ tương quan giữa các khối, làm SE quá nhỏ. Khối quá dài cho quá ít khối để ước tính SE ổn định. M05 dùng 20 khối chính và kiểm tra độ nhạy ở nhiều mức.
15. **ESS 100 có chứng minh đã cân bằng không?** Không. Đây là mục tiêu vận hành. Chuỗi vẫn có thể mắc kẹt hoặc trôi chậm. Cần kiểm tra nửa đầu, trung bình chạy và tính tái lập.
16. **Vì sao e hội tụ trước m_z?** Một phép quay tập thể giữ nguyên các tích vô hướng và chỉ thay đổi phần dị hướng. Các spin có thể đã đạt phân bố tương đối ổn định trong khi hướng tổng thay đổi rất chậm.

### Đáp ứng và bất định

17. **Hai chuỗi có dấu m_z khác nhau có mâu thuẫn không?** H đối xứng qua đảo toàn bộ spin. Dấu khác nhau có thể tương ứng hai miền tương đương. Nếu cả |m_z| hoặc |m_z|/m cũng thiếu ESS thì vấn đề còn nằm ở độ nghiêng của từ hóa.
18. **Có thể lật toàn bộ spin để tăng tốc không?** Phép lật bảo toàn H trong mô hình này nhưng giữ nguyên |m_z|, m_z² và m_z⁴. Tăng số lần đổi dấu nhân tạo sẽ không sửa được lấy mẫu góc. M05 giữ nguyên cập nhật cục bộ.
19. **Tại sao xét m và m² đồng thời?** χ_m phụ thuộc hiệu của hai số gần nhau là ⟨m²⟩ và ⟨m⟩². m² có thang tương quan riêng. Phải giữ hiệp phương sai giữa chúng khi tính sai số.
20. **Tại sao Binder nhạy với lấy mẫu kém?** Nó dùng tỷ số giữa mômen bậc bốn và bình phương mômen bậc hai. Những cấu hình hiếm có |m_z| lớn ảnh hưởng mạnh lên tử số. Không nên diễn giải giao điểm khi các kênh liên quan chưa đạt.
21. **χ_m và χ_z có ý nghĩa giống nhau không?** χ_z có thể biểu diễn đáp ứng cân bằng với trường năng lượng liên hợp dọc trục. χ_m mô tả độ rộng phân bố độ lớn trong hệ hữu hạn và hữu ích để tìm vùng thay đổi mạnh.
22. **Vì sao phải tính lại đại lượng sau mỗi lần jackknife?** Đạo hàm tuyến tính có thể kém chính xác với tỷ số hoặc phương sai. Bỏ cả khối rồi tính lại mọi mômen giữ được tương quan giữa chúng và phản ánh độ nhạy của chính hàm phi tuyến.
23. **Bootstrap phân cấp làm gì?** Chọn lại các seed có hoàn lại rồi chọn các khối trong từng seed đã chọn. Mỗi khối mang toàn bộ mômen cùng lúc. Với ba seed, khoảng kết quả còn nhạy với từng chuỗi và có thể bảo thủ do lặp lại nhiễu nội chuỗi.

### Kích thước và lưới nhiệt

24. **Tại sao mạng lớn có thể cần nhiều sweep hơn?** Khi chiều dài tương quan tăng, cập nhật cục bộ phải tái sắp xếp miền lớn hơn. Một sweep cũng đắt hơn theo L³. Phải đo ESS ở từng L.
25. **Vì sao đỉnh dao động dịch theo L?** Biên tuần hoàn và kích thước giới hạn các bước sóng khả dụng. Độ dài tương quan không thể tăng tự do. Vị trí đáp ứng mạnh nhất của một hệ hữu hạn vì thế có thể phụ thuộc L và đại lượng đo.
26. **Một cực đại ở mép lưới cho biết gì?** Chỉ biết giá trị lớn nhất trong các điểm đã thử. Thiếu dữ liệu một phía nên chưa xác định cực đại bên trong. Cần mở rộng miền trước khi nội suy.
27. **Khoảng bootstrap co về một điểm có nghĩa là hết sai số?** Không. Tất cả lượt lấy mẫu lại có thể chọn cùng một nút. Lưới nhiệt vẫn có khoảng cách hữu hạn, và sai số cân bằng hay mô hình chưa được bootstrap mô tả.
28. **Vì sao chưa công bố nhiệt độ Curie?** M05 chỉ đánh giá độ ổn định và cực đại phụ thuộc L. Xác định giới hạn nhiệt động lực học cần kiểm tra thêm kích thước, hiệu chỉnh theo kích thước và độ tin cậy của đại lượng dùng để ngoại suy. Việc này thuộc M06.
