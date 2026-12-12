# Hướng dẫn thực hành M05

## 1. Xác định đại lượng cần hội tụ

Đặt câu hỏi cụ thể trước khi chạy. Chẳng hạn với L = 8 ở 625 K, cần ước lượng độ lớn từ độ chuẩn hóa m đến mức SE nhỏ hơn 0,015 và xác định vùng có dao động m mạnh. Đó là bài toán hẹp hơn nhiều so với xác định nhiệt độ Curie của mẫu vĩ mô.

Một mạng gồm N = L³ ô có kích thước vật lý La × Lb × Lc. Khi L = 8, các cạnh dài 22,04 × 22,04 × 27,784 Å. Mỗi ô có một spin đơn vị. Một lần thử chọn ngẫu nhiên một ô, tạo hướng mới và nhận với xác suất $\min(1,\exp[-\Delta E/(k_BT)])$. Đổi trạng thái ngay nếu nhận. Tổng cộng N lượt thử tạo một sweep. Số sweep biểu diễn thời lượng thuật toán.

Sau mỗi sweep, bộ giải M04 ghi e = H/N, vectơ $\mathbf m=N^{-1}\sum_i\mathbf s_i$, ba vectơ xen kẽ và tỷ lệ nhận. Đặt $m=|\mathbf m|$, $z=m_z$, $q=|z|/m$. Đại lượng q bằng trị tuyệt đối cosin góc với trục dễ khi m khác 0. Các cột `A`, `C`, `G` là độ lớn của trung bình spin sau khi nhân dấu tương ứng $(-1)^z$, $(-1)^{x+y}$ và $(-1)^{x+y+z}$ với x,y,z ở đây là tọa độ nguyên của ô.

## 2. Chạy có kiểm soát

Xem [quy tắc đã commit](../../simulations/M05_convergence/protocol.md) và [mã thực hiện](../../simulations/M05_convergence). Tất cả các hàm dưới đây thuộc thư mục đó trừ khi ghi khác.

* `campaign.py` dùng `guard` để kiểm tra trạng thái M04, bộ vật liệu, mã nguồn so với bản đã kiểm định và ghi phiên bản. `dump` chỉ tạo tệp mới. `compile_kernel` biên dịch đúng kiểu đối số trước khi tách tiến trình. `timed` bao quanh lời gọi để ghi thời gian và trả nguyên kết quả. Hàm lồng `measured` cộng thời gian vào bộ đếm tương ứng.
* `batch` kiểm tra số lượt thử còn lại, dung lượng và kế hoạch, sau đó chia việc giữa tối đa hai tiến trình. `worker` chạy một seed qua `simulation.run` của M04, tính đại lượng sau phần bỏ đầu và trả thông tin thời gian. Không chia các spin tương tác sang hai tiến trình. Mỗi thư mục phần lưu chứa mảng spin, tổng, trạng thái PCG64, chuỗi và siêu dữ liệu. Luôn kiểm tra mã băm trước khi sử dụng lại.
* `compare_reference.m` dùng GNU Octave và các hàm MATLAB gốc. Nó dựng mạng, khởi tạo FM z, gọi `metropolis_sweep` từng sweep, ghi riêng hai pha và đối chiếu H, chuẩn spin. Biến `accepted` trước và sau sweep cho tỷ lệ nhận bằng hiệu chia N. `screen.py` đọc nhanh kết quả đã đóng lô để chọn vùng cần làm mịn.

Ví dụ L = 8, S4, ba seed tại một nhiệt độ cần $3\times512\times(20\,000+50\,000)=107\,520\,000$ lượt thử. Điều này giải thích vì sao phải đo tốc độ duy trì, bao gồm chi phí lưu. Với cùng lịch, L = 16 tốn gấp tám về số lượt thử.

## 3. Hai cách tăng độ dài

[measure.py](../../simulations/M05_convergence/measure.py) dùng `sources` để ghép lại từng quỹ đạo Numba, kiểm tra kế hoạch và tách rõ các nguồn Octave, Numba M05 và Numba M04. `stats` tính mômen từng sweep. `windows` liệt kê các cửa sổ không trùng nhau về cặp tham số bỏ đầu và số đo, mặc dù các mẫu bên trong có thể trùng. `tables` lưu các bảng theo seed, pha, khối và đại lượng. Nó tính tỷ lệ z dương và số lần đổi dấu giữa các mẫu có q > 0,5. Đây chỉ là chỉ báo qua lại giữa hai miền.

Ở L = 8, 625 K, FM, S4, giữ 50.000 sweep đo nhưng thay phần bỏ đầu từ 2.000 thành 20.000 làm m tăng từ 0,33224 lên 0,33292. Độ lệch khoảng 0,00068. Ngược lại, giữ mốc 20.000 rồi tăng số đo từ 5.000 qua 10.000, 20.000 đến 50.000 cho ESS nhỏ nhất lần lượt 37,3, 74,2, 146,0 và 386,9. Trường hợp này cần tăng phần đo rõ rệt hơn tăng phần bỏ đầu. `sensitivity` trong `subsets.py` ghép các cửa sổ với cùng chuỗi đầy đủ, tính độ lệch và tỷ số SE. Chỉ so độ nhạy, không cộng các cửa sổ vào số seed độc lập.

