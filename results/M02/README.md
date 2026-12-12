# Kết quả smoke test M02 — sơ bộ, chưa hội tụ

Mọi tệp trong [thư mục smoke](smoke/) thuộc cùng một lần kiểm tra nhỏ trên τ-MnAl, mạng 6³, năm lớp, 200 sweep cân bằng và 500 sweep đo. Chúng dùng để kiểm tra luồng tính, lưu dữ liệu và tái lập. Chưa có ước lượng $T_c$ hoặc đánh giá hội tụ từ các tệp này. [Cấu hình chạy](../../simulations/M02_smoke_test/config.json)

| Tệp | Nội dung |
| --- | --- |
| [scan-config.json](smoke/scan-config.json) | Thông số quét và Git SHA đã thực thi |
| [summary.csv](smoke/summary.csv) | Một hàng mỗi T, từ độ chuẩn hóa, e, χ giảm gọn, Cv, Binder, A/C/G, chấp nhận, thời gian và bộ đếm |
| [summary.json](smoke/summary.json) | Kết quả có nhãn, dataset/DOI, cấu hình, đơn vị, các quan sát đầy đủ (gồm A/m, T, dao động AFM) |
| `run-001.mat` đến `run-005.mat` | Một tệp mỗi T, có `snapshot.result`, `snapshot.state` và `snapshot.trace`. Lưu rng đầu/cuối, dữ liệu vật liệu, phiên bản, thời gian và spin cuối |
| `run-001-trace.csv` đến `run-005-trace.csv` | Chuỗi theo thứ tự 500 mẫu ở sweep 201–700. Các cột gồm e (meV/spin), m và ba vectơ so le chuẩn hóa |
| [observables.png](smoke/observables.png) | Đồ thị từ CSV, gồm tỷ lệ chấp nhận và ba kênh so le |

Ánh xạ `run-001` đến `run-005` lần lượt là 100, 300, 600, 700, 900 K với seed 42, 43, 44, 45, 46. Các tỷ lệ chấp nhận dùng 151.200 lần thử mỗi T, gồm cả cân bằng. `chi_z_per_meV` là đáp ứng với trường liên hợp đơn vị meV. `chi_abs_per_meV` là ước lượng theo trị tuyệt đối; cả hai khác độ cảm SI. `Cv_meV_per_spin_K` lấy trên mỗi spin. Có thể đọc tệp MAT bằng `r=load('results/M02/smoke/run-001.mat'); r.snapshot.result.observables` từ gốc kho.

Chương trình thực thi được ghi bằng Git SHA `66ca59e37f9d3ac82589bfebc899c35943aebe54`. Octave 9.4.0 lưu dữ liệu. Matplotlib 3.10.8 tạo hình từ bảng. Các giá trị hiển thị được đối chiếu lại từ trace. [Nhật ký lệnh](../../milestones/M02_MATLAB/EXECUTION.log)
