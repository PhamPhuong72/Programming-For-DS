# Kế hoạch Câu hỏi Nghiên cứu & Danh mục Kiểm tra Đạt chuẩn

- **Số lượng thành viên ($n$):** 3 thành viên (`Trần Trọng Tú - 24122024`, `Phạm Phương - 24122011`, `Cao Bản - 24122029`)
- **Tổng số câu hỏi ($2 \times n$):** 6 câu hỏi (4 câu hỏi Non-ML chuyên sâu + 2 câu hỏi Machine Learning có giám sát)
- **Phân công:** Mỗi thành viên phụ trách đúng 2 câu hỏi.

| Mã | Thành viên phụ trách | Câu hỏi cụ thể | Đối tượng thụ hưởng & Quyết định thực tế | Tiêu chí chiều sâu D1–D6 hoặc ML | Trạng thái |
|---|---|---|---|---|---|
| **Q1** | Trần Trọng Tú (`24122024`) | Trong anime `TV` đã chiếu xong từ 7 tập trở lên ($\ge 100$ người bắt đầu xem), series dài hơn (7–13 đến 53+ tập) có đi kèm tỷ lệ bỏ dở thực tế (`active_drop_rate`) cao hơn không, người bỏ dở dừng sớm đến mức nào (`early25_drop_share`), và xu hướng có giữ theo thể loại chính? | Ủy ban sản xuất & nền tảng streaming cân nhắc độ dài series TV và chú ý 25% số tập đầu | **D1, D3, D4, D5, D6** | Hoàn thành |
| **Q2** | Phạm Phương (`24122011`) | Với cùng một anime (kết thúc phát hành 2006–2012, hoàn thành đến 2017), nhóm hoàn thành trong năm kết thúc phát hành và nhóm hoàn thành sau 1–5 năm chênh lệch điểm và thứ hạng thế nào? Kết quả khác ra sao giữa các định dạng? | Đội ngũ xây dựng bảng xếp hạng và quản lý danh mục đọc chênh lệch điểm và mức ổn định thứ hạng giữa hai nhóm hoàn thành | **D1, D2, D3, D4, D6** | Hoàn thành |
| **Q3** | Cao Bản (`24122029`) | Các phần tiếp theo (`Direct Sequel`) cao điểm hơn phần gốc bao nhiêu, quy mô người xem giữ lại được bao nhiêu %, và bao nhiêu phần chênh lệch điểm đến từ hiệu ứng *tự chọn lọc khán giả* trên cùng tài khoản? | Nhà đầu tư & Studio phân bổ vốn giữa sản xuất *Sequel* và phát triển IP mới (*Standalone*) | **D1, D3, D4, D5, D6** | Hoàn thành |
| **Q4** | Cao Bản (`24122029`) | Độ hào phóng chấm điểm (`user_score_leniency`) và tỷ lệ hoàn thành thay đổi thế nào theo bậc thâm niên xem anime (`exp_tier`) và nhân khẩu học (`gender_clean`, nhóm tuổi)? | Đội ngũ Cá nhân hóa chuẩn hóa điểm người dùng và thiết kế luồng gợi ý cho người mới vs. người xem kỳ cựu | **D1, D2, D3, D4, D5, D6** | Hoàn thành |
| **Q5** | Trần Trọng Tú (`24122024`) | Dự báo xác suất một người dùng sẽ bỏ dở (`Dropped = 1`) thay vì hoàn thành (`Completed = 0`) một bộ anime TV đã phát sóng xong, dựa trên lịch sử xem các bộ khác của người dùng và siêu dữ liệu anime | Hệ thống Recommendation điều chỉnh thứ hạng gợi ý theo rủi ro bỏ dở cá nhân hóa | **ML – Classification** (chia theo băm MD5 của `username`, 4 fold, Pipeline, PR-AUC; bản chính `06_q5_experiments.ipynb`) | Hoàn thành |
| **Q6** | Phạm Phương (`24122011`) | Nhóm metadata nào giúp dự báo điểm cộng đồng (`score_clean`), và cấu hình nào có sai số thấp khi học từ anime khởi chiếu đến 2015 rồi kiểm tra trên giai đoạn 2016–2018? | Bộ phận mua bản quyền và quản lý danh mục tham khảo dự báo kèm sai số quan sát được khi sàng lọc anime | **ML – Regression** (`Temporal Split` ≤2015 → 2016–2018 + 5 cửa sổ CV theo năm, Pipeline, RMSE; bản chính `07-q6-experiments.ipynb`) | Hoàn thành |

## Danh mục kiểm tra độ phủ chung
- [x] Ít nhất 1 câu hỏi Học máy (có đầy đủ 2 câu hỏi ML: Q5 Phân loại & Q6 Hồi quy).
- [x] Mỗi câu hỏi Non-ML thỏa tối thiểu 2 tiêu chí trong `D1–D6` (mỗi câu Q1–Q4 đạt từ 5 đến 6 tiêu chí).
- [x] Tập hợp các câu hỏi Non-ML bao phủ tối thiểu 4/6 tiêu chí (thực tế bao phủ trọn vẹn **6/6 tiêu chí D1–D6**).
- [x] Mỗi câu hỏi đều nêu rõ động lực, đối tượng quan tâm và quyết định thực tế được hỗ trợ (`notebooks/03_question_formulation.ipynb`).
- [x] Mỗi câu hỏi đều có mô tả tiền xử lý bằng văn bản, kiểm toán số dòng (`report_row_change` / `verify_merge`), lý giải phương pháp, tối thiểu 2 biểu đồ đầy đủ nhãn, câu trả lời định lượng và giới hạn (`notebooks/04_data_analysis.ipynb`, `notebooks/Q2_new_ver.ipynb`, `notebooks/06_q5_experiments.ipynb`, `notebooks/07-q6-experiments.ipynb`).

## Danh mục kiểm tra câu hỏi Học máy (áp dụng cho cả Q5 và Q6)
- [x] Nêu rõ bài toán dự báo, người sử dụng, đặc trưng hợp lệ tại thời điểm dự báo và danh sách cột loại bỏ chống rò rỉ dữ liệu (*data leakage*).
- [x] Chia tách tập dữ liệu đúng bản chất (băm MD5 theo `username` cho Q5; `Temporal Split` ≤2015 vs 2016–2018 + 5 cửa sổ CV theo năm cho Q6).
- [x] So sánh mô hình cơ sở tầm thường (`DummyClassifier` / `DummyRegressor`) với ít nhất 2 mô hình ML; đặt toàn bộ tiền xử lý trong `sklearn.pipeline.Pipeline` & `ColumnTransformer`.
- [x] Tối ưu siêu tham số bằng kiểm định chéo chỉ trên tập Train; giữ nguyên tập Test cho một lần đánh giá cuối cùng duy nhất.
- [x] Lý giải thước đo đánh giá (`PR-AUC` cho dữ liệu lệch lớp ở Q5; `RMSE` & `MAE` cho dự báo điểm ở Q6); phân tích lỗi theo phân nhóm và ví dụ cụ thể; giải thích mô hình bằng `permutation_importance` và trả lời câu hỏi nghiệp vụ ban đầu.
