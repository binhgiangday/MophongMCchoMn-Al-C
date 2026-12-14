# Kiểm tra bảo toàn nghiên cứu Monte Carlo

**PASS** cho kiểm tra thay đổi tệp so với main tại `bab3805bca50dca387cb201d9023d6c705217e9f`. PDF đầu vào khớp với thesis/main.pdf tại mốc này.

| Bản | SHA-256 của PDF |
|---|---|
| Đầu vào | 8bae1f417f2e7414c2766072fe37e8cb664f84b169e040d8e26497bbf1cab3de |
| Sửa tổng quan | 4a6e425c608390408ea0fbd5038b0fd77fd0025d241f3f3e275cc5edb75a9397 |

Các lệnh sau chạy tại gốc kho. Hai lệnh cuối phải không xuất đường dẫn.

```sh
git diff --name-status bab3805
git diff --name-only bab3805 -- . ':(exclude)thesis' ':(exclude)theory_revision'
git diff --name-only bab3805 -- thesis/main.tex thesis/formatting.tex thesis/config thesis/packages.tex thesis/chapters/05.tex thesis/frontmatter/dau.tex thesis/appendices thesis/tables thesis/code
```

Mã MATLAB, Python, dữ liệu, cấu hình, thống kê, hình kết quả và hồ sơ M00–M09 giữ nguyên. Các bảng số hóa mới trong theory_revision chỉ phục vụ tổng quan. Hình 2.5 sử dụng lại thesis/figures/810.pdf nguyên trạng.

Kiểm tra dưới đây đã đạt với cả bốn tệp. Chỉ gỡ nhãn chương mới và khôi phục số dẫn chiếu cũ trong bộ nhớ trước khi so byte. Không ghi đè nguồn. Chương kết luận không cần chuẩn hóa.

```python
from pathlib import Path
import subprocess, re
for name in ['02','03','04','doichieu']:
    path = 'thesis/chapters/' + name + '.tex'
    s = Path(path).read_text()
    s = re.sub(r'\\label\{ch:(mc|code|result)\}', '', s)
    for i,k in enumerate(('mc','code','result'),2):
        s = s.replace('chương~\\ref{ch:'+k+'}', 'chương '+str(i))
    assert s.encode() == subprocess.check_output(['git','show','bab3805:'+path])
```

**NOT RUN** cho chạy lại MC, DFT hay kiểm định thống kê mới. Kiểm tra này chỉ xác nhận bảo toàn phiên bản đã lưu.