## 4. Đọc tự tương quan và khối

`diagnose` gọi `acf` của M04. Trừ trung bình, dùng tương quan FFT và chia cho tổng bình phương độ lệch để đặt $\rho(0)=1$. Cộng cặp $\rho(0)+\rho(1),\rho(2)+\rho(3),\ldots$ tới trước cặp đầu không dương. Trừ 1/2 và chặn dưới tại 1/2. Khi không ước lượng được, giữ cờ thiếu dữ liệu.

$$\tau_{\mathrm{int}}=\tfrac12+\sum_{t>0}\rho(t),\qquad ESS\simeq n/(2\tau_{\mathrm{int}}).$$

Với 100.000 mẫu và τ = 10.216 sweep, ESS chỉ khoảng 4,9. Đây là tình huống quan sát được cho z tại 300 K. Nếu τ giữ nguyên, để đạt 100 cần khoảng 2,04 triệu mẫu. Ước tính này có thể còn lạc quan nếu có chuyển động chậm chưa quan sát được.

Chia liên tiếp thành B khối, mỗi khối có n/B sweep. Tính SE của trung bình bằng độ lệch chuẩn mẫu của các trung bình khối chia $\sqrt{B}$. M05 dùng B = 20 và so với 40. Ví dụ n = 50.000 cho khối 2.500 sweep. Điều kiện khối ≥ 5τ cho phép τ tới 500, nhưng ESS ≥ 100 còn đòi τ ≤ 250. Vẫn cần kiểm tra chênh hai nửa, trung bình 75% và độ ổn định giữa các seed. Các ngưỡng là tiêu chí thiết kế thực hành.

## 5. Sai số của đại lượng phi tuyến

Trong `inference.py`, `estimates` nhận các mômen trung bình của cùng tập mẫu. Với $f=N/(k_BT)$,

$$C_v=f(\langle e^2\rangle-\langle e\rangle^2)/T,\qquad
\chi_X=f(\langle X^2\rangle-\langle X\rangle^2),\qquad
U_{4,z}=1-\frac{\langle z^4\rangle}{3\langle z^2\rangle^2}.$$

Đơn vị Cᵥ là meV/spin/K. χ theo trường liên hợp năng lượng có đơn vị meV⁻¹. X lần lượt là m, z hay |z|. Dùng cùng mômen bậc hai cho z và |z| nhưng bình phương trung bình khác nhau. Kiểm tra e và e² cho Cᵥ, m và m² cho χ_m. Binder cần z² và z⁴, cùng kiểm tra lấy mẫu dọc trục. Tự tương quan của m không đại diện được cho m².

`jackknife` nhận mảng có ba chiều là seed, khối và mômen. Gọi K là số seed, B là số khối mỗi seed, b là giá trị một khối. Khi bỏ khối b của seed i, đổi trung bình seed đó và vẫn giữ trọng số 1/K. Mã cốt lõi là

```python
deleted = chain_mu[:, None, :] + (chain_mu[:, None, :] - b) / (n - 1)
joint = estimates(mu + (deleted - chain_mu[:, None, :]) / k, L, T)
jk = np.sqrt((n - 1) * joint.var(axis=1).sum(axis=0))
```

Ở đây n = B và k = K. Tính lại cả biểu thức sau mỗi lần bỏ khối. SE dùng trong bảng là giá trị lớn hơn giữa jackknife phân tầng và độ lệch chuẩn các ước lượng theo seed chia căn K. Với ba seed, cả hai đại lượng còn nhiễu.

`bootstrap` tạo 1.500 bản sao. Mỗi lần chọn K seed có hoàn lại rồi chọn B khối có hoàn lại trong mỗi seed đã chọn. Lấy chung chỉ số cho mọi mômen. Phân vị 2,5% và 97,5% cho khoảng có điều kiện. Quy trình hai tầng có thể tính lặp một phần nhiễu nội chuỗi. Khoảng không bao gồm thiên lệch bỏ đầu hoặc sai số vật liệu.

`tolerance` trả ngưỡng thực dụng. `difference` chuẩn hóa độ lệch hai chuỗi độc lập theo căn tổng bình phương SE. `analyze` nhóm theo bộ giải, L, T, khởi tạo và lịch, áp dụng kiểm tra mômen, so từng cặp, so phần đầu với toàn bộ và so trạng thái đầu ở cùng lịch. `compare` đối chiếu hai bộ giải ở L = 4. `extrema` tìm cực đại rời rạc cho mỗi lưới rồi lặp lại phép tìm trong từng bản bootstrap. Độ dốc được ước lượng bằng $-[m(T_2)-m(T_1)]/(T_2-T_1)$ tại trung điểm. Nếu điểm tốt nhất nằm ở mép thì thiếu một phía để kết luận.

## 6. Đọc 15 hình

