# M08 · Đối chiếu thực nghiệm và đánh giá dữ liệu MnAlC

**Đỉnh của mạng L = 20 tại 625 K đã qua kiểm tra cục bộ. Nhiệt độ Curie của hệ vô hạn vẫn INCONCLUSIVE.** Bốn mạng cho phép thử ngoại suy, nhưng thay cửa sổ kích thước làm kết quả dịch hơn 12 K. Đối với MnAlC, bài báo đủ để so sánh tính chất và xu hướng. Chưa có dữ liệu liên kết đầy đủ để chạy mô phỏng riêng.

[Chỉ mục kết quả và 13 hình](../../results/M08/README.md) · [Kiểm chứng nguồn](SOURCE_VERIFICATION.md) · [Đánh giá MnAlC và thư nháp](MNALC_FEASIBILITY.md) · [Phương pháp](../../docs/experimental_comparison_method.md) · [Hướng dẫn mã](CODE_WALKTHROUGH_VI.md) · [34 câu bảo vệ](DEFENSE_QA.md) · [English](REPORT_EN.md)

## 1. Bằng chứng chuyển pha

M08 bắt đầu từ main 338de17 sau M07. Kiểm lại bảng lưu trữ M07 cho 627 chuỗi, 19.958.016.000 lượt thử, ba đỉnh đạt tại 625, 635, 625 K và ứng viên L20 ở 625 K vướng trôi tại 615 K. Giao Qₘ của 16 và 20 là 627,22 K sơ bộ. Với L8 bước 25 K, thay J4 theo hệ số 0,9 và 1,1 lần lượt cho 650 và 600 K. Với J5 thứ tự là 600 và 650 K. Các số này chỉ mô tả phép thử D. Trật tự AFM giữa các mặt của EX04 đã được Nieves công bố.

Đợt duy nhất của M08 dùng Numba float64, spin đơn vị, biên tuần hoàn, trường bằng không, năm lớp Nieves và dị hướng mục III. Ba seed FM mới 81001–81003, mỗi seed 80.000 sweep cân bằng và 200.000 đo. Chỉ thay bộ ba S5 tại L20, 615 K. [Quyết định từng đại lượng](../../results/M08/baseline_completion/decisions.csv) và [kiểm tra từng seed](../../results/M08/statistics/checks.csv) cho phép xem cả những kênh chưa đạt.

| Chỉ báo tại 615 K | Trung bình S6 ± SE | ESS nhỏ nhất của đầu vào | Kết luận |
|---|---:|---:|---|
| m | 0,282557 ± 0,001763 | 312,48 | Đạt |
| m² | 0,081711 ± 0,000919 | 348,32 | Đạt |
| m⁴ | 0,007207 ± 0,000139 | 424,97 | Đạt |
| χₘ (meV⁻¹) | 0,282658 ± 0,015911 | 312,48 | Đạt |
| Qₘ | 1,079429 ± 0,004237 | 348,32 | Đạt |
| Binder theo z | 0,465248 ± 0,017750 | 18,53 | Chỉ 6/12 kênh đạt |

S5 cho χₘ≈0,30455 và nửa đầu 0,24475, chênh lớn hơn dung sai 0,04568. S6 cho nửa đầu 0,280121, chênh 0,002537 nhỏ hơn 0,042399. Cả 6/6 kênh m, m² đạt, z lớn nhất giữa các chuỗi 1,432. Tỉ số SE khi chia 20 và 40 khối của m, m², m⁴ nằm trong 0,756–1,174. Không có nhóm xuất phát ngẫu nhiên S6. Chưa chứng minh hội tụ theo hướng spin.

![So sánh độ trôi](../../results/M08/figures/12_drift.png)

| L | Đỉnh χₘ (K) | Hai nút kề (K) | 95% vị trí bootstrap (K) | Đỉnh nhiệt dung (K) |
|---:|---:|---|---|---|
| 8 | 625 | 620, 630 | 620–635 | 590 chưa đạt |
| 12 | 635 | 630, 640 | 615–635 | 615 |
| 16 | 625 | 620, 630 | 620–630 | 620 |
| 20 | 625 | 615, 635 | 625–635 | 615 ở biên, chưa đạt |

Các đỉnh χₘ đều thỏa tiêu chí cực đại trong miền với hai nút kề qua kiểm. Ở L20, χₘ tại 625 và 635 K là 0,40686 ± 0,02575 và 0,39160 ± 0,01376 meV⁻¹. Có 1.052/1.500 lượt chọn 625 K, 448 lượt chọn biên 635 K. Nút đo cao nhất đã được kẹp nên không mở thêm đợt ngoài phạm vi xác nhận. Khoảng phân vị chỉ tính trên lưới đã đo. Không coi 635 K là giới hạn trên vật lý.

