# M06 · Chuyển pha từ của τ-MnAl lý tưởng

**Kết luận.** Mô phỏng cho thấy trật tự sắt từ suy yếu khi gia nhiệt. Các đỉnh dao động biên độ tập trung trong vùng 615–635 K trên các mạng đã khảo sát đủ hai phía. Đây là vùng bằng chứng hữu hạn, không phải khoảng tin cậy cho nhiệt độ Curie khối. Kết luận về $T_c(\infty)$ là **INCONCLUSIVE** vì thiếu cỡ lớn có đỉnh được kẹp, thiếu xu hướng dịch đỉnh rõ ràng và lấy mẫu hướng còn chậm.

[Quyết định về Tc](TC_DETERMINATION.md) · [Dữ liệu](../../results/M06/README.md) · [Mã và công thức](CODE_WALKTHROUGH_VI.md) · [30 câu hỏi](DEFENSE_QA.md) · [Nhật ký](EXECUTION.log)

## Mô hình cố định và đối chiếu

Chỉ sử dụng dữ liệu Nieves2017 đã xác minh trong M00, [PRB 96, 224411 (2017)](https://doi.org/10.1103/PhysRevB.96.224411). Ô tứ phương có a = b = 2,755 Å, c = 3,473 Å và mômen hiệu dụng 2,296 μB. Năm giá trị J theo meV là 34,749, 20,926, 15,089, −7,456 và 5,225 với bội số 4, 2, 4, 8 và 8. Giữ kᵤ = 0,248412061 meV/spin theo mục III và kB = 0,08617333262 meV/K. Giá trị dị hướng khác trong bảng nguồn vẫn được ghi trong JSON. Mômen dùng để đổi đơn vị.

$$H=-\tfrac12\sum_{ij}J_{ij}\mathbf s_i\cdot\mathbf s_j-k_u\sum_i s_{iz}^2.$$

Mỗi ô chứa một spin đơn vị cổ điển, biên tuần hoàn, không trường ngoài, bỏ lưỡng cực. Metropolis chọn vị trí có hoàn lại, cập nhật tuần tự và dùng float64. Không lật toàn hệ hay thay thuật toán. Hai CPU chạy các chuỗi độc lập. Không thực hiện DFT, không chỉnh tham số, không mô phỏng MnAlC.

Đã chạy hồi quy M00–M05 trong GNU Octave và Python, xác minh mã bộ giải, tính đủ điều kiện, quy ước năng lượng, phát lại 216 quyết định, khôi phục có kiểm tra, các bài toán giải tích và thống kê. Bốn ZIP M05 đều có sẵn và khớp SHA-256. M06 đọc quỹ đạo để tính m⁴ và các mômen xen kẽ ở từng sweep. Đối chiếu 833 dòng M05 theo giá trị, SE, ESS và trạng thái. Thử nghiệm M06 kiểm tra tỷ số, giao điểm thiếu hoặc nhiều nghiệm, cực đại biên và hàm fit trên dữ liệu tổng hợp.

## Thiết kế

[Giao thức](../../simulations/M06_phase_transition/protocol.md) được commit trước chiến dịch. Số sweep cân bằng và đo ghi theo nghìn. Mỗi nhóm dưới đây có ba chuỗi độc lập.

| L | T (K) | Bỏ + đo | Vai trò |
|---|---|---|---|
| 4 | 635 | 2 + 5 | Đối chứng mới cho từng bộ giải |
| 6 | 550–700 | 5 + 10 | Mốc Numba M04 |
| 8, 12, 16 | 575–675 | 20 + 50 | Lưới FM chính từ M05, thêm 620 và 630 K cho L = 16 |
| 8 | 625 | 40 + 100 | Tái sử dụng ba nhóm trạng thái đầu M05 |
| 12, 16 | 625 | 40 + 100 | Kiểm tra mới, mỗi nhóm gồm một FM, một ngẫu nhiên và một A-AFM |
| 16 | 620 | 40 + 100 | Kiểm tra riêng với ba seed FM mới vì một seed lịch ngắn chỉ đạt ESS của m là 93,4 |
| 20 | 625 | 20 + 50 | Thử chi phí và tự tương quan |
| 24 | 625 | 5 + 10 | Chẩn đoán ngắn, không dùng xác định đỉnh |

Với lịch hỗn hợp, ảnh hưởng của seed và khởi tạo còn lẫn nhau. Không cộng nhiều lần các mẫu trùng. Các phép xác nhận 625 K dùng seed khác lưới chính. Mốc 300 K của M05 vẫn thiếu mẫu góc với 100.000 sweep đo. M06 không chạy lại điểm này.

Ước lượng τ từ ACF bằng tổng cặp dương M05. Yêu cầu ESS ≥ 100, bề rộng mỗi khối ≥ 5τ, đủ 20 khối, tỷ số SE khi đổi bề rộng trong [0,6, 1,6], so hai nửa, trung bình chạy, cặp seed và dung sai thực dụng. Kiểm tra các mômen nền của từng đại lượng. SE là giá trị lớn hơn giữa jackknife theo khối với trọng số seed bằng nhau và SE giữa các seed. Khoảng phân vị 95% dùng 1.500 lần lấy lại seed rồi lấy khối trong mỗi seed. Các mômen dùng chung chỉ số tái lấy mẫu. Chỉ ba seed nên sai số giữa chuỗi còn nhiễu. Quy trình hai tầng có thể bảo thủ, trong khi tự tương quan chưa giải quyết có thể làm sai số quá nhỏ.

## Trật tự từ và hướng

Nhiệt độ tăng từ 575 lên 675 K làm m giảm từ 0,475 xuống 0,213 ở L = 8, từ 0,455 xuống 0,130 ở L = 12 và từ 0,448 xuống 0,084 ở L = 16. Tại 625 K, phân cực độ lớn tương ứng xấp xỉ 0,338, 0,277 và 0,235 T.

| L | S(FM) | S(A) | S(C) | S(G) |
|---:|---:|---:|---:|---:|
| 8 | 60,80 ± 0,68 | 2,921 ± 0,021 | 0,865 ± 0,004 | 0,340 ± 0,001 |
| 12 | 137,02 ± 2,47 | 3,025 ± 0,020 | 0,875 ± 0,003 | 0,341 ± 0,001 |
| 16 | 236,24 ± 5,10 | 3,079 ± 0,017 | 0,888 ± 0,003 | 0,342 ± 0,002 |

Các số trên dùng Numba FM tại 625 K, S(q) = N nhân trung bình bình phương biên độ tương ứng. Kênh FM tăng mạnh với cỡ, các kênh A/C/G chỉ dao động hữu hạn trong phạm vi đo. Bằng chứng phù hợp với sự mất trật tự sắt từ. Chưa có dấu hiệu phát triển AFM vĩ mô ở ba vectơ này. Không kết luận cho các vectơ khác.

Ở 625 K, lịch dài mới cho ESS của m từ 333–446 tại L = 12 và 270–316 tại L = 16, nhưng ESS của m_z lần lượt chỉ 90–112 và 40–62. Mômen chẵn không tự khắc phục lỗi lấy mẫu góc. Kết quả S5 tại L = 8 trong M05 không thể áp dụng nguyên cho mạng lớn. L = 20 cho ESS của m từ 56–109 và L = 24 chỉ 13–20 với lịch thử ngắn hơn. Không so trực tiếp hai dải này để suy ra quy luật theo kích thước.

## Đối chứng bằng mã MATLAB

Thực thi tệp .m trong GNU Octave, kernel batch. MATLAB thương mại **NOT RUN**. Tại L = 4 và 635 K, [đối chứng độc lập](../../results/M06/backend_comparison/results.csv) cho kết quả sau.

| Đại lượng | Octave | Numba | Kết luận |
|---|---:|---:|---|
| e (meV/spin) | −42,957 ± 0,277 | −43,802 ± 0,366 | INCONCLUSIVE |
| m | 0,4354 ± 0,0057 | 0,4585 ± 0,0078 | INCONCLUSIVE |
| χ_m (meV⁻¹) | 0,01967 ± 0,00091 | 0,01887 ± 0,00080 | PASS |
| Cᵥ (meV/spin/K) | 0,12489 ± 0,00353 | 0,13062 ± 0,00379 | PASS |
| Q_m | 1,2707 ± 0,0139 | 1,2388 ± 0,0120 | PASS |

Chênh e và m tương ứng 1,84 và 2,39 SE kết hợp, nhưng vượt dung sai tuyệt đối 0,5 meV/spin và 0,015. Không thể tuyên bố tương đương cho mọi đại lượng. Dữ liệu này cũng chưa đủ để quy kết sai mã.

## Vị trí đỉnh và độ tin cậy

[Bảng đỉnh](../../results/M06/peak_analysis/peaks.csv) ghi cả các điểm không đạt. Khoảng dưới đây là phân vị 2,5% và 97,5% của vị trí cực đại trên lưới sau 1.500 lần lấy mẫu lại. Chúng chỉ mô tả dao động thống kê trên các nút đã đo.

| L | Bước gần đỉnh (K) | T* từ χ_m (K) | Khoảng bootstrap (K) | Quyết định |
|---|---:|---:|---:|---|
| 6 | 25 | 625 | 625–650 | Mốc M04, lịch ngắn |
| 8 | 5 | 625 | 620–635 | PASS |
| 12 | 5 | 635 | 615–635 | PASS |
| 16 | 10 | 625 | 625–635 | PASS trên ba nút |
| 16 | 5 | 625 | 620–630 | INCONCLUSIVE |

Ví dụ ở L = 16, χ_m tại 620, 625 và 630 K lần lượt là 0,2642 ± 0,0190, 0,2957 ± 0,0337 và 0,2843 ± 0,0265 meV⁻¹. Hai chênh lệch nhỏ so với sai số. Tại 620 K, [lịch dài](../../results/M06/peak_analysis/longer620.csv) cho 0,2775 ± 0,0174 và khắc phục lỗi ESS. Tại 630 K vẫn có hai seed lệch quá 4 SE kết hợp. Vì thế thay riêng 620 K không xác nhận được đỉnh trên lưới mịn. Trên lưới 10 K, khoảng 14,5% lượt chọn nút biên. Không suy ra độ chính xác dưới bước lưới bằng nội suy.

Cực đại Cᵥ ở L = 12 và 16 lần lượt tại 615 [605–615] và 620 [615–620] K. Tại L = 8, ứng viên 590 K chưa đạt. Độ dốc giảm mạnh nhất của m ở L = 8 và 12 có trung điểm 617,5 và 612,5 K, với khoảng rộng 587,5–642,5 và 602,5–642,5 K. Dao động năng lượng và biên độ từ hóa có thể đạt cực đại ở các nhiệt độ khác nhau trên mạng hữu hạn.

## Giao điểm và giới hạn ngoại suy

Không có đoạn đủ tin cậy cho Binder theo z. Với Q_m, [bảng giao điểm](../../results/M06/binder/crossings.csv) cho kết quả sau. Khoảng phân vị chỉ xét các lượt có đúng một nghiệm.

| Cặp L | Giao trung tâm (K) | Khoảng có điều kiện (K) | Một nghiệm | Nhiều nghiệm |
|---|---:|---:|---:|---:|
| 8 và 12 | 625,85 | 622,69–628,22 | 1.139 | 361 |
| 12 và 16 | 623,03 | 619,16–635,75 | 928 | 572 |

Cả hai dưới ngưỡng 1.200/1.500. Hai cặp lớn hơn chỉ có một nhiệt độ chung. Không thể kết luận về độ trôi giao điểm. Chỉ L = 8 và 12 đủ điều kiện trên lưới chính. [Kiểm tra độ nhạy](../../results/M06/scaling/sensitivity.csv) không đủ bốn cỡ cho mô hình hằng, Ising hoặc Heisenberg, kể cả trước khi bỏ cỡ nhỏ nhất. Không báo hệ số, phần dư hay hình 10. Dị hướng yếu có thể làm thay đổi hành vi theo cỡ mạng. Chưa xác định lớp phổ quát.

Theo [hồ sơ nguồn](../../docs/source_verification_nieves2017.md), Nieves dẫn thực nghiệm 653 K và báo cáo động lực học spin 660 K. Cả hai cao hơn vị trí đỉnh hữu hạn quan sát được. Chưa có Tc khối để tính sai lệch. Khác biệt về cỡ, phương pháp, mô hình và mẫu thực vẫn cần được tách riêng.

## Chi phí và dữ liệu

Phân tích 147 chuỗi cũ và 27 chuỗi mới. Tổng 8.191.488.000 lần thử mới gồm 8.190.144.000 của 24 chuỗi Numba (686,45 giây theo đồng hồ, biên dịch riêng 8,61 giây) và 1.344.000 của ba chuỗi Octave (63,63 giây). Hai tiến trình chạy chồng thời gian. Phân tích mômen, xác định bằng chứng và vẽ hình lần lượt mất 21,67, 2,05 và 5,42 giây.

[Danh mục 14 cặp hình PNG/SVG và bảng số](../../results/M06/README.md) · [Danh sách tệp thô](../../results/M06/statistics/manifest.csv) · [SHA-256](../../results/M06/SHA256SUMS). Tệp M06_raw.zip bàn giao riêng ngoài Git, mã băm `308aa133102cd490b414608a282b06af44cfe4578ba4f9132d6596496df9fc79`.

## Khuyến nghị cho M07

Giữ bộ tham số hiện tại làm đối chứng. Trước khi diễn giải độ dịch đỉnh do tương tác trao đổi, cần xác nhận lại 630 K ở L = 16, bổ sung cỡ lớn có điểm hai phía và tăng số seed độc lập cho từng trạng thái đầu. Khi được phép khảo sát độ nhạy, dùng cùng cỡ, lưới, số seed và tiêu chí ESS cho từng cấu hình. M06 dừng tại đây.
