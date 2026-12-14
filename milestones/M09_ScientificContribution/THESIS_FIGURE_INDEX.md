# Danh mục hình và chú giải khoa học

Ưu tiên 3, 4, 6–7, 8–10, 11–14, 16–17, 19–20 cho chương 4. Hình 5 và 18 chỉ để minh họa giới hạn. Tên tệp nguồn tính từ results/M09, trừ khi chỉ rõ mốc khác. Xem [bảng điều kiện](../../results/M09/tables/02_conditions.csv) để tra chính xác seed, số sweep, ESS và cờ mỗi điểm.

Các quét MC dùng Numba, trường 0, biên tuần hoàn. Thanh sai số là ±1 SE nếu không ghi khác. Dấu rỗng báo chưa đạt ở các chuỗi có kiểm định, đường nối chỉ hướng dẫn mắt. M04 là thăm dò, sai số nội bộ ở CSV. Hình 6–9 cùng dùng exchange_sensitivity/grid.csv, χₘ (meV⁻¹) theo nhiệt độ (K), khởi tạo FM, ba seed S4 trên lưới chính 10 K, dấu × cho lưới phụ L8. Hình 11–15 dùng L8, ba seed S3 cho EX05 ngoài 625 K và EX04, S4 cho 625 K và các biến thể trừ điểm thay thế S5 năm seed. Hình 11–14 đo trực tiếp mỗi 25 sweep. Xem [quy ước](../../results/M09/README.md).

## 1. Độ lớn từ độ · [PNG](../../results/M09/figures/01_m.png) · [SVG](../../results/M09/figures/01_m.svg)

m không thứ nguyên giảm khi tăng T (K), chủ yếu do mất đồng hướng. Bên trái chỉ là quét thử L6,8 trong M04/temperature_scan/final_summary.csv. Bên phải dùng baseline_completion/grid.csv cho EX05 L8–20. Đuôi hữu hạn khác 0 không chứng minh trật tự xa.

## 2. Năng lượng mỗi spin · [PNG](../../results/M09/figures/02_energy.png) · [SVG](../../results/M09/figures/02_energy.svg)

Cùng nguồn và cỡ hình 1. e (meV/spin) tăng theo T (K) vì tương quan thuận yếu đi. Giá trị trơn và các cỡ gần nhau không kiểm được riêng sự đổi dấu mz.

## 3. Dao động độ lớn · [PNG](../../results/M09/figures/03_chi.png) · [SVG](../../results/M09/figures/03_chi.svg)

baseline_completion/grid.csv cho χₘ (meV⁻¹) theo T (K). L20 giảm rõ từ 635 đến 645 K khi dao động tập thể suy yếu. Các đỉnh đạt kiểm tra cục bộ. Hai giá trị 625 và 635 K gần nhau, không nội suy đỉnh.

## 4. Vị trí đỉnh và xác suất chọn · [PNG](../../results/M09/figures/04_peaks.png) · [SVG](../../results/M09/figures/04_peaks.svg)

Bảng 3 và bootstrap L20 của M08, M09. Trái là nhiệt độ đỉnh (K) theo L, khoảng 95%. Phải là phần trăm theo nút (K). Tần suất chọn 635 K giữ nguyên, vị trí biên thay đổi. Cv ở L8 và L20 chưa đạt.

## 5. Độ nhạy ngoại suy · [PNG](../../results/M09/figures/05_fit.png) · [SVG](../../results/M09/figures/05_fit.svg)

baseline_completion/fits.csv. Giao trục (K) và khoảng 95% cho ba quan hệ theo hai tập L. Thiếu dịch chuyển đơn điệu khiến bỏ L8 làm thay đổi mạnh hai hồi quy lũy thừa. Chỉ dùng thăm dò, không chọn lớp phổ quát.

## 6. Đáp ứng J₄ ở L8 · [PNG](../../results/M09/figures/06_J4_L8.png) · [SVG](../../results/M09/figures/06_J4_L8.svg)

Tăng hệ số nhân J₄ làm cạnh tranh mạnh, đỉnh 655 xuống 595 K. Điểm 590 K cao hơn trên lưới phụ. Dấu dịch đáng tin trong cửa sổ, độ lớn tùy bước.

## 7. Đáp ứng J₄ ở L12 · [PNG](../../results/M09/figures/07_J4_L12.png) · [SVG](../../results/M09/figures/07_J4_L12.svg)

Đỉnh 665 xuống 595 K. Dù sai phân trung tâm lớn hơn L8, đỉnh ở nhánh 0,9 rộng. Chưa phân giải được hiệu giữa cỡ.

## 8. Đáp ứng J₅ ở L8 · [PNG](../../results/M09/figures/08_J5_L8.png) · [SVG](../../results/M09/figures/08_J5_L8.svg)

Đỉnh từ 605 lên 645 K khi ghép thuận tăng. Nút 600 K dùng năm seed độc lập thay cho bộ ba có độ trôi. Cửa sổ 5 K có xác suất chạm biên cao.

## 9. Đáp ứng J₅ ở L12 · [PNG](../../results/M09/figures/09_J5_L12.png) · [SVG](../../results/M09/figures/09_J5_L12.svg)

Đỉnh 605 lên 655 K. Hai nút 595 và 605 K nhánh yếu gần nhau trong sai số. Kết luận dấu vững hơn vị trí từng đỉnh.