[Giao Qₘ](../../results/M08/baseline_completion/crossings.csv) 16–20 giữ 627,22 K vì đoạn 625–635 K không đổi. Có 1.491/1.500 lượt đúng một nghiệm, khoảng có điều kiện 619,13–631,56 K. Hai cặp nhỏ hơn chỉ có 1.149 và 1.042 lượt đúng một nghiệm, dưới ngưỡng 1.200. Không có đoạn Binder đủ điều kiện.

### Thử độ nhạy theo cỡ

[Hồi quy thăm dò](../../results/M08/baseline_completion/fits.csv) dùng cùng các lượt chọn nút, số mũ lấy từ tài liệu phương pháp đã ghi ở M06. Bảng ghi giao trục, khoảng 95% theo lấy mẫu và RMS phần dư, tất cả theo K.

| Mô hình | L8–20 | RMS | L12–20 | RMS |
|---|---|---:|---|---:|
| Hằng | 627,50 [621,25–632,50] | 4,33 | 628,33 [620,00–633,33] | 4,71 |
| Ising ν=0,63002 | 627,46 [617,86–637,00] | 4,33 | 614,99 [612,04–649,12] | 1,58 |
| Heisenberg ν=0,7112 | 627,30 [617,17–637,68] | 4,33 | 613,36 [610,34–652,23] | 1,63 |

Cả bốn cỡ cho RMS gần như mô hình hằng. Khi bỏ L8 chỉ còn một bậc tự do cho mô hình hai tham số. Khoảng bootstrap nới rộng và dịch đỉnh hữu hạn chưa phân giải được trên hai bước lưới. Vì vậy chỉ nhận diện vùng cần khảo sát gần 625–635 K, không báo sai lệch phần trăm Tc khối.

## 2. Đối chiếu với số liệu đã công bố

Đã kiểm 13 toàn văn, phụ lục Javaid và tóm tắt Koch. [Sổ 107 dòng](../../data/reference_values.csv) ghi cả hình học, mômen, trạng thái kiểm chứng và giới hạn. Các số B trong [thư mục số hóa](../../data/digitized) được tách khỏi số A. 152 điểm chuẩn hóa, 315 dấu Pasko tính cả hình phóng to và 19 tâm dấu hoặc cụm S2. Không suy số cặp từ số tâm.

**Nieves 2017.** ASD 40³ ở 0 T cho 660 K. Bài dẫn 653 K từ Koch [2], chưa truy cập toàn văn Koch. Hình 8 dùng thêm Kuo và Pareti. Gần nhiệt độ phòng, đọc được 0,801 ± 0,008 ở 301,8 ± 2,0 K cho ASD và 0,937 ± 0,008 ở 299,8 ± 4,0 K cho Mn55Al45 tại 0,8 T. Đây là độ rộng đọc hình. MC L8 của dự án tại 300 K cho 0,81071 ± 0,00030 theo SE. Khác trường, mẫu, cỡ mạng và định nghĩa từ độ khiến phép tính sai số chung giữa các đường thiếu cơ sở.

![Chuẩn hóa theo từng nguồn](../../results/M08/figures/02_normalized.png)

**Javaid 2025.** Bảng 1 cho các giá trị dưới đây, cặp số theo thứ tự 0 K và 300 K. Mômen và dị hướng gốc từ DFT, Tc và biến thiên từ độ theo MC, Ku(T) và tích năng lượng qua mô hình. Mn104Al96C2 có 0,9901 at.% C.

| Siêu ô | Tc MC (K) | μ₀Ms (T) | Ku (MJ/m³) | (BH)max (kJ/m³) |
|---|---:|---|---|---|
| Mn100Al100 | 600 | 1,02 / 0,81 | 1,65 / 0,83 | 102,10 / 64,69 |
| Mn104Al96 | 630 | 0,96 / 0,80 | 1,77 / 1,02 | 90,32 / 62,94 |
| Mn104Al96C2 | 610 | 0,95 / 0,78 | 1,75 / 0,95 | 89,28 / 59,36 |

Từ mẫu đầu sang mẫu thứ hai, Mn sai vị trí làm thay đổi môi trường trao đổi. Khi thêm hai C vào nền Mn104Al96, Tc công bố giảm 20 K. Hai so sánh này tách ảnh hưởng thay đổi thành phần kim loại khỏi bước thêm C, chưa xác lập quy luật phổ quát.

