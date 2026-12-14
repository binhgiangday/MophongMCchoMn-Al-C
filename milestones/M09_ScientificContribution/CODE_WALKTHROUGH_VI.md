# Từ một cấu hình spin đến kết luận vật lý

Đọc kèm [mã M09](../../simulations/M09_scientific_contribution), [cách chạy](../../results/M09/README.md) và [giải thích từng hình](THESIS_FIGURE_INDEX.md). Các số minh họa từ công thức dưới đây là phép tính tay. Các số có seed trong bảng là kết quả đo.

## A. Đại lượng cần đo

Một ô nguyên thủy đóng góp một hướng sᵢ có ba thành phần thực và độ dài 1. Mô hình Heisenberg cổ điển cho phép xoay liên tục. Mômen hiệu dụng 2,352 − 0,056 = 2,296 μB dùng đổi từ độ sang SI. J đã theo chuẩn spin đơn vị. Tại trường bằng 0,

    H = −½ Σᵢ Σⱼ Jᵢⱼ sᵢ·sⱼ − ku Σᵢ sᵢz²
    Cₙ = Σᵢ Σⱼ∈n(i) sᵢ·sⱼ / (N zₙ)
    eₙ = −zₙ Jₙ Cₙ/2

Mỗi cặp đi qua hai lần. Với J dương, song song có năng lượng thấp hơn. Với J âm, phản song song có lợi. Dị hướng ku dương ưu tiên cả +c và −c. Điểm khác biệt là dấu của tương tác mô tả xu hướng của một cặp còn dấu tương quan mô tả trung bình trong toàn mạng. FM lý tưởng cho Cₙ = 1. Lớp 4 có tám liên kết nên e₄ = −8(−7,456)/2 = +29,824 meV/spin. Ở 300 K, C₄ = 0,676331 cho +20,171. Tương quan này vẫn dương vì các tương tác khác giữ hai spin gần song song. Không thể biết năm C từ một phương trình năng lượng.

Cộng vectơ rồi chia N cho từ độ, lấy chuẩn cho m. Nếu nhân từng spin bằng (−1)^z, (−1)^(x+y), (−1)^(x+y+z) trước khi cộng, ta đo ba trật tự A, C và G. S(q)=⟨|Σᵢ sᵢ exp(iq·rᵢ)|²⟩/N đo cả cấu trúc dài hơn. Trạng thái hoàn toàn phù hợp cho S=N, spin độc lập đẳng hướng cho kỳ vọng 1. Cân bằng nhiệt làm suy giảm trật tự dài trong khi cặp gần còn tương quan. Hệ hữu hạn có đỉnh dao động tròn, không có kỳ dị kiểu giới hạn vô hạn.

Mạng này không có biến chiếm chỗ. Mn trên vị trí Al và C xen kẽ có thể đổi đường trao đổi, độ lớn mômen và độ bền pha. Đọc [đối chứng neutron](NOVELTY_MATRIX.md) và [số liệu carbon](../../results/M09/mnalc_discussion/README.md) trước khi chuyển từ mô hình sang mẫu thật.

## B. Thuật toán và thống kê

