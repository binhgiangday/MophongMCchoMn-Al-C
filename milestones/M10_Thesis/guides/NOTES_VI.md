# Kịch bản bảo vệ dự kiến 16 phút 40 giây

Mỗi trang dự kiến 50 giây, bao gồm thời gian chỉ đồ thị và giải thích câu chuyển. Đây là kế hoạch, chưa bấm giờ diễn tập. Mã hình dưới đây khớp cột id trong FIGURE_SOURCE_INDEX.csv. Trích dẫn đầy đủ ở cuối đồ án.

## 1. Trật tự từ và tương tác trao đổi trong pha τ-MnAl

Em xin trình bày kết quả mô phỏng của pha nền. Câu hỏi trung tâm là vì sao một tương tác phản sắt từ vẫn có thể đi cùng trật tự sắt từ và điều gì xảy ra khi thay đổi mức cạnh tranh này. Em tách rõ kết quả tính trực tiếp và phần đối chiếu tài liệu.

Nguyễn Hữu Bình Giang    /    Kỹ thuật vật liệu    /    Đại học Bách khoa Hà Nội

## 2. Vì sao mô phỏng pha nền τ-MnAl?

Nam châm không đất hiếm cần cả pha có tính từ phù hợp và vi cấu trúc chống đảo từ. Dữ liệu trao đổi phải có thông tin vị trí, bội và quy ước năng lượng. Nếu gán một thay đổi bất kỳ của J cho carbon thì không còn cơ sở để kiểm tra kết quả.

Nieves và cộng sự (2017)    /    Javaid và cộng sự (2025)

## 3. Chuyển pha từ và chuyển cấu trúc xảy ra ở hai thang nhiệt

Em chỉ hai nhánh nung và làm nguội để giải thích tại sao cần đọc điều kiện đo. Mốc Curie–Weiss 610 K khi làm nguội lại đến từ phép phân tích khác. Mô phỏng mạng cố định không mô tả biến đổi giữa các pha tinh thể.

Pasko và cộng sự, Hình 4    /    M08, số hóa có sai số   ·   Hình 809

## 4. Năm lớp trao đổi tạo 26 hướng láng giềng

Mạng cơ sở có hai cạnh 2,755 và cạnh dọc 3,473 angstrom. Mômen hiệu dụng 2,296 magneton Bohr dùng để đổi đơn vị. Năng lượng tổng có hệ số một nửa vì danh sách có hai hướng, còn năng lượng thay đổi tại một nút thì mất hệ số này.

Nieves và cộng sự (2017), Bảng I và mục III    /    M00

## 5. Một lượt Metropolis gồm N lần thử có hoàn lại

Em lấy cos góc cực đều để không dồn điểm về hai cực. Sau khi nhận, bộ giải cập nhật ngay spin, năng lượng và các tổng. Chỉ các lượt sau cân bằng mới đi vào chuỗi đo. Một lượt không có số giây vật lý tương ứng.

Metropolis và cộng sự (1953)    /    matlab/metropolis_sweep.m

## 6. Hai bộ giải cần hai phép đối chứng

Hình minh họa cách so sánh ở M05. Số kênh em báo cáo lấy riêng từ M09. Khi áp cùng phép thử thì kiểm từng quyết định. Khi lấy mẫu độc lập phải so trong bất định. Mã MATLAB chạy bằng Octave, còn Numba phục vụ tính quy mô lớn. MATLAB thương mại chưa chạy.

Hình đối chiếu M05    /    Số kênh từ M09, backend_comparison/sampling.csv   ·   Hình 515

## 7. Hướng từ hóa có thể thư giãn chậm

Hai cấu hình đảo dấu toàn bộ có cùng năng lượng nhưng thành phần z trái dấu. Vì vậy năng lượng ổn định chưa bảo đảm phân bố hướng đã ổn định. Em so trạng thái đầu, độ trôi, tự tương quan và số mẫu hiệu dụng trước khi dùng từng kênh.

M09    /    statistics/starts.csv   ·   Hình 19

## 8. Độ lớn từ độ giảm khi tăng nhiệt độ

Em tính trung bình trên spin trước, lấy chuẩn rồi mới trung bình theo thời gian. Hệ hữu hạn vẫn còn phần dư do dao động ở nhiệt độ cao. So trực tiếp với từ độ bão hòa đo có trường đòi hỏi xét cả điều kiện đo.

M09    /    baseline_completion/grid.csv   ·   Hình 01

## 9. Sườn nóng giúp xác định đỉnh ở L = 20

Tại 635 K giá trị còn khoảng 0,392. Điểm 645 K bổ sung sườn nóng để không chọn đỉnh chỉ vì hết miền quét. Đại lượng ở đây dùng phương sai chuẩn vectơ. Cột chiAbs trong mã MATLAB dùng trị tuyệt đối thành phần z.

M09    /    baseline_completion/grid.csv   ·   Hình 03

## 10. Các đỉnh hữu hạn nằm trong vùng 625–635 K

