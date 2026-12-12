# M03 — Kiểm chứng thống kê và hiệu năng

**A và B đạt kiểm tra nghiệm chính xác. C đạt tiêu chí định tính. D chưa đủ bằng chứng cân bằng.** Ở 300 K, hướng từ độ còn phụ thuộc mạnh vào cách khởi tạo.

## 1. Mục tiêu và ngân sách

M00 kiểm tra đầu vào, M01 kiểm tra năng lượng cấu hình và M02 kiểm tra cách thực thi từng bước. Lỗi chung về hệ số nhiệt độ hay phân bố đề xuất vẫn có thể qua so sánh nội bộ. A kiểm tra đối xứng cầu, B kiểm tra trọng số Boltzmann, C khảo sát hành vi tập thể và D khảo sát trí nhớ của trạng thái đầu. Sai số số học khi cộng trừ, sai số lấy mẫu trên chuỗi hữu hạn và độ dịch theo kích thước là ba vấn đề riêng. Độ phù hợp của giả thiết spin cổ điển hiệu dụng với vật liệu thực cần kiểm chứng riêng.

M02 lưu 756.000 lượt trong 82,015 s, khoảng 9.220 lượt/s. M03 dùng tốc độ này dự toán từng ca. A/B/D/C/P dùng 4.971.696 lượt, cộng 1.728 lượt profiler thành **4.973.424** ngoài kiểm thử. C với hai seed theo lịch 300+700 cần 7.280.000 lượt nên giảm còn 75+175 để giữ cả hai kích thước và hai seed. [Kế hoạch](../../simulations/M03_validation/plan.json) · [Tiêu chí trước khi chạy](../../simulations/M03_validation/criteria.md) · [Nhật ký](EXECUTION.log)

| Nhóm | Lượt thử | Ước tính từ M02 (s) | Đo tổng (s) |
| --- | ---: | ---: | ---: |
| A | 70.400 | 7,6 | 4,037 |
| B | 126.000 | 13,7 | 26,011 |
| D | 2.916.000 | 316,3 | 91,243 |
| C | 1.820.000 | 197,4 | 55,611 |
| P | 39.296 | 4,3 | 2,905 |

B chỉ có hai spin nên chi phí gọi hàm, kiểm tra và ghi mỗi sweep chiếm tỷ trọng lớn.

## 2. Độ tin cậy thống kê

Với chuỗi đo x đã trừ trung bình, đặt $\rho_k=\sum_{i=1}^{n-k}x_i x_{i+k}/\sum_{i=1}^{n}x_i^2$. Hiệp phương sai dùng mẫu số n ở mọi độ trễ rồi chuẩn hóa. Cộng các cặp $(\rho_0+\rho_1),(\rho_2+\rho_3),\ldots$ đến trước cặp đầu tiên không dương, trừ 1/2 để có $\tau_{\rm int}$ tính bằng sweep. Chặn dưới ở 1/2 để ESS không vượt n. Chuỗi hằng, ngắn dưới bốn mẫu, thiếu dữ liệu hoặc chưa thấy điểm cắt trả NaN. $\mathrm{ESS}=n/(2\tau_{\rm int})$ chỉ mang tính chẩn đoán khi chuỗi còn trôi.

Chia A/B/D thành các khối liên tiếp 100 sweep, lấy độ lệch chuẩn mẫu của trung bình các khối chia căn số khối. A/B gộp các khối đủ chiều dài từ seed độc lập. Khoảng 95% từng đại lượng dùng Student với bậc tự do bằng số khối trừ một. Chấm A/B bằng Bonferroni hai phía cho 12 đối chiếu, mức đuôi 0,025/12. Cần ít nhất 20 khối và độ dài khối ≥ 5 lần tau lớn nhất theo chuỗi. A có 40 khối, B có 120 khối mỗi x. Tau lớn nhất tương ứng 1,38 và 1,28 sweep. Bảng dưới dùng khoảng riêng từng đại lượng. Tệp comparison.csv ghi thêm nửa độ rộng đồng thời.

Với B khối, jackknife bỏ từng khối, tính lại đại lượng phi tuyến rồi lấy $\sqrt{(B-1)\sum_j(\theta_j-\bar\theta)^2/B}$. C dùng 14 khối 25 sweep, bảy khối mỗi seed. Sai số này mang tính thăm dò do chuỗi ngắn. Kiểm thử tổng hợp gồm nhiễu độc lập, AR(1) hệ số 0,7 với tau lý thuyết 2,833, chuỗi hằng/ngắn, phương sai jackknife và so hai chuỗi. Lần đầu ghi sai kỳ vọng jackknife của dãy 0…5 là 1. Ba phương sai sau bỏ khối là 1,25, 4,25 và 1,25 nên sai số đúng là 2. Đã sửa kỳ vọng kiểm thử và chạy đạt. [Mã thống kê](../../simulations/M03_validation/statistics_mc.py)

## 3. A và B — Nghiệm chính xác