Trong `plots.py`, `read` đọc CSV và `save` lưu PNG và SVG. `dynamics` tạo hình 1–6, `scan` tạo hình 7–14 và `reference` tạo hình 15. [Danh mục hình](../../results/M05/README.md). Vòng rỗng ở hình 7–12 biểu thị chưa đạt sàng lọc. Chỉ đọc các đoạn nối như chỉ dẫn thị giác.

| Hình | Cách đọc |
|---|---|
| 1 | So e từ ba trạng thái đầu. Vạch đứng là mốc cắt. Mỗi điểm tóm tắt 100 sweep để tránh che đường. |
| 2 | Xem m tiến về vùng chung. Mức dao động khác nhau theo nhiệt độ. |
| 3 | Trung bình chạy z đặt lại sau mốc cắt. Hai đường trái dấu chưa tự chứng minh sai lệch năng lượng. |
| 4 | Đuôi ACF dài cho biết mẫu cách xa nhau vẫn có tương quan. Trục độ trễ logarit. |
| 5 | Độ dài đo tăng theo trục ngang. Ba đường mảnh theo seed và đường trung vị cho thấy ESS vượt ngưỡng ở thời điểm khác nhau. |
| 6 | Tỷ số SE với mức 20 khối gần 1 trên nhiều độ rộng là dấu hiệu ổn định. Ít khối làm tăng nhiễu. |
| 7 | Đọc riêng độ lớn m và hình chiếu tuyệt đối. Ở T cao, m của mạng nhỏ vẫn có thể dương do dao động hữu hạn. |
| 8 | e tăng khi hệ mất trật tự. So các kích thước tại cùng T. |
| 9 | Phân biệt χ_m, χ_abs và χ_z. Tìm vùng đỉnh theo kênh đủ mẫu. |
| 10 | Cᵥ nhạy với dao động năng lượng. Vị trí đỉnh có thể khác χ_m. |
| 11 | Kiểm tra cờ trước khi đọc giao điểm Binder. Cắt nhau trên hình chưa đủ để suy ra điểm tới hạn. |
| 12 | So A/C/G theo L. Độ lớn dương trong mạng hữu hạn chưa chứng minh pha AFM. |
| 13 | So ứng viên theo kích thước. Thanh thể hiện biến thiên bootstrap trên lưới có sẵn. Không nối để ngoại suy. |
| 14 | Các lưới dùng lại điểm chung. Cực đại có thể đổi khi thêm điểm gần nhau kể cả khi không thay tham số. |
| 15 | So hai bộ giải tại cùng L và T. Thanh là SE danh nghĩa. Đánh giá dựa thêm vào bảng cờ và độ lệch chuẩn hóa. |

Mạng hữu hạn giới hạn chiều dài tương quan nên các đỉnh bị làm tròn và có thể dịch theo L. Lưới thưa cũng có thể làm các đỉnh khác nhau xuất hiện ở cùng một nút. Vì thế phải tách độ lệch do L, bước nhiệt, thống kê, cân bằng và mô hình. Chọn lịch M06 từ nhóm kiểm tra ở cùng L và T, rồi kiểm tra lại cho đại lượng chậm nhất cần dùng.

`package_raw.py` dùng `package` để lập bảng tệp theo pha, kiểm tra ranh giới và mã băm sau khi đóng gói. Mỗi quỹ đạo mới chỉ xuất hiện một lần. Xem [hướng dẫn tái lập](../../simulations/M05_convergence/README.md) để kiểm tra độc lập.

## 7. Kiểm toán và đề xuất

* Trong `audit.py`, `check_frame` đối chiếu từng cột tính lại với CSV đã công bố. `audit` so mã băm, kế hoạch, tổng lượt thử và đủ 20 khối mỗi pha trên mỗi seed rồi tái lập bảng từ các mômen. Các phép thử giả lập trong `tests/test_m05.py` kiểm tra thêm công thức chuẩn hóa với dữ liệu tổng hợp.
* Trong `time_report.py`, `timings` đọc đồng hồ từng tiến trình, gắn thời gian biên dịch và tính tốc độ theo thời gian lô. Hai tiến trình có thể chạy chồng nhau nên tổng giây tác vụ khác thời gian chờ thực tế.
* Trong `recommend.py`, `recommend` chọn lịch đầy đủ dài nhất đã thử ở mỗi cặp L và T, gom theo đại lượng và xét trạng thái đầu kém nhất. Ước tính số đo cần thiết bằng 2τ nhân mục tiêu ESS, làm tròn lên bội 5.000, giữ ít nhất số đo đã thử. Trường hợp chưa đạt, đề xuất thử lại với ít nhất hai lần phần đo. Đây là quy tắc lập dự toán sau phân tích. Mục tiêu dùng cho dự toán là 200 trong 575–650 K và 100 ngoài vùng đó. Cần đánh giá lại mốc bỏ đầu và độ ổn định của τ. Khi τ quá lớn, chỉ tăng số đo có thể không khả thi. Dòng L = 6 chỉ là mốc so sánh từ M04.
