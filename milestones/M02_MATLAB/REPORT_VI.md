# Milestone 2 — Bộ giải nguyên tử Monte Carlo MATLAB/Octave

M02 triển khai đủ 15 hàm cho mô hình Heisenberg cổ điển của τ-MnAl. Chương trình nạp dữ liệu Nieves đã xác minh từ CSV/JSON, dựng biên tuần hoàn, chạy Metropolis tuần tự, lưu trace theo sweep và có thể tiếp tục từ checkpoint. Các hàm, kích thước mảng và công thức được giải thích từng bước trong [hướng dẫn đọc mã tiếng Việt](CODE_WALKTHROUGH_VI.md).

## Mô hình và quy ước

Mỗi ô nguyên thủy tứ phương có một spin hiệu dụng đơn vị. Năng lượng theo meV là $H=-\frac12\sum_{i,j}J_{ij}\mathbf s_i\cdot\mathbf s_j-k_u\sum_i s_{iz}^2$, với trường ngoài bằng 0 và không có tương tác lưỡng cực. Danh sách láng giềng có hướng nên hệ số $1/2$ dùng trong tổng năng lượng. Khi đổi một spin, hai hướng của liên kết cùng thay đổi và hệ số này triệt tiêu. Mômen 2.296 μB dùng để quy đổi từ độ. J theo dữ liệu đã lấy cho spin đơn vị. Năm lớp là mặc định; cutoff thấp hơn thay đổi Hamiltonian có chủ đích. [Hồ sơ xác minh Nieves](../../docs/source_verification_nieves2017.md) · [DOI](https://doi.org/10.1103/PhysRevB.96.224411)

Mỗi sweep thử N lần chọn vị trí ngẫu nhiên có hoàn lại. Đề xuất đều trên cầu, so $\log U$ với $-\Delta E/k_BT$ ở nhánh tăng năng lượng. Mọi cập nhật được nhìn thấy ngay trong lần thử kế tiếp. Năng lượng và các tổng từ độ được cập nhật lũy kế, kiểm tra trực tiếp theo lịch, và ghi theo sweep sau cân bằng. Hàm quan sát dùng mẫu số R trong phương sai tổng thể, phân biệt $\chi_z$ và $\chi_{|z|}$, và quy đổi riêng từ độ A/m và phân cực từ T. Hệ số $\chi$ trong bảng dưới là giảm gọn (meV⁻¹). Các phép đo có thứ tự được giữ cho phân tích tương quan. [Mã và cách chạy](../../matlab/README.md)

## Kiểm thử thực tế

| Kiểm tra | Kết quả GNU Octave 9.4.0 |
| --- | --- |
| M00 dữ liệu và M01 cấu hình giải tích | PASS |
| Mạng 6³, 26 hướng, khoảng cách, nghịch đảo, biên và đầu vào sai | PASS |
| Chuẩn spin, trật tự FM/A/C/G và mômen của 12.000 hướng ngẫu nhiên | PASS |
| Năm năng lượng tham chiếu, hai cutoff và 120 đề xuất cục bộ | PASS, sai lệch $\Delta E$ lớn nhất $3.41\times10^{-11}$ meV |
| Metropolis phát lại từ cùng seed, tính lại H ở từng lần thử | PASS, 6/48 lần được chấp nhận trong bài kiểm tra |
| Quan sát tổng hợp và đường cong đỉnh/giao Binder tổng hợp | PASS |
| Tích hợp, số mẫu, tệp, seed, tiếp tục sau sweep 3 và 7 | PASS, trace, trạng thái cuối và rng trùng lần chạy liên tục |
| MATLAB | NOT RUN, thiếu trình thực thi |

Lần thử đầu dừng vì phép kiểm tra thông báo lỗi đòi chuỗi ký tự khác cách Octave mô tả kích thước sai. Đã chuẩn hóa chẩn đoán trong bộ giải. Lần chạy trọn bộ mất **1.199 s**, mã thoát **0**. Dữ liệu tổng hợp chỉ xuất hiện trong kiểm thử. [Nhật ký lệnh và đầu ra](EXECUTION.log)

## Smoke test sơ bộ, chưa hội tụ

Chạy đúng cấu hình yêu cầu với năm nhiệt độ trên mạng $6^3$, năm lớp, 200 sweep cân bằng, 500 sweep đo, stride 1, khởi tạo FM dọc z độc lập và seed 42–46. Mỗi nhiệt độ có 151.200 lần thử, 500 mẫu đo ở sweep 201–700. Tỷ lệ chấp nhận tính trên cả hai giai đoạn. [Cấu hình JSON](../../simulations/M02_smoke_test/config.json)

| T (K) | Seed | ⟨‖m‖⟩ | ⟨abs(mz)⟩ | e (meV/spin) | χz (meV⁻¹) | χabs (meV⁻¹) | Cv (meV/spin/K) | Binder z |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100 | 42 | 0.941862 | 0.935731 | −102.916 | 0.001034 | 0.001034 | 0.091618 | 0.666604 |
| 300 | 43 | 0.814844 | 0.783944 | −83.915 | 0.019883 | 0.019883 | 0.137027 | 0.661774 |
| 600 | 44 | 0.419690 | 0.268374 | −44.507 | 0.035762 | 0.035762 | 0.224085 | 0.532621 |
| 700 | 45 | 0.282217 | 0.155086 | −31.975 | 0.113092 | 0.028063 | 0.097527 | 0.304276 |
| 900 | 46 | 0.139811 | 0.060697 | −19.354 | 0.016139 | 0.006180 | 0.034371 | 0.026749 |

| T (K) | ⟨‖mA‖⟩ | ⟨‖mC‖⟩ | ⟨‖mG‖⟩ | Chấp nhận | Thời gian trong hàm (s) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 100 | 0.027872 | 0.021338 | 0.012228 | 3.833% | 15.584 |
| 300 | 0.076592 | 0.034786 | 0.022587 | 13.220% | 15.918 |
| 600 | 0.102961 | 0.055096 | 0.034680 | 37.428% | 16.837 |
| 700 | 0.105551 | 0.060350 | 0.038460 | 48.655% | 16.889 |
| 900 | 0.100610 | 0.066983 | 0.043840 | 62.933% | 16.581 |

Tổng thời gian thực **82.015 s** cho **756.000** lần thử, khoảng **9.22 nghìn lần thử/s** trên môi trường đã ghi. Năm tệp MAT lưu cả trạng thái đầu/cuối của rng, cấu hình chính xác, spin cuối và trace. Số đo so le có hướng, độ cảm so le, đơn vị SI và các thông số đều có trong kết quả đầy đủ. Octave thiếu bộ công cụ đồ họa. Đồ thị đã được vẽ từ CSV bằng Matplotlib 3.10.8. [Tệp và đơn vị](../../results/M02/README.md) · [Bảng CSV](../../results/M02/smoke/summary.csv) · [Đồ thị](../../results/M02/smoke/observables.png)

## Giới hạn

Mỗi nhiệt độ chỉ có một seed, một kích thước và lưới T thưa. Trace vẫn có tương quan, nên M02 chưa cung cấp thanh sai số cho smoke test. Kết quả là phép chạy kiểm tra luồng, chưa kiểm chứng hội tụ, trạng thái cơ bản hay nhiệt độ Curie. Không có phép so sánh định lượng với thực nghiệm. Hàm xác định nhiệt độ trả đỉnh/giao hữu hạn và cờ chất lượng lưới, được kiểm tra bằng đường tổng hợp. Trường khoảng tin cậy mang NaN vì M02 chưa lấy lại mẫu qua các seed cho phép ước lượng này. Chiến dịch kiểm chứng độc lập của M03 và các phép chạy sản xuất nằm ngoài M02.
