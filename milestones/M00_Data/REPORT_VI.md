# Milestone 0 — Chuẩn hóa dữ liệu đầu vào cho τ-MnAl

## 1. Mục tiêu và phạm vi

Chuẩn bị dữ liệu cho đề tài mô phỏng Monte Carlo nguyên tử về sự phụ thuộc nhiệt độ của tính chất từ trong nam châm vĩnh cửu Mn–Al–C. Giai đoạn này lập bộ đầu vào cho τ-MnAl lý tưởng, tách giá trị đối chiếu khỏi đầu vào và kiểm tra các hệ quả giải tích của quy ước Hamiltonian. Các đại lượng theo nhiệt độ, khảo sát hội tụ và xác định chuyển pha thuộc các mốc sau. Việc mở rộng sang MnAlC cần số liệu trao đổi đã xác minh riêng cho thành phần có carbon.

## 2. Cơ sở khoa học và nguồn gốc

Bộ dữ liệu chính mô tả τ-Mn₅₀Al₅₀ lý tưởng. Trợ lý nghiên cứu đã độc lập đối chiếu bài Nieves và cộng sự (2017) bằng PDF gốc do giảng viên hướng dẫn cung cấp. Codex ghi nhận kết quả đối chiếu và kiểm tra dữ liệu trong kho mã. Codex không trực tiếp đọc PDF. Nieves là bộ dữ liệu duy nhất được xác minh và đủ điều kiện mô phỏng. [Hồ sơ xác minh](../../docs/source_verification_nieves2017.md)

- Ô nguyên thủy L1₀ tứ phương có hai nguyên tử, với \(a=b=2.755\) Å và \(c=3.473\) Å theo Bảng I. Mô hình gán một spin hiệu dụng cho mỗi ô. Mục III báo cáo 26.358 Å³. Tích \(abc\) từ các hằng số đã làm tròn trong Bảng I cho 26.360156825 Å³. Hồ sơ lưu cả hai giá trị và dùng thể tích tính được cho phép quy đổi từ các hằng số mạng.
- Mômen Mn là 2.352 μB và mômen Al là −0.056 μB theo Bảng I. Mômen hiệu dụng 2.296 μB bằng tổng đại số theo ô. Dấu âm của Al thể hiện chiều ngược với Mn trong quy ước đã cho.
- Dị hướng đơn trục có trục dễ z và mật độ năng lượng \(K_u=1.51\times10^6\) J/m³. Hồ sơ JSON lưu cả ba phiên bản năng lượng dị hướng.

| Nguồn dị hướng | J/spin | Vai trò |
| --- | ---: | --- |
| Bảng I, trang 224411-3 | 39 × 10⁻²⁴ | Giá trị trích ở bảng |
| Mục III, trang 224411-5, và phương trình (3) | 39.8 × 10⁻²⁴ | Giá trị mặc định |
| Tính từ \(K_u abc\) | 39.80383680575 × 10⁻²⁴ | Kiểm tra quy đổi, loại C |

Bảng I cho từng lớp láng giềng. Các độ dời là số nguyên theo các trục ô mạng. Số phối trí đếm các láng giềng thuộc lớp đó. Dấu của \(J\) cho biết cặp spin ưu tiên song song hoặc đối song theo Hamiltonian chuẩn.

| Lớp | Độ dời đại diện | Số phối trí | J (meV) |
| ---: | --- | ---: | ---: |
| 1 | (1,0,0) | 4 | 34.749 |
| 2 | (0,0,1) | 2 | 20.926 |
| 3 | (1,1,0) | 4 | 15.089 |
| 4 | (1,0,1) | 8 | −7.456 |
| 5 | (1,1,1) | 8 | 5.225 |

## 3. Chuẩn hóa đơn vị và Hamiltonian

Khoảng cách của lớp có vectơ \((d_x,d_y,d_z)\) bằng \(\sqrt{(ad_x)^2+(bd_y)^2+(cd_z)^2}\) theo Å. Cột khoảng cách mang nhãn C vì được tính từ thông số ô mạng. Năng lượng trao đổi đã có đơn vị meV. Đổi J/spin sang meV/spin bằng cách chia cho \(1.602176634\times10^{-22}\) J/meV. Khi tính \(K_uV\), đổi thể tích từ Å³ sang m³ bằng hệ số \(10^{-30}\). Dùng \(k_B=0.08617333262\) meV/K. Nhiệt độ dùng K, mômen dùng μB, từ độ dùng A/m và phân cực từ dùng T.

