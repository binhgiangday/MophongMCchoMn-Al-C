# Đọc mô hình trao đổi từ công thức đến dữ liệu

## 1. Từ mômen nguyên tử đến spin đơn vị

Một ô có một spin hiệu dụng $|s_i|=1$. Mômen 2,296 μB chỉ dùng khi đổi từ hóa sang đơn vị vật lý. Với biên tuần hoàn và không trường ngoài,

$$H=-\frac12\sum_{ij}J_{ij}s_i\cdot s_j-k_u\sum_i s_{iz}^2.$$

Mỗi liên kết có hai chiều nên năng lượng toàn phần chia đôi. Khi đổi một spin, hai số hạng đối xứng cùng đổi. Do đó $\Delta H=-(s'_i-s_i)\cdot\sum_jJ_{ij}s_j-k_u(s_{iz}'^2-s_{iz}^2)$ không còn hệ số 1/2. Chấp nhận nếu năng lượng giảm hoặc với xác suất $\exp[-\Delta H/(k_BT)]$. Một sweep là N = L³ lần chọn có hoàn lại. Không xem số sweep là thời gian vật lý.

Khi cấu hình ban đầu còn ảnh hưởng, các trung bình có thể ổn định giả. Ở M06, hai seed bất đồng tại 630 K trên mạng 16³. Vì một đỉnh cần cả hai điểm lân cận, sai số này ảnh hưởng cả quyết định ở 625 K. M07A tăng độ dài, đổi seed, giữ hai nhóm khởi tạo riêng và kiểm tra mạng 20³. Độ dài lớn hơn vẫn phải qua kiểm tra độc lập.

## 2. Tính năng lượng theo lớp

Đặt $p_n$ là trung bình tích vô hướng trong lớp n. Với spin thẳng hàng dọc z, $e=-\sum_n z_n J_n p_n/2-k_u$ tính bằng meV/spin. Nhân từng cột dưới đây với số láng giềng và J, cộng rồi nhân −1/2, trừ 0,248412061.

| Cấu hình, dấu tại ô (i,j,k) | J₁ | J₂ | J₃ | J₄ | J₅ |
|---|---:|---:|---:|---:|---:|
| Số láng giềng | 4 | 2 | 4 | 8 | 8 |
| FM, +1 | + | + | + | + | + |
| A, (−1)ᵏ | + | − | + | − | − |
| C, (−1)ⁱ⁺ʲ | − | + | + | − | + |
| G, (−1)ⁱ⁺ʲ⁺ᵏ | − | − | + | + | − |

Ví dụ EX05 có $e_F=-223,356/2-0,248412061=-111,926412061$ meV/spin. J₅ chỉ bằng 5,225 meV mỗi liên kết, nhưng có tám hướng nên góp 41,800 meV vào tổng trao đổi và −20,900 meV/spin vào e_F. Khi đổi FM thành A, chỉ các lớp đổi dấu còn lại trong hiệu. Mỗi lớp đó đóng góp $-z_nJ_n(-1-1)/2=z_nJ_n$.

$$e_A-e_F=2J_2+8\alpha J_4+8\beta J_5=41.852-59.648\alpha+41.800\beta.$$

Hiệu dương ưu tiên FM, âm ưu tiên A trong cặp này. Tại β = 1, α₀ = 83,652/59,648. Tại α = 1, β₀ = 17,796/41,800. Khi α tăng, J₄ trở nên âm hơn. Tại α = 1 và β = 0,5, hiệu chỉ còn 3,104 meV/spin nên cần thử khởi tạo đối nghịch. Đường bằng năng lượng không bao gồm entropy.

## 3. Kiểm tra các vector sóng khác

Đặt $x=\cos(q_xa), y=\cos(q_yb), z=\cos(q_zc)$. Cộng mỗi cặp số mũ liên hợp cho $2\cos$. Bốn đường chéo xy cho 4xy, tám đường chéo không gian cho 8xyz.

