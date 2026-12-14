# 44 câu hỏi bảo vệ và gợi ý trả lời

Hãy tập trả lời bằng một nhận định, một phép tính hoặc nguồn và một giới hạn. Số bảng theo [chỉ mục](THESIS_TABLE_INDEX.md).

## Mô hình và phạm vi

1. **Tên đề tài có C, vì sao mô phỏng MnAl?** Pha nền τ quyết định khung tương tác trong nghiên cứu này. Có bộ tham số năm lớp kiểm được cho MnAl. Với C, em dùng đối chiếu từng thành phần đã công bố và ghi rõ phạm vi ngay sau mục tiêu.
2. **Vì sao không tính DFT mới?** Câu hỏi là tương tác đã biết ảnh hưởng ra sao ở nhiệt độ hữu hạn. Dựng J cho hợp kim mất trật tự cần nghiên cứu điện tử riêng, gồm siêu ô, cấu hình hóa học, hội tụ và ánh xạ spin.
3. **Vì sao chọn Nieves?** Có mạng, bội, dấu J, mômen và quy ước năng lượng đủ tái lập, cùng kết quả cắt lớp để kiểm. Mức phù hợp với mẫu thực phải được hỏi riêng.
4. **Có thể nhân tất cả J để đạt 653 K?** Như vậy số dùng để thử sẽ trở thành số dùng để hiệu chỉnh. Hơn nữa 653 K là số dẫn lại trong Nieves, chưa rõ mẫu hoàn toàn tương đương.
5. **J₄ âm từ đâu?** Bảng I của Nieves cho −7,456 meV. Với dấu trừ trong H, cặp này giảm năng lượng khi phản song song. MC dùng dấu đó, không suy cơ chế điện tử riêng của lớp 4.
6. **J₅ nhỏ hơn độ lớn J₄, vì sao quan trọng?** J₂ cũng ghép mặt phẳng. Khi cộng 8J₅=41,8 meV vào khe −17,796, dấu đổi và FM thuận lợi hơn A 24,004 meV/spin.
7. **Tại sao cần bội phối trí?** Một spin có hai láng giềng lớp 2 nhưng tám lớp 5. Tổng có trọng số tương ứng là 41,852 và 41,8 meV, gần bằng nhau dù J từng cặp khác nhiều.
8. **Hệ số ½ xuất hiện ở đâu?** Danh sách có hướng lưu i→j và j→i. Tổng toàn mạng phải chia đôi, còn khi đổi đúng một spin thì cộng chênh lệch các liên kết chạm spin đó một lần.
9. **Vì sao dùng spin đơn vị?** Đây là chuẩn của Hamiltonian hiệu dụng. Độ dài cố định giữ dao động hướng và bỏ dao động biên độ. Nhân lại J với bình phương mômen sẽ đổi thang năng lượng.
10. **Một ô có Mn và Al, vì sao một spin?** Mômen Al cảm ứng ngược chiều được gộp qua 2,352−0,056=2,296 μB. Mô hình mất khả năng quay độc lập hai phân mạng.
11. **ku nào được sử dụng?** Mục III ghi 39,8×10⁻²⁴ J, tương ứng 0,248412 meV/spin. Bảng I ghi 39. Bảng 1 lưu cả hai và chỉ đánh dấu một dòng dùng.
12. **Trục dễ quyết định FM hay AFM?** −ku sz² thưởng cả hai dấu của z. Hai cấu hình FM và A thẳng dọc c có cùng dị hướng, nên dấu khe giữa chúng do trao đổi quyết định.

## Lấy mẫu và kiểm chứng