**Kim 2022.** Bảng 3 cho nền kim loại 50:50 với dãy C 0 / 0,78 / 1,54 / 2,33 / 3,03 at.%. Tc trường trung bình giảm 685 / 642 / 614 / 590 / 572 K. Ở 300 K, σs giảm 137,96 / 135,50 / 132,64 / 129,14 / 126,42 emu/g và Ku giảm 1,11 / 1,07 / 1,05 / 1,02 / 1,01 MJ/m³. Mốc MFA ở x=0 khác 600 K MC của Javaid ngay trước khi thêm C. Không ghép hai dãy để suy ảnh hưởng riêng của C.

**Thực nghiệm.** Pasko đo Mn54Al44C2 phun băng ở 1,4 T với tốc độ 5 K/phút. Khi nung thấy ε→τ khoảng 786 K. Khi nguội, ngoại suy phía sắt từ cho 592 K, phía thuận từ cho nhiệt độ Curie–Weiss 610 K. Con số 610 K trùng về số học với Tc MC Javaid cho mẫu khác. Bản Pasko kiểm được kết thúc ở Hình 5. Mỗi nhánh chính có 118 điểm với J lớn nhất đọc được khoảng 460 mT trên nhánh nguội, gần 310 K. Không ngoại suy nó về 300 K. Lực kháng từ công bố 0,19 T tại 300 K và 0,23 T tại 100 K.

Mẫu B của Crew cho Ms 442 kA/m và Hc 271 kA/m. Kohmoto cho σs 52 emu/g và Hc 2,6 kOe tại x=4. Jian cho Mr 54,8 A m²/kg và μ₀iHc 0,28 T. [Điều kiện thí nghiệm](../../data/experimental/samples.csv) giải thích vì sao không dùng các số này như điểm đo cùng đường M(T).

## 3. Độ lớn phân cực và đại lượng suy ra

Ở 0 K, quy đổi ô Nieves cho 807.777 A/m, hay 1,01508 T, phù hợp độ làm tròn 1,02 T. Tại 300 K, M05 L8 cho 654.871 A/m, tương ứng **0,82294 T** [0,82224–0,82370]. Hiệu với Javaid Mn100Al100 là +12,94 mT [12,24–13,70] nếu giữ mốc 0,81 T cố định. Khoảng này chỉ phản ánh lấy mẫu MC. Chưa tính độ làm tròn nguồn, mô hình hay kích thước.

[Bảng C](../../results/M08/theoretical_comparison/derived.csv) minh họa n=3 cho Ku≈0,805 MJ/m³, H_A≈1,955 MA/m và μ₀H_A≈2,457 T ở 300 K. Giả định từ dư tối đa và đường khử từ chưa gãy tới 327,4 kA/m cho giới hạn lý tưởng 134,73 kJ/m³. Javaid dùng hệ số 0,7 nên không so trực tiếp. Không dự đoán lực kháng từ hoặc vòng trễ.

## 4. Khả thi và phạm vi tính

Chỉ Nieves đủ mười điều kiện. Javaid, Edström, Anand và Adhikary thiếu ánh xạ hoặc quy ước đầy đủ. Choi cho tổng J₀. Kim và Pasko cung cấp tính chất. Không có bộ MnAlC nào được bật, không có pilot hay Hình 14. Không chạy DFT mới, không điều chỉnh J, không gửi thư.

Bốn đợt S6 cộng 6,72 tỷ lần thử, 1.241,18 giây theo thời gian thực của các đợt, trung bình 5,41 triệu lần thử/giây. Toàn lệnh mất 1.246,92 giây. Chạy đồng thời với khảo cứu, giới hạn một điểm như giao thức. Không có hạn mức CPU tổng được cấp bằng số để xác nhận chính xác tỉ trọng 15–25%. Đã kiểm chín ZIP cũ và 336 thành viên trong kho mới ở results/M08/M08_raw.zip ngoài Git. Xem [SHA-256](../../results/M08/SHA256SUMS) và [nhật ký](EXECUTION.log). GNU Octave và Python dùng kiểm thử, Python/NumPy xử lý số, Numba chạy MC. MATLAB thương mại **NOT RUN**.

**Đề xuất cho M09, chưa thực hiện.** Xin tệp tương tác, cấu trúc và cấu hình chạy của Javaid, đối chiếu bản Koch nếu được cấp. Với MnAl, ưu tiên kiểm biên trên L20 và lưới chung mịn hơn quanh đỉnh, thêm xuất phát độc lập để kiểm kênh z trước khi tăng cỡ. Giữ các tiêu chí thống kê đã công bố.
