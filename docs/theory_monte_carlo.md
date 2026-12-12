# Cơ sở tính toán cho Monte Carlo spin Heisenberg

[Báo cáo lý thuyết M01](../milestones/M01_Theory/REPORT_VI.md) trình bày vật liệu, 26 độ dời, Hamiltonian, phép lấy mẫu và bảng công thức quan sát. Tài liệu này nối các công thức với phép tính bằng mạng và chuỗi số đo.

## Từ cấu hình đến năng lượng

Với mạng tứ phương, có thể viết một cấu hình thẳng hàng dưới dạng $\mathbf s_i=(-1)^{\mathbf p\cdot\mathbf r_i}\hat z$, trong đó $\mathbf r_i=(x_i,y_i,z_i)$ là tọa độ nguyên và mỗi thành phần p bằng 0 hoặc 1. Dấu tích hai spin cách nhau $\mathbf d$ bằng $(-1)^{\mathbf p\cdot\mathbf d}$ vì $2\mathbf p\cdot\mathbf r_i$ chẵn. Đóng góp chỉ phụ thuộc lớp đối với bốn cấu hình sau.

| $\mathbf p$ | Cấu hình | $Q_p=\sum_{\mathbf d} J(\mathbf d)(-1)^{\mathbf p\cdot\mathbf d}$ |
| --- | --- | --- |
| (0,0,0) | FM | $4J_1+2J_2+4J_3+8J_4+8J_5$ |
| (0,0,1) | A-AFM | $4J_1-2J_2+4J_3-8J_4-8J_5$ |
| (1,1,0) | C-AFM | $-4J_1+2J_2+4J_3-8J_4+8J_5$ |
| (1,1,1) | G-AFM | $-4J_1-2J_2+4J_3+8J_4-8J_5$ |

Mỗi spin có tổng cặp theo hướng $Q_p$. Chia tổng năng lượng cho $N$ cho $e=-Q_p/2-k_u$. Chẳng hạn ở lớp 5 của C-AFM, $d_x+d_y$ luôn chẵn nên cả 8 cặp song song. Ở G-AFM, $d_x+d_y+d_z$ luôn lẻ và cả 8 cặp đối song. Cùng ý tưởng cho các vectơ sóng trật tự $\mathbf q=(p_x\pi/a,p_y\pi/b,p_z\pi/c)$, vì $e^{i\mathbf q\cdot\mathbf R_i}=\eta_p(i)$ với $\mathbf R_i=(ax_i,by_i,cz_i)$. Những kênh này nhận diện các cấu hình chọn trước. Có thể cần hệ số cấu trúc ở các $\mathbf q$ khác nếu xuất hiện dấu hiệu trật tự ngoài bốn kênh.

Trong tổng cặp trực tiếp, mỗi cột của bảng láng giềng biểu diễn một độ dời. Với cột k, tính và cộng $\sum_i\mathbf s_i\cdot\mathbf s_{j(i,k)}$ rồi nhân $J_k$. Lấy một nửa tổng với dấu âm và trừ phần dị hướng. Thay một spin rồi tính lại toàn bộ là phép đối chứng cho cập nhật cục bộ. So sánh với sai số tuyệt đối thích hợp vì hai phép tính cộng số thực theo thứ tự khác nhau. [Kiểm thử giải tích GNU Octave](../tests/test_analytic_configurations.m)

## Từ số đo tức thời đến đáp ứng và độ bất định

Mỗi số đo chứa $e$, $\mathbf m$ và ba $\mathbf m_p$, đều chuẩn hóa trên toàn bộ $N$ spin. Ví dụ trạng thái A-AFM hoàn hảo trên mạng chẵn cho $\mathbf m=\mathbf 0$, $\mathbf m_A=\hat z$, $\mathbf m_C=\mathbf m_G=\mathbf 0$. Nếu một chuỗi đi qua hai miền FM lý tưởng $+\hat z,-\hat z$ với tần suất bằng nhau, $\langle m_z\rangle=0$ và $\langle|m_z|\rangle=\langle m_z^2\rangle=1$. Do đó $\chi_z^*=N\beta$ trong ví dụ hai trạng thái, còn $\chi_{|z|}^*=0$. Sự khác nhau đến từ dao động đổi dấu. Binder của ví dụ bằng $2/3$. Với phân bố Gaussian có trung bình 0 và phương sai hữu hạn, $\langle m_z^4\rangle=3\langle m_z^2\rangle^2$, cho Binder bằng 0.

Đáp ứng so le được suy ra bằng cách thêm $-h_p N m_{p,z}$ vào Hamiltonian dùng cho đạo hàm. Thay $m_z$ bằng $m_{p,z}$ trong công thức phương sai cho $\partial\langle m_{p,z}\rangle/\partial h_p$. Trường từ đều chỉ liên hợp với tổng từ độ. Đỉnh của kênh so le có thể gợi ý nhiệt độ Néel nếu trật tự so le bền hơn khi tăng kích thước.

Lưu chuỗi có thứ tự thời gian lấy mẫu hoặc tổng từng khối kèm thứ tự để tính sai số. Với đại lượng tuyến tính $X$ được ghi mỗi $\Delta s$ sweep, tự tương quan ở độ trễ k là $\rho_X(k)=\operatorname{Cov}(X_t,X_{t+k})/\operatorname{Var}(X)$. Dùng quy ước $\tau_{\rm int}=\tfrac12+\sum_{k\ge1}\rho_X(k)$ tính theo khoảng giữa hai mẫu, khi đó $n_{\rm eff}\approx n/(2\tau_{\rm int})$. Nhân $\tau_{\rm int}$ với $\Delta s$ để đọc theo sweep. Hằng số ở từng chuỗi có phương sai bằng 0 khiến $\rho$ không xác định. Báo cờ chẩn đoán và đối chiếu giữa các khởi tạo. Với các tỷ số và phương sai, tính lại toàn bộ công thức khi bỏ một khối đủ dài hoặc lấy mẫu lại theo khối. [Kế hoạch hội tụ và sai số](convergence_plan.md)