13. **Một lần thử làm gì?** Chọn một site, một hướng mới đều trên cầu và tính ΔH từ láng giềng. Nhận chắc chắn khi giảm năng lượng, còn lại nhận với xác suất exp(−ΔH/kBT). Khi từ chối vẫn giữ mẫu hiện hành.
14. **Vì sao lấy z đều?** Phần tử góc khối là dφ d(cos θ) về độ lớn. Lấy θ đều sẽ thiên về hai cực, tạo sai lệch có thể bị nhầm với dị hướng.
15. **Một sweep có cập nhật mọi site đúng một lần?** Có N lần thử có hoàn lại. Một site có thể lặp hoặc bị bỏ qua, nên số sweep chỉ là đơn vị công việc lấy mẫu, không đổi ra giây động lực học.
16. **Biên tuần hoàn giải quyết điều gì?** Site ở biên vẫn đủ 26 láng giềng. Đổi lại chỉ chứa q với qL/2π nguyên, có thể loại oan bước sóng dài nếu chọn L không phù hợp.
17. **Tại sao cần hai mã?** Mã .m giúp kiểm tra công thức và đáp ứng yêu cầu đào tạo. Numba chạy số lần thử lớn. So cùng spin kiểm đại số, còn so chuỗi độc lập kiểm phân bố có tính sai số.
18. **Có thật đã chạy MATLAB?** Mã tương thích MATLAB được chạy bằng GNU Octave 9.4.0, gồm ba chuỗi L4 ở 625 K. MATLAB thương mại chưa chạy, toàn bộ quét lớn dùng Numba.
19. **Phép kiểm mạnh nhất về năng lượng là gì?** Tính lại từ Cₙ, so tổng cặp có trọng số và tổng cập nhật bằng ΔH. Sai lệch H/N lớn nhất 4,85×10⁻¹¹ meV/spin sau làm tròn, thấp hơn ngưỡng 10⁻⁸.
20. **Nếu công việc gián đoạn?** Ghi spin, tổng, bộ sinh và băm liên kết mỗi đoạn. Bộ thử so mảng nối chuỗi với chạy liền và từ chối tệp hỏng. Ba chuỗi thiếu đoạn cuối được lưu riêng rồi thay bằng seed mới.
21. **Khi nào coi như cân bằng?** Kiểm độ trôi theo thời gian, độ dài khối, ESS, phân tán giữa seed và đầu khác nhau khi có. PASS luôn gắn với từng đại lượng và lịch đo, chưa loại trừ trạng thái bền giả.
22. **Vì sao năng lượng ổn còn mz chưa ổn?** Đảo hướng tập thể có thể gần như giữ nguyên các tích vô hướng. Ở L8 625 K bắt đầu FM, ESS năng lượng tối thiểu khoảng 966 trong khi mz chỉ khoảng 68.
23. **ESS được tính thế nào?** Ước tính thời gian tự tương quan tích phân τ từ chuỗi sau cân bằng rồi dùng n/(2τ). Với dữ liệu ghi thưa, cả n và τ phải cùng đơn vị lần ghi.
24. **Vì sao cần nhiều seed?** Một chuỗi dài có thể ở mãi trong một miền cấu hình. So các trung bình độc lập giúp nhận ra chênh giữa miền, còn dùng khối xử lý phụ thuộc trong mỗi chuỗi.
25. **Vì sao không ép mz về 0?** Ở trường 0 hai phía đối xứng, nhưng trên thời gian chạy hữu hạn việc đổi dấu có thể rất chậm. Ép đổi dấu che mất chẩn đoán lấy mẫu của chính biến cần kiểm.
26. **Tại sao dùng jackknife cùng bootstrap?** Bỏ từng khối để ước lượng SE của hàm mômen. Lấy lại seed và khối để truyền dao động qua phép chọn đỉnh rời rạc. Cả hai cần giữ hiệp phương sai giữa các cột cùng lúc.

## Đọc kết quả