1. Lập N=L³ vị trí, cộng độ dời nguyên và lấy phần dư theo L để nối hai mặt đối diện. Mỗi hàng có 4+2+4+8+8 láng giềng, không lặp và có chiều ngược. Biên tuần hoàn bỏ bề mặt tự do và giới hạn bước sóng.
2. Chọn ngẫu nhiên một vị trí có hoàn lại. Đề xuất hướng đều trên cầu bằng z đều trong [−1,1] và φ đều trong [0,2π). Đều theo góc cực sẽ làm dày điểm ở cực. Với hᵢ=ΣⱼJᵢⱼsⱼ, ΔH=−(s′−s)·hᵢ−ku(s′z²−sz²). Không chia hai ở đây vì cả hai chiều cùng đổi. FM +z sang x tốn 223,356+0,248412 meV.
3. Nhận nếu ΔH≤0 hoặc u<exp(−ΔH/kBT), kB=0,08617333262 meV/K. Đề xuất đối xứng giúp tỉ số xác suất thuận/ngược bằng tỉ số trọng số Boltzmann. Chỉ khi nhận mới thay spin và các tổng. N lần thử là một sweep, không cho thời gian vật lý. Seed tái tạo luồng giả ngẫu nhiên. Giữ trạng thái bộ sinh để nối chuỗi.
4. Bỏ phần cân bằng, đo trong phần còn lại, không nối các nhiệt độ. Kiểm hai nửa và trung bình 75% đầu so với toàn chuỗi. Với τ=½+Σρ hiệu dụng, ESS=n/(2τ). Ví dụ m ở L8 625 K FM có τ lớn nhất 84,38 sweep nên ESS nhỏ nhất xấp xỉ 296 trong 50.000 sweep. Với Cₙ, n chỉ bằng số sweep đo chia 25. Trong checks đơn vị τ là lần ghi, trong decisions là sweep.
5. Chia 20 khối theo thời gian từng seed. Điều kiện từng kênh gồm ESS≥100, rộng ≥5τ, SE20/SE40 trong [0,6,1,6], độ lệch hai nửa ≤4 sai số kết hợp, độ lệch chạy ≤3 SE. Lưu cả SE với 5,10,50,100 khối. Kiểm chênh chuỗi, độ ổn định nửa đầu, ngưỡng sai số và khởi tạo khi có. ESS lớn không loại trừ mắc kẹt.
6. Từ e=H/N, χₘ=N Var(m)/(kBT), Cv=N Var(e)/(kBT²), U=1−⟨mz⁴⟩/(3⟨mz²⟩²), Qm=⟨m⁴⟩/⟨m²⟩². χₘ là chỉ báo dao động độ lớn, khác đáp ứng dọc dùng mz. Phải tái tính hàm phi tuyến sau mỗi lần bỏ một khối theo seed. Lấy SE lớn hơn giữa jackknife và độ phân tán trung bình giữa seed. Xét riêng các mômen nền. Không cộng phương sai lớp như thể các lớp độc lập.
7. Mỗi lượt bootstrap lấy lại seed rồi khối trong seed, đồng bộ các cột cùng thời điểm, độc lập giữa nhiệt độ. Chọn lại cực đại trong 1.500 lượt. Nút quan sát và hai bên phải đạt. Báo phân vị 2,5 và 97,5% trên lưới và tần suất chạm biên. Khoảng này có điều kiện theo cửa sổ đã chọn, chưa kể điểm bị bỏ sót.
8. Đặt J′=λJ. Đạo hàm tương đối (1/T*)dT*/dλ tại 1 xấp xỉ [T*(1,1)−T*(0,9)]/(0,2T*(1)). L8 lưới 10 K cho (595−655)/125=−0,48. Dùng chung lần rút nền ở hai hệ số, thay từng nhiệt độ ±nửa bước cho kịch bản rời rạc. Để xét T*(L)=Tc+A L^(−1/ν), thay ν cố định và bỏ L nhỏ nhất. Giao trục nhạy với lựa chọn này nên chưa thể dùng như Tc.

## C. Đi theo mã nguồn

### MATLAB và Octave

```matlab
% Ví dụ sử dụng trong check9 sau khi tạo lat, nb, off, id, s, mat.
q = pi*[0 0 0; 0 0 1; 0 0 1/3]; % L = 6 cho phép cả ba q
[C,en,ea,e,S,Jq] = shell9(s,lat,nb,off,id,mat,q);
assert(abs(sum(en)+ea-e)<1e-8);
```

