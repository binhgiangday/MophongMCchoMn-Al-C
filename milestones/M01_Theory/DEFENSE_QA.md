# Câu hỏi bảo vệ Milestone 1

1. **Trật tự L1₀ có ý nghĩa gì?** Mn và Al chiếm các lớp xen kẽ theo trục z. Ô nguyên thủy tứ phương có hai nguyên tử và hằng số c khác a, b.
2. **Tại sao ô có hai nguyên tử nhưng chỉ một spin?** Mô hình hiệu dụng gán một vectơ đơn vị cho mỗi ô. Mômen dùng khi đổi đơn vị là tổng đại số 2.296 μB của Mn và Al theo quy ước nguồn.
3. **Heisenberg cổ điển khác Ising ở đâu?** Hướng spin Heisenberg biến thiên liên tục trên mặt cầu. Ising chỉ có hai hướng và bỏ qua độ nghiêng.
4. **J4 âm nói lên điều gì?** Với dấu trừ trước J, cặp lớp 4 có năng lượng thấp hơn khi đối song. Do các lớp khác ưu tiên song song, cần so tổng năng lượng toàn mạng.
5. **Số phối trí 26 đến từ đâu?** Cộng 4 + 2 + 4 + 8 + 8, tính cả mỗi độ dời và nghịch đảo. Các dấu ở mỗi thành phần khác 0 được chọn độc lập.
6. **Dị hướng z có phân biệt +z với −z không?** Hai hướng có cùng năng lượng do bình phương $s_z$. Xoay sang x làm tăng riêng phần dị hướng $k_u$ trên mỗi spin.
7. **Vì sao J không nhân mômen?** J theo bộ đầu vào đã là năng lượng của tương tác giữa các vectơ đơn vị. Mômen dùng khi đổi từ độ hoặc ghép trường dò.
8. **Vì sao tổng năng lượng có 1/2?** Bảng láng giềng chứa hai hướng của từng liên kết. Hệ số này khử đếm đôi.
9. **Tại sao $\Delta E$ không có 1/2?** Cả hạng đi từ i và hạng đi đến i thay đổi bằng nhau. Tổng hai hạng triệt tiêu hệ số 1/2 khi liệt kê mọi láng giềng của i.
10. **Biên tuần hoàn xử lý số âm ra sao?** Dùng modulo, chẳng hạn $\operatorname{mod}(-1,6)=5$. Cộng 1 sau khi quấn vòng để có chỉ số MATLAB.
11. **Vì sao A-AFM cần cỡ chẵn theo z?** Chu kỳ dấu của $ (-1)^z $ dài hai ô. Nếu số lớp lẻ, hai lớp ở mối nối tuần hoàn sẽ cùng dấu.
12. **Vì sao $\theta$ đều cho mặt cầu lệch?** Dải mặt cầu chứa diện tích tỷ lệ với $\sin\theta$. Lấy đều $u=\cos\theta$ cho xác suất đúng theo diện tích.
13. **Tại sao đề xuất Metropolis độc lập trên cầu đối xứng?** Mật độ hướng mới là hằng số đối với góc khối và chọn vị trí đều. Đảo chiều cập nhật có cùng mật độ đề xuất.
14. **Cân bằng chi tiết có đủ để một lần chạy đã cân bằng?** Cân bằng chi tiết bảo đảm phân bố đích dừng. Tốc độ tiếp cận còn phụ thuộc rào năng lượng và tương quan. Kiểm tra nhiều trạng thái đầu và độ dài chạy.
15. **Vì sao đôi khi chấp nhận tăng năng lượng?** Phân bố Boltzmann cho trạng thái năng lượng cao xác suất dương ở $T>0$. Xác suất mũ giúp lấy mẫu đúng trọng số.
16. **Một sweep có bao nhiêu cập nhật?** Có N lần thử, gồm chấp nhận và từ chối. Với chọn có hoàn lại, số lần thử trên từng spin có thể khác nhau.
17. **Vì sao không đổi sweep ra giây?** Metropolis thiết kế để lấy mẫu cân bằng và chưa có quy luật động lực gắn đề xuất với thời gian vật lý.
18. **Bỏ đoạn cân bằng có mục đích gì?** Giảm ảnh hưởng của trạng thái khởi tạo lên trung bình. So chuỗi từ nhiều khởi tạo để chọn đoạn bỏ hợp lý.
19. **Độ cảm theo dấu khác ước lượng trị tuyệt đối thế nào?** Đáp ứng theo trường đều dùng phương sai của $m_z$. Chỉ báo hữu hạn theo trị tuyệt đối thiếu đóng góp do đổi dấu toàn hệ.
20. **Tính phân cực từ bằng cách nào?** Nhân từ độ chuẩn hóa với mômen trên thể tích ô để ra A/m, rồi nhân $\mu_0$ để ra T.
21. **Từ độ tổng bằng 0 có chứng minh thuận từ không?** A-AFM có thể có tổng bằng 0 và trật tự so le bằng 1. Từ độ có dấu của hệ FM hữu hạn cũng có thể đảo chiều, khiến trung bình có dấu gần 0.
22. **Chọn trật tự nào để tìm nhiệt độ Néel?** Xem các kênh A, C, G và tương quan không gian. Nếu một kênh chiếm ưu thế, so đỉnh dao động và Binder so le của kênh đó qua các kích thước.
23. **Tại sao cắt sau lớp 4 làm đổi thứ tự FM và A-AFM?** Đóng góp vào chênh lệch từ lớp 5 là $8J_5=41.8$ meV/spin vì các cặp đó đổi dấu ở A-AFM. Lược lớp này làm chênh lệch giảm từ 24.004 xuống −17.796.
24. **Trong năm lớp, FM z thấp nhất trong bảng. Đã biết trạng thái cơ bản chưa?** Bảng chỉ bao phủ năm cấu hình, nên cần xem thêm chu kỳ và các hướng không thẳng hàng trước khi kết luận.
25. **Chậm tới hạn ảnh hưởng báo sai số ra sao?** Nhiều mẫu liên tiếp có tương quan, làm số mẫu hiệu dụng thấp hơn số mẫu ghi. Tăng thời lượng và đánh giá sai số theo khối hoặc seed.
26. **Một đỉnh độ cảm có phải $T_c$ chính xác không?** Trên mạng hữu hạn, đỉnh phụ thuộc kích thước, lưới nhiệt và định nghĩa ước lượng. Giao điểm Binder và ngoại suy theo L có thể cung cấp thêm bằng chứng.
27. **Lưu seed có đủ tiếp tục chuỗi từ giữa chừng không?** Cần cả trạng thái rng, spin, sweep, bộ tích lũy, giai đoạn, trạng thái lưu mẫu và cấu hình chính xác.
28. **Đã mô phỏng MnAlC hay đo được $T_c$ chưa?** M01 chỉ thực hiện các phép tính giải tích trên τ-MnAl. MnAlC cần bộ trao đổi được xác minh theo thành phần, còn $T_c$ cần lấy mẫu và kiểm tra kích thước.
29. **Tại sao kiểm tra bằng mạng 6³?** Mạng nhỏ cho tính tổng cặp trực tiếp, tránh láng giềng trùng và tương thích cả ba mẫu AFM. Phép tính kiểm tra quy ước, không kiểm tra hội tụ.
30. **Nguồn của tham số được xác minh thế nào?** Trợ lý nghiên cứu đối chiếu PDF Nieves do giảng viên cung cấp trong M00. Proxy chặn truy cập DOI của M01, nên M01 dựa trên hồ sơ M00 và ghi giới hạn đọc toàn văn. [Hồ sơ M00](../../docs/source_verification_nieves2017.md)