27. **Đỉnh χₘ xác định thế nào?** Tìm nút có N Var(m)/(kBT) lớn nhất và kiểm cả hai hàng xóm. Chọn lại nút mỗi lần bootstrap. Đây là dao động độ lớn, chưa đồng nhất với cảm thụ dọc trong trường nhỏ.
28. **Điểm 645 K giải quyết vấn đề gì?** Trước đó 635 K nằm ở biên và thắng 448/1.500 lượt. Với 645 K, 635 K vẫn có thể thắng nhưng trở thành nút trong, không lượt nào chọn biên nóng mới.
29. **Sao không gọi 625 K là Tc?** Ở cỡ hữu hạn hàm phân hoạch trơn, cực đại phụ thuộc chỉ báo và lưới. Ngay giữa các cỡ, L12 cho 635 K còn L20 cho 625 K.
30. **Vì sao không lấy trung bình các ngoại suy?** Chúng dùng lại cùng dữ liệu và giả định khác nhau. Bỏ L8 làm giao trục Heisenberg đổi từ khoảng 627 sang 613 K, cho thấy bất ổn hệ thống mà trung bình không khắc phục.
31. **Giao Binder chưa rõ vì đâu?** Cần lấy mẫu tốt mz, trị tuyệt đối và các lũy thừa cao cùng lúc. Không có đủ nút chung đạt. Giao Qm 16–20 là kiểm khác dựa trên độ lớn, còn tạm thời.
32. **Cách tính S₄ và S₅?** Chia hiệu đỉnh tại hệ số 1,1 và 0,9 cho 0,2 lần đỉnh nền cùng lưới. L12 cho −70/127 và 50/127. Đây là sai phân hữu hạn, chưa chứng minh tuyến tính.
33. **S₄ âm có nghĩa tăng J₄ đại số làm giảm đỉnh?** Biến điều khiển là hệ số nhân dương. Tăng hệ số làm J₄ âm hơn, nghĩa là tăng độ lớn cạnh tranh. Phải nêu rõ biến điều khiển trước khi nói chiều thay đổi.
34. **Có thể kết luận lớp 4 nhạy hơn lớp 5?** Trị tuyệt đối trung tâm lớn hơn ở hai cỡ, nhưng khoảng hiệu trên lưới 10 K đều chứa 0. Chưa đủ bằng chứng xếp hạng hay kết luận bằng nhau.
35. **Lưới 5 K có hết sai số?** Có thêm điểm nội bộ, song cửa sổ cục bộ được chọn theo quét trước. J5lo còn khoảng 39% lượt chọn một đầu cửa sổ, nên cần xem cả lưới chính.
36. **Cₙ được tính trực tiếp ra sao?** Cứ 25 sweep cộng tích vô hướng trong từng lớp rồi chia Nzₙ. Một cặp được đếm hai chiều ở cả tử và mẫu. Từ độ tổng không xác định duy nhất các liên kết này.
37. **Tại sao e₄ dương?** Tại 625 K FM ban đầu, C₄ khoảng 0,160 và hệ số −z₄J₄/2 dương 29,824. Tích khoảng +4,77 meV/spin là chi phí của lớp cạnh tranh trong cấu hình chung.
38. **EX04 có C₅ khác 0 hợp lý không?** Khoảng cách hình học vẫn tồn tại và các đường ghép gián tiếp tạo tương quan. Chỉ e₅ bằng 0 đúng do đặt J₅ bằng 0 trong phép thử cắt.
39. **S(q) và J(q) khác nhau gì?** J(q) là biến đổi các hệ số Hamiltonian theo meV. S(q) là cường độ từ cấu hình có dao động nhiệt. S lớn ở q=0 cho thấy thiên FM trong hộp đang xét.
40. **Bốn vectơ có đủ lập giản đồ pha?** Chúng chỉ phân biệt một số mẫu thẳng hàng. Hài k=2 ở L12 thêm bước sóng sáu ô nhưng vẫn bỏ nhiều q, và spin cố định không mô tả đầy đủ điều biến biên độ.
41. **Vì sao Sato thấy AFM?** Pha gần hợp thức, trật tự hóa học cao có tín hiệu sáu ô. Liên kết qua Al và sai vị trí Mn ảnh hưởng tương tác. EX05 gộp mạng con và dùng một bộ J cố định, nên khác biệt có thể bắt nguồn từ mô hình vật liệu.
42. **Carbon tác động thế nào và có xác định được J không?** Javaid thêm hai C trên nền giàu Mn cho 630 xuống 610 K. Kim thấy nhiệt độ MFA giảm dù pha τ có thể bền hơn. Một nhiệt độ không xác định nhiều liên kết và mômen cục bộ, nên không gán các biến thể D cho C.
43. **Vì sao chưa dự đoán Hc?** Đảo từ phụ thuộc vi cấu trúc, tạo mầm, ghim vách và tốc độ quét trường. MC cân bằng trường 0 bỏ các cơ chế đó. Trường dị hướng từ Ku và Ms chỉ là thang nội tại.
44. **Đâu là phần tái hiện, phần mới và điều kiện đăng báo?** Đảo FM–A khi cắt lớp là kết quả Nieves. Đóng góp dự án là đáp ứng có bất định ở hai cỡ cùng phân giải từng lớp. Cần kiểm thêm cỡ, biên cửa sổ, mode chậm và khoảng trống tài liệu trước khi gửi.
