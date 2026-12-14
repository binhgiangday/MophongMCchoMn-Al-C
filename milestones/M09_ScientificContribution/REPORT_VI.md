# M09 · Độ nhạy nhiệt độ mất trật tự của τ-MnAl

**Kết luận chính.** Trên cả hai cỡ mạng, tăng độ lớn liên kết cạnh tranh J₄ làm hạ nhiệt độ đỉnh dao động từ độ. Tăng J₅ làm đỉnh dịch lên. Dữ liệu phân biệt được chiều dịch, chưa phân biệt được độ lớn hai đáp ứng hay sự thay đổi theo cỡ. Câu hỏi này có thể trả lời ngay cả khi chưa biết chính xác Tc khối.

[Quy trình tái lập](../../results/M09/README.md) · [Chứng cứ từng luận điểm](../../results/M09/tables/08_claims.csv) · [Hình và chú giải](THESIS_FIGURE_INDEX.md) · [Bảng](THESIS_TABLE_INDEX.md) · [Hướng dẫn](CODE_WALKTHROUGH_VI.md)

## 1. Mô hình và kiểm chứng

Nền EX05 là τ-MnAl L1₀ lý tưởng, a=b=2,755 Å, c=3,473 Å, một spin cổ điển 2,296 μB mỗi ô. Dùng spin đơn vị, biên tuần hoàn, trường bằng 0, không lưỡng cực. Dữ liệu Nieves 2017, Bảng I và mục III, đọc qua bộ nạp chung. J=(34,749, 20,926, 15,089, −7,456, 5,225) meV và z=(4,2,4,8,8). Chọn ku=0,248412061 meV/spin từ mục III và lưu chênh với Bảng I. Không chỉnh theo thực nghiệm. Các thử nghiệm cắt hoặc thay J thuộc nhóm D.

Đã đối chiếu mã, tệp vật liệu, các mốc M00–M08 và băm mười ZIP M04–M08. [Nhật ký](EXECUTION.log) lưu kiểm hình học, ΔH, lấy mẫu, năng lượng, đại lượng, chuỗi tương quan, chạy tiếp và tái lập đỉnh. Mã MATLAB-compatible chạy trên GNU Octave 9.4.0. Bốn trạng thái FM/A/C/G có dấu tương quan lần lượt +++++, +−+−−, −++−+, −−++−. Trên chúng và một cấu hình sau 12 sweep L6, sai khác lớn nhất của các cột so Numba là 6,19×10⁻¹² trở xuống. Ba chuỗi mỗi mã tại L4, 625 K, 2.000+5.000 sweep cho [30/41 đối chiếu đạt](../../results/M09/backend_comparison/sampling.csv), gồm năm C, m, χₘ. Chưa kết luận 11 kênh gồm mz, |mz|, mz², orient, Binder, χz, χabs, ea, e₁, ex, et. Các sai số thống kê lớn hoặc cờ chẩn đoán không phủ định phép kiểm cùng cấu hình. MATLAB thương mại chưa chạy.

**Khối lượng mới.** 185 chuỗi Numba và 3 Octave đủ chiều dài, tổng 14.388.608.000 lượt thử. [Cộng thời gian lô](../../results/M09/statistics/cost.csv) được 1.400,80 s Numba và 140,93 s Octave. Đây là tổng thời lượng đo, các tác vụ có chạy đồng thời, không tính biên dịch ban đầu, hồi quy, phân tích, đóng gói hay khoảng ngắt phiên. Ba tiền tố 94011–13 lỗi chỉ chạy 960.000 lượt, 0,60 s, tổng kể cả lỗi 14.389.568.000, chưa tính bài thử phần mềm. Sửa đoạn cuối không tròn 5.000 rồi chạy bộ độc lập 94021–23. Phân tích ban đầu cũng phát hiện trùng tên C2 và kiểu dữ liệu hỗn hợp trong bảng rộng. Đổi tên corr1…5, kiểm tập tên rời nhau, ép kiểu đúng và đọc lại chuỗi. Giữ vết lỗi trong nhật ký, có lệnh chạy đồng thời nên đầu ra có thể xen kẽ.

## 2. Đỉnh hữu hạn

Dùng 20 khối thời gian mỗi seed, kiểm mômen nền theo M05–06, jackknife và sàn biến thiên giữa seed. 1.500 lượt bootstrap hai tầng chọn lại nút, không làm trơn. ± là một SE, ngoặc vuông là khoảng lấy mẫu 95% có điều kiện trên lưới. Sai số lưới riêng, chưa tính thiên lệch cân bằng, hiệu ứng cỡ và cấu trúc Hamiltonian.

| L | Đỉnh χₘ và khoảng (K) | Nửa bước tại đỉnh (K) | Đỉnh Cv (K) |
|---|---|---|---|
| 8 | 625 [620,635] | 2,5 | 590 chưa đạt |
| 12 | 635 [615,635] | 2,5 | 615 [605,615] |
| 16 | 625 [620,630] | 2,5 | 620 [615,625] |
| 20 | 625 [625,635] | 5 | 615 ở biên thấp |