\[
H=-\tfrac12\sum_{i,j}J_{ij}\,\mathbf s_i\cdot\mathbf s_j-k_u\sum_i s_{i,z}^2,\qquad |\mathbf s_i|=1.
\]

Tổng có hướng đếm cả \(i\to j\) và \(j\to i\). Hệ số 1/2 đưa đóng góp của mỗi cặp về một lần. Tích vô hướng dùng spin đơn vị, nên \(J_{ij}\) đi thẳng vào năng lượng. Mômen hiệu dụng dành cho quy đổi đại lượng từ tính. Mô hình khối ban đầu đặt trường ngoài bằng 0 và bỏ tương tác lưỡng cực. Với mọi spin cùng hướng z, tích vô hướng bằng 1 và \(s_{i,z}^2=1\), cho năng lượng mỗi spin \(-\frac12\sum_n z_nJ_n-k_u=-111.926412061\) meV. Đây là năng lượng của cấu hình cho trước, chưa xác định cấu hình cơ bản.

## 4. Trình tự triển khai và cấu trúc thư mục

1. Kiểm tra nhánh, phiên bản và các tệp hiện có. Tạo nhánh `milestone-00-data`.
2. Ghi riêng số chép từ nguồn và số tính từ công thức. Chọn dị hướng Mục III, ghi rõ hai giá trị còn lại.
3. Lập sổ nguồn, ghi dữ liệu sơ bộ Javaid và tách các giá trị đối chiếu.
4. Viết kiểm thử MATLAB/Octave với kỳ vọng độc lập và kiểm tra trạng thái nguồn.
5. Kiểm tra môi trường, ghi lệnh thực tế và rà soát kết quả.

| Đường dẫn | Chức năng |
| --- | --- |
| `AGENTS.md`, `README.md`, `CHANGELOG.md`, `.gitignore` | Ràng buộc nghiên cứu, cách chạy, lịch sử và quy tắc Git |
| `data/raw/javaid2025_exchange_preliminary.csv` | J1–J3 ước lượng theo đề bài từ Hình S2, J4–J5 ghi NA |
| `data/standardized/nieves2017_exchange.csv` | Năm lớp trao đổi, độ dời, phối trí, khoảng cách và nguồn |
| `data/standardized/nieves2017_material.json` | Cấu trúc, mômen, dị hướng, đơn vị, Hamiltonian và cờ sử dụng |
| `data/source_registry.csv` | Thành phần, định danh nguồn, vị trí và quyền dùng |
| `data/reference_values.csv` | Các đại lượng đối chiếu lý thuyết và thực nghiệm, gồm điều kiện đo nếu biết |
| `data/experimental/` | Thư mục dành cho dữ liệu thực nghiệm trong các mốc sau |
| `tests/test_input_data.m` | Kiểm thử dữ liệu và năng lượng giải tích |
| `docs/`, `matlab/`, `python/`, `simulations/`, `results/`, `report/` | Vị trí dành cho tài liệu, mã, cấu hình chạy, kết quả và báo cáo sau này |
| `milestones/M00_Data/` | Báo cáo Việt–Anh và bảng trạng thái |

## 5. Nội dung và cách đọc mã kiểm thử

[`test_input_data.m`](../../tests/test_input_data.m) nhận không đối số, tìm gốc kho mã từ đường dẫn của chính nó, đọc CSV dạng trường không trích dẫn và dùng `jsondecode` để nạp JSON. Khi sai điều kiện, `assert` dừng thử nghiệm. Không cần toolbox.

1. `str2double` đọc số lớp, số phối trí và J. `isequal` đối chiếu với các hằng số ghi độc lập trong mã từ đề bài. Kiểm tra tổng phối trí 26 và dấu của J4.
2. `prod(lattice)` tính thể tích. Bình phương từng thành phần độ dời sau khi nhân hằng số mạng rồi lấy căn cho khoảng cách. `assert_close` kiểm tra theo sai số tuyệt đối để xử lý làm tròn.
3. `sum(coordination .* J)` tính tổng trao đổi có trọng số, trong đó J4 đóng góp âm. Mã chia năng lượng Mục III cho hệ số J/meV và tính độc lập \(K_uV\) từ thể tích.
4. Dùng quy ước cặp có hướng và trục z để kiểm tra năng lượng FM. Đối chiếu từng giá trị giải tích với hằng số kỳ vọng thay vì lấy cột kết quả làm chuẩn.
5. Kiểm tra định dạng DOI hoặc mã bài, dữ liệu nguồn bắt buộc, mã tập duy nhất và sự nhất quán giữa JSON, bảng trao đổi và sổ nguồn. Nếu một tập được bật, sổ nguồn phải ghi `verified` và loại `pair_exchange`. Kiểm tra cấu trúc siêu dữ liệu không thay thế việc đọc bài gốc.

