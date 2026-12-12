# Bộ giải MATLAB/Octave cho τ-MnAl

Dùng MATLAB hoặc GNU Octave có `jsondecode` và `jsonencode`. Bộ giải dùng các hàm cơ bản, không cần toolbox chuyên dụng. M02 đã chạy trên GNU Octave 9.4.0. [Nhật ký](../milestones/M02_MATLAB/EXECUTION.log)

## Chạy từ gốc kho mã

~~~sh
octave --no-gui --quiet --eval "addpath('tests'); run_m02_tests"
~~~

Dùng cấu hình mẫu [config.json](../simulations/M02_smoke_test/config.json). Kho mã đã chứa dữ liệu chạy gốc, nên để chạy lại, sao chép JSON và đặt `outputDir` thành một thư mục chưa tồn tại. Ví dụ thay `results/M02/smoke` bằng `results/M02/repeat` trong bản sao.

~~~sh
octave --no-gui --quiet --eval "addpath('matlab'); main('simulations/M02_smoke_test/config-repeat.json');"
~~~

Trong MATLAB, gọi `addpath('tests'); run_m02_tests` để kiểm tra và `addpath('matlab'); main(configPath);` để chạy. `main` yêu cầu lệnh Git và các tệp mã/dữ liệu đã commit để ghi nguồn gốc. Đường dẫn ra tương đối tính từ gốc kho mã. Các cấu hình JSON mặc định chạy độc lập ở từng T và hỗ trợ nhiều hàng kích thước, nhiều cutoff và nhiều lần lặp. `cutoff` mặc định 5. Lựa chọn khởi tạo là `fm`, `random`, `a-afm`, `c-afm`, `g-afm`.

Để tiếp tục một quét bị ngắt, đổi `resume` thành `true` trong bản sao JSON, giữ `outputDir` của quét và dùng cùng bản mã, dữ liệu, runtime và thông số vật lý. `checkpointEvery` là số sweep giữa hai lần lưu. `0` chỉ lưu ở điểm dừng/kết thúc. Mỗi thư mục có một tiến trình ghi. Kết quả đã hoàn tất được đọc lại; lần dở tiếp tục từ checkpoint hợp lệ mới nhất. Nếu chưa có checkpoint của lần dở, lần đó bắt đầu lại với seed đã định. Tham số trực tiếp `stopAfterSweep` của `run_temperature` cho phép thử tiếp tục từ mốc đặt trước. [Cấu trúc dữ liệu và các tệp xuất](../results/M02/README.md)

## Mục lục hàm

| Nhóm | Hàm |
| --- | --- |
| Nguồn và hình học | [load_material_data.m](load_material_data.m), [build_lattice.m](build_lattice.m), [build_neighbors.m](build_neighbors.m) |
| Spin và năng lượng | [initialize_spins.m](initialize_spins.m), [random_unit_vector.m](random_unit_vector.m), [total_energy.m](total_energy.m), [delta_energy.m](delta_energy.m) |
| Lấy mẫu và lưu | [metropolis_sweep.m](metropolis_sweep.m), [run_temperature.m](run_temperature.m), [run_temperature_scan.m](run_temperature_scan.m), [save_checkpoint.m](save_checkpoint.m) |
| Quan sát và phân tích | [calculate_observables.m](calculate_observables.m), [find_critical_temperature.m](find_critical_temperature.m), [plot_results.m](plot_results.m) |
| Điểm vào | [main.m](main.m) |

Các đối số vị trí theo thiết kế M01. `run_temperature` chấp nhận đối số trạng thái ban đầu tùy chọn và các trường checkpoint trong cfg. `calculate_observables` chấp nhận cấu hình sai số khối tùy chọn. Ví dụ phân tích đỉnh hoặc giao sử dụng dữ liệu tổng hợp trong [bộ kiểm thử](../tests/run_m02_tests.m). Hàm phân tích báo $T^*(L)$ hoặc giao Binder hữu hạn. Trường khoảng tin cậy mang NaN và khoảng kẹp chỉ phản ánh lưới nhiệt. [Giải thích các hàm và ví dụ](../milestones/M02_MATLAB/CODE_WALKTHROUGH_VI.md)
