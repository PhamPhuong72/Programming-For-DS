# Phân tích Hành vi Khán giả và Dự báo trên Hệ sinh thái MyAnimeList (80.08 Triệu Bản ghi)

## 1. Tổng quan dự án và thông tin nhóm

### 1.1. Tổng quan dự án

Dự án thực hiện quy trình Khoa học Dữ liệu hoàn chỉnh đầu–cuối (*end-to-end reproducible Data Science workflow*) trên hệ dữ liệu thực tế quy mô lớn của cộng đồng **MyAnimeList (MAL)** gồm **14,478 tựa anime**, **302,673 tài khoản người dùng** và **80,075,053 tương tác danh sách cá nhân**.

Từ việc tự kiểm toán dữ liệu thô (~5 GB), phát hiện và xử lý tất định các bẫy dữ liệu phức tạp (tài khoản tên `"null"`, bản sao đổi tên, tràn bộ đếm 16-bit/24-bit, ngày phát sóng tự điền), nhóm xây dựng và trả lời **6 câu hỏi nghiên cứu có chiều sâu**, kết nối trực tiếp phân tích thống kê kiểm soát biến nhiễu (`D1–D6`) với các mô hình Học máy chống rò rỉ dữ liệu (`Group-based Split` & `Temporal Split`).

### 1.2. Thông tin nhóm và phân công nhiệm vụ

- **Môn học:** CSC17104 – Lập trình cho Khoa học Dữ liệu (*Programming for Data Science*)
- **Trường:** Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM (`fit@hcmus`)

| Thành viên | MSSV | Câu hỏi sở hữu | Nhiệm vụ chuyên môn trong dự án |
|---|---|---|---|
| **Trần Trọng Tú** | `24122024` | **Q1** (Non-ML), **Q5** (ML – Classification) | Kiểm toán chất lượng dữ liệu thô, xây dựng pipeline làm sạch tất định `step4_clean_v1` (27 phân mảnh Parquet trên Kaggle), phân tích tỷ lệ bỏ dở & mô hình phân loại rủi ro bỏ dở theo nhóm người dùng (chia theo băm MD5 của `username`). |
| **Phạm Phương** | `24122011` | **Q2** (Non-ML), **Q6** (ML – Regression) | Quản trị kho mã nguồn GitHub, chuẩn hóa kiến trúc module `src/`, phân tích chênh lệch điểm và thứ hạng theo độ trễ hoàn thành sau năm kết thúc phát hành (2006–2012), xây dựng mô hình hồi quy dự báo điểm cộng đồng từ metadata với 5 cửa sổ CV theo năm. |
| **Cao Bản** | `24122029` | **Q3** (Non-ML), **Q4** (Non-ML) | Thu thập & đối chiếu mô tả nguồn dữ liệu, khai phá đồ thị nhượng quyền `related` giải mã Nghịch lý Simpson ở các phần tiếp theo (*Sequel*) và phân tích độ khắt khe chấm điểm theo thâm niên/nhân khẩu học. |

---

## 2. Nguồn dữ liệu, Giấy phép và Công trình liên quan

### 2.1. Nguồn dữ liệu và truy vết phiên bản

