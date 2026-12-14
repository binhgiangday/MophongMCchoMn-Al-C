# Tám bảng đề nghị

Dùng số chữ số phù hợp SE khi đưa vào chương chính. CSV giữ độ chính xác phục vụ tính lại. Đưa các dòng đầy đủ vào phụ lục.

| Bảng | Chương và cách đọc |
|---|---|
| [1. Vật liệu](../../results/M09/tables/01_material.csv) | 2. Nguồn, đơn vị gốc và quy đổi. Chỉ ku có use=active được dùng |
| [2. Điều kiện](../../results/M09/tables/02_conditions.csv) | 3–4. L là số ô mỗi cạnh, T theo K. Chọn đúng metric và dòng PASS. Không có lịch tốt cho mọi biến. Thử S3 ngoài vùng đỉnh, S4 cho L8,12 quanh đỉnh, S5 cho L20 645 K. Phải kiểm lại khi đổi điều kiện |
| [3. Đỉnh](../../results/M09/tables/03_peaks.csv) | 4. N, nút theo K, đỉnh, khoảng chọn 95%, nửa bước trái/phải và tần suất biên. Không dùng Cv chưa đạt |
| [4. Độ nhạy](../../results/M09/tables/04_models.csv) | 4. Mỗi bộ ba có chung S, thấp/nền/cao là ba J theo meV. Lưới 5 K báo riêng. Xem cả cột edge |
| [5. Tương quan](../../results/M09/tables/05_correlations.csv) | 4. C₁–C₅ không đơn vị và hiệu ghép cặp C₄−C₅ với SE, phân vị 95%, cờ. Không nhầm C₂ với C2 so le trong tệp mômen |
| [6. Năng lượng](../../results/M09/tables/06_energies.csv) | 4. en1–5, ex, ea, et theo meV/spin. numerical kiểm đồng nhất đại số. Đọc cờ thống kê riêng |
| [7. Tài liệu](../../results/M09/tables/07_literature.csv) | 1 và 4. Tra thành phần, phương pháp, T đo, trường và vị trí gốc. NA khi không có đối chiếu trực tiếp |
| [8. Luận điểm](../../results/M09/tables/08_claims.csv) | 5. Từng phát biểu, số liệu, hình, bất định, giới hạn và mức sử dụng cho đồ án hoặc bài báo |

Bảng 2, 5 và 6 giữ cả các lần kiểm, kể cả S4 và S5 của J5lo ở 600 K. Khi so đỉnh dùng S5 tại nút đó. Không ghép hai nhóm để thu hẹp khoảng.
