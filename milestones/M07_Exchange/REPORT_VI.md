# M07 · Tương tác trao đổi và cạnh tranh trật tự từ trong τ-MnAl

**Kết quả chính.** J₁ đóng góp lớn nhất vào tổng trao đổi FM, nhưng không nối các mặt xy. J₄ và J₅ cạnh tranh trực tiếp khi định hướng các mặt kề. Trên mạng 8³, tăng độ lớn J₄ thêm 10% hạ đỉnh dao động FM một bước 25 K. Tăng J₅ thêm 10% nâng đỉnh một bước. **Tc khối vẫn INCONCLUSIVE**. Không có cơ sở dựng biên pha nhiệt động lực học.

[Chỉ mục hình và bảng](../../results/M07/README.md) · [Mã và công thức](CODE_WALKTHROUGH_VI.md) · [Văn liệu](SCIENTIFIC_NOVELTY.md) · [Câu hỏi](DEFENSE_QA.md) · [Nhật ký](EXECUTION.log)

## Mô hình và đối chứng

Xuất phát từ main 1f1a8b2 sau PR #7, lưu [giao thức](../../simulations/M07_exchange/protocol.md) ở a61343e trước lấy mẫu. Chỉ dùng [Nieves 2017](https://doi.org/10.1103/PhysRevB.96.224411) làm dữ liệu gốc. Đã đọc lại CSV/JSON và kiểm tra a = b = 2,755 Å, c = 3,473 Å, 2,296 μB, J = (34,749, 20,926, 15,089, −7,456, 5,225) meV, z = (4,2,4,8,8), kᵤ = 0,248412061 meV/spin theo mục III và kB = 0,08617333262 meV/K. Không sửa dữ liệu, bộ giải hoặc kết quả trước. [Cấu hình](../../results/M07/models.json) ngoài EX05 đều là giả định loại D, không đại diện nồng độ C.

Một spin đơn vị trên mỗi ô, biên tuần hoàn, không trường, không lưỡng cực. Dùng Metropolis tuần tự với năng lượng $H=-\tfrac12\sum_{ij}J_{ij}s_i\cdot s_j-k_u\sum_i s_{iz}^2$. Mỗi seed có 20 khối. Dùng lại kiểm tra M05–M06 cho từng mômen và đại lượng, gồm ESS ≥ 100, độ rộng ≥ 5τ, độ ổn định SE, trôi, sai khác seed và trạng thái đầu. Dùng SE lớn hơn giữa jackknife theo khối và SE giữa seed. Khoảng trong ngoặc vuông là phân vị 2,5% và 97,5% từ 1.500 lượt lấy mẫu lại seed và khối. PASS của đỉnh cần cả nút cực đại và hai điểm kề đạt. Không nội suy giữa các nút.

## M07A · Xác nhận mốc chuẩn

Ở L = 16, 630 K, mỗi nhóm ba seed mới chạy 40.000 sweep cân bằng và 100.000 sweep đo (S5). [Bảng xác nhận](../../results/M07/baseline_completion/confirm.csv) cho m bằng 0,20514 ± 0,00236 (FM) và 0,20576 ± 0,00264 (ngẫu nhiên). χₘ tương ứng 0,29125 ± 0,00792 và 0,28787 ± 0,00857 meV⁻¹. m, m², m⁴ và χₘ đều đạt. ESS tối thiểu của m là 173 và 242 sau làm tròn. Dùng riêng FM trên lưới, thay 620 và 630 K bằng S5, giữ các nút S4 (20.000 + 50.000) còn lại. Mốc 625 K có kiểm tra độc lập S5 trong M06, không gộp chuỗi.

| L | T* từ χₘ (K) | Khoảng theo nút (K) | Kết luận |
|---|---:|---:|---|
| 8 | 625 | 620–635 | PASS, kế thừa |
| 12 | 635 | 615–635 | PASS, kế thừa |
| 16 | 625 | 620–630 | PASS, bước 5 K |
| 20 | 625 | 625–635 | INCONCLUSIVE |

L = 20 có ba seed FM S5 mỗi điểm 615, 625, 635 K. m giảm từ 0,2812 qua 0,2106 đến 0,1448. χₘ lần lượt 0,3046 ± 0,0262, 0,4069 ± 0,0258, 0,3916 ± 0,0138 meV⁻¹. Dù ESS tối thiểu tại 615 K khoảng 117, χₘ trôi quá dung sai khi so nửa đầu với toàn bộ phần đo. Khoảng 30,3% lượt chọn cực đại ở biên. Cᵥ lớn nhất ở biên 615 K. Mở rộng một bộ ba S5 tại L = 20 tốn 3,36 tỷ lần thử, L = 24 tốn 5,81 tỷ tại một nhiệt độ. Giữ ngân sách cho M07B.

