# Finite-temperature magnetic ordering and exchange-interaction sensitivity in τ-MnAl: An atomistic Monte Carlo study

**INCONCLUSIVE · Chưa sẵn sàng gửi.** Bản đề cương nội bộ. Chưa chọn tác giả, chưa liên hệ tạp chí.

## Working abstract

We examine how competing interplane exchange interactions affect finite-size magnetic ordering in ideal τ-MnAl. The classical unit-spin Hamiltonian uses the five-shell interaction set of Nieves et al. with a fixed uniaxial anisotropy. We compare finite-lattice magnetization fluctuations, shell-resolved correlations and energy contributions under periodic boundary conditions. The maxima of the magnetization-magnitude fluctuation estimator occur at grid points between 625 and 635 K for linear sizes of 8, 12, 16 and 20 cells. Increasing the magnitude of the antiferromagnetic fourth-shell interaction lowers the peak, whereas increasing the positive fifth-shell interaction raises it at both sizes examined for sensitivity. On the eight-cell lattice at 625 K the fourth shell retains a positive correlation and contributes a positive exchange energy. The qualitative responses survive conditional block resampling. The relative ranking of their magnitudes, finite-size dependence and thermodynamic-limit transition temperature remain unresolved. The analysis isolates sensitivity to individual Hamiltonian parameters. Extending it to carbon-bearing samples requires composition-specific interactions and structural information.

**Keywords** · τ-MnAl, classical Heisenberg model, Monte Carlo, exchange competition, finite-size effects, spin correlations.

## Cấu trúc và bằng chứng

1. Đặt câu hỏi về cạnh tranh giữa các lớp nối mặt. Đối chiếu Nieves 2017, Sato 2019–2020, Javaid 2025, Kim 2022 và tình trạng công bố gần nhất. Giải thích giới hạn của lựa chọn mô hình FM.
2. Trình bày hằng số, dựng láng giềng, kiểm chứng bộ giải, lịch chạy và cách chọn đỉnh. Công khai seed, lưới, tự tương quan, lấy mẫu lại và các trường hợp chưa kết luận. Tách nội suy khỏi chọn nút.
3. Trình bày sườn nóng và ước lượng đỉnh, so các lựa chọn ngoại suy. Đưa kết quả phụ thuộc kích thước vào phân tích độ bền của kết luận.
4. Trình bày mức đáp ứng khi nhân một lớp với 0,9 và 1,1. So tương quan, năng lượng cùng nhịp lấy mẫu và phổ cấu trúc. Đối chiếu khoảng cách năng lượng hai ứng viên ở 0 K.
5. Thảo luận giới hạn nhận dạng tham số từ dữ liệu nhiệt, các trạng thái điều biến ngoài bộ bốn vectơ và dữ liệu cần có cho MnAlC.

|Hình đề xuất|Dữ liệu M09|Thông điệp cần kiểm|
|---|---|---|
|1|magnetic_order/gaps.csv|Bỏ lớp 5 làm đổi dấu hiệu năng lượng giữa hai ứng viên|
|2|baseline_completion/grid.csv và bootstrap.csv|Đỉnh trên lưới và độ bất định theo cỡ|
|3|exchange_sensitivity/response.csv và contrasts.csv|Dấu bền trong phạm vi đã xét, chưa xếp hạng|
|4|shell_correlations và shell_energies|Chi phí năng lượng lớp 4 và kiểm tra tổng|
|5|magnetic_order/structure.csv và statistics/starts.csv|Độ tin cậy theo mode và trạng thái ban đầu|

## Phản biện cần giải quyết trước khi gửi

- **Trùng lặp.** Tái hiện đổi trật tự khi cắt lớp đã có ở Nieves. Kiểm chứng thuật toán là điều kiện phương pháp. Câu hỏi tiềm năng nằm ở liên hệ định lượng giữa đáp ứng nhiệt độ và tương quan phân lớp. Chưa có căn cứ tuyên bố đầu tiên trên thế giới.
- **Phụ thuộc cửa sổ.** Cần đặt trước lưới chung rộng hơn, kiểm phân bố đỉnh ở hai biên, thử biên độ nhiễu nhỏ hơn và ít nhất một cỡ bổ sung. Kiểm đồng thời các hiệu ghép cặp.
- **Định hướng chậm.** Cần thêm bằng chứng từ chuỗi độc lập và ESS theo từng mode, xử lý 11/41 kênh chưa đạt và EX04. Việc khép năng lượng không giải quyết vấn đề này.
- **Tính đúng vật lý.** Kiểm các vectơ điều biến phù hợp, độ trật tự và điều kiện mẫu. Không dùng nhiệt độ khối hoặc hiệu ứng C làm kết luận chính.
- **Khả năng tái lập.** Hoàn thiện lưu trữ thô, đối chiếu lại 12 ZIP và quyền tái sử dụng hình, kiểm phiên bản xuất bản và tác giả. Chỉ cân nhắc gửi sau rà soát độc lập cùng giảng viên. Các phép tính đề xuất chưa thực hiện trong M10.