## 6. Kết quả chạy và giới hạn

Máy cloud chạy Debian GNU/Linux 13.7 (trixie), x86_64, với Python 3.12.14 và Git 2.56.1. GNU Octave 9.4.0 được chạy từ các gói Debian đã xác minh chữ ký kho và checksum trong chỉ mục APT, giải nén vào vùng ghi được của workspace. MATLAB không có sẵn và chưa chạy.

Lệnh thực tế chạy từ gốc kho mã. Bật `pipefail` để bảo toàn mã thoát của Octave khi ghi nhật ký.

```bash
set -euo pipefail
runtime=/workspace/scratch/octave-apt.rVQObi/runtime/usr
export OCTAVE_HOME="$runtime"
export LD_LIBRARY_PATH="$runtime/lib:$runtime/lib/x86_64-linux-gnu:$runtime/lib/x86_64-linux-gnu/octave/9.4.0${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
"$runtime/bin/octave-cli" --no-init-file --no-site-file --no-history --quiet --eval "addpath('tests'); test_input_data" 2>&1 | tee /tmp/m00-octave.log
```

**Lần chạy ban đầu trước khi đối chiếu PDF.** Máy cloud nhận HTTP 403 từ proxy khi truy cập APS, APS Harvest và arXiv. Kiểm thử trả mã thoát 0 với 0 bộ được bật. Nhật ký nguyên văn:

```text
PASS: five shells; coordination 26; Table I values and J4 sign
PASS: cell volume 26.360156825 angstrom^3; derived shell distances
PASS: weighted exchange 223.356 meV
PASS: default anisotropy 0.248412061 meV/spin
PASS: aligned FM energy -111.926412061 meV/spin
PASS: registry and eligibility metadata (0 enabled datasets)
PASS: all M00 input-data checks completed
```

**PASS** cho thử nghiệm âm. Khi đặt một mục trao đổi `unverified` thành `true` trong bản sao tạm, cùng hàm kiểm thử trả mã thoát khác 0 với lỗi `Only verified pair-exchange datasets can be enabled.` Bản dữ liệu trong Git giữ nguyên.

Cài đặt APT toàn hệ thống thất bại vì thư mục danh sách chỉ đọc. Trình cài Miniforge kiểm tra được checksum nhưng dừng vì không ghi được `~/.conda`. APT tải được các gói qua cấu hình riêng sau khi chuyển chỉ mục, cache và bản sao trạng thái dpkg vào workspace. Lần chạy Octave đầu thiếu đường dẫn thư viện GraphicsMagick. Sau khi thêm thư mục thư viện, lần thử tiếp theo phát hiện biểu thức chính quy kiểm tra mã bài sai độ dài. Đã sửa định dạng cho mã Choi và chạy lại thành công. Tùy chọn `--no-history` tránh ghi lịch sử vào thư mục chỉ đọc.

**NOT RUN** trên MATLAB. Có thể chạy lại bằng GNU Octave cài cục bộ theo lệnh trong README. M00 chỉ thực hiện kiểm thử dữ liệu và phép tính giải tích.

**Lần chạy chốt mốc sau khi đối chiếu PDF.** GNU Octave 9.4.0 hoàn tất kiểm thử với mã thoát 0 và đúng một bộ được bật là Nieves. Thử nghiệm âm bật riêng bộ trao đổi Javaid chưa xác minh trong bản sao tạm. Kiểm thử trả mã thoát 1 và thông báo từ chối đúng điều kiện. [Lệnh và nhật ký chạy thực tế](CLOSEOUT_EXECUTION.log)

## 7. Câu hỏi phản biện