Em đọc từng cực đại theo nút. Mỗi lần lấy mẫu lại theo khối đều chọn lại nút nên phân bố có thể rời rạc và lệch. Các khoảng còn phụ thuộc lưới và cửa sổ đã tính. Dãy nhiệt độ không biến thiên đơn điệu theo kích thước.

M09    /    tables/03_peaks.csv   ·   Hình 04

## 11. Ngoại suy thay đổi khi bỏ mạng nhỏ nhất

Ngoại suy giả định đã vào miền tiệm cận. Dị hướng hữu hạn có thể gây chuyển tiếp giữa các chế độ. Giao Binder còn phụ thuộc lấy mẫu theo trục. Em giữ các phép khớp ở mức thăm dò và chưa chọn lớp phổ quát.

M09    /    baseline_completion/fits.csv   ·   Hình 05

## 12. Lớp thứ năm đảo thứ tự năng lượng FM và A

Hai ứng viên thẳng hàng dọc z có cùng dị hướng. Chỉ các lớp nối hai mặt khác dấu làm thay đổi hiệu năng lượng. Em cộng hai lần J2 và tám lần mỗi J4, J5. Đây là tái hiện cạnh tranh đã có trong công trình Nieves.

M07 và M09    /    magnetic_order/gaps.csv   ·   Hình 17

## 13. Trật tự hữu hạn phản ánh cạnh tranh giữa các lớp

Hình cho thấy việc bỏ năng lượng của một lớp vẫn cho phép đo tương quan ở khoảng cách đó. Tương quan phụ thuộc tất cả các lớp còn lại. Không gán mọi khác biệt của EX04 cho một trạng thái cân bằng đã xác định.

M09    /    tables/05_correlations.csv   ·   Hình 14

## 14. Hai lớp tác động ngược chiều lên đỉnh

Em nhân từng J với 0,9 và 1,1, lấy hiệu hai đỉnh chia 0,2 lần đỉnh gốc. Đáp ứng lớp 4 là âm 0,480 và âm 0,551. Lớp 5 là dương 0,320 và dương 0,394. Chưa đủ chứng cứ xếp hạng độ lớn hay suy ra phụ thuộc kích thước.

M09    /    exchange_sensitivity/response.csv    /    Lưới 10 K   ·   Hình 10

## 15. Lớp 4 vẫn có tương quan dương

J âm ưu tiên hai spin phản song song nếu đứng riêng. Trong mạng, một spin đồng thời thuộc nhiều liên kết. Môi trường tổng thể giữ tích vô hướng trung bình dương. Đây là lý do phải đo trực tiếp tương quan thay vì suy từ dấu J.

M09    /    shell_correlations/diagnostics.csv   ·   Hình 11

## 16. Lớp 4 làm tăng năng lượng trung bình

Nhân C4 với âm một nửa bội phối trí và J4 cho hệ số dương 29,824 meV. Tổng năm lớp cộng dị hướng phải khớp năng lượng trên cùng cấu hình. Phép cộng khép kín kiểm công thức, chưa kiểm thời gian lấy mẫu.

M09    /    shell_energies/diagnostics.csv   ·   Hình 12

## 17. Bốn vectơ sóng chỉ nhận diện một số kiểu trật tự

Phổ trao đổi là thuộc tính của Hamiltonian. Phổ cấu trúc dùng cấu hình spin được lấy mẫu. Trên mẫu gần hợp thức có trật tự hóa học cao, neutron cho thấy bức tranh phức tạp hơn. Em không dùng bốn kênh để kết luận giản đồ pha đầy đủ.

M09    /    magnetic_order/structure.csv    /    Sato và cộng sự (2020)   ·   Hình 16

## 18. So sánh cần giữ đúng thành phần và phương pháp

Khi thêm carbon, độ bền pha và nhiệt độ trật tự từ có thể thay đổi theo các hướng khác nhau. Dữ liệu này chỉ hỗ trợ thảo luận về xu hướng. Không có phép quy đổi hợp lệ từ phần trăm thay đổi J4, J5 sang nồng độ C.

Javaid và cộng sự (2025), Bảng 1    /    M09, tables/07_literature.csv   ·   Hình 20

## 19. Điều kiện để mở rộng sang Mn–Al–C

Nếu mở rộng, em sẽ kiểm tra trường hợp pha nền trước rồi thay đổi có kiểm soát thành phần và khuyết tật. Đường trễ cần lịch sử trường, hình dạng và cơ chế chuyển miền. Các chuỗi trường bằng không của đồ án chưa trả lời câu hỏi đó.

Phạm vi mô hình    /    Chương 1 và chương 5

## 20. Kết quả vững nhất là chiều dịch chuyển của đỉnh

Em xin kết luận ở hai mức. Về số học, chương trình vượt qua các kiểm tra trực tiếp trong phạm vi đã nêu. Về vật lý, vùng đỉnh hữu hạn và tương quan theo lớp cho thấy cơ chế cạnh tranh. Ưu tiên tiếp theo là mở rộng cửa sổ nhiệt và kiểm tra các hướng thư giãn chậm. Em xin cảm ơn hội đồng.

Nguyễn Hữu Bình Giang    /    Kỹ thuật vật liệu
