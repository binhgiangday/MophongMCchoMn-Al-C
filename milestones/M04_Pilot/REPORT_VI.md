# M04 · Tăng tốc và khảo sát thăm dò τ-MnAl

**Ưu tiên khảo sát 575–650 K trong M05.** Trên lưới cách nhau 25 K, cực đại dao động độ lớn từ độ của L = 8 nằm ở 600 K trong đợt quét đầu và ở 625 K trong ba điểm chạy dài hơn. Chênh lệch một bước lưới cho thấy độ nhạy với lấy mẫu. M04 chưa xác định nhiệt độ Curie hay chứng minh hội tụ.

[Kiểm định](BACKEND_VALIDATION.md) · [13 hình và dữ liệu](../../results/M04/README.md) · [Giải thích mã](CODE_WALKTHROUGH_VI.md) · [Nhật ký](EXECUTION.log) · [Hỏi đáp](DEFENSE_QA.md)

## 1. Đầu vào và quyết định chọn bộ giải

Chỉ dùng [Nieves và cộng sự, Phys. Rev. B 96, 224411 (2017)](https://doi.org/10.1103/PhysRevB.96.224411), bộ dữ liệu M00 đã xác minh. Các giá trị công bố (A) gồm a = b = 2,755 Å, c = 3,473 Å, mômen hiệu dụng 2,296 μB, J₁…J₅ = (34,749, 20,926, 15,089, −7,456, 5,225) meV. Số láng giềng từng lớp là 4, 2, 4, 8, 8. Giữ lựa chọn dị hướng mục III trong JSON và ghi chú khác biệt của nguồn tại M00. Dùng kᵤ = 0,248412061 meV/spin và kB = 0,08617333262 meV/K. Mỗi ô có một spin cổ điển đơn vị. Biên tuần hoàn, trường ngoài bằng không, bỏ tương tác lưỡng cực.

$$H=-\tfrac12\sum_{ij}J_{ij}\,\mathbf s_i\cdot\mathbf s_j-k_u\sum_i s_{iz}^2.$$

Từ thể tích ô và mômen suy ra (C) Mₛ ≈ 807.777 A/m. Không nhân lại J với mômen. Tham số kiểm thử nhân tạo chỉ xuất hiện trong bài toán mẫu. Không thực hiện DFT, không thay đổi J và chưa chạy MnAlC.

**PASS** cho hồi quy M00–M03 và kiểm định M04. Hai bộ giải cho cùng hình học, năng lượng chuẩn và 216 quyết định khi đọc cùng đề xuất, trong đó nhận 134. Sai lệch ΔE lớn nhất bằng 0 ở độ chính xác đã dùng. Kiểm tra đơn vị, tiếp tục từ điểm lưu và 14 so sánh thống kê đều đạt, với |z| lớn nhất giữa hai bộ giải là 1,934. Kiểm định một spin cho ⟨u²⟩ chính xác 0,531265, Octave 0,539802 ± 0,006718 và Numba 0,546505 ± 0,006683. Các phép thử này có khả năng phát hiện sai lệch trong phạm vi đã thử.

### Tốc độ đo được, lượt thử mỗi giây

| L | Octave gốc | Octave tạo số theo lô | Numba | Numba / theo lô |
|---:|---:|---:|---:|---:|
| 6 | 9.606 | 33.602 | 6.655.200 | 198× |
| 8 | 9.841 | 35.689 | 9.998.253 | 280× |
| 12 | 10.082 | 36.682 | 10.371.998 | 283× |
| 16 | 10.453 | 39.058 | 9.895.362 | 253× |

Mỗi số là trung bình hai lần chạy 8 sweep từ FM z ở 650 K, gồm tạo số ngẫu nhiên và ghi mẫu vào bộ nhớ. [Bảng thời gian](../../results/M04/performance) tách khởi tạo, lấy mẫu, phân tích và ghi tệp. Lần gọi làm nóng mất 1,057 s gồm một sweep. Đo riêng biên dịch trong tiến trình khác mất 1,111 s. Phép đo ngắn nên tốc độ có thể dao động. Chọn Numba tuần tự float64 cho thăm dò. MATLAB chạy bằng GNU Octave vẫn là bộ giải tham chiếu. Giữ nguyên đối chứng Octave M03 ở 300, 650 và 900 K.

## 2. Cân bằng phụ thuộc đại lượng

M03 ghi nhận ESS của m_z chỉ khoảng 3,5–7,1 trên 1.000 mẫu ở 300 K. Do đó bắt đầu với lịch 3, tăng dần ở các nhiệt độ còn thiếu mẫu. Mỗi dòng dưới đây có chín chuỗi độc lập ở L = 6, ba seed cho mỗi trạng thái FM z, ngẫu nhiên và A-AFM z. Số trong bốn cột cuối là **ESS nhỏ nhất** trong chín chuỗi.

| T (K) | Lịch | Bỏ đầu + đo (sweep) | e | m | abs_z | m_z |
|---:|---:|---:|---:|---:|---:|---:|
| 900 | 3 | 2.000 + 5.000 | 650,2 | 487,2 | 466,4 | 214,4 |
| 650 | 4 | 5.000 + 10.000 | 245,7 | 106,4 | 129,5 | 26,2 |
| 300 | 5 | 10.000 + 20.000 | 698,4 | 169,7 | 7,4 | 3,2 |
| 300 | 6 | 20.000 + 50.000 | 1.720,1 | 206,9 | 8,1 | 3,9 |

[Quy tắc đặt trước](../../simulations/M04_pilot/protocol.md) đòi ESS ≥ 100, độ dài khối lớn ≥ 5τ, tỷ số SE khi tăng gấp đôi độ dài khối trong [0,6, 1,6], chênh hai nửa ≤ 4 SE kết hợp và chênh trung bình tại 75% với cuối chuỗi ≤ 3 SE. So sánh từng cặp chuỗi với ngưỡng 4 SE kết hợp. Đây là bộ tiêu chí sàng lọc. Dấu m_z được xét riêng, không buộc quay từ hay đảo dấu.

* **900 K** đạt cả bốn kênh ở lịch 3. Có thể bắt đầu bằng lịch này cho vùng nhiệt cao.
* **650 K** ở lịch 3 chỉ 4/9 chuỗi đạt cho m và 1/9 cho |m_z|. Lịch 4 đạt cho e, m và |m_z| ở cả chín chuỗi, chỉ 1/9 đạt cho m_z. Dùng lịch 4 để thăm dò, cần kéo dài khi xét đáp ứng có dấu.
* **300 K** số chuỗi đạt cho m tăng từ 0 lên 7 rồi 9 và 9 qua các lịch 3–6. Dùng lịch 5 làm mốc ban đầu cho e và m. Ở lịch 6, m trung bình khoảng 0,813–0,816 nhưng m_z trải từ −0,331 đến +0,362 và |m_z| từ 0,439 đến 0,608. Mỗi chuỗi chỉ có 1–8 lần đổi dấu giữa các mẫu có |m_z| > 0,5. Khác dấu có thể do đối xứng. ESS thấp ngay cả khi bỏ dấu cho thấy hướng từ hóa vẫn được lấy mẫu kém. **INCONCLUSIVE** cho cả hai kênh dọc trục.

## 3. Quét nhiệt độ và độ bất định

Hai kích thước L = 6, 8 có 20 điểm từ 50 đến 1.000 K cách nhau 50 K, thêm 525, 575, 625, 675 và 725 K. Mở rộng xuống 525 K để xem sườn dưới của vùng nhiệt dung cao. Khởi tạo FM z độc lập ở mỗi điểm. Vùng 50–450 K dùng lịch 5 một seed, 500–750 K lịch 4 ba seed, 800–1.000 K lịch 3 một seed. Sau đó chạy riêng lịch 6 cho L = 8 ở 600, 625, 650 K, ba seed mỗi điểm. Tổng cộng 63 + 94 + 9 chuỗi, 1.198.504.000 lượt thử trong hai pha vật lý.

| T (K) | m, L = 6 | m, L = 8 | e, L = 8 (meV/spin) |
|---:|---:|---:|---:|
| 50 | 0,9720 | 0,9712 | −107,55 |
| 300 | 0,8145 | 0,8083 | −83,81 |
| 600 | 0,4449 | 0,4002 | −43,74 |
| 625 | 0,3783 | 0,3365 | −39,35 |
| 650 | 0,3274 | 0,2646 | −35,52 |
| 900 | 0,1399 | 0,0933 | −19,61 |
| 1.000 | 0,1230 | 0,0821 | −17,06 |

Bảng trên dùng [lưới đầy đủ và SE](../../results/M04/temperature_scan/final_summary.csv). Trong 94 chuỗi, 94 đạt sàng lọc nội chuỗi cho e, 79 cho m, 39 cho |m_z| và 25 cho m_z. Ở L = 8, 600 K, ESS của m ban đầu chỉ khoảng 44–84. Sau khi tăng thời lượng, ESS đạt 397–607 nhưng m_z chỉ đạt 32–79. Vì vậy cần đọc riêng các kênh. Cả chín chuỗi dài đạt cho e, m và |m_z|.

| L = 8, lịch 6 | m | χ_m (meV⁻¹) | Cᵥ (meV/spin/K) |
|---|---:|---:|---:|
| 600 K | 0,40886 ± 0,00173 | 0,05794 ± 0,00194 | 0,18052 ± 0,00200 |
| 625 K | 0,32982 ± 0,00217 | 0,07706 ± 0,00186 | 0,17336 ± 0,00214 |
| 650 K | 0,26150 ± 0,00202 | 0,06720 ± 0,00118 | 0,14323 ± 0,00135 |

Mỗi chuỗi chia 20 khối liên tiếp. Dấu ± là một SE jackknife bỏ lần lượt một khối, tính lại đồng thời các mômen. Lấy mẫu bootstrap 2.000 lần theo khối với seed 7404 để tìm phân vị 2,5% và 97,5% của vị trí cực đại rời rạc. Trên lưới tinh 25 K, **đỉnh giả tới hạn hữu hạn** theo χ_m là 625 [625, 650] K cho L = 6 và 600 [600, 650] K cho L = 8. Với Cᵥ lần lượt là 575 [550, 600] và 600 [600, 600] K. Đợt dài L = 8 cho χ_m cực đại ở 625 [625, 625] K trong ba điểm. Cᵥ cao nhất tại biên 600 K nên chưa kẹp được đỉnh.

Các khoảng này chỉ mô tả biến thiên trên lưới đã lấy mẫu. Một khoảng thu về một điểm vẫn chịu giới hạn bước lưới, thời lượng, tự tương quan, số seed và kích thước. Đặc biệt, χ_z cần lấy mẫu cân bằng hai miền đối xứng. χ_m và χ_abs đo dao động biên độ. Chưa có cơ sở suy ra chuyển pha từ giao điểm Binder hoặc khẳng định trật tự AFM.

## 4. Đề xuất cho M05

Khảo sát 575–650 K cách 5–10 K và kiểm tra hai sườn 550–675 K. Bắt đầu gần đỉnh với ít nhất ba seed và 20.000 + 50.000 sweep, điều chỉnh riêng theo L và τ. Bổ sung nhiều kích thước, trạng thái đầu khác nhau và kiểm tra độ ổn định khi tăng độ dài khối cho chính các mômen bậc cao. Tách thời gian đổi hướng khỏi thời gian ổn định năng lượng. Chỉ xét ngoại suy kích thước sau khi các kiểm tra đó đạt. M05 chưa chạy.
