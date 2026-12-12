# Câu hỏi bảo vệ M03

1. **Vì sao phải kiểm tra thêm sau M02?** Hai đường tính H và ΔE vẫn có thể cùng dùng sai quy ước. Nghiệm chính tắc cho phép đối chiếu cả phân bố lấy mẫu.
2. **A kiểm tra tính chất nào của kernel?** Khi mọi năng lượng bằng nhau, từng đề xuất phải được nhận. Các mômen spin cho biết hướng đề xuất có phù hợp phân bố cầu.
3. **Vì sao bình phương mỗi thành phần trung bình bằng 1/3?** Đối xứng quay làm ba trung bình bằng nhau và tổng bình phương luôn bằng một.
4. **Tại sao m² bằng 1/N theo trung bình?** Trong tổng N² tích, N tích đường chéo bằng 1 và tích chéo có kỳ vọng 0 vì độc lập.
5. **Một sweep ở A có tạo mẫu hoàn toàn mới?** Chọn vị trí có hoàn lại nên vài vị trí có thể chưa được thay. Mẫu sau vẫn mang thông tin của mẫu trước.
6. **Tại sao chọn B?** Một liên kết có nghiệm giải tích với cả hai dấu J, nhạy với dấu năng lượng và chuẩn hóa nhiệt độ.
7. **Vì sao B chỉ có một năng lượng cặp?** Hai hàng láng giềng là hai chiều của một liên kết, hệ số 1/2 đưa tổng về một lần.
8. **Tại x=0 tính coth thế nào?** Dùng giới hạn x/3 tiến đến 0 để tránh chia cho 0.
9. **Năng lượng B là của hệ hay mỗi spin?** Công thức −JC là của cặp. Cột e ghi mỗi spin nên nhân hai khi kiểm tra.
10. **Tại sao J âm vẫn cho năng lượng trung bình âm?** C âm khi x âm, tích JC dương và Hamiltonian có dấu trừ.
11. **Khoảng Bonferroni dùng làm gì?** Chia mức sai lầm 0,05 cho 12 đối chiếu để kiểm soát rủi ro loại sai ít nhất một kỳ vọng.
12. **Vì sao không ghép đuôi và đầu hai seed để tính ACF?** Hai đoạn thuộc hai quá trình độc lập, điểm nối không phải một chuyển tiếp Metropolis.
13. **ACF của dãy hằng có bằng 0 không?** Phương sai bằng 0 nên phép chuẩn hóa không xác định. Báo NaN.
14. **Khi nào ESS nhỏ?** Khi nhiều sweep có tương quan dương kéo dài, số mẫu độc lập tương đương giảm mạnh.
15. **Tại sao dùng jackknife cho Binder?** Bỏ cùng khối cho cả hai mômen rồi tính lại tỷ số giúp giữ hiệp phương sai của tử và mẫu.
16. **C có bao nhiêu láng giềng?** Sáu vị trí theo ±x, ±y, ±z. Mạng tuần hoàn lập phương được dựng riêng.
17. **Vì sao chọn Q cho C?** Chuẩn vectơ bất biến khi quay toàn hệ. Q dùng mômen bậc bốn và bậc hai của chuẩn này.
18. **Vì sao C không xác nhận được nhiệt độ tới hạn khối?** Lưới T thưa, kích thước hữu hạn và chuỗi đo ngắn gây ba nguồn bất định riêng.
19. **FM, random và A-AFM khác gì?** Chúng khởi đầu với ba dạng trật tự khác nhau, giúp phát hiện trí nhớ của cấu hình ban đầu.
20. **Năng lượng gần phẳng có đủ không?** H có thể biến thiên ít khi toàn bộ từ độ quay chậm. Cần quan sát cả hướng và độ lớn.
21. **Vì sao tách tỷ lệ nhận hai pha?** Một giai đoạn tháo trật tự ban đầu có thể có tỷ lệ nhận khác hẳn giai đoạn đo.
22. **Sinh trước đề xuất có vi phạm cập nhật tuần tự không?** Mỗi ΔE vẫn dùng spin đã cập nhật. Chỉ số và hướng đề xuất độc lập với cấu hình.
23. **Vì sao cùng seed giữa hai nhánh không cho cùng quỹ đạo?** Thứ tự tiêu thụ biến ngẫu nhiên thay đổi. Muốn phát lại phải dùng đúng nhánh và runtime.
24. **Có thể dùng Numba để cập nhật mọi spin song song?** Cập nhật các vị trí tương tác đồng thời cần chứng minh quy tắc lấy mẫu. Cách dễ kiểm chứng là biên dịch vòng lặp tuần tự và song song hóa các seed độc lập.
25. **Có thể giảm sai số kích thước bằng cách tăng sweep?** Tăng sweep xử lý sai số lấy mẫu. Cần khảo sát nhiều kích thước để đánh giá độ dịch hữu hạn.
