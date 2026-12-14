# Nghiệm thu theo bằng chứng

|Hạng mục|Trạng thái|Bằng chứng và giới hạn|
|---|---|---|
|M10A · Nền main, lịch sử, danh mục, ma trận, bộ khung|PASS|434bf53, PR #1–10, SOURCE_INVENTORY.md, LITERATURE_PROVENANCE.csv, CLAIM_AUDIT.md|
|Kiểm toàn bộ hình và bản in 01, 03, 04, 05|INCONCLUSIVE|Có lớp chữ và một số bản rời. Tải bản gộp nhị phân gặp lỗi 403|
|Đọc lại 12 archive thô|FAIL|Không có trong bộ làm việc, xem ARCHIVES.md|
|Kiểm tệp kết quả M08 và M09|PASS|51/51 và 120/120 SHA-256|
|M10B · Năm chương và phụ lục, mã, hình, bảng|PASS|thesis/main.tex, hai chỉ mục, VERIFY bằng verify_tables.py. Ba chương đầu ngắn hơn dự kiến|
|M10C · PDF và ZIP độc lập|PASS|104 trang, 45 hình, 46 bảng, 23 trích mục, dựng lại thành công. Xem THESIS_QA.md|
|Đúng phông Times New Roman trên bản PDF này|FAIL|Dùng Liberation Serif theo phương án thay thế cho phép|
|Overleaf trực tuyến, in giấy|NOT RUN|Kiểm cục bộ XeLaTeX|
|M10D · Mã, thực hành, 92 câu hỏi|PASS|899 dòng mã lõi và ba hàm phân tích, hai phép thử Octave, hướng dẫn và bằng chứng tại demo|
|MATLAB thương mại và MATLAB Online|NOT RUN|Bài tập không cần Git đã chạy trong Octave|
|Tái chạy toàn chiến dịch, DFT mới, mô phỏng MnAlC|NOT RUN|Ngoài phạm vi|
|So chuỗi độc lập trên mọi kênh|INCONCLUSIVE|30 PASS, 11 INCONCLUSIVE|
|Đỉnh hữu hạn và dấu đáp ứng lớp 4, 5|PASS|Các cỡ và lưới nêu trong CLAIM_AUDIT.md|
|Tc khối, lớp phổ quát, thứ hạng và giản đồ pha|INCONCLUSIVE|Chưa đủ cỡ, bằng chứng cân bằng và vectơ sóng|
|M10E · Phiếu duyệt, đề cương bài báo, trình chiếu|PASS|SUPERVISOR_REVIEW.md, PUBLICATION_PLAN.md, PPTX và PDF 20 trang cùng ghi chú|
|Đề tài, mẫu khoa và hồ sơ hành chính|PENDING SUPERVISOR APPROVAL|MISSING_METADATA.md|
|Đủ điều kiện công bố|INCONCLUSIVE|Còn thiếu thử độ bền và rà trùng lặp|
|Nộp chính thức, gửi bài, hợp nhất main, mốc tiếp|NOT RUN|Chỉ bàn giao để xem xét|
