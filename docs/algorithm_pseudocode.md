# Mã giả Monte Carlo cho τ-MnAl

Các bước dưới đây mô tả thiết kế cho chương trình MATLAB/Octave trong tương lai. Đơn vị năng lượng là meV và nhiệt độ là K. Chọn láng giềng đối xứng, một spin đơn vị trên ô và hai loại khởi tạo đối chứng cho khảo sát cân bằng.

## Khởi tạo

~~~text
đọc dữ liệu Nieves và kiểm tra định danh, trạng thái xác minh, đơn vị và J hữu hạn
kiểm tra kích thước nguyên và T > 0, số sweep và bước lấy mẫu hợp lệ
tạo N ô với tọa độ nguyên, ánh xạ sang chỉ số từ 1 đến N
tạo bảng láng giềng tuần hoàn từ độ dời và kiểm tra tính đối xứng
nếu tạo phân mạng AFM, kiểm tra kích thước chẵn trên các trục đổi dấu
đặt bộ sinh ngẫu nhiên theo seed của lần chạy
gán spin FM, A/C/G-AFM hoặc hướng ngẫu nhiên đều tùy cấu hình
tính tổng H, tổng spin S và các tổng có dấu S_A, S_C, S_G từ đầu
tạo chuỗi đo rỗng, đếm số lần thử và chấp nhận bằng 0
~~~

Chỉ yêu cầu cạnh chẵn trên trục có phân mạng đổi dấu. Với mô hình dùng bảng láng giềng duy nhất, chọn mỗi cạnh từ 3 trở lên để tránh tự nối hoặc hai độ dời nghịch đảo chập vào một chỉ số. Kiểm tra quy ước thể tích và các hệ số dị hướng theo dữ liệu.

## Thử một spin và thực hiện một sweep

~~~text
thử một spin:
    i ← chỉ số nguyên đều trong [1,N], chọn có hoàn lại
    s_old ← spin[i]
    s_new ← hướng đều trên cầu từ hai số ngẫu nhiên độc lập
    b ← tổng J[k] * spin[láng_giềng[i,k]] trên các cột k
    d ← s_new - s_old
    dE ← -dot(d,b) - ku * (s_new.z^2 - s_old.z^2)
    tăng đếm thử
    nếu dE <= 0 hoặc log(U) < -dE/(kB*T), U đều trong (0,1):
        spin[i] ← s_new
        H ← H + dE
        S ← S + d
        cập nhật S_p ← S_p + eta_p[i] * d cho p trong A,C,G
        tăng đếm chấp nhận
    nếu từ chối, giữ spin, H và các tổng

một sweep:
    lặp N phép thử tuần tự, lần sau nhìn trạng thái mới nhất
    khi đến kỳ kiểm tra, tính lại H và các tổng từ spin
    so sánh với sai số làm tròn theo N; dừng chẩn đoán nếu lệch quá ngưỡng
~~~

Lấy log cho nhánh tăng năng lượng để tránh tính trực tiếp hàm mũ rất nhỏ. Với rng và thứ tự thử giống nhau, khi dùng đo đếm để kiểm tra, tính lại H chỉ dùng cho chẩn đoán hoặc hiệu chỉnh sai số làm tròn theo lịch cố định. Nếu dùng đề xuất chỏm cầu, xây dựng cơ sở trực chuẩn quanh spin cũ và lấy $u$ đều trên $[\cos\theta_{\max},1]$.

## Cân bằng, đo và quét nhiệt

~~~text
mỗi lần chạy tại một T:
    chạy n_equil sweep, theo dõi chuỗi chẩn đoán và tỷ lệ chấp nhận
    sau n_equil, mở bộ tích lũy đo riêng
    chạy n_measure sweep
    cứ stride sweep, lưu e = H/N, m = S/N và m_p = S_p/N
    ghi chỉ số sweep, thời gian lấy mẫu và các bộ đếm
    cuối chặng, ước lượng trung bình, dao động, tự tương quan và sai số khối

quét nhiệt:
    xác định lưới T, kích thước, cutoff và lịch khởi tạo trước khi chạy
    lập danh sách seed khác nhau cho mỗi bản lặp, lưu seed và loại rng
    với mỗi kích thước, cutoff và T, chạy các bản lặp cân bằng độc lập
    nếu dùng chạy nối tiếp theo chiều gia nhiệt/làm nguội:
        lấy cấu hình cuối của T trước làm đầu vào, cân bằng lại
        dùng các chuỗi quét riêng cho mỗi bản lặp, lưu chiều quét và trạng thái kế thừa
    gộp kết quả với khoảng bất định, giữ các chuỗi và ID riêng
    tìm vùng đỉnh trên lưới thô, rồi thiết kế lưới mịn và thêm seed ở vùng đó
~~~

Tránh khởi tạo lại rng mỗi sweep hoặc mỗi spin. Các seed riêng áp dụng cho các bản lặp cấp lần chạy hoặc cấp chuỗi quét. Các điểm T kế thừa spin trong cùng chuỗi quét có thể tương quan. Khi đánh giá bất định của đỉnh giữa các nhiệt độ, giữ nguyên cụm theo chuỗi quét. Ghi chính xác thứ tự sinh số ngẫu nhiên, phiên bản chương trình và runtime khi cần tái lập.

## Checkpoint và tiếp tục

~~~text
tại ranh giới sweep theo chu kỳ:
    gói phiên bản schema và mã, dữ liệu đầu vào kèm checksum và cấu hình đầy đủ
    gói ID lần chạy, seed, loại và trạng thái đầy đủ của rng
    lưu spin, H, S và S_p, chỉ số T và sweep, pha cân bằng/đo và các bộ đếm
    lưu các mẫu cùng checkpoint hoặc lưu độ dài và ID đoạn dữ liệu đã cam kết
    ghi tệp tạm trong cùng thư mục, xác nhận đọc được rồi đổi tên ở ranh giới cam kết
    giữ checkpoint hợp lệ trước đó đến khi xác nhận phiên bản mới

khi tiếp tục:
    kiểm tra schema, ID, phiên bản mã, dữ liệu, kích thước và thông số
    khôi phục phần chuỗi đo đã cam kết, loại trừ ghi trùng theo ID và số sweep
    nạp cấu hình và kiểm tra lại H và các tổng
    khôi phục trạng thái rng trước phép thử tiếp theo
    tiếp tục tại đúng sweep kế tiếp và cùng giai đoạn
~~~

Kiểm thử bằng cách so chuỗi của một lần chạy liền mạch và một lần chạy tạm dừng trên cùng runtime và cấu hình. Kiểm tra cả khi checkpoint ở cuối giai đoạn cân bằng và giữa giai đoạn đo. Từ chối tiếp tục nếu thông số hoặc dữ liệu thay đổi. Nếu cần khởi tạo một nhánh chạy khác từ cấu hình lưu, cấp ID chạy mới. [Đặc tả MATLAB](matlab_function_specification.md)
