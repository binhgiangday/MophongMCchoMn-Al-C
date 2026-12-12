# M04 · 25 câu hỏi bảo vệ

1. **Mục tiêu khoa học chính của M04 là gì?** Đo chi phí, kiểm định bộ giải tăng tốc và tìm vùng nhiệt độ đáng khảo sát sâu hơn. Hai kích thước nhỏ chỉ cho thông tin thăm dò.
2. **Vì sao vẫn giữ MATLAB?** Cài đặt tham chiếu cho phép kiểm tra lại hình học, năng lượng, từng đề xuất và chuẩn hóa bằng một đường tính độc lập chạy được trên Octave.
3. **Vì sao chỉ dùng Nieves2017?** Đây là bộ trao đổi cặp đủ điều kiện trong danh mục đã xác minh. Thay thành phần hóa học có thể làm thay đổi J và đòi hỏi dữ liệu riêng.
4. **Hệ số 1/2 trong H từ đâu?** Bảng láng giềng có cả i→j và j→i. Chia hai để mỗi liên kết đóng góp đúng một lần.
5. **Tại sao ΔE cục bộ không chia hai?** Khi thay một spin, cả hai chiều của mỗi liên kết liên quan đều đổi như nhau. Chúng triệt tiêu hệ số 1/2.
6. **Dấu của J₄ quan trọng thế nào?** Với H có dấu trừ, J₄ âm ưu tiên ngược chiều. Đổi dấu sẽ làm thay đổi năng lượng cạnh tranh giữa các cấu hình.
7. **Tại sao kiểm tra FM x và FM z?** Hai trạng thái có cùng trao đổi. Hiệu năng lượng trên spin bằng kᵤ, nên phép thử tách được dấu và đơn vị dị hướng.
8. **Vì sao chọn u đều thay vì góc cực đều?** Diện tích trên cầu tỷ lệ với sinθ dθ dφ. Lấy u = cosθ đều cho đúng trọng số các vành cầu.
9. **Tạo số theo lô có làm biến đổi luật Metropolis?** Các biến ngẫu nhiên vẫn có cùng phân bố và từng đề xuất được xét trên trạng thái mới nhất. Thứ tự dùng số thay đổi nên quỹ đạo cụ thể có thể khác.
10. **Tại sao tránh cập nhật đồng thời các spin tương tác?** Nếu cả hai đề xuất đọc cấu hình cũ thì lần thứ hai bỏ qua tác động của lần thứ nhất. Xác suất chuyển trạng thái khi đó có thể sai.
11. **Vì sao Numba nhanh hơn?** Vòng lặp có kiểu xác định được biên dịch thành mã máy. Tính trước láng giềng và giữ tổng lũy kế còn tránh tính lại toàn bộ H sau mỗi lần thử.
12. **Tại sao đo riêng thời gian biên dịch?** Chi phí này xuất hiện khi biên dịch chữ ký mới. Gộp vào tám sweep đầu sẽ che khuất tốc độ lấy mẫu ổn định.
13. **Cùng seed có đủ để so hai ngôn ngữ?** Không. Thuật toán và thứ tự rút số có thể khác. M04 truyền cùng chỉ số, vectơ và U rồi so cả 216 quyết định.
14. **Bài toán spin tự do kiểm tra điều gì?** Đẳng hướng cho ⟨sₓ²⟩ = 1/3 và độc lập cho ⟨m²⟩ = 1/N. Năng lượng bằng không và mọi đề xuất đều được nhận.
15. **Nghiệm hai spin thu được thế nào?** Đặt C là tích vô hướng. Tích phân exp(xC) trên [−1,1] cho 2sinh(x)/x. Đạo hàm log theo x cho coth(x) − 1/x, bằng 0 theo giới hạn tại x = 0.
16. **Bài toán một spin bổ sung gì?** Nó cô lập dị hướng. Tích phân với trọng số exp(2u²) cho mômen bậc hai 0,531265 và bậc bốn 0,382816. Hệ số 2 là nhân tạo.
17. **Hai khoảng tin cậy giao nhau có đủ không?** Không. So trực tiếp chênh lệch trung bình chia căn tổng bình phương hai SE độc lập, kiểm tra từng nghiệm chính xác và độ dài khối. Ngưỡng 4 chỉ dùng sàng lọc.
18. **Khôi phục chỉ bằng seed ban đầu có đúng không?** Chỉ khi phát lại chính xác mọi bước trước đó. Cách trực tiếp là lưu trạng thái RNG hiện thời, spin, tổng, cấu hình và chuỗi đã ghi rồi kiểm tra toàn bộ trước khi tiếp tục.
19. **Một sweep có cập nhật mọi spin đúng một lần?** Không. N lần chọn có hoàn lại có thể chọn cùng một vị trí nhiều lần và bỏ qua vị trí khác.
20. **Tại sao 50.000 mẫu vẫn thiếu?** Nếu τ khoảng 1.667 sweep thì ESS xấp xỉ 50.000/(2 × 1.667) ≈ 15. Nhiều mẫu liên tiếp chứa gần cùng thông tin.
21. **Hai chuỗi có m_z trái dấu có nghĩa là sai?** H bất biến khi đảo mọi spin. Hai miền trái dấu có thể tương đương. Cần so e, m, |m_z|, thời gian tương quan và tần suất đổi hướng.
22. **Vì sao dùng jackknife theo khối?** Mẫu gần nhau có tương quan và các mômen trong một tỷ số phụ thuộc nhau. Bỏ cả khối rồi tính lại đại lượng giúp giữ các quan hệ đó. Khối quá ngắn vẫn cho SE thiếu tin cậy.
23. **χ_m có phải đáp ứng dọc trục không?** χ_m dùng phương sai độ lớn. Đáp ứng dọc trục theo trường liên hợp dùng phương sai m_z có dấu với lấy mẫu cân bằng đầy đủ.
24. **Khoảng bootstrap [625,625] K có nghĩa là sai số bằng không?** Không. Các lần lấy lại khối tập trung trên cùng điểm lưới. Bước 25 K, chỉ ba nhiệt độ chạy dài, sai lệch do lấy mẫu và kích thước vẫn còn.
25. **Vì sao đề xuất 575–650 K thay vì ấn định 660 K?** Cᵥ có cực đại lưới ở 575–600 K, còn χ_m nhạy với lịch đo quanh 600–650 K. M05 cần quét dày, nhiều L và seed với kiểm tra riêng các kênh chậm trước khi suy ra giới hạn kích thước.
