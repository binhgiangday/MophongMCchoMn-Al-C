# M08 · Hồ sơ kiểm chứng

Đọc [danh sách tệp và SHA-256](../../results/M08/literature_verification/sources.csv) cùng [bảng từng giá trị](../../data/reference_values.csv), [sổ tra cứu](../../results/M08/literature_verification/search.csv) và [ma trận điều kiện](../../results/M08/exchange_dataset_qualification/gates.csv). Kiểm ngày 13/12/2026. Các bí danh số chỉ là tên tạm khi xử lý bản người nghiên cứu cung cấp trên Drive. Đã xem 13 toàn văn và một phụ lục. Riêng Koch chỉ xem siêu dữ liệu và tóm tắt Crossref. Trang là số in nếu có. Với SI Word dùng thứ tự trang lưu trong bản cung cấp và tên bảng, hình vì dàn lại có thể đổi trang. Không đưa tài liệu gốc lên Git.

## Đọc bài theo từng lớp

1. Ghép tiêu đề, tác giả, DOI hoặc PII rồi đối chiếu bản bài báo và tệp bổ sung. Với một bản thảo được chấp nhận, tra theo số bảng trước khi dùng số trang của bản xuất bản.
2. Đọc chú thích bảng, tiêu đề cột và dấu ngoặc. Ví dụ 1,02 (0,81) T của Javaid là hai nhiệt độ. Không diễn giải 0,81 thành độ lệch chuẩn.
3. Trở lại phần phương pháp. Đánh dấu VSM, XRD, DFT, MC, ASD hoặc mô hình trường trung bình. Ghi mẫu, trường, lịch nhiệt, đơn vị gốc và độ tin cậy riêng cho từng phép đo.
4. Giữ A cho con số viết rõ, kể cả kết quả tính của tác giả. B dành cho đọc hình, C cho phép suy ra của dự án, D cho can thiệp giả định M07. Trạng thái kiểm chứng độc lập với bốn loại này. Ghi NA khi thiếu. Bảng M00 cũ được bảo tồn trong data/literature.
5. Chỉ chuyển số từ nguồn sang đầu vào sau khi đủ cả mười điều kiện vật lý. Đối chiếu ba nhãn thành phần, dấu âm, trục và các số thập phân một lượt nữa.

## MnAl và ba nguồn thực nghiệm khác nhau

