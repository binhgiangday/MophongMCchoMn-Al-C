# Biên bản kiểm tra bản thảo

- PASS · XeLaTeX → BibTeX → XeLaTeX hai lần, A4, 104 trang PDF gồm năm chương (trang in 1–12, 13–21, 22–33, 34–64, 65–66), năm phụ lục, 45 hình, 46 bảng và 23 mục tham khảo (22 công trình và kho mã). Ba chương đầu ngắn hơn khoảng dự kiến. Số trang là kết quả dàn trang, không chèn nội dung lặp để đạt chỉ tiêu.
- PASS · Xem bản dựng thu nhỏ và phóng to mẫu bìa, trang nội dung. Đối chiếu mục lục, đầu chương, chú thích, biểu thức, chữ Việt, bảng, trích mã, phụ lục và tài liệu tham khảo. Không thấy lỗi tràn lề, thiếu glyph hay tham chiếu chưa xác định trong log cuối. Kiểm tra trực quan theo mẫu, chưa đọc soát bản in giấy.
- PASS · Giải nén gói độc lập 92 tệp, kiểm CRC, chạy make và so khớp văn bản từng trang. Không yêu cầu PDF bài báo hoặc dữ liệu thô. Xem EXECUTION.log để đối chiếu phiên bản và SHA-256. Overleaf trực tuyến NOT RUN.
- PASS · Chạy python3 milestones/M10_Thesis/verify_tables.py từ gốc repo. Đối chiếu 171 tệp manifest, mã, bảng, đỉnh, sai phân và năng lượng. Giới hạn của phép kiểm là các tệp đã lưu.
- PENDING SUPERVISOR APPROVAL · Dùng Liberation Serif thay Times New Roman, cỡ 13 pt, bước cơ sở 16,5 pt để xấp xỉ giãn dòng Word. Trích dẫn số với ieeetr. Cần xem lại phân trang trên máy có Times New Roman nếu đổi font. Thông tin hành chính, tên đề tài và quy cách đóng quyển chưa duyệt.
- INCONCLUSIVE · Một phần hình và bản in gốc trong thư viện, lấy mẫu độc lập 11 kênh, ngoại suy nhiệt động và xếp hạng độ nhạy. Không dùng việc biên dịch thành công để xác nhận những nội dung này.
