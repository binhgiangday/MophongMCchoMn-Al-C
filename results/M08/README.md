# M08 · Chỉ mục kết quả

[Báo cáo](../../milestones/M08_Comparison/REPORT_VI.md) · [Tái lập](../../simulations/M08_comparison/README.md) · [Nhật ký](../../milestones/M08_Comparison/EXECUTION.log) · [Mã băm 51 tệp](analysis.sha256)

| Nhóm | Bảng số và tài liệu |
|---|---|
| Hoàn thiện MnAl | [Kế hoạch](baseline_completion/plan.json), [quyết định S6](baseline_completion/decisions.csv), [lưới](baseline_completion/grid.csv), [đỉnh](baseline_completion/peaks.csv), [giao](baseline_completion/crossings.csv), [khớp thử](baseline_completion/fits.csv) |
| Thống kê | [Chuỗi](statistics/chains.csv), [khối](statistics/blocks.csv), [kênh](statistics/checks.csv), [1.500 lượt chọn đỉnh](statistics/bootstrap_nodes.csv) |
| Nguồn | [Tài liệu và mã băm](literature_verification/sources.csv), [tra cứu](literature_verification/search.csv), [sổ giá trị](../../data/reference_values.csv), [phân quyền](../../data/source_registry.csv) |
| Thực nghiệm | [Mẫu](../../data/experimental/samples.csv), [số đo](../../data/experimental/measurements.csv), [khả năng so sánh](experimental_comparison/comparability.csv), [miền các nhánh](experimental_comparison/branch_windows.csv) |
| Lý thuyết | [Công bố](../../data/literature/published.csv), [thành phần](theoretical_comparison/composition.csv), [MC dự án](theoretical_comparison/project_mc.csv), [suy ra](theoretical_comparison/derived.csv) |
| Đọc hình | [Chuẩn hóa](../../data/digitized/normalized.csv), [Pasko](../../data/digitized/pasko_F4.csv), [Javaid](../../data/digitized/javaid_S2.csv), [hiệu chuẩn](../../data/digitized/README.md) |
| Trao đổi và MnAlC | [Mười điều kiện](exchange_dataset_qualification/gates.csv), [dữ liệu thiếu](mnalc_feasibility/missing.csv), [đánh giá và thư nháp](../../milestones/M08_Comparison/MNALC_FEASIBILITY.md) |

Nhiệt độ tính bằng K, e theo meV/spin, χₘ theo meV⁻¹, Cv theo meV/(spin K), thời gian theo giây. Khoảng trống hay NA là thiếu hoặc không áp dụng. Các ô trạng thái độc lập theo đại lượng. Chỉ số low/high của đỉnh là phân vị vị trí rời rạc. Đơn vị hậu tố T trong J_T, delta_T là tesla.

Kho thô ngoài Git tại `results/M08/M08_raw.zip` (118.200.100 byte), [SHA256SUMS](SHA256SUMS), [336 thành viên](statistics/manifest.csv). Đường dẫn trong ZIP tính từ gốc kho. Mỗi seed trong `results/M08/raw/` có 56 đoạn, mỗi đoạn gồm meta.json và chain.npz. Bốn tệp wave*.json lưu thời gian và số lần thử từng đợt. Các ZIP M04–07 vẫn ở thư mục mốc tương ứng.

## Hình theo số yêu cầu

| Số | Nội dung | Ảnh | Vector |
|---:|---|---|---|
| 1 | Từ độ MC của MnAl | [PNG](figures/01_current.png) | [SVG](figures/01_current.svg) |
| 2 | So sánh M(T)/M(0) | [PNG](figures/02_normalized.png) | [SVG](figures/02_normalized.svg) |
| 3 | Từ độ ở 300 K | [PNG](figures/03_room_temperature.png) | [SVG](figures/03_room_temperature.svg) |
| 4 | Đỉnh hữu hạn và mốc tài liệu | [PNG](figures/04_finite_size.png) | [SVG](figures/04_finite_size.svg) |
| 5 | Nhiệt độ theo thành phần | [PNG](figures/05_composition.png) | [SVG](figures/05_composition.svg) |
| 6 | Ba siêu ô Javaid | [PNG](figures/06_javaid.png) | [SVG](figures/06_javaid.svg) |
| 7 | Tc trường trung bình của Kim | [PNG](figures/07_kim_tc.png) | [SVG](figures/07_kim_tc.svg) |
| 8 | Từ độ và dị hướng của Kim | [PNG](figures/08_kim_properties.png) | [SVG](figures/08_kim_properties.svg) |
| 9 | Nhánh nung và nguội Pasko | [PNG](figures/09_pasko.png) | [SVG](figures/09_pasko.svg) |
| 10 | Trao đổi theo khoảng cách Javaid | [PNG](figures/10_exchange.png) | [SVG](figures/10_exchange.svg) |
| 11 | Điều kiện sử dụng dữ liệu | [PNG](figures/11_eligibility.png) | [SVG](figures/11_eligibility.svg) |
| 12 | Độ trôi tại 615 K | [PNG](figures/12_drift.png) | [SVG](figures/12_drift.svg) |
| 13 | Bất định lấy mẫu | [PNG](figures/13_uncertainty.png) | [SVG](figures/13_uncertainty.svg) |

Hình 14 không áp dụng do chưa đủ dữ liệu chạy MnAlC.