* **shell9** nhận s kích thước N×3, tọa độ N×3, nb N×26 đánh số từ 1, off 26×3, id 26×1, mat chứa J và ku tính theo meV, q K×3 rad/ô. K ở đây là số vectơ. Vòng k chọn cột láng giềng. Nhân từng phần tử s với s(nb(:,k),:) và cộng chiều 2 được N tích vô hướng. Cộng theo id rồi chia Nz. C và en là hàng 1×5, ea và e là số meV/spin. Pha phức nhân s cho K×3, cộng bình phương môđun cho S cột K×1. cos(q offᵀ) nhân trọng số cho Jq cùng cỡ theo meV. Kiểm chuẩn, bội, qL/2π nguyên và tổng độc lập. Nhầm nhân ma trận với nhân từng phần tử làm sai C.
* **check9** không đối số. Dùng load_material_data, build_lattice, build_neighbors, initialize_spins và total_energy cũ. Ghi 5×216 hàng spin và 5 hàng kết quả, xác nhận S=N ở bốn trạng thái đúng và thử trạng thái thứ năm sau 12 sweep 650 K. Mẫu này chỉ kiểm mã.
* **reference9** không đối số. L4, ba seed, mỗi vòng gọi metropolis_sweep, sau mỗi 25 vòng gọi shell9 và so H. Ghi x 7000×14 và y 280×9, trạng thái cuối MAT và mô tả JSON. Ở L4 chỉ số hài 2 có qz=π. Bỏ qua seed đã có JSON, không chạy đè. Kiểm đường dẫn, phiên bản và kích thước trước khi dùng lại.

### Python và Numba

```python
# Ví dụ kiểm trên cùng ảnh spin sau khi đã dựng graph
nb, w, signs = graph
c, ea, direct = shells(s, nb, w, mat['ku'], ZARR)
en = -0.5 * ZARR * mat['J'] * c
assert abs(en.sum() - direct) < 1e-8
```

