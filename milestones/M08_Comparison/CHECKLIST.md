# M08 · Trạng thái hoàn thành

| Nội dung | Kết quả | Chứng cứ |
|---|---|---|
| M00–07 trên main, chỉ cho phép M08 | Đạt | 338de17, [AGENTS](../../AGENTS.md), [giao thức](../../simulations/M08_comparison/protocol.md) |
| Hồi quy và 9 ZIP M04–07 | Đạt | [Nhật ký trước và sau đổi danh mục](EXECUTION.log) |
| Kiểm lại chuỗi, đỉnh, giao, J4/J5 của M07 | Đạt | [Mã kiểm tra](../../simulations/M08_comparison/audit8.py) |
| Ba seed mới S6 tại 615 K | Đã chạy | [Chuỗi](../../results/M08/statistics/chains.csv), [kênh](../../results/M08/statistics/checks.csv) |
| Đỉnh χₘ L20 | Đạt cục bộ | [Đỉnh](../../results/M08/baseline_completion/peaks.csv), biên bootstrap 29,87% |
| Kiểm ngoại suy và giao | Đã chạy, Tc vô hạn INCONCLUSIVE | [Hồi quy](../../results/M08/baseline_completion/fits.csv), [giao](../../results/M08/baseline_completion/crossings.csv) |
| Xác minh công bố và đơn vị | Đã đối chiếu, Koch chỉ có tóm tắt | [Hồ sơ](SOURCE_VERIFICATION.md), [sổ số liệu](../../data/reference_values.csv) |
| Hình 8, Hình 2, S2 và Hình 4 | Đã số hóa có giới hạn | [Mốc đọc](../../data/digitized/README.md), bản Pasko không có Hình 6 |
| Phân loại và so sánh | Đã thực hiện | [Phương pháp](../../docs/experimental_comparison_method.md), [kết quả](../../results/M08/README.md) |
| Mười tiêu chí và kiểm mã phần mềm | Chỉ Nieves đủ | [Bảng quyết định](../../results/M08/exchange_dataset_qualification/gates.csv) |
| Mở rộng và pilot MnAlC | NOT RUN do thiếu dữ liệu | [Báo cáo thiếu và thư chưa gửi](MNALC_FEASIBILITY.md) |
| PNG và SVG | 13 cặp, Hình 14 không áp dụng | [Chỉ mục](../../results/M08/README.md) |
| Tái lập | Đạt | [51 tệp kiểm SHA-256](../../results/M08/analysis.sha256), [ZIP](../../results/M08/SHA256SUMS) |
| Học liệu | Hoàn thành | [Việt](REPORT_VI.md), [Anh](REPORT_EN.md), [mã](CODE_WALKTHROUGH_VI.md), [34 câu](DEFENSE_QA.md) |
| DFT mới, điều chỉnh J, MATLAB thương mại, gửi thư, M09 | Không thực hiện | Không thay bảng chuẩn hay bộ giải |