$$J(q)=2J_1(x+y)+2J_2z+4J_3xy+4J_4(x+y)z+8J_5xyz.$$

Hàm tuyến tính theo từng biến khi cố định hai biến kia. Đẩy lần lượt mỗi biến đến một đầu đoạn [−1,1] mà không giảm giá trị. Do đó luôn có cực đại ở một trong tám đỉnh. Các đỉnh đồng hạng có thể nối bằng đoạn phẳng. Theo Parseval, tổng trọng số Fourier của spin đơn vị cố định, nên $e\geq-\max_q J(q)/2-k_u$. Sóng dấu tại đỉnh đạt cận này với trục z và L chẵn. Lập luận chỉ dùng cho mô hình một spin/ô đang xét. EX01 độc lập q_z, mọi cách chọn dấu dọc z cho từng mặt FM đều đồng năng lượng.

## 4. Nhận diện từ quỹ đạo

Ở mỗi sweep, $M_q=N^{-1}\sum_i s_i e^{iqr_i}$. Bốn kênh m,A,C,G là độ lớn của M tại 000,001,110,111 theo đơn vị π trên từng hằng số mạng. Đo $S(q)=N\langle|M_q|^2\rangle$. Nếu biên độ tiến đến hằng số khi tăng L, S tăng như N. Spin độc lập cho S xấp xỉ 1. Một giá trị lớn trên một mạng chỉ gợi ý tương quan. Không suy ra pha thuận từ chỉ vì m nhỏ khi A lớn.

EX01 dùng $p=L^{-1}\sum_k|L^{-2}\sum_{i,j}s_{ijk}|$. Hai mặt có từ hóa ngược nhau có thể cho m = 0 và p = 1. Với các mặt độc lập, $N\,\mathrm{Var}(p)=L^2\overline{\mathrm{Var}(p_k)}$. Ghi riêng từng mặt để phát hiện thư giãn chậm.

Với u là m, A, C, G hoặc p, $\chi_u=N(\langle u^2\rangle-\langle u\rangle^2)/(k_BT)$ đo dao động biên độ theo meV⁻¹. Đây không phải đáp ứng tuyến tính của thành phần có dấu. $C_v=N\mathrm{Var}(e)/(k_BT^2)$ có đơn vị meV/spin/K. Đỉnh A liên hệ trật tự Néel. Đỉnh FM liên hệ trật tự Curie. Cả hai chỉ là T* hữu hạn khi chưa ngoại suy.

## 5. Độ bất định và độ nhạy

Mỗi seed có 20 khối theo thời gian. $ESS=n/(2\tau)$ với τ tính theo sweep. Ví dụ n = 100.000 và τ = 600 cho ESS ≈ 83,3, dưới 100. Xem cả độ rộng khối, tỷ số SE, trôi theo thời gian, sai khác giữa seed và giữa trạng thái đầu. Tính lại hiệu hai mômen sau khi xóa từng khối. Chọn SE lớn hơn giữa jackknife và độ phân tán trung bình từ các seed. Lấy mẫu lại seed và khối cùng lúc cho mọi mômen, chọn lại nút cực đại ở mỗi lượt.

$$S_i=\frac{T^*_{+}-T^*_{-}}{0.2T^*_0}.$$

Ví dụ minh họa giả định 600, 625, 650 K theo thứ tự trừ, gốc, cộng cho S = 0,4. Tăng 10% biên độ J âm làm J âm hơn. S âm nghĩa là tăng độ lớn liên kết làm giảm T* theo phép thử đó. Tính lại cả tử lẫn mẫu trong mỗi lượt. Giữ chung cùng lượt gốc cho mọi so sánh. Khoảng phân vị không chứa sai số rời rạc nhiệt độ. Hai đỉnh cùng nút không chứng minh đạo hàm bằng không.

## 6. Các hàm trong thư mục simulations/M07_exchange

Đọc theo thứ tự dữ liệu đi từ tham số đến hình.

