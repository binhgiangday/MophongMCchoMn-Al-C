# M06 · 30 câu hỏi bảo vệ

1. **Chuyển pha từ là gì?** Đó là sự thay đổi trật tự từ tập thể. Trong mô phỏng hữu hạn ta tìm dấu hiệu của sự thay đổi này qua phân bố từ độ và năng lượng.
2. **Curie và Néel khác gì nhau?** Nhiệt độ Curie gắn với sự mất trật tự sắt từ hoặc ferri từ. Nhiệt độ Néel gắn với sự mất trật tự phản sắt từ, cần xét trật tự xen kẽ.
3. **Vì sao một đỉnh chưa đủ để nhận diện pha?** Nhiều dạng biến đổi cấu hình đều làm dao động tăng. Phải kiểm tra kênh trật tự nào nổi trội và sự thay đổi theo kích thước.
4. **L bằng 16 tương ứng bao nhiêu spin?** Có 16³ = 4.096 spin. Ba cạnh vật lý dài 44,08, 44,08 và 55,568 Å vì ô cơ sở tứ phương.
5. **Vì sao có hệ số một nửa trong trao đổi?** Mỗi cặp xuất hiện hai lần khi cộng theo danh sách có hướng. Thay một spin làm cả hai chiều đổi nên ΔE cục bộ dùng toàn bộ trường trao đổi.
6. **J₄ âm có tạo pha AFM không?** Nó ưu tiên ngược chiều ở lớp đó. Kết quả toàn hệ còn phụ thuộc bốn lớp còn lại và số láng giềng của từng lớp.
7. **Vì sao không nhân J với mômen Mn?** J đã chuẩn hóa cho spin đơn vị. Mômen dùng khi đổi từ độ sang A/m rồi phân cực sang tesla.
8. **Vì sao m vẫn dương ở nhiệt độ cao?** Độ lớn của tổng hữu hạn không triệt tiêu hoàn toàn. Với spin độc lập, trung bình m² bằng 1/N.
9. **Vì sao đo χ_m?** Dao động độ lớn thường mạnh khi hệ chuyển từ có trật tự sang mất trật tự. Đại lượng này hữu ích để khoanh vùng hữu hạn ngay cả khi chiều từ hóa đổi chậm.
10. **Đáp ứng dọc trục dùng đại lượng nào?** Dùng phương sai m_z có dấu khi đã lấy mẫu cân bằng. Trường liên hợp ở đây có đơn vị năng lượng nên kết quả giảm gọn có đơn vị meV⁻¹.
11. **Vì sao Cᵥ có cực đại?** Phân bố năng lượng mở rộng khi nhiều cấu hình khác nhau tham gia. Theo phân bố chính tắc, đạo hàm năng lượng trung bình liên hệ trực tiếp với phương sai năng lượng.
12. **Tại sao đỉnh Cᵥ và χ_m lệch nhau?** Hai phép đo dùng hai phân bố khác nhau. Hiệu ứng làm tròn hữu hạn, khoảng lưới và nhiễu có thể đổi vị trí cực đại rời rạc.
13. **Thế nào là đỉnh được kẹp?** Hai bên phải có số liệu đáng tin cậy với giá trị thấp hơn. Cực đại ở biên cần mở miền đo.
14. **Tại sao không khớp đa thức bậc cao?** Dữ liệu nhiễu có thể tạo thêm cực đại giả. Một fit cục bộ cũng cần độ cong âm, đủ điểm, kiểm tra phần dư và ổn định theo cửa sổ.
15. **T* khác Tc thế nào?** T* phụ thuộc L, đại lượng và cách tìm đỉnh. Tc của hệ vô hạn đòi hỏi phân tích giới hạn kích thước và kiểm tra miền tiệm cận.
16. **Binder dọc trục có giới hạn nào?** Với hai đỉnh hẹp đối xứng, U tiến gần 2/3. Với phân bố Gaussian tâm 0, mômen bậc bốn bằng ba lần bình phương mômen bậc hai nên U gần 0.
17. **Q_m đo gì?** Nó là tỷ số mômen bậc bốn và bình phương mômen bậc hai của độ lớn. Khi m gần như cố định, Q_m gần 1. Không dùng chuẩn Gaussian một thành phần cho độ lớn vectơ.
18. **Vì sao phải đọc lại dữ liệu thô?** Bình phương trung bình m² theo khối làm mất dao động nội khối. Cần nâng m lên lũy thừa bốn ở từng sweep trước khi lấy trung bình.
19. **Giao điểm được tính ra sao?** Tính hiệu giữa hai cỡ tại các nhiệt độ chung. Khi hai đầu một đoạn hợp lệ trái dấu, giải phương trình tuyến tính cho hiệu bằng 0.
20. **Nếu có nhiều giao điểm thì sao?** Ghi số lần nhiều nghiệm trong bootstrap. Không chọn riêng nghiệm gần nhiệt độ mong muốn vì sẽ làm lệch phân bố.
21. **Mômen chẵn có tránh được thiếu mẫu hướng không?** Đảo toàn hệ giữ nguyên m_z² nhưng quay góc nghiêng làm thay đổi nó. Chuỗi mắc kẹt ở một góc vẫn có thể sai dù dấu được cân bằng.
22. **ESS có ý nghĩa gì?** Nó ước tính số mẫu độc lập có cùng phương sai trung bình với chuỗi tương quan. Thời gian tự tương quan dài có thể làm hàng chục nghìn mẫu chỉ tương đương vài chục mẫu độc lập.
23. **Vì sao phải giữ seed trong bootstrap?** Khối từ cùng chuỗi chia sẻ lịch sử. Lấy lại seed rồi lấy khối bên trong giúp giữ cấu trúc giữa các lần chạy và tương quan giữa các mômen.
24. **Tại sao không cộng thêm các cửa sổ M05?** Cửa sổ ngắn dùng lại mẫu của chuỗi dài. Cộng hai lần làm tăng giả số thông tin độc lập.
25. **Vì sao cần nhiều kích thước?** Chiều dài tương quan bị giới hạn bởi kích thước hộp. Dãy kích thước giúp kiểm tra độ dịch và ảnh hưởng của việc bỏ mạng nhỏ.
26. **ν = 0,63002 và 0,7112 từ đâu?** Đây là tham chiếu cho lớp Ising và Heisenberg ba chiều. Chúng là giả thuyết khi thử mô hình tỉ lệ, không phải tham số đo riêng cho MnAl.
27. **Dị hướng yếu có vai trò gì?** Ở thang ngắn spin có thể giống mô hình gần đẳng hướng. Ở thang dài trục dễ có thể chọn hai miền dấu. Chưa biết các cỡ khảo sát nằm ở đâu trong quá trình chuyển tiếp này.
28. **S(q) giúp phân biệt trật tự thế nào?** Ở vectơ trật tự vĩ mô, S(q) có thể tăng theo N. Nếu S(q) giữ cỡ hữu hạn khi N tăng, biên độ chuẩn hóa đang giảm và có thể chỉ là dao động.
29. **Có cần ép kết quả về 660 K?** Không. 660 K là kết quả ASD công bố, còn 653 K là thực nghiệm được bài báo dẫn. Hiệu chỉnh J để khớp sẽ làm mất tính độc lập của phép tính.
30. **Giới hạn quan trọng nhất khi bảo vệ là gì?** Nêu rõ số cỡ có đỉnh được kẹp, bề rộng khoảng lấy mẫu và tình trạng mômen trục. Khi thiếu bằng chứng ngoại suy, chỉ báo vùng hữu hạn và đề xuất phép đo tiếp theo.