* **core9.shells** cùng đầu vào hình học nhưng nb bắt đầu từ 0, w dài 26, z dài 5. Đặt k về 0 ở mỗi site, tăng theo từng cặp. Tích ba thành phần được cộng riêng vào c và tổng có trọng số h. Trả c dài 5, ea và −h/(2N). EX04 vẫn duyệt 26 cột. **spectrum** nhận s, xyz, q và L, từ chối q không tương thích, trả K giá trị S như trên.
* **prepare** tách U kích thước B×4 thành B chỉ số, B×3 hướng và B số chấp nhận. **chunk** lấy s, tổng, graph, rng, vật liệu, L, T và số sweep chia hết cho 25. Mỗi đợt B=25N, evolve cập nhật tại chỗ. Mảng x và y theo [từ điển](../../results/M09/README.md). Tổng mặt phẳng L×3 qua FFT lấy hàng 2, chú ý thứ tự z. Cuối đoạn tính lại mọi tổng. **check** đọc cấu hình Octave, đối chiếu với công thức dấu, năng lượng, phổ, hàm draws cũ và sáu bộ tham số. Không dùng chung giá trị ngẫu nhiên để suy ra hội tụ thống kê.
* **run9.spec** gom L,T,model,seed,số sweep và khởi tạo thành một bản ghi. **design** sinh danh sách từng lô, tránh đo lại đầu mút M07. **task** nhận bản ghi và mốc dừng, lặp từng 5.000 sweep, chặn đoạn cuối bằng min, chỉ khôi phục khi hàm băm liên kết, mã và điều kiện khớp. Trả seed, mốc, mã băm và giây. **batch** nhận tên và danh sách đồng cỡ, tính số lần thử, byte và giây ước tính, hai tiến trình chạy chuỗi độc lập. Kiểm tổng và chạy lại bằng restart9, đặc biệt 7.000 sweep.
* **reduce9.traces** đọc kế hoạch, bản ghi thời gian, dấu kiểm và tệp MAT, phát từng bộ metadata,x,y hoàn chỉnh. **collect** loại cân bằng, dựng Cₙ,eₙ và mômen, kiểm đóng năng lượng rồi ghi một hàng/seed, một hàng/kênh/seed và 20 hàng khối/seed. Tên corr2 dành cho láng giềng, C2 trong dữ liệu dài là bình phương biên độ so le C. Kiểm hai tập tên rời nhau.
* **linear** nhận khối và chẩn đoán. Hàm con **estimate** nhận mảng seed×khối×16, trả trung bình, SE bảo thủ, hai thành phần SE và số theo seed. Với trung bình tuyến tính, sai số loại một khối bằng độ lệch chuẩn khối chia căn số khối. Kiểm từng cặp seed, mốc 0,015 cho C, 0,5 meV/spin cho e và 0,03 cho S/N, tỉ lệ nhận. e₅ bằng đúng 0 ở EX04 không có ESS. **decisions** ghép với analyze của M06, so khởi tạo cùng lịch và so backend. Xem cột flags trước khi dùng mean.
* **evidence9.moments** nối khối M06–09, chọn lại theo ids. **baseline** nhận quyết định và khối, thêm 645 K, loại trùng bằng khẳng định duy nhất, gọi peak, crossings, fits cũ và trả lưới gốc cùng lượt rút. **matched** nhận thêm lưới gốc và lượt rút, ghép lưới theo T, chọn lịch dài ở điểm thay thế, kiểm m² vượt A²,C²,G² hơn 4 SE kết hợp và m,m² đạt. Đây là kiểm ưu thế hữu hạn. **sensitivity** nhận bảng đỉnh và các vectơ 1.500 nút, chỉ chia khi cả ba đỉnh dùng được, ghi cả hiệu giữa cỡ. **response_bounds** nhận ba nhiệt độ và bước theo K, lấy min/max của tám tổ hợp nửa bước. Không coi đó là khoảng tin cậy.
* **tables9.fourier** tính cos trên 26 độ dời cho tám góc và năm điểm dọc, so đa thức, xuất biên và khe. **references** lọc sổ nguồn theo đại lượng, kiểm phần trăm nguyên tử và giữ đơn vị gốc. **wide** chuyển mỗi nhóm chuỗi sang một hàng với năm trường cho mỗi đại lượng. **summarize** nhận decisions, kiểm hai tổng năng lượng, đổi S/N về S bằng N và xuất bảng. **contrasts** ghép cùng L,T,FM để tính hiệu và căn tổng phương sai của hai nhóm độc lập. Phân biệt nhóm bằng ids khi trùng nhiệt độ.
* **plots9.canvas** nhận tiêu đề, nguồn và số ô, tạo hình và trục. **series** sắp T, vẽ mean ± SE và tô rỗng nếu chưa đạt. **axes_T** thêm K, đơn vị và chú giải. **save** xuất PNG 300 dpi và SVG cố định metadata. **baseplots** dùng grid và bảng 3 cho hình 1–5. **perturbations** dùng grid biến thể và response cho 6–10. **decomposition** lọc decisions và structure cho 11–16. **mechanism** ghép khe, điểm M07 và khởi tạo cho 17–19. **literature** đối chiếu bảng 7 với quy đổi M08 cho 20. Kiểm số đường, nhãn, sai số và mã băm để phát hiện sai nhóm.
* **archive9.cost** cộng thời gian lô và đếm lần thử từ tệp thực, tách tiền tố lỗi. **archive** nén từng thành viên, đọc lại và so kích thước, SHA-256. Các chương trình độc lập preflight.py, restart9, sources9, quick9, follow9 và test9 lần lượt kiểm nền, nối chuỗi, nhận dạng PDF, xem sơ bộ L12, lập danh sách tinh chỉnh và kiểm chéo bảng. Không trộn đầu ra quick9 vào kết luận.

## D. Đọc kết quả

Theo [20 chú giải](THESIS_FIGURE_INDEX.md), trước hết xác định trục, cấu hình và đại lượng, sau đó xem cờ cùng sai số trong [tám bảng](THESIS_TABLE_INDEX.md). Thử tính lại điểm 300 K, tiếp theo so 625 K giữa ba khởi tạo và giải thích vì sao m đạt nhưng mz chưa đạt. Cuối cùng dùng hình 5 và 10 để phân biệt bất định của ngoại suy với dấu đáp ứng hữu hạn.
