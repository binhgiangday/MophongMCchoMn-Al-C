# Checklist Milestone 1

| Trạng thái | Công việc | Bằng chứng |
| --- | --- | --- |
| Hoàn tất | Tạo nhánh M01 từ main sau PR #1, cập nhật phạm vi trong AGENTS và giữ các ràng buộc khoa học | Base và lệnh chạy trong [nhật ký](EXECUTION.log) |
| Hoàn tất | Báo cáo Việt–Anh, cấu trúc L1₀, 26 độ dời, Hamiltonian và suy dẫn MCMC, đại lượng FM/AFM | [Báo cáo Việt](REPORT_VI.md), [báo cáo Anh](REPORT_EN.md), [cơ sở tính toán](../../docs/theory_monte_carlo.md) |
| Hoàn tất | Mã giả cân bằng, đo, quét nhiệt, seed và tiếp tục từ checkpoint | [Mã giả](../../docs/algorithm_pseudocode.md) |
| Hoàn tất | Đặc tả 15 hàm MATLAB và kế hoạch hội tụ, tự tương quan, Binder | [Đặc tả hàm](../../docs/matlab_function_specification.md), [kế hoạch hội tụ](../../docs/convergence_plan.md) |
| Hoàn tất | 30 câu hỏi bảo vệ | [Câu hỏi và trả lời](DEFENSE_QA.md) |
| PASS | Giải tích M01 trên 6³, gồm FM và A/C/G-AFM, hai cutoff và biến thiên cục bộ | [Mã kiểm thử](../../tests/test_analytic_configurations.m), [nhật ký](EXECUTION.log) |
| PASS | Hồi quy dữ liệu M00 trên Octave | [Nhật ký](EXECUTION.log) |
| Bị chặn | Mở toàn văn qua DOI Nieves và Metropolis trong M01 | Proxy CONNECT 403. Nieves dùng hồ sơ xác minh M00, Metropolis dùng thông tin thư mục từ đề bài |
| NOT RUN | Kiểm thử MATLAB | Không có trình thực thi trong môi trường |
| Chờ mốc sau | Xây bộ giải, lấy mẫu Monte Carlo và kiểm tra hội tụ, xác định nhiệt độ trật tự | [Kế hoạch hội tụ](../../docs/convergence_plan.md) |
| Chờ xác minh | Dữ liệu trao đổi cho MnAlC và các bộ khác | [Sổ nguồn](../../data/source_registry.csv) |