1. **Vì sao chọn Mn₅₀Al₅₀?** Thành phần lý tưởng phù hợp với bộ trao đổi Nieves và cho phép tách ảnh hưởng của thành phần khỏi kiểm tra ban đầu.
2. **Vì sao ô hai nguyên tử có một spin?** Mô hình hiệu dụng gộp mômen theo ô, với độ lớn 2.296 μB dùng khi quy đổi từ độ.
3. **Vì sao J4 âm có ý nghĩa?** Theo dấu trừ của Hamiltonian, cặp J4 ưu tiên đối song và cạnh tranh với các lớp J dương.
4. **Tại sao có hệ số 1/2?** Cặp i–j xuất hiện hai lần trong tổng theo cả hai hướng.
5. **Vì sao J không nhân mômen?** Các biến spin trong Hamiltonian là vectơ đơn vị và J đã có thứ nguyên năng lượng.
6. **Vì sao chọn dị hướng Mục III?** Đề bài chọn 39.8 × 10⁻²⁴ J/spin làm mặc định. Giá trị này cũng gần phép tính \(K_uV\).
7. **Có thể tăng J để đưa Tc về 653 K không?** Giữ nguyên số công bố để phép so sánh có ý nghĩa. Sai khác cần được phân tích qua mô hình, kích thước, lấy mẫu và thành phần.
8. **Có thể đặt J4 và J5 của Javaid bằng 0 không?** Chưa có thông tin xác định chúng bằng 0. CSV ghi NA và khóa tập dữ liệu.
9. **Có thể lấy J0 của Choi làm J1 không?** J0 là đại lượng tổng hợp, nên không xác định được hệ số của một lớp riêng.
10. **Phân biệt 592 K và 610 K của Pasko thế nào?** 592 K là nhiệt độ Curie phía sắt từ. 610 K là nhiệt độ Curie–Weiss phía thuận từ. Phép đo phụ thuộc nhiệt độ dùng trường 1.4 T.
11. **Giá trị −111.926412061 meV/spin chứng minh điều gì?** Nó kiểm tra quy ước đếm cặp, dấu và đơn vị của cấu hình spin cùng hướng z. Cần mô phỏng riêng để khảo sát Tc hay hội tụ.
12. **Khi nào có thể mô phỏng MnAlC?** Khi có dữ liệu trao đổi đủ lớp cho đúng thành phần, kèm xác minh quy ước Hamiltonian, chuẩn hóa và phạm vi tương tác.
13. **Vì sao nhãn A vẫn có thể đi cùng `unverified`?** A mô tả nguồn gốc của số công bố. Trạng thái xác minh ghi nhận việc đối chiếu nguồn. Trợ lý nghiên cứu đã đối chiếu Nieves. Các bộ khác vẫn chờ xác minh.

## 8. Tài liệu tham khảo và công việc đối chiếu

- Nieves, Arapan, Schrefl và Cuesta-Lopez (2017), *Atomistic spin dynamics simulations of the MnAl τ-phase and its antiphase boundary*. Trợ lý nghiên cứu đã đối chiếu Mục II.A, Bảng I và Mục III cùng phương trình (3). Kết quả công bố gồm Tc ASD 660 K trên lưới 40 × 40 × 40 spin, Tc thực nghiệm được trích dẫn 653 K và phân cực từ 1.02 T tại 0 K. [DOI](https://doi.org/10.1103/PhysRevB.96.224411)
- Javaid và cộng sự (2025). Xác minh Hình S2, Bảng 1, quy ước, cutoff và tính đầy đủ. Giữ các siêu ô Mn100Al100, Mn104Al96 và Mn104Al96C2 với Tc Monte Carlo lần lượt 600, 630 và 610 K. [DOI](https://doi.org/10.1016/j.jmmm.2025.172921)
- Edström và cộng sự (2014). Số hóa Hình 4 cho MnAl và MnAl giàu Mn rồi kiểm tra Hamiltonian. [DOI](https://doi.org/10.1103/PhysRevB.90.014402)
- Anand và cộng sự (2014). Kiểm tra Bảng 1, độ dài spin và quy ước trao đổi giữa các phân mạng. [DOI](https://doi.org/10.1016/j.jallcom.2014.01.251)
- Adhikary và cộng sự (2025). Số hóa Hình 4 và xác minh chuẩn hóa năng lượng. Thành phần chứa Fe nằm ngoài phạm vi ban đầu. [DOI](https://doi.org/10.1007/s00339-025-08777-4)
- Choi và cộng sự (2023). Kiểm tra Bảng IV về J0 = 4.88 mRy và nhiệt độ đối chiếu 685 K. [Mã bài S0304885323011630](https://www.sciencedirect.com/science/article/pii/S0304885323011630)
- Kim và cộng sự (2022). Kiểm tra Bảng 3 về Tc trường trung bình 685, 642, 614, 590 và 572 K theo hàm lượng carbon 0, 0.78, 1.54, 2.33 và 3.03 at.%. [DOI](https://doi.org/10.1016/j.jallcom.2022.165773)
- Pasko và cộng sự (2013). Đối chiếu Hình 4 và 5 cho Mn54Al44C2 và hai nhiệt độ đặc trưng. [DOI](https://doi.org/10.1051/epjconf/20134006008)
