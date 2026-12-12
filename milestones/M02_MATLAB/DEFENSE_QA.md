# Câu hỏi bảo vệ Milestone 2

1. **Có những kiểm tra nào trước khi lấy J từ CSV?** Bộ nạp so ID, DOI, thành phần, trạng thái xác minh, đơn vị và vị trí nguồn. Mỗi hàng phải có J hữu hạn và khớp cột gốc.
2. **Tại sao vẫn cần kiểm thử M00 khi bộ nạp đã kiểm tra dữ liệu?** M00 có kỳ vọng độc lập từ nguồn và kiểm tra giá trị số. Bộ nạp tập trung vào tính nhất quán khi chạy.
3. **Chuyển $39.8\times10^{-24}$ J/spin vào mã thế nào?** Bộ nạp lấy giá trị Mục III từ JSON rồi chia cho hệ số J/meV cũng lưu trong JSON.
4. **Ma trận spin có hình dạng gì và đọc spin số i ra sao?** N × 3. Hàng `spins(i,:)` chứa x, y, z của spin i.
5. **Tại sao `ndgrid` phù hợp với `sub2ind`?** Cả hai dùng chỉ số thứ nhất chạy nhanh nhất. Trật tự khi dàn từng mảng tọa độ khớp với thứ tự chỉ số tuyến tính.
6. **Ô $(0,0,0)$ dịch $(-1,0,0)$ đi đâu khi L=6?** Đến $(5,0,0)$ theo `mod`. Đổi sang chỉ số x từ 1 được 6.
7. **Vì sao cạnh 2 bị từ chối?** Dịch +1 và −1 tại cạnh 2 cho cùng một chỉ số. Bộ giải giả định các hướng vật lý nối tới chỉ số khác nhau.
8. **Kiểm tra tính thuận nghịch của láng giềng như thế nào?** Với mọi i và độ dời d, đi theo d rồi −d phải về i với cùng lớp và hệ số.
9. **Tại sao A-AFM chạy được với kích thước 3 × 4 × 4?** A-AFM chỉ đổi dấu theo z và z có bốn ô. C-AFM cần x chẵn nên bị từ chối trên mạng này.
10. **Đo kênh G ra sao nếu một chiều là số lẻ?** Bộ giải đánh dấu kênh không tuần hoàn và xuất NaN cho kênh đó trong trace.
11. **Làm sao tránh cấp phát N × K × 3 khi tính H?** Lặp theo từng cột láng giềng, tính mảng tích số N × 3 và cộng ngay.
12. **Kiểm thử nào dễ phát hiện hệ số 1/2 bị bỏ quên?** Cấu hình FM đồng hướng có tổng trao đổi biết trước. So năng lượng mỗi spin với tham chiếu giải tích sẽ thấy hệ số sai.
13. **Vì sao sai số kiểm tra $\Delta E$ không đặt bằng 0?** Hai tổng năng lượng toàn mạng có thể lớn và gần nhau. Phép cộng và trừ số chấm động làm xuất hiện sai số làm tròn.
14. **Khi từ chối, những biến nào thay đổi?** RNG và bộ đếm lần thử tiếp tục. Spin, H, tổng từ độ và bộ đếm nhận giữ nguyên.
15. **Lần thử sau thấy spin cũ hay spin mới?** Thấy spin mới đã nhận vì mã thay hàng ngay bên trong vòng lặp tuần tự.
16. **Tại sao dùng log của số ngẫu nhiên?** Với $\Delta E>0$, so sánh log tương đương kiểm tra xác suất Boltzmann và tránh tính hàm mũ quá nhỏ.
17. **Bài thử phát lại Metropolis độc lập ở chỗ nào?** Nó gieo cùng seed và sinh cùng đề xuất nhưng tính H toàn hệ trước/sau để quyết định, thay vì dùng hàm chênh lệch cục bộ.
18. **H được kiểm tra lại ở đâu?** Sau mỗi `checkEvery` sweep và ở sweep cuối. Sai số vượt ngưỡng làm lần chạy dừng để chẩn đoán.
19. **Cân bằng 3, đo 8, stride 2 cho số sweep nào?** 5, 7, 9, 11. Công thức lấy mẫu là phần đo đã qua phải là bội dương của stride.
20. **Tại sao không dùng `var(x)` mặc định?** Mặc định thường chia $R-1$. Công thức dao động yêu cầu trung bình mômen với mẫu số R, nên dùng `var(x,1)`.
21. **Tại sao tính chuẩn m từng mẫu trước khi lấy trung bình?** Chuẩn của trung bình có thể nhỏ khi đổi dấu. Đại lượng cần báo là trung bình chuẩn của mỗi trạng thái.
22. **Dãy tổng hợp ±1 kiểm tra được gì?** Binder bằng $2/3$; $\chi_z$ dương vì có đổi dấu và $\chi_{|z|}=0$ vì độ lớn hằng.
23. **Tại sao Binder có thể NaN?** Nếu mọi mẫu có $m_z=0$, mômen bậc hai bằng 0 và mẫu số của công thức bằng 0. Một mẫu cũng chưa đủ để báo Binder trong M02.
24. **Khi nào sai số jackknife có ý nghĩa?** Cần đủ khối và khối dài so với tương quan. Có ba khối chỉ là điều kiện tối thiểu để tính, không chứng minh đủ độc lập.
25. **Nếu chỉ lưu seed rồi dừng giữa lần chạy, sai ở đâu?** Seed đặt rng về đầu chuỗi. Khôi phục cần trạng thái RNG đầy đủ cùng spin, bộ đếm và vị trí mẫu.
26. **Làm sao biết restart không lặp lại mẫu cũ?** Checkpoint giữ `recorded` và `completed`. Bộ giải kiểm tra hai bộ đếm và dãy số sweep, rồi ghi từ mẫu kế tiếp.
27. **Lỗi giữa lúc ghi checkpoint ảnh hưởng bản cũ ra sao?** Dữ liệu mới được ghi sang tệp tạm trước. Bản cũ chỉ được thay ở bước đổi tên, và lỗi ghi được báo.
28. **Tại sao không dùng số điểm trong CSV làm số mẫu độc lập?** Các sweep liên tiếp đi qua cấu hình tương quan. Cần ước lượng độ trễ tương quan hoặc sai số theo khối.
29. **Hàm đỉnh làm gì khi giá trị cao nhất ở đầu lưới?** Trả cờ đỉnh biên và $T^*=\mathrm{NaN}$, vì dữ liệu không kẹp một cực đại nội miền.
30. **Có đọc được $T_c$ từ hình smoke test không?** Hình có một cỡ mạng, một seed mỗi T và năm điểm T. Nó kiểm tra luồng tính và xuất kết quả; chưa có dữ liệu hội tụ để xác định $T_c$.
