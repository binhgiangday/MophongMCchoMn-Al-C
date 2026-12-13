# Điều kiện mở rộng sang MnAlC

**Chưa đủ dữ liệu cho mô phỏng vật lý mới.** [Bảng chấm từng điều kiện](../../results/M08/exchange_dataset_qualification/gates.csv) dùng V khi đủ, P khi biết một phần, U khi chưa xác lập. Cả mười cột phải là V. Chỉ Nieves2017 đã có từ M00 đạt điều kiện. Trường hợp Javaid có đủ tính chất tham khảo vẫn bị khóa ở cấp tương tác. Không triển khai bộ giải mới, không có benchmark, pilot, quét nhiệt hay Hình 14.

## Vì sao thiếu thông tin

Với spin đơn vị, năng lượng cặp có thể viết

$$E=-\tfrac12\sum_{i,j,\mathbf R} \mathbf s_i^\top \mathbf J_{ij}(\mathbf R)\mathbf s_j
-\sum_i k_i(\mathbf s_i\cdot\hat n_i)^2.$$

Tổng này chứa hai chiều của mỗi liên kết. Cần ánh xạ từ tọa độ nguyên tử sang chỉ số spin, cả vectơ tịnh tiến sang ô bên cạnh và quan hệ nghịch đảo $J_{ji}(-R)=J_{ij}(R)^\top$. Mômen toàn ô là tổng vectơ $\sum_i |\mu_i|\mathbf s_i$. Nếu hướng đã là −z, nhân thêm mômen âm sẽ đảo dấu lần nữa. Cần biết liệu tham số trao đổi đã chứa độ lớn mômen.

- Một Mn thay Al đổi cả loại láng giềng và dấu của hình chiếu từ. Xen kẽ C làm biến dạng cục bộ và thay đổi cấu trúc điện tử. Bốn nguyên tử sai vị trí trong một trăm vị trí Al tương ứng 4% phân mạng Al, dù toàn mẫu không C chỉ có 52 at.% Mn. Hai nguyên tử C trong 202 nguyên tử làm thay đổi mẫu số.
- Trên S2 trên cùng, ba tâm đọc được gần (2,750 Å, 13,92 meV), (3,475 Å, 10,48 meV), (3,890 Å, 6,82 meV). Hai vùng còn lại có các dấu chồng nhau. Diện tích đám điểm không xác định số liên kết. Hai cặp có thể bằng khoảng cách nhưng một cặp gần C và cặp kia xa C. Đổi chỗ đầu mút giữa các liên kết thay đổi trường cục bộ mà có thể giữ nguyên hình chiếu J(d). J4, J5 tương ứng với mô hình năm lớp không được xác lập từ hình này. Để NA.
- Tổng J₀ cho một phương trình nhiều ẩn. Ngay cả trong ví dụ hai lớp, tăng J₁ thêm δ và giảm J₂ đi z₁δ/z₂ vẫn giữ tổng. Suy ngược từ Tc MFA mất thêm thông tin. Không lấy các biến thể D của M07 làm hàm lượng C.

## Kiểm tra độc lập quy ước

Kiểm mã nguồn thay vì suy hệ số từ tỉ số hai con số.

1. [TB2J 0.7.6 trên PyPI](https://pypi.org/project/TB2J/0.7.6/), wheel SHA-256 `5f560c63a93bf7cbe3bca464434d8e4e8541e6cbecb213bd50abd3a9de805991`. Trong `TB2J/io_exchange/io_vampire.py` dòng 43–56, bộ xuất duyệt (R,i,j) và ghi thành phần tensor theo `Jtensor[i,j]*2.0/J` với J là đơn vị joule của ASE. Dòng 84–92 dùng chuẩn vectơ cho độ lớn và hướng chuẩn hóa. Phải kiểm cả tệp dị hướng vì bộ xuất có thể để hệ số mặc định bằng không.
2. [VAMPIRE v6.0, mã 4c9651d](https://github.com/richard-evans/vampire/tree/4c9651daecc86c3e6b6df0c8055fcd9e89fd900c). Đọc `src/exchange/unroll.cpp` dòng 92–102 chia cho mômen, `src/exchange/energy.cpp` 102–106 có dấu âm trong tích cục bộ, `src/statistics/energy.cpp` 162, 178 khôi phục mômen và chia đôi tổng năng lượng trao đổi hai chiều. Cặp vô hướng J>0 có năng lượng song song thấp hơn phản song song 2J khi mỗi cặp chỉ tính một lần.
3. Điều đó xác nhận hành vi mặc định của phần mềm. Bài báo chưa cho biết S2 vẽ trước hay sau chuyển, đã lọc tương tác nào, có thay tệp UCF hoặc tự viết mã chuyển hay không. Không nhân đôi điểm S2. Không vay dị hướng Nieves để bù dữ liệu thiếu.

## Dữ liệu cần xin

[Nhật ký tra cứu](../../results/M08/literature_verification/search.csv) ghi các truy vấn, lỗi truy cập và kết quả thực. Mục khả dụng dữ liệu tr. 6 của Javaid nêu cung cấp theo yêu cầu. Không thấy ma trận trong các vị trí kiểm tra. Tình trạng này có thể thay đổi. [Danh mục thiếu](../../results/M08/mnalc_feasibility/missing.csv) liên kết tệp cần xin với mục đích.

Sau khi nhận dữ liệu, cần kiểm đếm nguyên tử và spin riêng, dựng liên kết nghịch đảo với tịnh tiến, so năng lượng FM và trạng thái có Mn sai vị trí ngược chiều. Đối chiếu ΔE cục bộ với tính lại toàn hệ, xác suất Metropolis, từ độ có trọng số, seed và ví dụ chuẩn của tác giả. Chỉ sau các bước này mới bàn tới quét nhiệt.

## Draft for the researcher · unsent

**Subject — Request for reproducibility files for Mn–Al and Mn–Al–C, JMMM 621, 172921**

Dear Professor Lee,

I am studying finite-size effects in atomistic Monte Carlo calculations for τ-MnAl and would like to compare with your 2025 paper and supplement. Would you be willing to share the numerical inputs behind Table 1 and Figure S2 for Mn100Al100, Mn104Al96 and Mn104Al96C2, or point me to a public archive?

In particular, I would appreciate the relaxed cell vectors and coordinates with species and spin indices, antisite and interstitial labels, reference spin directions and moment magnitudes, and the TB2J exchange.out or equivalent indexed pair lists including cell translations, tensor components, units, reciprocal pairs, filtering thresholds and cutoff. Could you clarify the Hamiltonian, pair counting, spin normalization and whether Figure S2 shows values before or after any rescaling for VAMPIRE?

If available, the conversion script and actual VAMPIRE unit-cell, material and input files would help establish the site anisotropies, easy axes, applied field, boundary conditions, simulation dimensions, sampling schedule, definition of magnetization and criterion for Tc. A small reference energy or benchmark output would also help us validate the mapping.

Please let me know how you would like these materials cited and whether redistribution is permitted. Thank you for considering this request.

Kind regards,
[Researcher name and affiliation]
