# M05 · Quyết định hội tụ và cách chọn cấu hình M06

**Đơn vị ra quyết định là một đại lượng ở một bộ điều kiện xác định.** Không có số sweep chung bảo đảm hội tụ cho mọi kích thước và nhiệt độ.

* [Bảng quyết định đầy đủ](../../results/M05/finite_size/decisions.csv) ghi kích thước, nhiệt độ, bộ giải, trạng thái đầu, số seed, mã seed, phần bỏ đầu và phần đo, giá trị, SE, khoảng bootstrap, τ lớn nhất, ESS nhỏ nhất, độ rộng khối, thống kê đối chiếu, cờ và trạng thái.
* [Bảng lịch thử cho M06](../../results/M05/finite_size/M06_candidates.csv) chọn riêng theo L, T và đại lượng. `recheck` là mốc đã qua kiểm tra cần xác nhận lại trên seed mới. `retest_only` là dự toán cần kiểm tra lại trước khi dùng. Không coi dự toán là kết quả chạy. `M04_baseline_only` chỉ dùng làm mốc cỡ nhỏ.
* [Bảng cửa sổ](../../results/M05/mcs/windows.csv) so riêng việc tăng thời gian cân bằng và đo. [Chẩn đoán theo seed](../../results/M05/mcs/diagnostics.csv) cho biết chính xác phép thử nào chưa đạt.
* [Các ứng viên cực đại](../../results/M05/temperature_step/peaks.csv) giữ cả các cực đại ở biên. `local_ok` kiểm tra các nút sát ứng viên, `all_ok` kiểm tra toàn lưới. PASS ở đây chỉ cho biết ứng viên có hai phía và các kênh cục bộ đạt sàng lọc. Khoảng bootstrap rộng vẫn có thể bao trùm nhiều nút. Với độ dốc, vị trí là trung điểm hai nhiệt độ kế nhau.

## Cách đọc cờ

| Cờ | Ý nghĩa và cách xử lý |
|---|---|
| channels | Ít nhất một seed và mômen chưa đạt. Xem ESS, độ rộng khối, tỷ số SE, hai nửa, trung bình chạy. |
| pair | Có hai seed cùng trạng thái đầu cách nhau trên bốn SE kết hợp. Kiểm tra từng chuỗi trước khi gộp. |
| start | Khác trạng thái đầu vượt bốn SE kết hợp hoặc ngưỡng thực dụng. Cần khảo sát thời gian thư giãn. |
| drift | Nửa đầu và toàn bộ phần đo khác quá mức thực dụng. Cửa sổ chồng nhau nên đây là kiểm tra độ nhạy. |
| se | Độ bất định còn vượt mục tiêu. |
| stability | Tỷ số SE nửa đầu trên SE toàn bộ ngoài [0,5, 3]. |
| seeds | Thiếu ba seed độc lập. |

SE lớn nhất cho phép là 0,5 meV/spin cho e, 0,015 cho m và từng biên độ A/C/G, 0,03 cho các trung bình trục và hướng, 0,06 cho Binder. Với Cᵥ và các χ, dùng giá trị lớn hơn giữa 0,005 theo đơn vị tương ứng và 15% độ lớn. Các dòng chẩn đoán bổ trợ e² dùng max(1, căn trung bình e²), m² dùng 0,03. Việc xét Cᵥ, χ và Binder dùng trực tiếp các kiểm tra chuỗi của mômen cùng kiểm tra phi tuyến của chính đại lượng theo [giao thức](../../simulations/M05_convergence/protocol.md).

## Lịch ưu tiên

| Điều kiện | Lịch khởi điểm theo sweep | Hành động |
|---|---|---|
| L = 6, lưới M04 | 5.000 + 10.000 | Chỉ dùng đối chiếu lịch sử. Chạy lại với lịch bằng các mạng khác nếu dùng trong phân tích kích thước. |
| L = 8, 300 K | 40.000 + 100.000 | Dùng cho e, m và kiểm tra đại lượng bất biến. Chưa chọn được lịch tin cậy cho hướng, χ_z và Binder. |
| L = 8, 575–650 K | 20.000 + 50.000 | Mốc cho e, m, Cᵥ và χ_m. Xem các điểm bị gắn cờ riêng. Với đáp ứng dọc trục, thử 40.000 + 100.000 như đợt kiểm tra tại 625 K. |
| L = 8, 900 K | 10.000 + 20.000 | Lịch đã thử từ ba trạng thái đầu. Có thể khảo sát giảm chi phí trên seed mới. |
| L = 12, vùng đỉnh | 20.000 + 50.000 trở lên | Tăng theo τ để ưu tiên ESS ≥ 200. Thêm trạng thái đầu độc lập. |
| L = 16, 615–635 K | Thử 40.000 + 100.000 | S4 cho ESS của m chỉ hơn 100 ở một số seed. Kiểm tra S5 thực sự trước khi nhận kết quả. Mốc này chưa chạy ở L = 16. |
| L ≥ 20 | Chưa xác lập | Đo chi phí và τ tại số ít điểm trước. Đánh giá từng kênh khi tăng L. |

Mỗi lịch mới cần ít nhất ba seed mỗi trạng thái được khảo sát. Chọn lại độ dài khối nếu 20 khối không đáp ứng độ rộng ≥ 5τ. Tăng số đo nếu điều chỉnh khối làm số khối quá ít. Khi gặp trôi, đánh giá riêng thời gian bỏ đầu. Không sửa J và không dùng lật dấu để tạo thêm sự kiện đảo từ.