**A, PASS.** Với 16 spin độc lập, $J=k_u=0$, mọi hướng có trọng số bằng nhau. Đối xứng cho $\langle s_\alpha\rangle=0$, $\langle s_\alpha^2\rangle=1/3$. Trong bình phương tổng spin chỉ còn N tích đường chéo theo kỳ vọng, do đó $\langle m^2\rangle=1/N$. Hai seed 3101–3102 chạy 200+2.000 sweep. Trung bình xyz là −0,000030, 0,003350, −0,002573. Mômen bậc hai lần lượt 0,333035, 0,333297, 0,333669. Trung bình m² bằng **0,063342 ± 0,001000** (một sai số chuẩn), khoảng 95% [0,061319, 0,065365] chứa 0,062500. Năng lượng trao đổi, dị hướng và Cv bằng 0, tỷ lệ nhận 100%. [Bảng A](../../results/M03/A/comparison.csv) · [Hình A](../../results/M03/A/comparison.png)

**B, PASS.** Chọn spin thứ nhất làm trục cực, đặt $u=\cos\theta=\mathbf s_1\cdot\mathbf s_2$. Một liên kết tương hỗ cho $E=-Ju$. Tích phân phương vị và hướng spin thứ nhất chỉ tạo hằng số. Với $x=J/(k_BT)$,

$$
Z(x)\propto\int_{-1}^{1}e^{xu}du=2\sinh(x)/x,\qquad C=\partial_x\log Z=\coth x-1/x.
$$

Khi x nhỏ, $C=x/3+O(x^3)$ nên tại 0 dùng 0. Mỗi x dùng ba seed, 200+4.000 sweep ở 300 K. Đo trực tiếp tích vô hướng, đối chiếu từng sweep với $2e=-Ju$. Trung bình năng lượng cặp bằng $-JC$, sai số chuẩn bằng trị tuyệt đối J nhân sai số chuẩn của C.

| x | C chính xác | C đo ± SE | Khoảng 95% C | E đo / chính xác (meV/cặp) |
| ---: | ---: | ---: | --- | ---: |
| −2 | −0,537315 | −0,536905 ± 0,005467 | [−0,54773, −0,52608] | −27,7601 / −27,7813 |
| −1 | −0,313035 | −0,320967 ± 0,005608 | [−0,33207, −0,30986] | −8,2976 / −8,0926 |
| 0 | 0 | −0,003370 ± 0,005584 | [−0,01443, 0,00769] | 0 / 0 |
| 1 | 0,313035 | 0,318971 ± 0,006484 | [0,30613, 0,33181] | −8,2460 / −8,0926 |
| 2 | 0,537315 | 0,535228 ± 0,005816 | [0,52371, 0,54674] | −27,6734 / −27,7813 |

Sai lệch tuyệt đối lớn nhất của C là 0,007931 tại x=−1. [Khoảng và sai lệch C, E](../../results/M03/B/comparison.csv) · [Hình B](../../results/M03/B/comparison.png)

## 4. C — Mạng lập phương đơn giản

**PASS định tính.** Mô hình nhân tạo sáu láng giềng, $J=10$ meV, $k_u=0$. Dùng $m=\|\sum_i\mathbf s_i\|/N$, $\chi_m=N\operatorname{Var}(m)/(k_BT)$, $C_V=N\operatorname{Var}(e)/(k_BT^2)$ và tỷ số Binder $Q=\langle m^4\rangle/\langle m^2\rangle^2$ bất biến khi quay toàn hệ. Khi trật tự mạnh Q gần 1. Với ba thành phần Gaussian đẳng hướng độc lập, Q tiến đến 5/3.

Khi $\theta=k_BT/J$ tăng từ 0,8 đến 1,8, m giảm 0,801 → 0,210 ở L=6 và 0,783 → 0,131 ở L=8. Năng lượng tăng từ −21,45 lên −6,73 và từ −21,18 lên −6,58 meV/spin. Hai kích thước có cực đại lưới của χ ở θ=1,5 với 0,0838 ± 0,0222 và 0,1230 ± 0,0270 meV⁻¹. Cv cao nhất trên lưới ở 1,4. [Bảng C](../../results/M03/C/summary.csv) · [Hình C](../../results/M03/C/cubic.png)

