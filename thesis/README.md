# Bản thảo HUST

Chọn main.tex, XeLaTeX và BibTeX. Chạy make từ thư mục này hoặc nạp gói nguồn lên Overleaf. Cấu hình tại config/metadata.tex. Không yêu cầu đường dẫn tuyệt đối. Dùng Times New Roman nếu có, Liberation Serif nếu thiếu. Cần Latin Modern Mono cho mã. XeLaTeX, ieeetr và bộ TeX Live đầy đủ được khuyến nghị.

1. Vật liệu Mn–Al–C, vi cấu trúc và tính chất từ.
2. Cơ sở DFT và tương tác trao đổi.
3. Mô hình spin, suy dẫn ước lượng và thống kê.
4. MATLAB, Octave, Numba và kiểm chứng.
5. Hội tụ, đỉnh hữu hạn, đáp ứng trao đổi, đối chứng thực nghiệm và cacbon.
6. Kết luận, giới hạn, hướng phát triển.

Phụ lục đi trước danh mục theo mẫu. Thư mục code lưu bản trích nguyên văn để in, không thay cho checkout Git khi chạy. Bản thảo chưa được duyệt.

Khi giải nén lần đầu, chạy thêm một lượt sau make để ổn định danh mục và số trang.

```sh
make && xelatex -interaction=nonstopmode -halt-on-error main.tex
```
