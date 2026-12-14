# M10 · Báo cáo bàn giao bản thảo

Nguyễn Hữu Bình Giang · Kỹ thuật vật liệu · Đại học Bách khoa Hà Nội

Nhánh milestone-10-graduation-thesis xuất phát từ main tại 434bf538c627f7a8d8807e7e0825017c339fc287. Mười lần hợp nhất PR từ #1 đến #10 tương ứng M00–M09. Không thay bộ giải, cấu hình nghiên cứu hay kết quả cũ. Hồ sơ này dành cho phản biện và trình thầy, chưa duyệt nộp.

## Đọc theo mục đích

- Đồ án ở [thesis/main.pdf](../../thesis/main.pdf). Từ thư mục thesis chạy make bằng XeLaTeX và BibTeX. Kiểm tra [thông tin cần bổ sung](MISSING_METADATA.md) trước khi in. [Biên bản QA](THESIS_QA.md) giải thích phông chữ và đối chiếu hai bản dựng.
- Tra cứu 24 công trình qua [danh mục](LITERATURE_PROVENANCE.csv) và [mức tiếp cận](SOURCE_INVENTORY.md). Hai phiên bản Kim dùng chung một công trình. Hai preprint không đưa vào 22 mục khoa học đã trích. Nguồn thứ 23 là kho mã. Chỉ số trang gộp dùng định vị. Đối chiếu lại tác giả Peczak cho mốc nghịch đảo 0,6929(1), giữ số cũ.
- Dùng [kiểm toán luận điểm](CLAIM_AUDIT.md), [chỉ mục hình](FIGURE_SOURCE_INDEX.csv) và [chỉ mục bảng](TABLE_SOURCE_INDEX.csv) để truy nguyên kết quả. Chạy `python3 milestones/M10_Thesis/verify_tables.py` tại gốc kho. Xem [nhật ký](EXECUTION.log) và [12 gói thô còn thiếu](ARCHIVES.md).
- [Sổ tay](Huong_dan_code_MATLAB_MnAl.pdf) giải thích các khối lệnh của 15 tệp và ba hàm phân tích. [Bài thực hành](Huong_dan_chay_Monte_Carlo.pdf) có cả cách chạy khi không có Git. [92 câu hỏi](Cau_hoi_phan_bien_do_an.pdf) và [20 trang trình chiếu](Bao_ve_MnAl.pdf) dùng để luyện tập. Sửa [PowerPoint](Bao_ve_MnAl.pptx) và đối chiếu [lời nói](guides/NOTES_VI.md). Các hình là ảnh kết xuất từ đồ thị của kho. PDF trình chiếu là bản ảnh.
- Dựng lại ba tài liệu học tập bằng `bash milestones/M10_Thesis/guides/make.sh reader qa run` trên máy có XeLaTeX, Noto Sans, Noto Sans Mono và Liberation Serif. Lệnh ghi PDF vào thư mục M10. Đọc [phiếu trình thầy](SUPERVISOR_REVIEW.md) và [kế hoạch bài báo](PUBLICATION_PLAN.md).

## Kết luận có thể bảo vệ

Mô hình spin đơn vị τ-MnAl theo Nieves cho đỉnh dao động độ lớn từ độ ở 625, 635, 625 và 625 K tại L bằng 8, 12, 16 và 20. Khoảng bootstrap 95% có điều kiện lần lượt là 620–635, 615–635, 620–630 và 625–635 K. Chưa xác lập nhiệt độ chuyển pha khối.

Trên lưới 10 K, tăng độ lớn J₄ làm đỉnh giảm, tăng J₅ làm đỉnh tăng ở L8 và L12. Dấu được hỗ trợ trong cửa sổ đã đo. Xếp hạng độ lớn và phụ thuộc kích thước chưa rõ. Ở L8, 625 K, EX05 khởi tạo FM, C₄ = 0,15988 ± 0,00105 và e₄ = +4,7683 ± 0,0312 meV/spin. Dấu dương của năng lượng phản ánh chi phí của liên kết phản sắt từ trong cấu hình còn tương quan dương.

Đối chứng lấy mẫu độc lập đạt 30/41 kênh, còn 11 kênh chưa kết luận. Chỉ mô phỏng trực tiếp pha nền. Ảnh hưởng của C được phân tích theo công bố. Không suy nồng độ C từ J, không dự đoán đường trễ hay lực kháng từ. Chưa đủ bằng chứng gửi bài báo. Xem [bảng nghiệm thu](CHECKLIST.md) trước khi quyết định sử dụng.