[Giao Qₘ](../../results/M07/baseline_completion/crossings.csv) của 16–20 là **627,22 K [618,63–631,34]**, sơ bộ với 1.459/1.500 lượt có đúng một nghiệm, 25 thiếu và 16 nhiều nghiệm. Khoảng này có điều kiện trên một nghiệm. Hai cặp 8–12 và 12–16 chỉ đạt 1.149 và 1.042, dưới ngưỡng 1.200. Binder dọc z thiếu đoạn đạt. Tỷ số mômen có thể đạt khi phương sai biên độ trôi vì chúng phụ thuộc các tổ hợp mômen khác nhau. Ba đỉnh tin cậy 625, 635, 625 K không thể hiện sự dịch chuyển đơn điệu. Chưa đủ bốn cỡ để khớp hằng, Ising ν = 0,63002 hay Heisenberg ν = 0,7112 và thử bỏ cỡ nhỏ nhất. Các fit đều NOT RUN. Không gán khoảng Tc khối từ một giao điểm hoặc so sai lệch khối với 653 K thực nghiệm và 660 K ASD.

## Đối chiếu bộ giải

[GNU Octave 9.4 và Numba](../../results/M07/backend_comparison/results.csv) chạy độc lập, L = 4, ba seed mỗi bộ giải. EX05 ở 635 K dùng 10.000 + 20.000 sweep. e bằng −43,478 ± 0,196 và −43,415 ± 0,139 meV/spin. m bằng 0,4531 ± 0,0043 và 0,4485 ± 0,0026. Cả hai đạt tiêu chí từng nhóm, khoảng cách dưới 4 SE kết hợp và dưới dung sai lần lượt 0,5 và 0,015. χₘ, Cᵥ và Qₘ cũng đạt.

Lịch ngắn 2.000 + 5.000 cho EX04 ở 550 K đạt m và χₘ, nhưng chênh e 0,528 meV/spin vượt ngưỡng và χ_A chưa đạt. B05 ở 500 K đạt e, chênh m 0,0256 vượt 0,015. Không suy rộng tương đương cho mọi mô hình. MATLAB thương mại NOT RUN.

## M07B · Cắt lớp và trật tự từ

Tính trước năng lượng trực tiếp cho tám vector góc rồi đối chiếu J(q). Bảng ghi meV/spin cho năng lượng và meV cho tổng. Nhiệt độ là nút ứng viên ở L = 8.

| Mô hình | ΣzJ | e FM | e A | e C | e G | Chỉ báo nhiệt (K) |
|---|---:|---:|---:|---:|---:|---|
| EX01 | 138,996 | −69,746 | −69,746 | 69,250 | 69,250 | Từng mặt 375 [325–375] PASS |
| EX02 | 180,848 | −90,672 | −48,820 | 48,324 | 90,176 | FM 525 [500–525] PASS |
| EX03 | 241,204 | −120,850 | −78,998 | 18,146 | 59,998 | FM 725 [700–725] INCONCLUSIVE |
| EX04 | 181,556 | −91,026 | −108,822 | −11,678 | 89,822 | A 600 [575–600] PASS sau xác nhận |
| EX05 | 223,356 | −111,926 | −87,922 | −32,578 | 110,722 | FM 625 [625–625] PASS trên lưới 25 K |

EX01 tại 200 K cho biên độ trung bình từng mặt 0,777, còn m toàn hộp xấp xỉ 0,264. Các mặt độc lập nên không quy đỉnh này thành Tc sắt từ ba chiều. Tại 500 K, EX04 có m = 0,0665, A = 0,5618 và S(0), S(A), S(C), S(G) lần lượt 2,71, 162,86, 0,52, 0,28. EX05 có m = 0,6113, A = 0,0564 và 192,15, 1,95, 0,60, 0,25. Đó là bằng chứng trực tiếp cho đổi kênh trật tự. Đỉnh A liên quan trật tự Néel. Nieves đã báo phản sắt từ giữa các mặt khi bỏ J₅.

## Thay đổi từng lớp

Thử ±10% cả năm lớp. Mỗi nút có ba seed FM ở L = 8. Lịch 5.000 + 10.000 (S2) chưa đủ cho các đối chiếu đỉnh. [Xác nhận](../../results/M07/sensitivity/confirmation.csv) thay 22 bộ ba quanh đỉnh bằng S4, dùng lại EX05 S4 M06 tại 575–675 K. Cùng bảy nút 550–700 K cách 25 K. Ba nút quanh mỗi đỉnh được chấp nhận đều S4. Ngoài cửa sổ có nút S2, xem trạng thái từng dòng.