## 10. Hệ số đáp ứng · [PNG](../../results/M09/figures/10_response.png) · [SVG](../../results/M09/figures/10_response.svg)

exchange_sensitivity/response.csv và contrasts.csv. Trục ngang không đơn vị, từng hàng là lớp, L và bước K. Thanh đậm 95% bootstrap, thanh mảnh là kịch bản lưới. Hai dấu ngược nhau hợp với khe FM–A. Chưa đủ chứng cứ xếp hạng.

## 11. Tương quan theo lớp · [PNG](../../results/M09/figures/11_correlations.png) · [SVG](../../results/M09/figures/11_correlations.svg)

Bảng 5. Cₙ và C₄−C₅ không đơn vị theo K. EX05 giữ C₁ rõ ở 900 K do tương tác gần mạnh. Các mô hình D có C₄ dưới C₅ trong cửa sổ đã đo. Lấy chuỗi dài tại 600 K của J5lo. C gần 0 chỉ nói về trung bình tích vô hướng.

## 12. Đóng góp trao đổi · [PNG](../../results/M09/figures/12_shell_energy.png) · [SVG](../../results/M09/figures/12_shell_energy.svg)

Bảng 6. eₙ (meV/spin) theo K. Lớp 1 hạ năng lượng nhiều nhất, lớp 4 gây chi phí dương suy giảm nhanh khi nóng lên. Các điểm EX05 này đạt. Không diễn giải eₙ như năng lượng tự do.

## 13. Tổng và dị hướng · [PNG](../../results/M09/figures/13_total.png) · [SVG](../../results/M09/figures/13_total.svg)

Bảng 6. e, e trao đổi và e dị hướng (meV/spin) theo K. Hai đường bên trái gần nhau vì ku nhỏ. Nhiệt độ cao tiến gần −ku/3 do hướng gần đẳng hướng. 100–600 K thành phần dị hướng chưa đạt, dù tổng khép kín.

## 14. Ảnh hưởng cắt lớp · [PNG](../../results/M09/figures/14_cutoff.png) · [SVG](../../results/M09/figures/14_cutoff.svg)

Bảng 5. C₄ và C₅ theo K âm cho EX04, dương cho EX05 tại 300 K. Ghép gián tiếp cho phép C₅ khác 0 ngay cả khi J₅ bị loại. Đầu A và FM khác nhau, EX04 tại 600 K chưa đạt hai kênh này.

## 15. Chỉ báo trật tự · [PNG](../../results/M09/figures/15_order.png) · [SVG](../../results/M09/figures/15_order.svg)

magnetic_order/order.csv. Biên độ FM,A,C,G không đơn vị theo K. EX05 thiên FM, EX04 thiên A vì đổi dấu khe. Biên độ A ở 300,600 K của EX04 và m ở 100 K của EX05 chưa đạt. Không suy nhiệt độ Néel.

## 16. Phổ ứng viên · [PNG](../../results/M09/figures/16_structure.png) · [SVG](../../results/M09/figures/16_structure.svg)

magnetic_order/structure.csv. S(q) không đơn vị thang log theo K, L12 S4 cho J4hi và J5hi. Mode đồng nhất lớn hơn hài sáu ô do ghép hiệu dụng còn thuận. Chỉ đo năm q, không bác bỏ phổ neutron mẫu thật.

## 17. Đường suy biến và J(q) · [PNG](../../results/M09/figures/17_boundary.png) · [SVG](../../results/M09/figures/17_boundary.svg)

magnetic_order/boundary.csv, gaps.csv, fourier.csv. Trái β theo α, hai hệ số nhân không đơn vị. Phải J theo meV trên qz/π. Đổi dấu độ dốc theo cos qz làm đổi đầu cực đại. Đại số 0 K, không có sai số MC, không dùng làm biên pha nhiệt.

## 18. Ưu thế rời rạc · [PNG](../../results/M09/figures/18_map.png) · [SVG](../../results/M09/figures/18_map.svg)

magnetic_order/map_M07.csv. Nhiệt độ K và mô hình L8, chỉ báo phân loại M07 dùng cờ và khoảng cách giữa biên độ có xét SE. A150 thiên A ở 600–700 K còn A125 thiên FM tại các điểm 600,650,700 K. Ô trống chưa đo, dấu chéo chưa phân biệt. Tín hiệu yếu ở nhiệt cao không chứng minh pha bền.

## 19. Độ nhạy khởi tạo · [PNG](../../results/M09/figures/19_diagnostics.png) · [SVG](../../results/M09/figures/19_diagnostics.svg)

statistics/starts.csv. EX05 L8 625 K S4, FM, ngẫu nhiên, A. Trái trung bình theo biến, phải ESS tối thiểu thang log. m ổn định nhưng mz dưới 100 do xoay tập thể chậm. Không áp kết luận khởi tạo này cho L20.

## 20. So sánh công bố · [PNG](../../results/M09/figures/20_literature.png) · [SVG](../../results/M09/figures/20_literature.svg)

Bảng 7 và M08/theoretical_comparison/derived.csv. Phân cực 300 K (T) theo mẫu với khoảng 95% M05 L8, nhiệt độ (K) theo at.% C từ Javaid, Kim và Pasko. Nền Mn dư có thể đổi chiều so với thêm C. Khác phương pháp, không có sai số nguồn đồng nhất và không suy J(C).