1. **Bộ dữ liệu gốc (*Raw Source Dataset*):**
   - **Tên & Đường dẫn:** [MyAnimeList Dataset trên Kaggle](https://www.kaggle.com/datasets/azathoth42/myanimelist)
   - **Tác giả gốc:** Matěj Račinský (Czech Technical University in Prague), công bố năm **2018** (`doi: 10.34740/KAGGLE/DSV/45582`).
   - **Phương pháp thu thập:** Thu thập trang công khai từ `MyAnimeList.net` (tập hợp `username` từ diễn đàn thử thách xem anime 2015–2018 và ~40,000 câu lạc bộ đầu tiên; kết thúc tháng 05/2018).
   - **Giấy phép:** Open Database License / Database Contents License (`DbCL-1.0`) — cho phép sử dụng tự do cho mục đích học tập và nghiên cứu kèm trích dẫn tác giả gốc.

2. **Bộ dữ liệu đã làm sạch tất định của nhóm (*Processed Dataset — `step4_clean_v1`*):**
   - **Đường dẫn Kaggle công khai:** [chuyenhocielts/myanimelist-clean](https://www.kaggle.com/datasets/chuyenhocielts/myanimelist-clean)
   - **Quy mô sau làm sạch:** `AnimeList_clean.csv` (**14,478** dòng), `UserList_clean.csv` (**302,673** dòng sau khi loại 2 bí danh trùng lặp hoàn toàn `Io_Otonashi` và `Dojin_`), và `user_anime_list_parts/` (**27 phần Parquet, 80,075,053 dòng sạch**, nén còn ~0.82 GB kèm nhật ký `manifest.csv`, `row_count_log.csv`, `value_cleaning_log.csv`).

### 2.2. Khai báo các phân tích công khai hiện có và Điểm khác biệt của nhóm

Trên [trang Code công khai của dataset gốc](https://www.kaggle.com/datasets/azathoth42/myanimelist/code), đa số các notebook hiện có đi theo 3 hướng: *(1)* xây dựng hệ gợi ý Collaborative Filtering, *(2)* thống kê mô tả đơn biến theo thể loại/studio, hoặc *(3)* hồi quy dự đoán `score` nhưng đưa cả các biến hậu nghiệm (`members`, `scored_by`, `favorites`, `rank`) vào làm đầu vào gây **rò rỉ dữ liệu (*data leakage*)**.

**Điểm khác biệt cốt lõi của đồ án nhóm:**
- **Tự kiểm toán & làm sạch từ 3 bảng thô gốc** thay vì dùng bản lọc sẵn của tác giả; phát hiện và bảo toàn tài khoản thật có `username == "null"` (261 dòng), sửa 313 thời lượng tính bằng giây, khử 373 ngày phát sóng tự điền năm 2018 và các giá trị tràn số học (`65,535`, `16,777,215`).
- **Kiểm soát chặt biến nhiễu và thiên lệch chọn mẫu ở cả 4 câu hỏi Non-ML** (loại `Plan to Watch` khỏi mẫu số tỷ lệ bỏ dở; đối sánh trên *cùng từng anime* giữa nhóm hoàn thành cùng năm kết thúc phát hành và sau 1–5 năm; đối sánh điểm Phần 1 -> Phần 2 trên *cùng một tài khoản* để giải mã Nghịch lý Simpson; chuẩn hóa độ hào phóng `user_score_leniency`).
- **Thiết kế 2 bài toán Học máy chống rò rỉ dữ liệu:** Q5 chia Train/Test và fold theo băm MD5 của `username`, và chỉ tính thói quen người dùng từ phần danh sách tách riêng khỏi các dòng cần dự báo; Q6 chỉ dùng metadata anime (loại bỏ hoàn toàn biến hậu nghiệm `members`, `scored_by`, `rank`, `favorites`) kèm `Temporal Split` $\le 2015 \to 2016\text{–}2018$ và 5 cửa sổ CV theo năm.

---

## 3. Danh sách 6 Câu hỏi Nghiên cứu

### 3.1. Nhóm 1: Phân tích thống kê chuyên sâu (Câu hỏi 1 – 4, bao phủ đủ 6/6 tiêu chí `D1–D6`)

- **Câu hỏi 1 (`D1, D3, D4, D5, D6` — Trần Trọng Tú):** Trong anime `TV` đã chiếu xong từ **7 tập trở lên** (≥ 100 người bắt đầu xem), series dài hơn (từ 7–13 tập đến 53+ tập) có đi kèm tỷ lệ bỏ dở thực tế (`active_drop_rate`) cao hơn không, người bỏ dở dừng sớm đến mức nào (`early25_drop_share`), và xu hướng này có còn giữ khi xét theo thể loại chính hay không?
- **Câu hỏi 2 (`D1, D2, D3, D4, D6` — Phạm Phương):** Với cùng một anime (kết thúc phát hành **2006–2012**, hoàn thành đến **2017**), nhóm người dùng hoàn thành trong năm kết thúc phát hành và nhóm hoàn thành sau **1–5 năm** đánh giá khác nhau bao nhiêu? Hai bảng xếp hạng và danh sách top có giống nhau không, và kết quả khác thế nào giữa các định dạng? **Bản chính: [Q2_new_ver.ipynb](notebooks/Q2_new_ver.ipynb)** (phần Q2 cũ trong notebook `04` chỉ giữ để đối chiếu lịch sử).
- **Câu hỏi 3 (`D1, D3, D4, D5, D6` — Cao Bản):** Các phần tiếp theo trực tiếp (`Direct Sequel`) chênh lệch điểm số và quy mô khán giả thế nào so với phần gốc, và bao nhiêu phần trăm mức tăng điểm đến từ hiệu ứng *tự chọn lọc khán giả* trên cùng một tài khoản?
- **Câu hỏi 4 (`D1, D2, D3, D4, D5, D6` — Cao Bản):** Độ hào phóng chấm điểm (`user_score_leniency`) và tỷ lệ hoàn thành thay đổi thế nào theo bậc thâm niên xem anime (`exp_tier`) và đặc điểm nhân khẩu học (`gender_clean`, nhóm tuổi)?

### 3.2. Nhóm 2: Học máy có giám sát (Câu hỏi 5 – 6)

- **Câu hỏi 5 (`ML – Classification` — Trần Trọng Tú):** Dự báo xác suất người dùng sẽ **bỏ dở (`Dropped = 1`)** thay vì **hoàn thành (`Completed = 0`)** một bộ anime TV đã phát sóng xong, tốt hơn đoán ngẫu nhiên bao nhiêu, dựa trên lịch sử xem các bộ khác của người dùng và siêu dữ liệu anime (chia theo băm MD5 của `username`, 4 fold, tối ưu `PR-AUC` trong `scikit-learn Pipeline`). Bản cơ bản nằm ở [04_data_analysis.ipynb](notebooks/04_data_analysis.ipynb); **kết quả chính nằm ở [06_q5_experiments.ipynb](notebooks/06_q5_experiments.ipynb)**.
- **Câu hỏi 6 (`ML – Regression` — Phạm Phương):** Đánh giá hồi cứu khả năng dự báo `score_clean` từ metadata anime, huấn luyện trên anime khởi chiếu đến 2015 và kiểm tra trên giai đoạn 2016–2018. **Bản chính: [07-q6-experiments.ipynb](notebooks/07-q6-experiments.ipynb)**; phần Q6 trong notebook `04` đã deprecated. Bản mới so sánh 10 bộ đặc trưng, 6 mô hình học và Dummy, thử mã hóa mọi thể loại/studio, kiểm định bằng 5 cửa sổ năm rồi tune top 3 cặp trước khi mở Test. Metadata chưa được xác minh đã có trước phát sóng.

  **Chạy Q6 trên Kaggle:** upload riêng notebook `07-q6-experiments.ipynb`, gắn dataset [myanimelist-clean](https://www.kaggle.com/datasets/chuyenhocielts/myanimelist-clean), chọn **Run All**. Không cần `src/`, notebook khác, Internet hay GPU. Notebook tự dò `AnimeList_clean.csv` trong `/kaggle/input` và ghi CSV/PNG/tóm tắt vào `/kaggle/working/q6_experiments`. Nếu có nhiều bản dữ liệu, đặt `DATA_PATH` ở cell cấu hình. Chạy local dùng CSV trong `data/processed/` hoặc `step4_clean_v1.zip` ở repo; kết quả lưu tại `artifacts/q6_experiments`.

---

## 4. Tổng hợp các phát hiện chính (Key Findings)

1. **Nghịch lý điểm số của các phần phim tiếp theo (*Sequel Survivorship / Simpson's Paradox* — Bất ngờ nhất, Q3):** `Direct Sequel` có điểm công bố cao hơn `Standalone` tới **`+0.875` điểm** (`7.184` vs `6.309`), nhưng đánh mất trung vị **43.74%** lượng người xem (tỷ lệ giữ chân **56.26%**). Theo dõi **581,474 lượt chấm trên cùng tài khoản**, nhóm tiếp tục xem Phần 2 vốn đã chấm Phần 1 cao hơn nhóm dừng lại **`+0.643` điểm** (`8.037` vs `7.395`), nhưng **chính họ lại chấm Phần 2 thấp hơn Phần 1 là `-0.153` điểm** (`7.884` vs `8.037`).
2. **Series TV rất dài đi kèm bỏ dở nhiều hơn, và phần lớn người bỏ dở dừng trong 25% số tập đầu (Q1):** Trong **3,047 anime `TV` từ 7 tập** (32.3% số anime nhưng 67.0% lượt bắt đầu xem của mẫu 9,427), tỷ lệ bỏ dở trung bình là **9.84%** (7–13 tập), **10.63%** (14–26), **12.41%** (27–52) và **14.80%** (53+ tập), tức nhóm 53+ cao gấp **1.50 lần** nhóm 7–13 (Spearman với tổng giờ chiếu yếu, $r_s = 0.124$). *2-cour* cao hơn *1-cour* **10.79% so với 9.87%** ($p = 5.5 \times 10^{-4}$), nhưng chênh lệch này không còn rõ khi chỉ giữ anime từ 500 người xem; tính cả `on_hold` thì là **19.91% so với 15.97%** và rõ ở cả ba ngưỡng. **71.3% đến 80.9%** người đã bỏ dở dừng trong 25% số tập đầu. Đây là dữ liệu quan sát, không áp dụng cho Movie, OVA, Special, ONA.
3. **Trên cùng một anime, nhóm hoàn thành sau 1–5 năm chấm thấp hơn nhẹ nhưng thứ hạng tổng thể tương quan cao (Q2, kết quả chính từ [Q2_new_ver.ipynb](notebooks/Q2_new_ver.ipynb)):** Trên **1,157 anime** kết thúc phát hành **2006–2012** đạt ngưỡng **$\ge 50$ lượt `Completed` mỗi nhóm** (trọng số ngang nhau mỗi anime), chênh lệch $\Delta$ (sau 1–5 năm trừ cùng năm kết thúc) có trung bình **`−0.1060` điểm**, trung vị **`−0.1034` điểm** và **71.1%** (`823/1,157`) anime có $\Delta < 0$. Mức âm tập trung ở cửa sổ **3–5 năm (`−0.218`)** trong khi **1–2 năm gần như đi ngang (`−0.015`)**; riêng **602 anime TV** gần 0 nhất (**`−0.0437`**) còn Movie (`−0.228`) và ONA (`−0.255`) âm mạnh hơn. Hai bảng xếp hạng vẫn rất ổn định (**Spearman = `0.9600`**, **Kendall tau-b = `0.8320`**, giao **17/20** tác phẩm trong top-20). Đây là kết quả mô tả trong mẫu (điểm lấy từ snapshot 05/2018, năm hoàn thành $\neq$ năm chấm điểm).
4. **Thâm niên xem càng cao, người dùng càng chấm điểm khắt khe (Q4):** Chỉ số chuẩn hóa `user_score_leniency` giảm đơn điệu từ **`+0.441` điểm** ở nhóm *Casual (10–50 bộ)* xuống **`-0.136` điểm** ở nhóm *Power Watchers (401+ bộ)* ($r_s = -0.2102, p < 10^{-169}$), dù nhóm *Power* có tỷ lệ hoàn thành cao nhất (**84.71%**).
5. **Mô hình dự báo chống rò rỉ đạt hiệu quả thực tiễn rõ rệt (Q5 & Q6):**
   - **Q5 (Classification, kết quả chính từ [06_q5_experiments.ipynb](notebooks/06_q5_experiments.ipynb)):** `LightGBM` đã tune đạt **`Test PR-AUC = 0.5131`** (CI 95%: `0.4921–0.5340`, gấp **6.16×** Baseline `0.0833`), **`ROC-AUC = 0.8900`** (`Precision = 46.46%`, `Recall = 53.53%` ở ngưỡng 0.5) trên **4,802 người dùng mới** (359,884 dòng, mẫu 30,000 người).
     - Mốc chỉ dùng đặc trưng cơ bản trên cùng dữ liệu đạt `0.4257`; chênh lệch **`+0.0874`** (CI 95%: `0.0822–0.0932`).
     - Đặc trưng đóng góp nhiều nhất: CV PR-AUC của LightGBM tăng từ `0.4168` lên `0.4912` khi thêm thói quen người dùng, thống kê của anime và SVD. Xử lý lệch lớp (gồm SMOTE) và đổi cách tiền xử lý không làm PR-AUC tăng đáng kể.
     - Giới hạn: đánh giá hồi cứu (lịch sử có thể gồm bộ xem sau), chưa kiểm chứng cho anime mới, xác suất đầu ra cao hơn tỷ lệ thực tế.
     - Bản cơ bản ở notebook `04` (4,000 người, đặc trưng Leave-One-Out) đạt `PR-AUC = 0.3803`; hai bản khác dữ liệu và cách tạo đặc trưng nên không so trực tiếp.
   - **Q6 (Regression, kết quả chính từ [07-q6-experiments.ipynb](notebooks/07-q6-experiments.ipynb)):** Cấu hình **`Full_all_genres` + `HistGradientBoosting`** được chốt bằng 5 cửa sổ CV theo năm (**`CV RMSE = 0.5765`**). Trên **1,287 anime Test (2016–2018)**, mô hình đạt **`Test RMSE = 0.6670`** (giảm **25.7%** so với Dummy `0.8979`), **`Test MAE = 0.5052` điểm** và **`R² = 0.4350`**. Trong đối chiếu nhóm đặc trưng, thêm nhóm **D (studio và phần trước)** vào nền A giảm RMSE mạnh nhất (`0.0762`, 5/5 fold), còn bỏ nhóm **E (năm và mùa khởi chiếu)** khỏi Full làm RMSE tăng nhiều nhất (`0.0520`, 5/5 fold); trên Test, xáo trộn **thời lượng mỗi tập** làm RMSE tăng lớn nhất (`0.147` điểm) và MAE tăng từ `0.475` (2016) lên `0.602` (2018). *(Bản lịch sử deprecated ở notebook `04` đạt Test RMSE `0.6706`, không dùng làm kết quả chính).*

---

## 5. Cấu trúc thư mục dự án

```text
Programming-For-DS/
├── notebooks/                                  # 5 notebook theo quy trình đồ án & 3 notebook phân tích chuyên sâu Q2/Q5/Q6
│   ├── 01_data_collection.ipynb                # Pha 3.1: Chủ đề, nguồn, giấy phép & phương pháp thu thập
│   ├── 02_data_exploration.ipynb               # Pha 3.2: EDA, kiểm toán chất lượng, làm sạch & kiểm định 80M dòng
│   ├── 03_question_formulation.ipynb           # Pha 3.3: Đặt 6 câu hỏi nghiên cứu, tiêu chí D1–D6 & đặc tả ML
│   ├── 04_data_analysis.ipynb                  # Pha 3.4: Q1, Q3, Q4 & bản cơ bản Q5 (Q2/Q6 bản chính xem notebook riêng)
│   ├── 05_project_summary.ipynb                # Pha 3.5: Tổng kết insights, hạn chế, hướng mở rộng & phản tư 3 thành viên
│   ├── Q2_new_ver.ipynb                        # Q2 chính: so sánh điểm & thứ hạng cùng năm kết thúc vs sau 1–5 năm
│   ├── 06_q5_experiments.ipynb                 # Q5 chính: mở rộng đặc trưng, lệch lớp, so sánh nhiều mô hình & ngưỡng
│   ├── 07-q6-experiments.ipynb                 # Q6 chính: 10 bộ đặc trưng × 6 mô hình, 5 cửa sổ CV theo năm; chạy độc lập trên Kaggle
│   └── preprocessing_pipeline/                 # Chuỗi notebook kiểm toán thô & đóng gói Parquet trên Kaggle (Steps 1–5)
│
├── src/                                        # Các module Python tái sử dụng
│   ├── __init__.py                             # Khởi tạo package
│   ├── audit.py                                # Kiểm toán thay đổi số dòng (report_row_change), merge D1 & missingness
│   ├── utils.py                                # Tự động dò đường dẫn dữ liệu, streaming Parquet, Bootstrap CI, đồ thị related
│   └── models.py                               # Xây dựng ColumnTransformer/Pipeline & tính Permutation Importance
│
├── artifacts/                                  # Các biểu đồ PNG đã xuất phục vụ báo cáo & thuyết trình
│   ├── preprocessing_charts/
│   ├── q1_figures/
│   ├── q2_finish_airing/
│   ├── q5_figures/
│   ├── q6_experiments/
│   └── slide_charts/
│
├── data/                                       # Thư mục dữ liệu (không commit file lớn lên Git theo quy định)
│   ├── raw/                                    # Đặt 3 file gốc từ azathoth42/myanimelist (nếu chạy lại từ đầu)
│   └── processed/                              # Giải nén bộ step4_clean_v1 từ chuyenhocielts/myanimelist-clean
│
├── docs/                                       # Tài liệu kế hoạch câu hỏi, thứ tự khám phá & ghi chú thuyết trình
│   ├── exploration_order.md
│   ├── presentation_notes_vn.md
│   └── question_plan.md
│
├── slides.pdf                                  # Bộ slide thuyết trình tổng kết đồ án (15 phút trình bày)
├── environment.yml                             # Cấu hình môi trường Conda chuẩn (gồm cả lightgbm & imbalanced-learn)
├── requirements.txt                            # Danh sách thư viện Python cho pip
├── LLM_USAGE.md                                # Nhật ký khai báo sử dụng công cụ AI/LLM minh bạch
└── README.md                                   # Tài liệu hướng dẫn dự án
```

---

## 6. Hướng dẫn cài đặt và chạy lại dự án (Reproducibility Guide)

### Bước 1: Clone repository và tạo môi trường Conda (hoặc pip)

```bash
git clone https://github.com/PhamPhuong72/Programming-For-DS.git
cd Programming-For-DS

# Cách 1 (Khuyến nghị theo chuẩn môn học — Conda):
conda env create -f environment.yml
conda activate csc17104-final

# Cách 2 (Sử dụng pip):
pip install -r requirements.txt
```

### Bước 2: Tải dữ liệu sạch vào `data/processed/`

Tải bộ dữ liệu đã làm sạch **`step4_clean_v1`** từ Kaggle ([chuyenhocielts/myanimelist-clean](https://www.kaggle.com/datasets/chuyenhocielts/myanimelist-clean), ~819 MB) và giải nén vào `data/processed/` bằng Kaggle CLI (hoặc tải thủ công qua trình duyệt):

```bash
kaggle datasets download -d chuyenhocielts/myanimelist-clean -p data/processed --unzip
```

*(Tùy chọn: Nếu muốn chạy lại từ con số 0 bước tạo Parquet trong `notebooks/preprocessing_pipeline/04_clean_data_run.ipynb`, tải thêm 3 file gốc từ [azathoth42/myanimelist](https://www.kaggle.com/datasets/azathoth42/myanimelist) vào `data/raw/`).*

### Bước 3: Chạy các Notebook theo đúng thứ tự

Khởi động JupyterLab (`jupyter lab`) và chạy các notebook theo trình tự sau:
1. `notebooks/01_data_collection.ipynb` — Bối cảnh thu thập, giấy phép và sai lệch mẫu.
2. `notebooks/02_data_exploration.ipynb` — Khám phá dữ liệu, đối chiếu log làm sạch và kiểm định 27 phân mảnh Parquet (~1.5 phút).
3. `notebooks/03_question_formulation.ipynb` — Đặc tả 6 câu hỏi nghiên cứu và ma trận tiêu chí.
4. `notebooks/04_data_analysis.ipynb` — Phân tích chuyên sâu Q1, Q3, Q4 và bản cơ bản Q5 (bản chính Q2, Q5, Q6 chạy ở 3 notebook bên dưới).
5. `notebooks/Q2_new_ver.ipynb` — Phân tích Q2 chính (độ trễ hoàn thành sau năm kết thúc phát hành 2006–2012, thứ hạng & kiểm tra độ bền).
6. `notebooks/06_q5_experiments.ipynb` — Thí nghiệm mở rộng Q5 chính (khoảng 2.5 giờ CPU trên Kaggle; đặt biến môi trường `Q5_QUICK=1` để chạy thử nhanh trên mẫu nhỏ).
7. `notebooks/07-q6-experiments.ipynb` — Thí nghiệm Q6 chính, chạy độc lập với dataset sạch trên Kaggle hoặc local (CPU, không cần Internet).
8. `notebooks/05_project_summary.ipynb` — Tổng hợp phát hiện chính, hạn chế, hướng mở rộng và phản tư cá nhân của 3 thành viên.
