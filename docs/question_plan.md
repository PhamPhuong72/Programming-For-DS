# Kế hoạch Câu hỏi Nghiên cứu & Danh mục Kiểm tra Đạt chuẩn

- **Số lượng thành viên ($n$):** 3 thành viên (`Trần Trọng Tú - 24122024`, `Phạm Phương`, `Cao Bản`)
- **Tổng số câu hỏi ($2 \times n$):** 6 câu hỏi (4 câu hỏi Non-ML chuyên sâu + 2 câu hỏi Machine Learning có giám sát)
- **Phân công:** Mỗi thành viên phụ trách đúng 2 câu hỏi.

| Mã | Thành viên phụ trách | Câu hỏi cụ thể | Đối tượng thụ hưởng & Quyết định thực tế | Tiêu chí chiều sâu D1–D6 hoặc ML | Trạng thái |
|---|---|---|---|---|---|
| **Q1** | Trần Trọng Tú (`24122024`) | Trong nhóm người dùng đã thực sự bắt đầu xem (`my_status_clean` ∈ {1,2,3,4}), tổng thời lượng cam kết (`total_runtime_hours`, số tập) ảnh hưởng thế nào đến tỷ lệ bỏ dở thực tế (`active_drop_rate`) và tiến độ bỏ cuộc sớm sau khi kiểm soát định dạng & thể loại? | Ủy ban sản xuất & nền tảng streaming quyết định cấu trúc *split-cour* (12 tập) thay vì 24+ tập liền mạch | **D1, D3, D4, D5, D6** | Hoàn thành |
| **Q2** | Phạm Phương | Mặt bằng điểm cá nhân (`my_score_clean`) và tỷ lệ bỏ dở dịch chuyển ra sao giai đoạn 2006–2018, và hiện tượng anime mới điểm cao phản ánh lạm phát điểm hay độ trễ khám phá (`watch_lag_years`)? | Đội ngũ xếp hạng nền tảng & mua bản quyền hiệu chỉnh thuật toán xếp hạng theo độ trễ thời gian | **D1, D2, D3, D4, D5** | Hoàn thành |
| **Q3** | Cao Bản | Các phần tiếp theo (`Direct Sequel`) cao điểm hơn phần gốc bao nhiêu, quy mô người xem giữ lại được bao nhiêu %, và bao nhiêu phần chênh lệch điểm đến từ hiệu ứng *tự chọn lọc khán giả* trên cùng tài khoản? | Nhà đầu tư & Studio phân bổ vốn giữa sản xuất *Sequel* và phát triển IP mới (*Standalone*) | **D1, D3, D4, D5, D6** | Hoàn thành |
| **Q4** | Cao Bản | Độ hào phóng chấm điểm (`user_score_leniency`) và tỷ lệ hoàn thành thay đổi thế nào theo bậc thâm niên xem anime (`exp_tier`) và nhân khẩu học (`gender_clean`, nhóm tuổi)? | Đội ngũ Cá nhân hóa chuẩn hóa điểm người dùng và thiết kế luồng gợi ý cho người mới vs. người xem kỳ cựu | **D1, D2, D3, D4, D5, D6** | Hoàn thành |
| **Q5** | Trần Trọng Tú (`24122024`) | Dự báo xác suất một người dùng sẽ bỏ dở (`Dropped = 1`) thay vì hoàn thành (`Completed = 0`) một bộ anime TV dựa trên thông tin sẵn có trước khi xem | Hệ thống Recommendation điều chỉnh thứ hạng gợi ý theo rủi ro bỏ dở cá nhân hóa | **ML – Classification** (`GroupShuffleSplit` + `GroupKFold`, Leave-one-out, Pipeline, PR-AUC) | Hoàn thành |
| **Q6** | Phạm Phương | Dự báo điểm cộng đồng (`score_clean`) của anime sắp ra mắt chỉ từ siêu dữ liệu tiền sản xuất (*pre-release metadata*) | Bộ phận Licensing thẩm định giá trị bản quyền trước mùa chiếu | **ML – Regression** (`Temporal Split` ≤2015 → 2016–2018 + `TimeSeriesSplit`, Pipeline, RMSE) | Hoàn thành |

## Danh mục kiểm tra độ phủ chung
- [x] Ít nhất 1 câu hỏi Học máy (có đầy đủ 2 câu hỏi ML: Q5 Phân loại & Q6 Hồi quy).
- [x] Mỗi câu hỏi Non-ML thỏa tối thiểu 2 tiêu chí trong `D1–D6` (mỗi câu Q1–Q4 đạt từ 4 đến 5 tiêu chí).
- [x] Tập hợp các câu hỏi Non-ML bao phủ tối thiểu 4/6 tiêu chí (thực tế bao phủ trọn vẹn **6/6 tiêu chí D1–D6**).
- [x] Mỗi câu hỏi đều nêu rõ động lực, đối tượng quan tâm và quyết định thực tế được hỗ trợ (`notebooks/03_question_formulation.ipynb`).
- [x] Mỗi câu hỏi đều có mô tả tiền xử lý bằng văn bản, kiểm toán số dòng (`report_row_change` / `verify_merge`), lý giải phương pháp, tối thiểu 2 biểu đồ đầy đủ nhãn, câu trả lời định lượng và giới hạn (`notebooks/04_data_analysis.ipynb`).

## Danh mục kiểm tra câu hỏi Học máy (áp dụng cho cả Q5 và Q6)
- [x] Nêu rõ bài toán dự báo, người sử dụng, đặc trưng hợp lệ tại thời điểm dự báo và danh sách cột loại bỏ chống rò rỉ dữ liệu (*data leakage*).
- [x] Chia tách tập dữ liệu đúng bản chất (`GroupShuffleSplit`/`GroupKFold` theo `username` cho Q5; `Temporal Split` ≤2015 vs 2016–2018 + `TimeSeriesSplit` cho Q6).
- [x] So sánh mô hình cơ sở tầm thường (`DummyClassifier` / `DummyRegressor`) với ít nhất 2 mô hình ML (thực tế 3 mô hình ML mỗi câu); đặt toàn bộ tiền xử lý trong `sklearn.pipeline.Pipeline` & `ColumnTransformer`.
- [x] Tối ưu siêu tham số bằng kiểm định chéo (`GridSearchCV`) chỉ trên tập Train; giữ nguyên tập Test cho một lần đánh giá cuối cùng duy nhất.
- [x] Lý giải thước đo đánh giá (`PR-AUC` cho dữ liệu lệch lớp ở Q5; `RMSE` & `MAE` cho định giá điểm ở Q6); phân tích lỗi theo phân nhóm và ví dụ cụ thể; giải thích mô hình bằng `permutation_importance` và trả lời câu hỏi nghiệp vụ ban đầu.