Tại L20, χₘ theo meV⁻¹ ở 615,625,635,645 K là 0,28266±0,01591, 0,40686±0,02575, 0,39160±0,01376, 0,24065±0,00573. Ba seed mới 91000–02 S5 FM tại 645 K có ESS tối thiểu 213,82 cho mômen liên quan. M08 có 448/1.500 lượt chọn biên 635 K. M09 vẫn 448 lượt tại 635 K và 1.052 tại 625 K, không chọn 645 K. Đã khép phía nóng của χₘ. Không cần thêm nút để kiểm riêng biên này. Vẫn chưa biết vị trí liên tục của đỉnh hay biên thấp Cv.

Tại 625 K L8 thử độc lập ba seed S4 mỗi đầu FM, ngẫu nhiên, A. m lần lượt 0,33575±0,00237, 0,33096±0,00244 và 0,33153±0,00206. e, m, |mz|, χₘ và mức nhận khoảng 41,9% đạt. ESS tối thiểu mz tương ứng 68,93,89 sau làm tròn, mz và Binder chưa đạt. Không ép đảo dấu hoặc nhập nhóm này vào đường nền. Không suy kết quả khởi tạo L8 cho mọi mô hình.

**Ngoại suy.** Hồi quy hằng, ν=0,63002 và ν=0,7112 cho giao trục 627,50, 627,46 và 627,30 K. Bỏ L8 cho 628,33, 614,99 và 613,36 K. RMS cả bốn cỡ khoảng 4,33 K ngay cả khi khớp thêm hệ số. Giao Qm cặp 16–20 khoảng 627,22 K [619,13,631,56], 1.491 nghiệm duy nhất trong 1.500 lượt, chỉ hai nút chung đủ điều kiện, độ tin cậy tạm thời. Hai cặp nhỏ có 1.149 và 1.042 lượt duy nhất, dưới 80%. Binder chưa có giao đủ điều kiện. [Tệp fit](../../results/M09/baseline_completion/fits.csv) giữ phần dư, độ dốc và khoảng. Chỉ kết luận vùng đỉnh hữu hạn 625–635 K, khoảng các nút được chọn ở mức 95% gộp theo miền bao là 615–635 K. Không xem miền bao là khoảng tin cậy chung của Tc.

## 3. Đáp ứng theo từng liên kết

Lưới chính gồm năm nút cách 10 K cùng độ rộng, tịnh tiến theo đặc trưng M07. Dùng S4 ba seed FM, tái dùng nút biên L8 tương thích từ M07 và lưới nền M08. Chỉ thay J₄ thành −6,7104 hoặc −8,2016, hay J₅ thành 4,7025 hoặc 5,7475 meV. Thứ tự dưới đây là 0,9 → nền → 1,1. Các đỉnh đều ở trong, đạt kiểm tra ba nút và ưu thế m² so với A²,C²,G². Đây là điều kiện so đỉnh hữu hạn, không xác nhận pha ở vô hạn.

| L, bước | Lớp | Ba đỉnh K | Sᵢ và 95% | Kịch bản ±nửa bước |
|---|---|---|---|---|
| 8, 10 | 4 | 655 → 625 → 595 | −0,480 [−0,720,−0,400] | −0,565 đến −0,397 |
| 8, 10 | 5 | 605 → 625 → 645 | +0,320 [0,240,0,560] | 0,238 đến 0,403 |
| 12, 10 | 4 | 665 → 635 → 595 | −0,551 [−0,650,−0,394] | −0,635 đến −0,469 |
| 12, 10 | 5 | 605 → 635 → 655 | +0,394 [0,244,0,488] | 0,313 đến 0,476 |
| 8, 5 | 4 | 655 → 625 → 590 | −0,520 [−0,605,−0,512] | −0,562 đến −0,478 |
| 8, 5 | 5 | 605 → 625 → 645 | +0,320 [0,240,0,480] | 0,279 đến 0,361 |

Sᵢ lấy hiệu hai đầu chia 0,2 lần đỉnh nền, chọn lại cả ba đỉnh trong mỗi lượt. Tại 600 K J5lo, seed 95021 trượt kiểm hai nửa của m nên ban đầu chưa báo S₅ lưới phụ. Thay **toàn nút** bằng S5 độc lập 96000–04, χₘ=0,07855±0,00126, ESS tối thiểu 785, đạt 10/10 kênh. Giữ cả hai bộ. Khi đổi số seed, dòng số ngẫu nhiên bootstrap của các nhóm theo sau cũng thay đổi, gây sai khác phân vị nhỏ. Cửa sổ 5 K phụ thuộc đỉnh thô, xác suất chạm đầu cửa sổ tới 39,27% với J5lo. Không coi lưới phụ là bằng chứng độc lập. Khoảng hiệu S₄(12)−S₄(8) là [−0,170,0,226], S₅ là [−0,231,0,173]. Khoảng |S₄|−|S₅| đều xấp xỉ [−0,08,0,32]. Chưa chứng minh bằng nhau hoặc khác nhau.