| Lớp | T* khi ×0,9 | T* khi ×1,1 | Sᵢ(8) | Khoảng theo nút |
|---|---:|---:|---:|---|
| J₁, J₂, J₃ | Chưa xác nhận | Chưa xác nhận | NA | INCONCLUSIVE |
| J₄ | 650 K | 600 K | −0,40 | [−0,80, −0,40] |
| J₅ | 600 K | 650 K | +0,40 | [+0,40, +0,40] |

Ví dụ S₄ = (600 − 650)/(0,2 × 625). Cùng một nút trong 95% lượt không có nghĩa sai số bằng không. Chỉ một bước nhiệt ở tử đã tương ứng 0,20 đơn vị S. Không suy ra hai đạo hàm bằng nhau về độ lớn. Ở 625 K khi tăng 10%, [hiệu so với EX05](../../results/M07/sensitivity/confirmation_deltas.csv) của (m, e, Cᵥ, A) là (−0,0882, +3,554, −0,0381, +0,0100) cho J₄ và (+0,0644, −3,112, +0,0185, −0,0057) cho J₅. e theo meV/spin, Cᵥ theo meV/spin/K. Không xếp hạng độ nhạy nhiệt của năm lớp khi ba lớp chưa đạt.

## Cạnh tranh J₄–J₅

Hiệu e_A − e_F = 41,852 − 59,648α + 41,800β. Đường bằng năng lượng tại T = 0 qua α = 1,40243 khi β = 1 và β = 0,42574 khi α = 1. Tám góc xác nhận ưu tiên FM cho EX05, B05 (α = 1 và β = 0,5) và A125 (α = 1,25 và β = 1), ưu tiên A cho EX04 và A150 (α = 1,5 và β = 1). Hiệu lần lượt +24,004, +3,104, +9,092, −17,796 và −5,820 meV/spin.

Ở 200 K, B05 có m trung bình 0,781, 0,719 và 0,735 theo khởi tạo FM, A và ngẫu nhiên. ESS nhỏ nhất từng nhóm chỉ 10,5, 5,8 và 3,9. [Phân bố theo seed](../../results/M07/statistics/histograms.csv) và [các khối](../../results/M07/statistics/blocks.csv) cho phép kiểm tra các trạng thái tồn tại lâu. Chẳng hạn seed 76108 có trung bình m theo khối từ 0,406 đến 0,807. Cả chín chuỗi ở 200 K đều không có lần đảo dấu m − A trong phần đo. Sai khác trạng thái đầu là dấu hiệu thư giãn chậm, chưa chứng minh đồng tồn tại pha. Ở 500 K, A125 thiên về m và A150 thiên về A nhưng đại lượng trội đều chưa đạt. Các cực đại thăm dò B05, A125 và A150 ở 300, 500 và 400 K đều INCONCLUSIVE. Chỉ trình bày bản đồ hữu hạn tại điểm đã đo. Suy giảm biên độ khi nóng lên phù hợp với mất trật tự, chưa phân định được mọi vùng thuận từ hoặc bậc chuyển pha.

## Chi phí, giới hạn và M08

627 chuỗi mới, 19.958.016.000 lần thử. 618 chuỗi Numba dùng 19.949.568.000 lần trong 5.929,74 giây theo đồng hồ các lô, chưa tính biên dịch. Chín chuỗi Octave dùng 8.448.000 lần trong 3.116,79 giây lấy mẫu. Có chạy chồng thời gian. Các bài kiểm thử riêng không tính vào chiến dịch. Đã kiểm tra đủ 6.060 tệp ZIP và [SHA-256](../../results/M07/SHA256SUMS). Tệp M07_raw.zip bàn giao ngoài Git.

Độ tin cậy còn giới hạn bởi ba seed, thời gian tự tương quan, phụ thuộc trạng thái đầu, bước lưới và cỡ hữu hạn. L = 24 mới, L = 12 cho mô hình D, ±20%, quét dày, DFT và MnAlC đều NOT RUN. M08 nên ưu tiên xác nhận 615 K ở L = 20, lặp J₄/J₅ trên lưới 5–10 K ở L = 8 và 12, tăng thời lượng và số seed cho B05 với nhiều trạng thái đầu, rồi mới cân nhắc mở rộng bản đồ. Chưa triển khai M08.