K. Chen, A. M. Ferrenberg và D. P. Landau, *High-accuracy Monte Carlo study of the three-dimensional classical Heisenberg ferromagnet*, Physical Review B 43, 6087 (1991). Đề bài cung cấp $J/(k_BT_c)=0,6929\pm0,0001$, tương ứng θ khoảng 1,4432 và 167,5 K cho J nhân tạo. Chưa đối chiếu toàn văn độc lập. Kiểm tra C chưa xác lập nhiệt độ tới hạn giới hạn nhiệt động. [DOI](https://doi.org/10.1103/PhysRevB.43.6087)

## 5. D — Trí nhớ của cấu hình đầu

**INCONCLUSIVE.** Dùng duy nhất Nieves đã xác minh, L=6, 26 hướng, trường ngoài 0, năm lớp, 500 sweep cân bằng và 1.000 sweep đo. Thứ tự các bộ ba là FM, ngẫu nhiên, A-AFM. Mỗi ca dùng seed riêng. Đường mảnh là mẫu tức thời, đường đậm là trung bình chạy đặt lại khi bắt đầu đo.

| K | e (meV/spin) | Trung bình chuẩn m | Trung bình mz | ESS của mz |
| ---: | --- | --- | --- | --- |
| 300 | −84,24 / −83,61 / −84,17 | 0,817 / 0,812 / 0,818 | 0,704 / −0,033 / 0,225 | 5,9 / 3,5 / 7,1 |
| 650 | −37,56 / −36,50 / −37,85 | 0,334 / 0,315 / 0,343 | −0,003 / 0,085 / 0,153 | 11,5 / 9,7 / 10,0 |
| 900 | −19,73 / −19,74 / −20,11 | 0,141 / 0,145 / 0,137 | −0,012 / 0,019 / 0,004 | 30,7 / 43,3 / 78,8 |

So hai chuỗi độc lập bằng hiệu trung bình và $SE_\Delta=\sqrt{SE_1^2+SE_2^2}$. Gắn cờ khi hiệu tuyệt đối vượt 2 SE. Trong 63 phép so thăm dò có 7 cờ, đều ở 300 K. Năng lượng FM trừ ngẫu nhiên là −0,633 ± 0,293 meV/spin. Sáu cờ còn lại thuộc mz và trị tuyệt đối mz. Với mz, tau 71–143 sweep ở 300 K khiến khối 100 sweep quá ngắn và sai số có thể bị đánh giá thấp. Dùng cờ tin cậy sơ bộ nếu tau ≤20 và ESS ≥50. Các cờ D chưa hiệu chỉnh đa kiểm định và mỗi khởi tạo chỉ có một seed, nên chưa tách được hoàn toàn ảnh hưởng của seed và trạng thái đầu. 650 K còn ESS thấp. 900 K nhất quán hơn về e và độ lớn m. Cân bằng đòi hỏi phân bố quan sát đã mất phụ thuộc đáng kể vào khởi tạo. Đường năng lượng gần phẳng vẫn có thể đi cùng hướng từ độ quay chậm.

[Chuỗi và trung bình chạy](../../results/M03/D/chains.png) · [Tau, ESS, SE](../../results/M03/D/summary.csv) · [So sánh từng cặp](../../results/M03/D/comparisons.csv) · [Tỷ lệ nhận từng pha](../../results/M03/D/acceptance.csv)

## 6. Hiệu năng và M04

Ở 650 K, mỗi phép đo P chạy tám sweep từ FM z. Tốc độ chỉ dùng thời gian kernel. Mỗi đường dùng seed riêng, chưa lặp đo hiệu năng.

| L | Tham chiếu (thử/s) | Sinh trước (thử/s) | Tăng tốc |
| --- | ---: | ---: | ---: |
| 6 | 9.434 | 33.264 | 3,53× |
| 8 | 9.402 | 31.955 | 3,40× |
| 12 | 9.581 | 32.077 | 3,35× |

Profiler đường tham chiếu 1.728 lượt cho thời gian riêng randi 84,7 ms, metropolis_sweep 39,8 ms, delta_energy 19,8 ms, random_unit_vector 18,9 ms. Truy cập chỉ số láng giềng và nhân trọng số nằm trong delta_energy, cập nhật tổng nằm trong sweep. Profiler chưa tách riêng từng dòng. Ghi checkpoint thử trong P mất 6,2–11,0 ms, CSV ngắn 0,43–1,17 ms. Sinh trước vị trí và hướng giảm số lần gọi hàm. Mặc định M02 giữ đường tham chiếu. M03 bật tùy chọn trong trạng thái trước khi gọi sweep. Mỗi nhánh cần đúng thứ tự RNG khi phát lại. [Tốc độ](../../results/M03/P/timing.csv) · [Hồ sơ hàm](../../results/M03/profile/timing.csv)

M04 nên chạy nhiều seed mỗi khởi tạo, kéo dài cả pha cân bằng và đo tại 300 và 650 K, theo dõi đảo dấu, độ trôi, ESS và vùng ổn định của sai số khi tăng độ dài khối. Sau đó mới khảo sát kích thước và bước nhiệt. NumPy phù hợp dựng bảng và phân tích. Numba có thể biên dịch vòng lặp tuần tự trên mảng liên tục, chạy song song các chuỗi độc lập. Cần đối chiếu cùng chỉ số, đề xuất và số đều, kiểm tra lại A/B, đo riêng thời gian biên dịch, kernel và I/O. Chưa đo tốc độ Numba.

[Rà soát 15 hàm và mã mới](CODE_REVIEW_VI.md) · [25 câu hỏi bảo vệ](DEFENSE_QA.md) · [Checklist](CHECKLIST.md)
