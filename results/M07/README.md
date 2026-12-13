# M07 · Chỉ mục dữ liệu

[Báo cáo](../../milestones/M07_Exchange/REPORT_VI.md) · [Tái lập](../../simulations/M07_exchange/README.md) · [Cấu hình](models.json) · [Nhật ký](../../milestones/M07_Exchange/EXECUTION.log)

| Thư mục | Nội dung |
|---|---|
| [baseline_completion](baseline_completion) | [Nút và seed](baseline_completion/grid.csv), [đỉnh](baseline_completion/peaks.csv), [giao](baseline_completion/crossings.csv), [nhóm mới](baseline_completion/confirm.csv) |
| [exchange_cutoff](exchange_cutoff) | [Năng lượng góc](exchange_cutoff/energy.csv) và [đỉnh S2](exchange_cutoff/peaks.csv). Dùng cột minima như chuỗi ba ký tự |
| [sensitivity](sensitivity) | [Hiệu S2](sensitivity/contrasts.csv), [lưới cập nhật](sensitivity/updated.csv), [xác nhận](sensitivity/confirmation.csv), [hiệu cập nhật](sensitivity/confirmation_deltas.csv), [dịch đỉnh](sensitivity/final_shifts.csv), [độ nhạy cuối](sensitivity/final_response.csv). response và shifts không tiền tố là sàng lọc S2 |
| [competing_exchange](competing_exchange) | [Bản đồ S2](competing_exchange/map.csv) và [các mặt cắt](competing_exchange/scan.csv) |
| [magnetic_order](magnetic_order) | [S(q) và phân cực](magnetic_order/structure.csv) của chuỗi mới |
| [statistics](statistics) | [Chuỗi](statistics/chains.csv), [khối](statistics/blocks.csv), [chẩn đoán](statistics/checks.csv), [quyết định](statistics/decisions.csv), [từng mặt](statistics/layers.csv), [phân bố](statistics/histograms.csv), [chi phí](statistics/cost.csv), [danh mục ZIP](statistics/manifest.csv) |
| [backend_comparison](backend_comparison) | [GNU Octave so với Numba](backend_comparison/results.csv) |
| [mcs](mcs) | plan.json và timings.json cho mỗi lô Numba. Bản ghi half là phần đầu của cùng seed |
| [figures](figures) | Hình từ các CSV, PNG và SVG |

M07_raw.zip ngoài Git, kiểm tra với [SHA256SUMS](SHA256SUMS). Đường dẫn trong ZIP tính từ gốc kho. Quỹ đạo theo sweep gồm e, ba thành phần mỗi vector FM, A, C, G và tỷ lệ chấp nhận. EX01 có thêm tệp layers. Mỗi dòng histogram là một seed và một đại lượng, 40 khoảng đều từ lo đến hi, h0 đến h39 ghi số mẫu. Khối 0–19 theo thời gian. Mọi phép đo tính trên phần sau cân bằng. Đơn vị K, meV/spin, meV⁻¹, meV/(spin K), giây. Trường trống là không áp dụng hoặc không có kết quả.

## Đọc hình

Thanh sai số biểu diễn một SE trừ khi ghi khoảng bootstrap. Dấu × là chưa đạt, đường nối chỉ hướng dẫn mắt. Hình 4 và 12 là giải tích. Các hình còn lại dùng dữ liệu Monte Carlo.

| Hình | Ý nghĩa | Tệp |
|---|---|---|
| 1 | m giảm khi nóng, χₘ tăng quanh vùng đỉnh | [PNG](figures/fig01.png) · [SVG](figures/fig01.svg) |
| 2 | Đỉnh 20³ chưa đạt dù có hai phía | [PNG](figures/fig02.png) · [SVG](figures/fig02.svg) |
| 3 | Đối chứng 635 K cho e, m, χₘ | [PNG](figures/fig03.png) · [SVG](figures/fig03.svg) |
| 4 | J₁ lớn nhất theo tổng FM. Chênh A và FM đổi dấu ở EX04 | [PNG](figures/fig04.png) · [SVG](figures/fig04.svg) |
| 5 | EX01 cần đọc cả biên độ từng mặt | [PNG](figures/fig05.png) · [SVG](figures/fig05.svg) |
| 6 | Năng lượng mỗi spin với các mức cắt | [PNG](figures/fig06.png) · [SVG](figures/fig06.svg) |
| 7 | EX04 dùng A và EX01 dùng từng mặt | [PNG](figures/fig07.png) · [SVG](figures/fig07.svg) |
| 8 | Đỉnh Cᵥ không nhất thiết trùng χ | [PNG](figures/fig08.png) · [SVG](figures/fig08.svg) |
| 9 | EX04 và EX05 có kênh trội khác nhau | [PNG](figures/fig09.png) · [SVG](figures/fig09.svg) |
| 10 | S theo lưới và hiệu m giữa hai mức tại 625 K | [PNG](figures/fig10.png) · [SVG](figures/fig10.svg) |
| 11 | Ứng viên đỉnh trên cùng lưới. J₁–J₃ chỉ là S2 | [PNG](figures/fig11.png) · [SVG](figures/fig11.svg) |
| 12 | Đường bằng năng lượng tại 0 K | [PNG](figures/fig12.png) · [SVG](figures/fig12.svg) |
| 13 | Kênh trội S2 ở điểm đo. Điểm nhỏ ở T cao không xác nhận trật tự vĩ mô | [PNG](figures/fig13.png) · [SVG](figures/fig13.svg) |
| 14 | m và A cạnh tranh khi thay α, β | [PNG](figures/fig14.png) · [SVG](figures/fig14.svg) |
| 15 | ESS và SE cho từng chỉ báo, có cả S2 và S4 | [PNG](figures/fig15.png) · [SVG](figures/fig15.svg) |