- [Nieves et al.](https://doi.org/10.1103/PhysRevB.96.224411), PRB 96, 224411 (2017). II.A trang 2 ghi 1,02 T và 1,51 MJ/m³. Bảng I trang 3 cho a=b=2,755 Å, c=3,473 Å, mômen Mn 2,352 và Al −0,056 μB, hiệu dụng 2,296 μB. Năm cặp (z,J/meV) là (4 · 34,749), (2 · 20,926), (4 · 15,089), (8 · −7,456), (8 · 5,225) với dấu chấm giữa phân cách z và J. Đối chiếu trực tiếp với bảng chuẩn M00. Bảng ghi 39 và mục III trang 5 ghi 39,8 theo đơn vị 10⁻²⁴ J mỗi nguyên tử. Duy trì lựa chọn thứ hai, 0,248412 meV/spin. Phương trình (3) và mục III mô tả mô hình. ASD 40³ cho 660 K. Hình 8 trang 6 biểu diễn M(T)/M(0) của Mn50Al50 ở 0 T và hai mẫu thực nghiệm khác. Phần hình nhỏ về số lớp tương tác không thuộc đường M(T). Trật tự phản sắt từ giữa mặt khi cắt ở lớp 4 đã có trong bài.
- 653 K trong mục III dẫn [Koch et al. (1960), 31, S75](https://doi.org/10.1063/1.1984610), tài liệu [2]. Crossref mô tả gần Mn1.11Al0.89 cho pha τ. Tóm tắt không có số 653. Trang và PDF của AIP trả 403, chưa tìm thấy bản đầy đủ trong nguồn đã tra. Mẫu cụ thể, chế tạo, tỉ lệ pha, trường, quy trình nhiệt và cách chuẩn hóa cho phép đo này đều NA. Không gán nhiệt độ ấy cho một trong hai đường thực nghiệm Hình 8.
- Đường tròn xanh [34] được ghi Mn55Al45, 0,8 T. [Kuo et al.](https://doi.org/10.1016/0304-8853(92)90053-Q), tr. 183–185, Hình 3, mẫu đúc bằng nóng chảy cảm ứng trong Ar, xử lý 1373 K một giờ, tôi dầu, ủ 800 K 30 phút và tôi dầu. VSM và máy đo B–H, M lấy tại 0,8 T từ các đường theo trường trong khoảng 4–1000 K. Mốc gần 635 K. Tốc độ khoảng 5 K/phút nêu cho điện trở, chưa xác nhận cho M. Tỉ số dùng ở đây là cách trình bày lại của Nieves.
- Tam giác xanh lá [35] ghi Mn53.5Al46.5, 0 T theo Nieves. [Pareti et al.](https://doi.org/10.1063/1.336723), tr. 3825, 3827, phần II và Hình 7, dùng phần trăm khối lượng, nền Mn70,5Al29,5 và đường với hàm lượng C 0 hoặc 0,5. Mẫu đa tinh thể nấu hồ quang, 1100 °C trong Ar 24 giờ rồi tôi, dãy xử lý 350/450/580 °C trong 5–60 phút. VSM PAR và phép đo xung, σs theo emu/g. Không suy ra máy đo ở trường bằng không chỉ từ nhãn đường thứ cấp. Không tự chọn một lịch ủ hay chuẩn hóa lại σs.

## Nguồn tính cho MnAlC

[Javaid, Mishra, Park & Lee, JMMM 621, 172921 (2025)](https://doi.org/10.1016/j.jmmm.2025.172921). Đối chiếu đủ 21 ô thuộc tính Bảng 1 tr. 3 với đề bài, kể cả giá trị trong ngoặc tại 300 K. Mục 2–3 tr. 2–3 dùng VASP 5.4.4 GGA-PBE, tối ưu ô tứ phương a=2,750 Å, c=3,474 Å, nhân 5×5×4. Từ độ gốc từ DFT, Ku từ chênh năng lượng có spin–quỹ đạo theo trục c dễ và a khó. OpenMX 3.9 và TB2J 0.7.6 cho trao đổi, VAMPIRE 6.0 chạy MC cho Tc và M(T). Ku(T) dùng Callen–Callen n≈3. Tích năng lượng là ước tính với hệ số 0,7 nhân từ độ, xem phần thảo luận tr. 3. Giữ giá trị in với độ làm tròn gốc. Hình 2 chỉ vẽ hai hệ không C. Hình 1 là sơ đồ.

Bốn Mn thay Al được bố trí xa nhau. C xen kẽ trong lớp Mn gần Mn sai vị trí, khoảng 1,87 Å và có dịch chuyển khỏi mặt phẳng. Phụ lục Bảng S1 định nghĩa Mn(N) bình thường 2,37, Mn(Anti) trên vị trí Al −3,01, Mn(C) gần C nhất −2,02 μB. Hình S1 và thảo luận liên hệ trường hợp sau với Mn sai vị trí gần C. Không tự gán mọi Mn gần C cùng một số. [Hình S2 đã số hóa](../../data/digitized/javaid_S2.csv). Xem [đánh giá tính khả thi](MNALC_FEASIBILITY.md) về dấu và hệ số.

[Sumin Kim et al., J. Alloys Compd. 919, 165773 (2022)](https://doi.org/10.1016/j.jallcom.2022.165773), “Composition and Property Optimization of Rare-Earth-Free Mn-Al-C Magnet by Phase Stability and Magnetic Behavior Analysis”. Đối chiếu PII S0925838822021648 và tiêu đề trên bản thảo với Crossref. Khớp đủ 15 giá trị Bảng 3 tr. 20. Phương pháp tr. 5–7 dùng DFT và trường trung bình, phương trình (2) cho 2γJ₀/(3kB), phương trình (3) dùng Brillouin và (4) mô tả dị hướng theo nhiệt độ. Không gán 685 K là kết quả MC.

## Các bảng trao đổi khác

| Tài liệu đã xem | Thông tin dùng được | Lý do giữ ngoài đầu vào |
|---|---|---|
| [Edström 2014](https://doi.org/10.1103/PhysRevB.90.014402) tr. 2–3 | Bảng I, Hình 4. 670 K MC cho Mn1.14Al0.86. Ô Tc cho MnAl lý tưởng để trống | Chưa có danh sách đầy đủ với ánh xạ phân mạng và quy ước chuyển |
| [Anand 2014](https://doi.org/10.1016/j.jallcom.2014.01.251) tr. 235–236 | Mục 3.3, Bảng 1. Ghi riêng cả J_R và Jᴴ_R cùng bội, vectơ, khoảng cách cho bảy hàng | J_R = Jᴴ_R S Sⱼ. Ví dụ hàng đầu 4,423 và −0,612 meV. Phải hiểu khai triển biến thiên năng lượng quanh FM, chiều spin và vị trí chiếm chỗ. Thiếu ánh xạ mẫu, ngưỡng cắt xác nhận và dị hướng nhất quán |
| [Adhikary 2025](https://doi.org/10.1007/s00339-025-08777-4) tr. 3, 9 | Phương trình (1) có −½ cho tổng có hướng, Hình 4 | Đồ thị thiếu ánh xạ cặp đã xác minh. Không dùng hệ chứa Fe |
| [Choi 2023](https://doi.org/10.1016/j.jmmm.2023.171513) tr. 7, 14 bản thảo | Bảng IV, J₀=4,88 mRy, 685 K MFA, các số phối trí 4/2/4 | Tổng có trọng số không cho nghiệm duy nhất cho từng J |

## Mẫu thực nghiệm có C

Xem [điều kiện từng mẫu](../../data/experimental/samples.csv). [Pasko et al., EPJ Web Conf. 40, 06008](https://doi.org/10.1051/epjconf/20134006008) dài bốn trang, kết thúc ở Hình 5. Không có Hình 6 trong bản đã kiểm tra. Bảng 1 phân biệt AQ và HT. Hình 3 đo theo trường sau ủ lò. Hình 4 theo nhiệt độ xuất phát ở AQ. Phần phóng to cho chuyển cấu trúc gần 786 K. Hình 5 dựa trên nhánh nguội, hai giao trục của J² và 1/J. Tr. 4 xác nhận lực kháng từ 0,23 T tại 100 K và 0,19 T tại 300 K cho Mn54Al44C2. Giá trị 0,23 T ở nhiệt độ phòng được bàn tại tr. 3 cho mẫu Mn49Al49C2 khác.

Đối chiếu [Crew](https://doi.org/10.1016/S0956-716X(99)80057-0), [Kohmoto](https://doi.org/10.1088/1742-6596/266/1/012016) và [Jian](https://doi.org/10.1016/j.jallcom.2014.10.138). Phân biệt từ dư, từ độ trong trường hữu hạn và từ độ bão hòa ngoại suy. Kết quả này phụ thuộc xử lý và hình học mẫu. Không ghép các bột nghiền thành dãy chỉ thay đổi C.