## 4. Tương quan, năng lượng và trật tự

Đo trực tiếp mỗi 25 sweep. Trên 62 nhóm, 307/310 kết quả C đạt, riêng EX04 L8 600 K C₂,C₄,C₅ chưa đủ. EX05 L8 FM từ 100 tới 900 K có C₁ giảm 0,925→0,194 và C₄ giảm 0,897→0,010. Tương quan gần còn đáng kể phía trên vùng đỉnh. C=1 và −1 là hoàn toàn song song và ngược chiều, gần 0 có thể do triệt tiêu.

| Lớp | Cₙ ở 625 K | eₙ (meV/spin) |
|---|---|---|
| 1 | 0,37884±0,00058 | −26,329±0,040 |
| 2 | 0,21929±0,00100 | −4,589±0,021 |
| 3 | 0,31823±0,00064 | −9,603±0,019 |
| 4 | 0,15988±0,00105 | +4,768±0,031 |
| 5 | 0,17424±0,00104 | −3,642±0,022 |

EX05 L8 FM mới ở 625 K cho C₄−C₅=−0,014363±0,000125 từ mẫu ghép cặp. Chênh nhỏ nhưng phân giải rõ. ex=−39,39457±0,06844, ea=−0,082895±0,000289, et=−39,47747±0,06847 meV/spin. e đo mỗi sweep khác nhẹ et lấy thưa. Lớp 1,2,3,5 hạ năng lượng FM, lớp 4 tăng. FM dọc lý tưởng cho (−69,498, −20,926, −30,178, +29,824, −20,900), ex=−111,678 và et=−111,926412. Sai lệch tuyệt đối lớn nhất tổng trao đổi 3,96×10⁻¹² trở xuống và H/N dưới 4,85×10⁻¹¹ meV/spin. Khép năng lượng không bảo đảm hội tụ ea, đặc biệt EX05 100–600 K.

Cùng 600 K, C₄/C₅ ở nền 0,213/0,226 giảm còn 0,137/0,155 khi tăng |J₄|, 0,163/0,176 khi giảm J₅. Tại 650 K, nền 0,115/0,131 tăng thành 0,174/0,186 khi giảm |J₄| và 0,152/0,168 khi tăng J₅. [Hiệu và SE](../../results/M09/shell_correlations/common_T.csv) dùng nhóm độc lập. Ở 300 K EX04 cho C₄=−0,657 và C₅ hình học −0,653 dù e₅=0. EX05 cho +0,676 và +0,682. Các so sánh cắt có đầu khác nhau nên xét cùng khe giải tích.

Với x,y,z là cos của từng thành phần q theo rad/ô, J(q)=2J₁(x+y)+2J₂z+4J₃xy+4J₄(x+y)z+8J₅xyz. Hàm tuyến tính theo từng biến khi giữ hai biến còn lại nên đạt cực đại ở ít nhất một đỉnh khối [−1,1]³, có thể suy biến. Trục c cho hệ số cos qz bằng Δe=A−FM=2J₂+8αJ₄+8βJ₅. Biên hai trạng thái ở α=1,40243 khi β=1 hoặc β=0,42574 khi α=1. EX05 có khe +24,004, EX04 −17,796 meV/spin. J(0), J(00π/3), J(00π) của EX05 là 223,356, 211,354, 175,348 meV. Trục dễ tương thích các trạng thái thẳng hàng.

Với J4hi L12 595 K, S(FM,A,C,G,q sáu ô) lần lượt 122,99, 3,87, 0,89, 0,32, 13,65. Hài dọc k=2 ứng với sáu ô chỉ ở L12 trong loạt này. Không dùng L8 để loại sáu ô. Hình 18 là phân loại điểm M07, chưa cho giản đồ pha, chuyển bậc một hoặc trật tự xa ở nhiệt cao.

## 5. Đối chiếu và phạm vi

ASD Nieves 40³ khoảng 660 K và số 653 K được dẫn lại khác đỉnh MC hữu hạn. M05 L8 cho phân cực 300 K 0,82294 T [0,82224,0,82370], so với 0,81 T của Javaid cho Mn100Al100. Khoảng chỉ phản ánh MC. Sato cho bằng chứng AFM sáu ô ở pha gần hợp thức. Xem [đối chiếu chín nghiên cứu](NOVELTY_MATRIX.md) và [phân tích MnAlC](../../results/M09/mnalc_discussion/README.md) về thành phần, dị hướng, mômen, phương pháp và lịch nhiệt. Dự án không tính DFT mới, không mô phỏng trực tiếp MnAlC, không gán J cho C, không suy Hc. [Đánh giá công bố](PUBLICATION_READINESS.md) và [phạm vi đồ án](THESIS_SCOPE_LIMITATIONS.md) giới hạn các tuyên bố tương ứng.
