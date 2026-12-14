# M09 · Dữ liệu và tái lập

[Báo cáo](../../milestones/M09_ScientificContribution/REPORT_VI.md) · [Hình](../../milestones/M09_ScientificContribution/THESIS_FIGURE_INDEX.md) · [Bảng](../../milestones/M09_ScientificContribution/THESIS_TABLE_INDEX.md) · [Giao thức](../../simulations/M09_scientific_contribution/protocol.md) · [Lệnh đã chạy](../../milestones/M09_ScientificContribution/EXECUTION.log)

## Chạy từ thư mục gốc

Môi trường đã chạy dùng Python 3.12.14, NumPy 2.3.5, Numba 0.68.1, SciPy 1.17.0, pandas 2.2.3, Matplotlib 3.10.8 và GNU Octave 9.4.0. Lệnh dưới cần các phiên bản thư viện và phông tương thích để so khớp từng byte. Không cần chạy lại MC để tạo hình.

```bash
set -e
export OPENBLAS_NUM_THREADS=1
d=simulations/M09_scientific_contribution
export PYTHONPATH=python:simulations/M03_validation:simulations/M04_pilot:simulations/M05_convergence:simulations/M06_phase_transition:simulations/M07_exchange:simulations/M08_comparison:$d
sha256sum -c results/M09/analysis.sha256
for script in reduce9 evidence9 tables9 plots9 test9
do
    python "$d/$script.py"
done
sha256sum -c results/M09/analysis.sha256
```

**Chạy lại từ dữ liệu thô** trong bản sao có lịch sử Git đầy đủ. Hai ZIP ngoài Git được bàn giao cùng [mã băm](SHA256SUMS). Kiểm bằng sha256sum -c với hai tệp ở cùng thư mục. Giải nén M09_raw.zip từ gốc vào results/M09/raw và backend_comparison, giữ biến M09_RAW chưa đặt hoặc đặt bằng đường dẫn tuyệt đối tới raw. Chạy python "$d/reduce9.py" --raw rồi chuỗi phân tích trên. [Manifest](statistics/manifest.csv) có SHA-256 và số byte từng phần. Tệp .mat nằm trong ZIP. M09_shell_samples.zip chứa mỗi seed hoàn chỉnh một tệp .npy gồm toàn bộ hàng y sau cân bằng, không đủ để kiểm ΔH mọi sweep. compact9.py so trực tiếp từng mảng với kho đầy đủ.

**Kiểm mã .m** trên bản sao bằng `octave --quiet --eval "addpath('tests','matlab','simulations/M03_validation','simulations/M09_scientific_contribution'); check9"` rồi chạy core9.py và restart9.py. Để chạy mới reference9, dùng thư mục đầu ra sạch cho oct*.json và oct*.mat. Mã bỏ qua seed đã lưu. Không chạy lệnh tạo chuỗi mới trong thư mục kết quả đã khóa.

**Tái chạy MC** dùng kế hoạch statistics/batches/*.json. Tạo bản sao mới có thư mục kết quả trống cho từng đợt, tạo statistics và backend_comparison, đối chiếu revision và versions trước khi chạy. Dùng run9.py upper tại 5ce9d2b, các lô J4lo_8 J4hi_8 J5lo_8 J5hi_8 J4lo_12 J4hi_12 J5lo_12 J5hi_12 starts shells tại 1a1aafe. Các lô tùy chỉnh crosscheck, fine8 và follow8 dùng tệp JSON chỉ gồm mảng jobs với đúng tên lô tại revision ghi trong kế hoạch. Tệp .timing đánh dấu lô hoàn tất. Việc khôi phục tại chỗ đòi hỏi cùng phiên bản và chuỗi mã băm, không dùng lẫn bản ghi cũ với seed mới. Tệp upper_140000 ghi thời gian tường đợt hai và thời gian từng seed tích lũy. Chỉ cộng hai wall để tính thời gian lô. Mốc đầu 5ce9d2b có lỗi khi tổng số sweep không chia hết cho 5.000, chỉ dùng với upper đã chia hết.

## Quy ước

* N=L³. S3, S4, S5, S6 chỉ lịch cân bằng + đo lần lượt 10k+20k, 20k+50k, 40k+100k và 80k+200k sweep. S₄ và S₅ có chỉ số dưới trong báo cáo chỉ hệ số đáp ứng. T tính theo K, e theo meV/spin, χ theo meV⁻¹, Cv theo meV/(spin K).
* x mỗi sweep có e, ba thành phần m, ba thành phần từng A,C,G và tỉ lệ nhận. y mỗi 25 sweep có corr1…5, ea, ex trực tiếp, et cập nhật, S(qz=4π/L). Dữ liệu thô Numba mỗi đoạn còn có s, sums, rng. Không lưu toàn bộ spin ở từng sweep.
* statistics/chains.csv có seed, commit, lịch, số lần thử, thời gian và sai số đóng. checks.csv có τ theo đơn vị ghi, ESS, độ trôi và SE các cỡ khối. blocks.csv giữ 20 hàng theo thứ tự cho từng seed. decisions.csv có τ theo sweep, SE, khoảng bootstrap 95%, flags. starts.csv lọc riêng 625 K. incomplete lưu kế hoạch bị loại. cost.csv sửa số lần thử thực, không sửa bản gốc.
* baseline_completion dùng lại nền M08 và thêm 645 K. exchange_sensitivity giữ kết quả trước và sau thay điểm, draws cuối và kịch bản lưới. Cả hai dùng lại đúng id từ M06–M08. shell_correlations/common_T.csv cho hiệu tại cùng nhiệt độ và cả hai lịch khi có. magnetic_order dùng q rad/ô và Q theo Å⁻¹, S_mean là S, mean là S/N. Hình 18 chỉ lọc một số mô hình M07.
* Bảng 8, sổ tra cứu tài liệu và bản thảo nhận định được biên soạn thủ công. Các bảng số 1–7 và 20 hình do mã sinh. Bộ kiểm analysis.sha256 bao gồm cả đầu vào khối và tệp gốc của M09 trong Git. Không bao gồm hai ZIP, tệp MAT hay Markdown.