* **base7.py**. Hàm base tạo danh sách hạt giống M07A, giới hạn hai chuỗi đồng thời và chia các cặp 20³ thành hai nửa. campaign.batch của M05 kiểm tra chữ ký, mã băm và trạng thái máy sinh số. Không cộng nửa đầu hai lần.
* **exchange7.m**. Nhận năm J, hai hệ số và ba nhiệt độ đã kiểm tra. Trả hiệu e_A − e_F, β tại hiệu bằng không và S. Đưa NaN khi thiếu đỉnh. Thử bằng bộ ba 90,100,110 K cho S = 1.
* **reference7.m**. Chọn EX05, EX04 hoặc B05, nhân J₅ trong bộ nhớ, so hiệu năng lượng bằng total_energy. Gọi metropolis_sweep cho từng sweep, kiểm tra chuẩn spin và năng lượng sau mỗi pha, lưu 14 cột quỹ đạo và JSON.
* **models7.py**. parameters kiểm tra dữ liệu gốc và tổng tích lũy. variants sinh các hệ số. exchange tính J(q) từ ba cosin. validate tạo sóng dấu cho từng góc, đối chiếu tổng trực tiếp, ghi JSON và bảng năng lượng.
* **design7.py**. groups chuyển danh sách mô hình và lưới thành nhóm chạy. designs lưu lô, seed đầu và lịch. Các đợt refine, long4, long5 chỉ chọn sau khi xem các đợt trước.
* **scan7.py**. launch tạo ba seed mỗi điều kiện. batch ước lượng thời gian và dung lượng, lưu kế hoạch, kiểm tra chữ ký khi chạy tiếp. sampler chỉ thay bộ tham số trong tiến trình con. observe tách phép đo EX01 theo sweep, gom L² spin liên tiếp trên từng mặt rồi lấy chuẩn. test7.py phát lại chính dãy số ngẫu nhiên trên bộ giải gốc để so từng phần tử.
* **preview7.py** tính phương sai từng chuỗi để chọn vùng quét tiếp. Bảng pilot chỉ dùng thiết kế. **reduce7.py** dùng sources đọc lại các đoạn có mã băm và tệp Octave. reduce_tables ghi 20 khối, chẩn đoán, phân bố và số lần m − A đổi dấu. decisions gọi lại joint.analyze theo từng mô hình để tránh gộp nhầm, chuyển p và p² vào vị trí m và m² riêng khi tính χ từng mặt, rồi so bộ giải.
* **baseline7.py**. node_draws lấy đúng seed của một nút và bootstrap toàn bộ mômen. peak chọn lại vị trí lớn nhất và tính tần suất chạm biên. baseline ghép các nút M06 và S5 đã chỉ định, gọi crossings của M06 để đếm cả giao điểm thiếu và đa nghiệm.
* **summary7.py**. screen xét đỉnh S2 theo kênh và lưới. order_map chọn biên độ lớn nhất nếu cả bốn kênh qua sàng lọc và chênh hai kênh đầu vượt hai lần tổng SE. Quy tắc hiển thị này chỉ xếp kênh, không kiểm định pha. contrast so với EX05 tại cùng T, cộng phương sai độc lập. follow trong **follow7.py** thay đúng những nút đã chỉ định, kiểm tra lại kênh phía lạnh, độ dài và hai phía đỉnh. Chỉ khi đủ bằng chứng mới thực hiện phép chia tính S.
* **archive7.py**. audit so mã seed, số khối và lần thử với thời gian từng lô. archive lưu ZIP theo đường dẫn từ gốc kho, đọc lại từng thành viên đối chiếu SHA-256 rồi băm toàn tệp.
* **plots7.py**. read đọc CSV. panel và save đặt bố cục và xuất hai định dạng. series đánh dấu trạng thái trên đường đo, ranges vẽ khoảng phân vị. baseline dựng hình 1–3, cutoffs hình 4–9, sensitivity hình 10–11, competition hình 12–14 và reliability hình 15. Xem [hướng dẫn đọc từng hình](../../results/M07/README.md).
