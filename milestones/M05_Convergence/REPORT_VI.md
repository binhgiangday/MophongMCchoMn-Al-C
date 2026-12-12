# M05 · Điều kiện hội tụ Monte Carlo của τ-MnAl

**Kết luận cho người hướng dẫn.** Trên lưới khảo sát chính, 20.000 sweep cân bằng và 50.000 sweep đo với ba seed FM độc lập đạt tiêu chí đã đặt cho m và χ_m ở L = 8, 12, 16. Cùng lịch vẫn thiếu mẫu dọc trục tại 625 K. Ở L = 8, tăng lên 40.000 + 100.000 cho cả ba trạng thái đầu giải quyết được kiểm tra này tại 625 K nhưng chưa đạt tại 300 K. Cần quyết định theo đại lượng, L và T. Chưa xác định nhiệt độ Curie giới hạn nhiệt động lực học.

[Bảng quyết định](CONVERGENCE_DECISIONS.md) · [Dữ liệu và 15 hình](../../results/M05/README.md) · [Giải thích mã](CODE_WALKTHROUGH_VI.md) · [28 câu hỏi](DEFENSE_QA.md) · [Checklist](CHECKLIST.md) · [Tái lập](../../simulations/M05_convergence/README.md)

## Mô hình và kiểm tra trước khi chạy

Chỉ dùng bộ [Nieves và cộng sự, Phys. Rev. B 96, 224411 (2017)](https://doi.org/10.1103/PhysRevB.96.224411) đã xác minh trong M00. Tham số công bố gồm a = b = 2,755 Å, c = 3,473 Å, mômen 2,296 μB và J₁…J₅ = (34,749, 20,926, 15,089, −7,456, 5,225) meV với số láng giềng (4, 2, 4, 8, 8). Chọn giá trị mục III đã chuẩn hóa thành kᵤ = 0,248412061 meV/spin và dùng kB = 0,08617333262 meV/K. Không thay đổi dữ liệu dị hướng gốc hoặc điều chỉnh J theo nhiệt độ đã công bố.

$$H=-\tfrac12\sum_{ij} J_{ij}\mathbf{s}_i\cdot\mathbf{s}_j-k_u\sum_i s_{iz}^2.$$

Mỗi ô chứa một spin cổ điển đơn vị. Mạng L³ tuần hoàn, không trường ngoài và không tương tác lưỡng cực. Giữ nguyên Metropolis chọn vị trí có hoàn lại, cập nhật tuần tự, float64. Không lật spin tập thể. Chỉ chia các chuỗi độc lập cho hai tiến trình.

M00–M04 đều vượt qua kiểm thử hồi quy. Đã kiểm tra lại hình học, ΔE, 216 quyết định phát lại, chuẩn hóa, 14 so sánh thống kê nhân tạo, khôi phục đúng từng bit, từ chối sai cấu hình và hỏng tệp. Mã vật liệu, MATLAB và Python trùng bản đã kiểm định. Truy cập được ba ZIP M04 và đã xác minh 740 cặp tệp. Dùng lại 21 chuỗi L = 6 ở 550–700 K làm mốc so sánh. Không cộng những chuỗi này vào chi phí mới.

Một thử nghiệm tổng hợp trong quá trình phát triển M05 phát hiện đảo vị trí hai cột χ_z và χ_abs. Đã sửa bằng cách chọn theo tên, thử lại với công thức M04 rồi mới tính các bảng chính thức. Không ảnh hưởng phép lấy mẫu. [Nhật ký](EXECUTION.log) ghi cả phát hiện và kết quả kiểm tra.

## Cân bằng và độ dài đo

[Quy tắc](../../simulations/M05_convergence/protocol.md) được commit trước chiến dịch. Ba seed độc lập cho mỗi nhóm. Tại L = 8 thử FM z, ngẫu nhiên và A-AFM z ở 300, 625 và 900 K. Các điểm quét chính dùng FM z khởi tạo độc lập. Mỗi sweep ghi một mẫu. S1–S5 tương ứng 2+5, 5+10, 10+20, 20+50 và 40+100 nghìn sweep. S1–S3 ở vùng đỉnh được đánh giá bằng cửa sổ ngắn hơn của cùng chuỗi. S5 ở 625 K dùng seed mới và được báo cáo riêng.

Ở 625 K và L = 8, nhóm FM S4 có m = 0,33292 ± 0,00223. Giữ 50.000 mẫu đo và đổi phần bỏ đầu từ 2.000 lên 20.000 làm m thay đổi 0,00068. Giữ phần bỏ đầu 20.000, các phần đo 5.000, 10.000, 20.000 và 50.000 cho ESS nhỏ nhất của m lần lượt 37, 74, 146 và 387. Tương ứng có 0, 2, 3, 3 chuỗi vượt qua kiểm tra nội chuỗi trên ba seed. Các cửa sổ chồng nhau nên chỉ cho biết độ nhạy. Tại 900 K, S3 cho ESS của m ít nhất khoảng 1.953 trong nhóm FM.

Tại 300 K, ngay cả S5 vẫn chỉ cho ESS của z khoảng 5–28 trên chín chuỗi. Mỗi chuỗi có 0–3 lần đổi dấu giữa những mẫu có |z|/m > 0,5. Trung bình z từ −0,644 đến +0,652, trong khi m chỉ từ 0,8102 đến 0,8120. Đảo dấu toàn hệ bảo toàn năng lượng. Tuy nhiên, ESS của |z| cũng chỉ xấp xỉ 13–28 và trung bình |z|/m dao động từ 0,592 đến 0,808. Như vậy mẫu góc vẫn thiếu ngay cả sau khi bỏ dấu. **INCONCLUSIVE** cho χ_z và Binder ở 300 K. Với τ quan sát lớn nhất khoảng 10.216 sweep, 200.000 mẫu của S6 có thể chỉ cho ESS khoảng 10 nếu τ giữ nguyên. Vì vậy không chạy S6 đồng loạt.

## Phương pháp ước lượng

Dùng e = H/N, m là độ lớn trung bình vectơ spin trong từng cấu hình, z là hình chiếu có dấu. Đại lượng χ_X = N Var(X)/(kBT) tính bằng meV⁻¹. Đáp ứng cân bằng theo trường năng lượng liên hợp dọc trục cần X = z và đủ mẫu cả hai miền. Dùng X = m hoặc |z| để theo dõi dao động biên độ. Cᵥ = N Var(e)/(kBT²), đơn vị meV/spin/K. Binder bằng 1 − ⟨z⁴⟩/(3⟨z²⟩²).

Ước tính τ bằng tổng cặp ACF dương đầu tiên, ESS = n/(2τ). Kiểm tra từng mômen trước khi dùng trong hàm phi tuyến. Mỗi seed chia 20 khối theo thời gian, so với 40 khối và khảo sát thêm bốn bề rộng. Kiểm tra ESS ≥ 100, bề rộng ≥ 5τ, độ ổn định trung bình chạy, hai nửa, các seed và trạng thái đầu, cùng dung sai thực dụng. Xem [bảng quyết định](CONVERGENCE_DECISIONS.md) để biết từng ngưỡng.

Dấu ± là một SE, lấy giá trị lớn hơn giữa jackknife bỏ khối giữ trọng số seed bằng nhau và SE giữa các seed. Bootstrap 1.500 lần với seed 5052026, lấy lại seed rồi lấy lại nguyên khối trong từng seed. Giữ các mômen cùng nhau và tính lại cực đại mỗi lần. Khoảng 2,5–97,5% có điều kiện theo lưới. Với ba seed, bootstrap hai tầng có thể bảo thủ do tính lặp nhiễu trong chuỗi, trong khi tương quan chưa giải quyết có thể làm SE quá nhỏ.

## Kích thước và bước nhiệt

Các giá trị dưới đây dùng nhóm FM trên lưới chính. S5 tại 625 K là đối chứng độc lập. Các khoảng trong ngoặc là phân vị bootstrap 95% của vị trí nút cực đại trên toàn bộ lưới khả dụng. Bước nhiệt ghi riêng tại đỉnh. L = 6 dùng Numba M04 với thời lượng ngắn hơn.

| L | m ở 625 K | χ_m ở cực đại (meV⁻¹) | T* theo χ_m (K) | Bước tại đỉnh (K) |
|---:|---:|---:|---:|---:|
| 6 | 0,37832 ± 0,00463 | 0,04367 ± 0,00242 | 625 [625, 650] | 25 |
| 8 | 0,33292 ± 0,00223 | 0,07515 ± 0,00227 | 625 [620, 640] | 5 |
| 12 | 0,27251 ± 0,00286 | 0,16360 ± 0,00820 | 635 [615, 635] | 5 |
| 16 | 0,23192 ± 0,00362 | 0,29570 ± 0,03367 | 625 [625, 635] | 10 |

Ở 625 K, e tăng từ −39,386 lên −37,694 meV/spin khi L tăng từ 8 lên 16. Các biên độ A/C/G giảm từ 0,0694/0,0379/0,0237 xuống 0,0252/0,0136/0,0084. Chưa có bằng chứng trật tự AFM vĩ mô. ESS nhỏ nhất của m ở cùng nhiệt độ giảm từ 387 qua 157 xuống 122. Tăng kích thước làm giảm số mẫu độc lập với cùng số sweep ở đây.

Lưới thưa 575, 600, 625, 650, 675 K chọn 625 K cho cả ba L mới. Lưới đều 10 K cục bộ lần lượt bao phủ 575–655, 605–645 và 615–635 K. Lưới đều 5 K bao phủ 585–655 K với L = 8 và 600–650 K với L = 12. Chỉ sử dụng các đoạn liên tiếp đúng bước sau khi kiểm tra lại nhãn lưới. Không có lưới 10 K cho L = 6. Các lưới chia sẻ dữ liệu, độ rộng miền khác nhau. Ở L = 12, χ_m(625 K) = 0,16148 ± 0,00614 rất gần χ_m(635 K). Độ dịch 10 K khi tinh lưới chưa phân giải được một xu hướng theo L. Không nội suy thêm hoặc chạy 2 K khi biến thiên lấy mẫu còn lớn.

![Ứng viên hữu hạn và khoảng bootstrap](../../results/M05/figures/fig13.png)

* Cᵥ trên lưới gộp có cực đại tại 575 [550, 600] K ở L = 6, 615 [605, 615] K ở L = 12 và 615 [600, 625] K ở L = 16. Ứng viên 590 [585, 610] K ở L = 8 **chưa đủ tin cậy** vì điểm kề 585 K có tỷ số SE của e là 0,591 tại seed 50302, dưới mức 0,60. Không đổi ngưỡng sau khi xem kết quả.
* Độ dốc giảm m lớn nhất tính bằng sai phân hai điểm liền kề ở L = 8, 12, 16 có trung điểm 617,5 [587,5, 642,5], 612,5 [602,5, 642,5] và 620 [607,5, 630] K. Đây là chỉ báo nhiễu, phụ thuộc khoảng cách hai điểm. L = 6 chưa đủ bằng chứng.
* χ_abs lớn nhất ở biên thấp của các lưới gộp. Không suy ra cực đại bên trong. Chưa đủ mômen trục đáng tin cậy trên hai phía để xác định giao Binder. Mọi nút và cờ vẫn nằm trong [bảng](../../results/M05/temperature_step/peaks.csv).

Ở L = 8, 625 K, S5 cho m = 0,33061 ± 0,00166 và χ_m = 0,07438 ± 0,00158 từ FM, phù hợp với S4 trong dung sai. Cả ba nhóm trạng thái đầu S5 đạt kiểm tra cho 17 đại lượng mỗi nhóm, với ESS của z trên chín chuỗi từ 141 đến 253. Kết quả này chỉ áp dụng cho điều kiện đã thử.

## Đối chứng của bộ giải tham chiếu

Chạy trực tiếp các tệp MATLAB bằng GNU Octave 9.4.0, kernel batch. MATLAB thương mại **NOT RUN** do không có chương trình. Dùng L = 4, S1, ba seed riêng mỗi bộ giải mỗi T. Sai số là một SE.

| T (K) | m Octave | m Numba | χ_m Octave | χ_m Numba |
|---:|---:|---:|---:|---:|
| 625 | 0,47326 ± 0,00515 | 0,46614 ± 0,00507 | 0,01797 ± 0,00087 | 0,01860 ± 0,00107 |
| 900 | 0,25639 ± 0,00211 | 0,25160 ± 0,00199 | 0,00805 ± 0,00020 | 0,00807 ± 0,00017 |

Độ lệch chuẩn hóa của m là 0,99 và 1,65. Cả e, m, Cᵥ và χ_m đều đạt đối chiếu ở hai nhiệt độ. Trong 34 đối chiếu có 26 PASS và 8 INCONCLUSIVE, đều liên quan đến hướng ở 625 K. Không suy ra tương đương thống kê từ việc các khoảng chồng nhau.

## Ngân sách và lưu trữ

156 chuỗi mới hoàn tất, không có chuỗi vật lý lỗi hay dở dang, tổng 14.215.296.000 lần thử. Đoạn đo tốc độ ban đầu 2,56 triệu lượt tiếp tục với cùng seed 50000 và chỉ tính một lần. Mỗi lô dưới 2 tỷ lượt.

| Bộ giải | L | Chuỗi | Lượt thử | Tổng thời gian lô (s) |
|---|---:|---:|---:|---:|
| Numba | 4 | 6 | 2.688.000 | 0,28 |
| Numba | 8 | 84 | 3.471.360.000 | 213,15 |
| Numba | 12 | 39 | 4.717.440.000 | 324,21 |
| Numba | 16 | 21 | 6.021.120.000 | 473,07 |
| GNU Octave | 4 | 6 | 2.688.000 | 155,72 |

Numba dùng 1.010,71 s theo đồng hồ lô cộng 19,09 s biên dịch riêng. Tốc độ gộp ở L = 8, 12, 16 xấp xỉ 16,29, 14,55 và 12,73 triệu lượt/s. Tổng giây công việc của các tiến trình gồm khởi tạo 0,41, lấy mẫu 1.872,86, ghi NPZ 50,11, kiểm tra và chi phí điểm lưu khác 7,58, phân tích nhanh 1,96. Octave dùng 0,073 s khởi tạo, 155,11 s lấy mẫu và 0,35 s ghi quỹ đạo. Hai bộ giải có thời gian chạy chồng nhau. Không cộng các số trên để suy ra thời gian thực toàn dự án. [Bảng thời gian](../../results/M05/statistics/times.csv) và [nhật ký](EXECUTION.log) tách các lần chạy và phân tích sau mô phỏng.

Bốn ZIP ngoài Git theo L có [mã SHA-256](../../results/M05/SHA256SUMS) và [danh mục 4.494 tệp](../../results/M05/statistics/manifest.csv). Đã kiểm tra từng tệp, hai pha, seed, khối thời gian và tính lại các bảng từ dữ liệu trong Git. Hình và bảng dùng Numba ngoại trừ đối chiếu ghi rõ GNU Octave.

## Khuyến nghị cho M06

Ưu tiên 605–645 K, tập trung 615–635 K, giữ hai sườn rộng hơn cho Cᵥ. Tăng số seed và kiểm tra thêm trạng thái đầu tại L = 12, 16. Bắt đầu bằng S4 tại L = 8 và thử S5 gần đỉnh ở các mạng lớn trước khi giảm bước nhiệt tiếp. [Bảng lịch theo đại lượng](../../results/M05/finite_size/M06_candidates.csv) chỉ là dự toán cần xác nhận. Hai CPU được ưu tiên cho độ dài đo, ba cỡ mạng mới và bước nhiệt. L ≥ 20 chưa chạy. Sai số mô hình, ảnh hưởng bỏ đầu, độ phân giải và kích thước hữu hạn không nằm trong các khoảng lấy mẫu. Không thực hiện DFT, MnAlC, ngoại suy hay M06.
