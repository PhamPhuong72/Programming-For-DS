# Ghi Chú Trình Bày & Hồ Sơ Q&A — Bản Chiếu Lớp (31 Trang)

- **Đồ án cuối kỳ:** Phân tích Hành vi Khán giả và Dự báo trên MyAnimeList (`80.075.053` tương tác)
- **Học phần:** `CSC17104 – Lập trình cho Khoa học Dữ liệu, FIT HCMUS`
- **Bản sao Canva đã chỉnh (Bản chiếu lớp):** `https://www.canva.com/design/DAHbxqRO6h0/edit` (`31` trang: `22` trang chính + `9` trang phụ lục `A1–A9`)
- **Bản Canva gốc đối chiếu (giữ nguyên):** `https://www.canva.com/design/DAHbvUd803U/kNqlBUj28GxOm3-oSmTxZg/edit`
- **Tổng thời lượng trình bày (gồm chuyển người):** **`14 phút 20 giây` (`860 giây`)** — nằm gọn trong khung mục tiêu `14:15 – 14:30`

---

## Bảng Điều Phối Thời Lượng (`14:20` = `860 giây`)

| Lượt trình bày | Trang | Người nói & MSSV | Nội dung phụ trách | Thời lượng | Đồng hồ |
|---|:---:|---|---|:---:|:---:|
| **Mở đầu & Làm sạch** | **01–03** | **Trần Trọng Tú** (`24122024`) | Bìa, quy mô 3 bảng & ví dụ làm sạch tài khoản `"null"` | `01:30` (`90s`) | `00:00 – 01:30` |
| **Lượt 1: Q1 & Q5** | **04–09** | **Trần Trọng Tú** (`24122024`) | Tỷ lệ bỏ dở theo số tập & phân loại bỏ dở (`GroupShuffleSplit`) | `03:50` (`230s`) | `01:30 – 05:20` |
| *Đổi người nói 1* | *Sau Trang 09* | *Tú → Phương* | *Chuyển mạch sang độ trễ thời gian* | *`00:07`* (`7s`) | `05:20 – 05:27` |
| **Lượt 2: Q2 & Q6** | **10–15** | **Phạm Phương** (`24122011`) | Độ trễ xem `watch_lag_years` & dự báo điểm trước phát hành | `03:45` (`225s`) | `05:27 – 09:12` |
| *Đổi người nói 2* | *Sau Trang 15* | *Phương → Bản* | *Chuyển mạch sang phần tiếp theo & bậc xem* | *`00:08`* (`8s`) | `09:12 – 09:20` |
| **Lượt 3: Q3 & Q4** | **16–21** | **Cao Bản** (`24122029`) | Tự chọn lọc ở phần tiếp theo & độ hào phóng theo bậc xem | `04:15` (`255s`) | `09:20 – 13:35` |
| **Tổng kết & Mở Q&A** | **22** | **Cao Bản** (`24122029`) | 3 phát hiện chính, giới hạn ảnh chụp `05/2018` & mời Q&A | `00:45` (`45s`) | `13:35 – 14:20` |
| **Phụ lục Q&A** | **23–31 (`A1–A9`)** | **Cả nhóm** | Tra cứu nhanh kiểm định, danh sách biến & đối chiếu tài liệu | *`10:00` Q&A* | *Bật khi hỏi* |

---

## Phần I — Gợi Ý Nói Từng Trang Chính (`Trang 01 – 22`)

### Trang 01 — Phân tích Hành vi Khán giả và Dự báo trên MyAnimeList
- **Biểu đồ giữ nguyên:** `Slide 01 chart: s01_cover_bipartite_network` (`mediaId=MAHbvxbsLnY`, khung `736x838.5 @ (1112,96)`)
- **Ghi chú người nói:**
  > [00:00 – 00:20 | 20 giây | Người nói: Trần Trọng Tú (24122024)]
  > - Gợi ý nói: Chào thầy cô và các bạn. Nhóm gồm Trần Trọng Tú, Phạm Phương và Cao Bản xin trình bày đồ án phân tích hành vi khán giả và dự báo trên MyAnimeList từ hơn 80 triệu tương tác.
  > - Phân công chi tiết của nhóm: Tú kiểm toán dữ liệu, phụ trách Q1 (tỷ lệ bỏ dở) và Q5 (mô hình dự báo bỏ dở theo cụm tài khoản); Phương chuẩn hóa mã nguồn src/, phụ trách Q2 (chuỗi thời gian & độ trễ xem) và Q6 (dự báo điểm trước phát hành); Bản khai phá đồ thị phần tiếp theo ở Q3 và chuẩn hóa điểm theo thâm niên ở Q4.
  > - Chuyển trang: Trước hết, mời thầy cô và các bạn nhìn vào quy mô ba bảng dữ liệu sau làm sạch.

### Trang 02 — Ba bảng dữ liệu sạch liên kết 14.478 anime với hơn 80 triệu tương tác
- **Biểu đồ giữ nguyên:** `Slide 02 chart: s02_relational_schema` (`mediaId=MAHbvyDsISI`, khung `1216x829.9 @ (64,164.0)`)
- **Ghi chú người nói:**
  > [00:20 – 00:55 | 35 giây | Người nói: Trần Trọng Tú (24122024)]
  > - Gợi ý nói: Bộ dữ liệu gốc do Matěj Račinský thu thập đến tháng 05/2018 theo giấy phép DbCL-1.0, sau làm sạch gồm 3 bảng liên kết 100% khóa ngoại: 14.478 tựa anime, 302.673 tài khoản (283.043 có danh sách xem) và hơn 80,07 triệu tương tác.
  > - Chi tiết cột đã chuyển từ slide vào ghi chú: AnimeList lưu định dạng, số tập, thời lượng, nguyên tác, điểm cộng đồng (score_clean) và chuỗi liên kết phần tiếp theo (related); UserList lưu giới tính, năm sinh, ngày tham gia; mỗi dòng tương tác (username, anime_id) lưu trạng thái xem, số tập đã xem, điểm cá nhân 1–10 (57,89% có chấm điểm) và ngày hoàn thành.
  > - Chuyển trang: Trước khi nối ba bảng này, bước kiểm toán chất lượng đã giúp nhóm tránh mất dữ liệu do các bẫy định dạng ngầm.

### Trang 03 — Tắt ép kiểu rỗng mặc định giúp bảo toàn 261 dòng của tài khoản tên "null"
- **Biểu đồ giữ nguyên:** `Slide 03 chart: s03_cleaning_before_after` (`mediaId=MAHbv5gmidE`, khung `1216x829.9 @ (64,164.0)`)
- **Ghi chú người nói:**
  > [00:55 – 01:30 | 35 giây | Người nói: Trần Trọng Tú (24122024)]
  > - Gợi ý nói: Khi kiểm toán 5 GB dữ liệu thô, ví dụ điển hình nhất là một tài khoản thật có tên đúng bằng chữ "null" (user_id 300142) sở hữu 261 dòng tương tác. Nếu đọc CSV mặc định, 261 dòng này bị biến thành giá trị rỗng và mất liên kết khóa ngoại; nhóm tắt ép kiểu mặc định để bảo toàn 100%.
  > - Số phụ & liên kết A1: Nhóm chỉ xóa 1.059 dòng trùng của 2 tài khoản đổi tên; toàn bộ lỗi tràn bộ đếm 16-bit (65.535 tập) hay thời lượng ghi bằng giây được chuyển về chuẩn thiếu và tổng hợp đầy đủ tại Phụ lục A1.
  > - Chuyển trang: Trên nền tảng dữ liệu sạch đó, em xin đi vào Câu hỏi 1 về tỷ lệ bỏ dở anime.

### Trang 04 — Loại dòng dự định xem (Plan to Watch) để chuẩn hóa mẫu số tỷ lệ bỏ dở
- **Biểu đồ giữ nguyên:** `Slide 04 chart: s04_q1_status_composition` (`mediaId=MAHbv4AM3cg`, khung `1244x820.2 @ (64,164)`)
- **Ghi chú người nói:**
  > [01:30 – 02:00 | 30 giây | Người nói: Trần Trọng Tú (24122024)]
  > - Gợi ý nói: Ở Câu hỏi 1, nếu chia số lượt bỏ dở cho tổng thành viên danh sách thì kết quả sẽ bị bóp méo, vì tới 24,22% bản ghi thuộc trạng thái dự định xem (Plan to Watch) — người dùng mới đánh dấu chứ chưa xem tập nào.
  > - Xử lý mẫu số: Nhóm chuẩn hóa mẫu số là số lượt thực sự đã bắt đầu xem (mã 1, 2, 3, 4 trên 9.427 anime đã chiếu xong có từ 100 người xem trở lên); trạng thái tạm ngưng (On Hold, 3,73%) được giữ ở mẫu số chuẩn và kiểm tra gộp vào tử số ở Phụ lục A3.
  > - Chuyển trang: Với mẫu số chuẩn đó, tỷ lệ bỏ dở thay đổi ra sao khi số tập phim tăng lên?

### Trang 05 — Tỷ lệ bỏ dở trung bình tăng 6,6 lần từ phim 1 tập lên nhóm 53+ tập
- **Biểu đồ giữ nguyên:** `Slide 05 chart: s05_q1_drop_by_ep_bucket` (`mediaId=MAHbvxq8CP4`, khung `1274x840.0 @ (64,160.0)`)
- **Ghi chú người nói:**
  > [02:00 – 02:40 | 40 giây | Người nói: Trần Trọng Tú (24122024)]
  > - Gợi ý nói: Biểu đồ cho thấy tỷ lệ bỏ dở trung bình không trọng số ở cấp anime tăng đơn điệu gấp 6,6 lần, từ 2,21% ở nhóm 1 tập lên 14,63% ở nhóm từ 53 tập trở lên, với các dải tin cậy 95% tách biệt hoàn toàn.
  > - Diễn giải các nhóm giữa (đã rút khỏi slide): Bước nhảy lớn nhất nằm ở ngưỡng chuyển từ phim ngắn 2–6 tập (4,07%) sang mùa chiếu chuẩn 7–13 tập (9,13%), sau đó tiếp tục tăng lên 10,39% (14–26 tập) và 12,35% (27–52 tập).
  > - Chuyển trang: Tuy nhiên nhóm 1 tập gồm nhiều phim điện ảnh và OVA, nên nhóm kiểm tra tiếp riêng bên trong dòng TV anime.

### Trang 06 — Trong dòng TV anime, phim 2-cour ghi nhận tỷ lệ bỏ dở cao hơn phim 1-cour
- **Biểu đồ giữ nguyên:** `Slide 06 chart: s06_q1_tv_cour_and_early_drop` (`mediaId=MAHbv1-0diw`, khung `1268x836.0 @ (64,162)`)
- **Ghi chú người nói:**
  > [02:40 – 03:25 | 45 giây | Người nói: Trần Trọng Tú (24122024)]
  > - Gợi ý nói: Khi tách riêng 3.086 bộ TV anime, cấu trúc 2 mùa (2-cour, 22–26 tập) vẫn có mối liên hệ quan sát được với tỷ lệ bỏ dở cao hơn 1 mùa (1-cour, 10–13 tập): 10,79% so với 9,87%, và lặp lại ở các thể loại chính.
  > - Chú thích bỏ sớm: Trên các ca đã bỏ dở có dữ liệu tiến độ hợp lệ, 71,4% đến 80,7% dừng ngay trong 1/4 thời lượng đầu (chi tiết p-value, Spearman và độ nhạy ngưỡng đặt tại Phụ lục A3).
  > - Chuyển trang: Từ mối liên hệ cấp bộ phim ở Q1, Câu hỏi 5 chuyển sang dự báo khả năng bỏ dở ở cấp tương tác cá nhân.

### Trang 07 — Chia cụm theo tài khoản để đánh giá mô hình trên 800 tài khoản mới
- **Biểu đồ giữ nguyên:** `Slide 07 chart: s07_q5_group_split_diagram` (`mediaId=MAHbv_H-RRc`, khung `1244x820.2 @ (64,164)`)
- **Ghi chú người nói:**
  > [03:25 – 04:00 | 35 giây | Người nói: Trần Trọng Tú (24122024)]
  > - Gợi ý nói: Ở Câu hỏi 5, nhóm dự đoán liệu một tài khoản sẽ bỏ dở hay hoàn thành một bộ TV anime. Dữ liệu được chia theo cụm tài khoản (GroupShuffleSplit): 3.200 tài khoản dùng huấn luyện và 800 tài khoản hoàn toàn mới dùng kiểm tra.
  > - Giới hạn phương pháp: Dù nhóm đã loại biến kết quả trực tiếp và trừ dòng đang xét theo Leave-One-Out, do 83,62% tương tác thiếu ngày xem nên đây là đánh giá hồi cứu — đặc trưng lịch sử của tài khoản và điểm cộng đồng vẫn có thể chứa thông tin phát sinh sau thời điểm xem.
  > - Chuyển trang: Trên tập kiểm tra độc lập gồm 800 tài khoản mới đó, các mô hình đạt hiệu năng ra sao?

### Trang 08 — HistGradientBoosting đạt Average Precision 0,3867, gấp 5,21 lần mức cơ sở
- **Biểu đồ giữ nguyên:** `Slide 08 chart: s08_q5_prauc_comparison` (`mediaId=MAHbv60GuQw`, khung `1274x840.0 @ (64,160.0)`)
- **Ghi chú người nói:**
  > [04:00 – 04:40 | 40 giây | Người nói: Trần Trọng Tú (24122024)]
  > - Gợi ý nói: Vì lớp bỏ dở trên tập Test chỉ chiếm 7,42%, một mô hình cơ sở đoán tất cả hoàn thành vẫn đạt Accuracy 92,58% nhưng không bắt được ca bỏ dở nào. Do đó nhóm chọn Average Precision (PR-AUC) làm thước đo chính.
  > - Kết quả: Trên 118.948 tương tác của 800 tài khoản mới, HistGradientBoosting đạt 0,3867 — cao gấp 5,21 lần mức cơ sở 0,0742 (ROC-AUC đạt 0,8641).
  > - Chuyển trang: Vậy khi chọn ngưỡng quyết định cụ thể, mô hình đánh đổi giữa độ nhạy và báo nhầm như thế nào?

### Trang 09 — Ở ngưỡng 0,50, mô hình bắt được 78,96% ca bỏ dở nhưng báo nhầm nhiều ở phim dài
- **Biểu đồ giữ nguyên:** `Slide 09 chart: s09_q5_error_by_ep_group` (`mediaId=MAHbv-l-YHs`, khung `1268x836.0 @ (64,162)`)
- **Ghi chú người nói:**
  > [04:40 – 05:20 | 40 giây | Người nói: Trần Trọng Tú (24122024)]
  > - Gợi ý nói: Tại ngưỡng 0,50 của mô hình cân bằng lớp, Recall đạt 78,96% đi kèm Precision 21,72%. Ở nhóm phim dài 27+ tập, báo nhầm tăng lên 34,08% vì tài khoản có lịch sử hay bỏ dở đôi khi vẫn kiên trì xem hết bộ hợp sở thích.
  > - Ví dụ anime cho Q&A (đã rút khỏi slide): Ngược lại, ca bỏ sót (FNR 21–24%) rơi vào tài khoản rất kiên trì (tỷ lệ bỏ dở lịch sử chỉ 1,4%–5,3%) bất ngờ dừng xem các phim điểm cao như Anohana (8,55), Boku no Hero Academia (8,44) hoặc Beck (8,37).
  > - Chuyển người [05:20 – 05:27 | 7 giây]: Tiếp theo, mời bạn Phạm Phương trình bày chiều thời gian và dự báo điểm ở Q2 và Q6.

### Trang 10 — Độ trễ xem tách thời điểm hoàn thành bộ phim khỏi năm anime phát hành
- **Biểu đồ giữ nguyên:** `Slide 10 chart: s10_q2_watch_lag_timeline` (`mediaId=MAHbvxlYG6Y`, khung `1268x836.0 @ (64,162)`)
- **Ghi chú người nói:**
  > [05:27 – 05:57 | 30 giây | Người nói: Phạm Phương (24122011)]
  > - Gợi ý nói: Cảm ơn Tú. Ở Câu hỏi 2, để kiểm tra mặt bằng điểm theo thời gian mà không bị lẫn lộn với tuổi đời bộ phim, nhóm định nghĩa độ trễ xem bằng năm hoàn thành trừ năm phát hành.
  > - Phạm vi mẫu: Trên hơn 80 triệu tương tác, chỉ 16,38% bản ghi có ngày hoàn thành đầy đủ hợp lệ (13,12 triệu dòng), và 8,27 triệu lượt chấm TV anime từ 2006 đến 2018 xác định được độ trễ xem.
  > - Chuyển trang: Trước hết, mời thầy cô và các bạn quan sát diễn biến điểm cá nhân trung bình qua 50 quý.

### Trang 11 — Điểm trung bình giảm trong tập lượt chấm có ngày hoàn thành
- **Biểu đồ giữ nguyên:** `Slide 11 chart: s11_q2_quarterly_score_volume` (`mediaId=MAHbv1ZTrpE`, khung `1274x840.0 @ (64,160.0)`)
- **Ghi chú người nói:**
  > [05:57 – 06:37 | 40 giây | Người nói: Phạm Phương (24122011)]
  > - Gợi ý nói: Chuỗi 50 quý cho thấy từ quý đầu 2006Q1 (7,69) đến quý đủ cuối 2018Q1 (7,37), điểm cá nhân trung bình giảm nhẹ trong tập lượt chấm có ngày hoàn thành; riêng quý 2018Q2 (7,39*) chưa trọn vẹn do dữ liệu đóng ngày 25/05/2018.
  > - Chi tiết quy mô lượt chấm (đã chuyển vào ghi chú): Cùng giai đoạn này, số lượt chấm theo quý tăng hơn 112 lần (từ 2.983 lên 334.627 lượt ở 2018Q1) khi việc xem nhiều phim theo mùa trở nên phổ biến.
  > - Chuyển trang: Để hiểu vì sao xem phim theo mùa có mặt bằng điểm thấp hơn, ta tách tiếp theo độ trễ xem.

### Trang 12 — Nhóm hoàn thành sau 1–5 năm chấm cao hơn 0,34–0,36 điểm
- **Biểu đồ giữ nguyên:** `Slide 12 chart: s12_q2_watch_lag_lollipop` (`mediaId=MAHbv_bLsTo`, khung `1274x840.0 @ (64,160.0)`)
- **Ghi chú người nói:**
  > [06:37 – 07:17 | 40 giây | Người nói: Phạm Phương (24122011)]
  > - Gợi ý nói: So với nhóm tham chiếu hoàn thành ngay năm phát hành (0 năm: 7,454 điểm, chiếm gần 40% lượt chấm), người hoàn thành sau 1–5 năm chấm cao hơn từ 0,34 đến 0,36 điểm do chỉ tìm xem lại các tác phẩm đã được truyền miệng sàng lọc.
  > - Ghi chú Q&A về bỏ dở theo thời gian: Trong Cell 13 của notebook, tỷ lệ dòng Dropped có ghi my_finish_date chỉ dao động 0,38%–0,98% vì người bỏ dở hầu như không nhập ngày hoàn thành; nhóm không kết luận xu hướng bỏ dở từ cột ngày này (đối chứng thêm tại Phụ lục A4).
  > - Chuyển trang: Chiều thời gian cũng chính là chìa khóa để thiết lập bài toán dự báo điểm trước phát hành ở Câu hỏi 6.

### Trang 13 — Tách tập theo năm phát hành: Train ≤ 2015 và Test 2016–2018
- **Biểu đồ giữ nguyên:** `Slide 13 chart: s13_q6_temporal_split_diagram` (`mediaId=MAHbv6MHQHk`, khung `1268x836.0 @ (64,162)`)
- **Ghi chú người nói:**
  > [07:17 – 07:52 | 35 giây | Người nói: Phạm Phương (24122011)]
  > - Gợi ý nói: Chuyển sang Câu hỏi 6, nhóm dự báo điểm cộng đồng trước ngày phát sóng bằng lát cắt thời gian: huấn luyện trên 8.214 anime từ 2015 trở về trước (5-fold TimeSeriesSplit) và kiểm tra trên 1.287 anime giai đoạn 2016–2018.
  > - Đặc trưng: Mô hình chỉ dùng 25 biến metadata trước phát hành như định dạng, nguyên tác, studio, thời lượng, thể loại; loại bỏ hoàn toàn các biến hậu nghiệm như số thành viên, lượt chấm hay thứ hạng (danh sách đầy đủ tại Phụ lục A8).
  > - Chuyển trang: Vậy sai số dự báo trên các mùa phim tương lai giảm được bao nhiêu?

### Trang 14 — HistGradientBoosting giảm sai số dự báo trên 1.287 anime giai đoạn 2016–2018
- **Biểu đồ giữ nguyên:** `Slide 14 chart: s14_q6_rmse_comparison` (`mediaId=MAHbv-GE-fk`, khung `1274x840.0 @ (64,162.0)`)
- **Ghi chú người nói:**
  > [07:52 – 08:32 | 40 giây | Người nói: Phạm Phương (24122011)]
  > - Gợi ý nói: Nhóm dùng RMSE làm thước đo chính trên thang điểm 1–10 (giá trị càng thấp càng tốt). HistGradientBoosting hạ Test RMSE từ 0,8979 của mức nền xuống 0,6706 (giảm 25,3%), vượt qua cả Ridge (0,7733) và RandomForest (0,6774).
  > - Chi tiết đi kèm: Mô hình đạt CV RMSE = 0,6046 trên tập huấn luyện, Test MAE = 0,5082 và R² = 0,4288 — giải thích được gần 43% phương sai điểm cộng đồng trước giờ phát sóng.
  > - Chuyển trang: Phần sai số còn lại tập trung ở những nhóm nguyên tác nào?

### Trang 15 — Nhóm nguyên tác Novel, Other và Original có sai số MAE cao hơn trong tập kiểm tra
- **Biểu đồ giữ nguyên:** `Slide 15 chart: s15_q6_mae_by_source` (`mediaId=MAHbv-ewZow`, khung `1274x840.0 @ (64,162.0)`)
- **Ghi chú người nói:**
  > [08:32 – 09:12 | 40 giây | Người nói: Phạm Phương (24122011)]
  > - Gợi ý nói: Phân tích sai số tuyệt đối trung bình (MAE) theo nguồn nguyên tác trên tập Test cho thấy nhóm Novel (0,683), Other (0,626) và kịch bản gốc Original (0,556) có biên độ sai số lớn hơn các nhóm Manga (0,478) hay Light novel (0,446).
  > - Giả thuyết & ca điển hình (dùng khi thảo luận): Một giả thuyết hợp lý là tác phẩm chuyển thể phổ biến đã có phản hồi độc giả trước đó, còn kịch bản gốc phụ thuộc mạnh vào chất lượng đạo diễn và hoạt họa khi lên sóng — chẳng hạn The Perfect World vượt dự báo +2,41 điểm (7,84 so với 5,43), trong khi Ousama Game thấp hơn dự báo −2,58 điểm (5,18 so với 7,76).
  > - Chuyển người [09:12 – 09:20 | 8 giây]: Tiếp theo, bạn Cao Bản sẽ trình bày Câu hỏi 3 và Câu hỏi 4 về hiệu ứng phần tiếp theo và thâm niên người dùng.

### Trang 16 — Phần tiếp theo đạt điểm cộng đồng cao hơn phim độc lập, nhưng quy mô người xem thu hẹp
- **Biểu đồ giữ nguyên:** `Slide 16 chart: s16_q3_sequel_gap_and_retention` (`mediaId=MAHbvi4K0cs`, khung `1256x828.1 @ (64,164.0)`)
- **Ghi chú người nói:**
  > [09:20 – 10:00 | 40 giây | Người nói: Cao Bản (24122029)]
  > - Gợi ý nói: Cảm ơn Phương. Ở Câu hỏi 3, nhóm tách bạch hai phép đo ở hai tập mẫu khác nhau. Thứ nhất, trên 8.600 anime đã chiếu xong, phần tiếp theo trực tiếp (Direct Sequel) đạt điểm cộng đồng cao hơn phim độc lập (Standalone) +0,875 điểm.
  > - Quy mô khán giả: Thứ hai, trên 497 cặp TV → TV, tỷ lệ quy mô người xem phần sau trên phần trước có trung vị chỉ đạt 56,26% — nghĩa là tập khán giả thu hẹp hơn 43%.
  > - Chuyển trang: Vậy những tài khoản nào đã ở lại chấm điểm phần 2? Hãy kiểm tra ngay ở điểm chấm phần 1 của họ.

### Trang 17 — Nhóm có điểm phần 2 đã chấm phần 1 cao hơn +0,643 điểm so với nhóm còn lại
- **Biểu đồ giữ nguyên:** `Slide 17 chart: s17_q3_part1_selection_gap` (`mediaId=MAHbvlkuRts`, khung `1256x828.1 @ (64,166.0)`)
- **Ghi chú người nói:**
  > [10:00 – 10:45 | 45 giây | Người nói: Cao Bản (24122029)]
  > - Gợi ý nói: Lưu ý quan trọng trên biểu đồ này: cả hai con số 8,037 và 7,395 đều là điểm chấm cho phần 1 trên 581.474 lượt đánh giá cá nhân. Nhóm có điểm phần 2 vốn đã chấm phần 1 cao hơn nhóm không có điểm phần 2 tới +0,643 điểm (Cohen's d = 0,393).
  > - Thiên lệch tự chọn lọc: Như vậy, những người ít hài lòng với phần 1 tự rút lui, khiến tập người chấm phần 2 nghiêng hẳn về nhóm khán giả yêu thích thương hiệu.
  > - Chuyển trang (Q3): Trang 17 vừa so sánh điểm phần 1 giữa hai nhóm tài khoản; sang Trang 18, ta chỉ xét riêng 329.245 cặp của các tài khoản chấm cả hai phần để xem họ chấm phần 2 tăng hay giảm.

### Trang 18 — Trên cùng tài khoản chấm cả hai phần, điểm trung bình giảm nhẹ sang phần 2
- **Biểu đồ giữ nguyên:** `Slide 18 chart: s18_q3_within_user_slope` (`mediaId=MAHbvpRm01U`, khung `1274x840.0 @ (64,162.0)`)
- **Ghi chú người nói:**
  > [10:45 – 11:30 | 45 giây | Người nói: Cao Bản (24122029)]
  > - Gợi ý nói: Khác với Trang 17 so sánh hai nhóm ở phần 1, Trang 18 giữ cố định tập người chấm trên 329.245 cặp của các tài khoản chấm cả hai phần. Kết quả đảo chiều: điểm trung bình giảm từ 8,037 ở phần 1 xuống 7,884 ở phần 2 (−0,153 điểm).
  > - Kết luận phương pháp: Như vậy, mức điểm công bố cao của phần tiếp theo chủ yếu phản ánh thiên lệch tự chọn lọc khán giả chứ không phải chất lượng tự động tăng qua các mùa (chi tiết kiểm định và lý do không gọi là Nghịch lý Simpson toàn phần nằm tại Phụ lục A5).
  > - Chuyển trang: Tiếp theo ở Câu hỏi 4, khi một tài khoản xem ngày càng nhiều anime, chuẩn chấm điểm của họ thay đổi ra sao?

### Trang 19 — Đo độ hào phóng cá nhân bằng độ lệch điểm so với mặt bằng của từng anime
- **Biểu đồ giữ nguyên:** `Slide 19 chart: s19_q4_leniency_formula` (`mediaId=MAHbvo6E9Ug`, khung `1268x836.0 @ (64,162)`)
- **Ghi chú người nói:**
  > [11:30 – 12:05 | 35 giây | Người nói: Cao Bản (24122029)]
  > - Gợi ý nói: Sang Câu hỏi 4, nếu chỉ nhìn điểm cá nhân trung bình thô thì người mới hay chấm cao vì mới xem các bộ nổi tiếng. Vì vậy, nhóm đo độ hào phóng bằng cách lấy điểm cá nhân trừ điểm cộng đồng của cùng anime, sau đó lấy trung bình theo từng tài khoản.
  > - Ví dụ ngắn: Chấm 8,5 cho bộ phim có điểm cộng đồng 7,9 cho thấy mức hào phóng +0,6 điểm so với mặt bằng chung.
  > - Chuyển trang: Khi áp chỉ số này lên 17.076 tài khoản qua 4 bậc số bộ đã xem, xu hướng hiện ra thế nào?

### Trang 20 — Độ hào phóng giảm đơn điệu từ nhóm mới xem đến nhóm xem kỳ cựu
- **Biểu đồ giữ nguyên:** `Slide 20 chart: s20_q4_leniency_diverging_bar` (`mediaId=MAHbvt8p1qM`, khung `1274x840.0 @ (64,162.0)`)
- **Ghi chú người nói:**
  > [12:05 – 12:50 | 45 giây | Người nói: Cao Bản (24122029)]
  > - Gợi ý nói: Biểu đồ phân kỳ quanh mốc cộng đồng 0,00 cho thấy độ hào phóng giảm đơn điệu qua cả 4 bậc: từ +0,441 ở nhóm Casual (10–50 bộ), xuống +0,178 ở Regular, +0,035 ở Avid và âm −0,136 ở nhóm Power (401+ bộ), chênh lệch tổng cộng 0,577 điểm.
  > - Ý nghĩa hệ thống: Độ lệch chuẩn chấm giữa các bậc kinh nghiệm rất rõ rệt (kiểm định Kruskal–Wallis H = 737,49 tại Phụ lục A6), gợi ý các hệ thống đề xuất nên chuẩn hóa tâm điểm chấm theo từng tài khoản.
  > - Chuyển trang: Liệu nhóm Power chấm thấp hơn vì họ dễ chán và hay bỏ dở giữa chừng?

### Trang 21 — Nhóm Power chấm khắt khe nhất nhưng đạt tỷ lệ hoàn thành cao nhất trong mẫu
- **Biểu đồ giữ nguyên:** `Slide 21 chart: s21_q4_completion_by_tier` (`mediaId=MAHbvpp-DqA`, khung `1274x840.0 @ (64,162.0)`)
- **Ghi chú người nói:**
  > [12:50 – 13:35 | 45 giây | Người nói: Cao Bản (24122029)]
  > - Gợi ý nói: Dữ liệu tỷ lệ hoàn thành trung bình theo tài khoản bác bỏ suy đoán nhóm kỳ cựu hay bỏ dở: tỷ lệ hoàn thành tăng dần từ 74,69% ở Casual lên 84,71% ở nhóm Power (trên 2.797 tài khoản).
  > - Giả thuyết thảo luận: Quan sát thực nghiệm cho thấy nhóm Power chấm khắt khe nhất nhưng hoàn thành cao nhất trong mẫu; một giả thuyết giải thích là người xem lâu năm đã hiểu rõ sở thích để chọn đúng phim hợp gu ngay từ đầu.
  > - Chuyển trang: Để khép lại phần trình bày chính, nhóm xin tóm lược ba phát hiện cốt lõi và giới hạn của dữ liệu.

### Trang 22 — Ba phát hiện chính từ 80 triệu tương tác trên MyAnimeList
- **Biểu đồ giữ nguyên:** `Slide 22 chart: s22_synthesis_summary` (`mediaId=MAHbvh9XSqo`, khung `1792x258 @ (64,146)`)
- **Ghi chú người nói:**
  > [13:35 – 14:20 | 45 giây | Người nói: Cao Bản (24122029)]
  > - Gợi ý nói: Tổng kết lại ba phát hiện chính: (1) Tỷ lệ bỏ dở tăng từ 2,21% lên 14,63% ở phim dài và dự báo được với Average Precision 0,3867; (2) Cùng tài khoản chấm phần 2 giảm 0,153 điểm, cho thấy điểm cao của phim cũ và phần tiếp theo chịu ảnh hưởng lớn của tự chọn lọc khán giả; (3) Metadata trước phát hành hạ Test RMSE xuống 0,6706, còn nhóm Power chấm khắt khe nhất nhưng hoàn thành tới 84,71%.
  > - Giới hạn & Q&A: Toàn bộ kết luận đặt trong phạm vi ảnh chụp tĩnh tháng 05/2018. Nhóm đã chuẩn bị 9 phụ lục A1–A9 và rất mong nhận được câu hỏi từ thầy cô và các bạn!

---

## Phần II — Ghi Chú Tra Cứu Nhanh Phụ Lục Q&A (`Trang 23 – 31` / `A1 – A9`)

### Trang 23 (`A1`) — Hỗ trợ Trang 02–03: Nguồn gốc dữ liệu, tràn số nguyên và chuẩn hóa đơn vị
- **Biểu đồ giữ nguyên:** `Slide 23 chart: s23_a1_cleaning_audit_summary` (`mediaId=MAHbv48dRtM`, khung `1204x821.7 @ (64,162)`)
- **Ghi chú Q&A:**
  > [Phụ lục A1 — Trả lời Q&A (~45–60 giây khi Hội đồng hỏi về nguồn dữ liệu & làm sạch)]
  > Thưa thầy cô, bộ dữ liệu gốc azathoth42/myanimelist do Matěj Račinský công bố năm 2018 theo giấy phép DbCL-1.0. Nguyên tắc làm sạch của nhóm là không xóa dòng mù quáng: ở bảng Anime, nhóm giữ nguyên 14.478 dòng và tạo các cột hậu tố _clean song song với cột gốc. Ở bảng Người dùng và Danh sách, nhóm chỉ loại đúng 2 tài khoản bị đổi tên trùng user_id và trùng khít 100% danh sách xem (tương ứng 1.059 dòng), đồng thời bảo toàn tài khoản thật có username là chuỗi "null". Toàn bộ 26 quy tắc biến đổi giá trị đều được xuất tự động ra value_cleaning_log.csv và vượt qua toàn bộ các câu lệnh assert hậu kiểm với 0 vi phạm.

### Trang 24 (`A2`) — Hỗ trợ Q1–Q4: Đối chiếu tiêu chí D1–D6 và định nghĩa 5 mẫu số hành vi
- **Biểu đồ giữ nguyên:** `Slide 24 chart: s24_a2_d1_d6_and_denominators` (`mediaId=MAHbv9tuZWA`, khung `1244x820.2 @ (64,162)`)
- **Ghi chú Q&A:**
  > [Phụ lục A2 — Trả lời Q&A (~45 giây khi Hội đồng hỏi về tiêu chí D1–D6 & mẫu số)]
  > Thưa Hội đồng, mỗi câu hỏi Non-ML từ Q1 đến Q4 của nhóm đều kết hợp từ 5 đến 6 tiêu chí chiều sâu, bao phủ trọn vẹn cả 6 trên 6 tiêu chí D1 đến D6 của đề bài: từ gộp đa bảng có verify_merge (D1), bảng chéo chuỗi thời gian/Cohort (D2), tạo biến dẫn xuất chuẩn hóa (D3), kiểm soát biến nhiễu (D4), suy luận khoảng tin cậy Bootstrap/kiểm định phi tham số (D5) đến kiểm tra độ bền vững qua nhiều ngưỡng lọc (D6). Mọi mẫu số đều được định nghĩa tường minh để khử hoàn toàn nhiễu từ 24,22% dòng Plan to Watch.

### Trang 25 (`A3`) — Hỗ trợ Q1: Kiểm định thống kê, phân tầng thể loại và độ bền ngưỡng lọc D6
- **Biểu đồ giữ nguyên:** `Slide 25 chart: s25_a3_q1_robustness_d6` (`mediaId=MAHbvxKXPEs`, khung `1244x820.2 @ (64,162)`)
- **Ghi chú Q&A:**
  > [Phụ lục A3 — Trả lời Q&A (~45 giây khi Hội đồng hỏi về độ nhạy ngưỡng lọc & On Hold ở Q1)]
  > Thưa thầy cô, nhóm đã thực hiện kiểm định độ bền vững hai chiều ở tiêu chí D6 cho Câu hỏi 1. Thứ nhất, khi nâng ngưỡng lọc từ 100 lên 500 và 1.000 người thực sự bắt đầu xem để loại hoàn toàn các phim kén khách, cấu trúc bậc thang 1-cour thấp hơn 2-cour và thấp hơn nhóm 27+ tập vẫn bảo toàn tuyệt đối. Thứ hai, nhiều người dùng trên MAL để trạng thái On Hold như một dạng bỏ cuộc ngầm; khi gộp cả Dropped và On Hold thành Abandon Rate, bất lợi của series 2-cour so với 1-cour thậm chí còn rõ rệt hơn nữa, tăng từ 15,97% lên 19,91%.

### Trang 26 (`A4`) — Hỗ trợ Q2: Ma trận thế hệ Cohort và đối chứng độc lập khi thiếu ngày xem
- **Biểu đồ giữ nguyên:** `Slide 26 chart: s26_a4_q2_cohort_heatmap` (`mediaId=MAHbv34S6rM`, khung `1244x820.2 @ (64,162)`)
- **Ghi chú Q&A:**
  > [Phụ lục A4 — Trả lời Q&A (~50 giây khi Hội đồng hỏi về 83,62% thiếu ngày xem & hiệu ứng thế hệ ở Q2)]
  > Thưa thầy cô, để đảm bảo hiện tượng xem muộn điểm cao không bị nhiễu bởi chất lượng riêng của từng thập kỷ và không bị lệch do 83,62% dòng thiếu ngày hoàn thành, nhóm thực hiện hai phép kiểm chứng. Thứ nhất, ma trận Cohort cắt chéo giai đoạn phát sóng với giai đoạn người dùng xem xong cho thấy ngay trong cùng một thế hệ phim, người đến sau vẫn chấm cao hơn người xem lúc mới chiếu. Thứ hai, khi đo trực tiếp điểm công bố cấp anime score_clean trên toàn bộ người dùng mà không cần ngày hoàn thành, 732 bộ TV giai đoạn 2014–2017 đạt trung bình 7,033 điểm, thấp hơn có ý nghĩa thống kê so với mức 7,283 điểm của 489 bộ TV giai đoạn 2006–2009, khẳng định hoàn toàn không có lạm phát điểm.

### Trang 27 (`A5`) — Hỗ trợ Q3: Tỷ lệ quy mô người xem, kiểm định ghép cặp và ranh giới Simpson
- **Biểu đồ giữ nguyên:** `Slide 27 chart: s27_a5_q3_graph_and_d6` (`mediaId=MAHbvsEbeCo`, khung `1244x820.2 @ (64,162)`)
- **Ghi chú Q&A:**
  > [Phụ lục A5 — Hỗ trợ Q3 (Trang 16–18)]
  > - Tỷ lệ quy mô người xem phần sau/phần trước (56,26%): Tính từ tổng số tài khoản xem phần sau chia tổng số tài khoản xem phần trước trên từng cặp trong 497 cặp TV → TV (scored_by ≥ 500), không gọi là tỷ lệ giữ chân từng cá nhân ở cấp tổng hợp này.
  > - Kiểm định & phương pháp: Khử trùng đa tiền truyện trên sequel_id (verify_merge +0 dòng nhân bội). Không chia tỷ lệ +0,643 / +0,875 vì hai phép đo thuộc hai tập mẫu khác nhau (497 cặp TV vs 8.600 anime).

### Trang 28 (`A6`) — Hỗ trợ Q4: Kiểm định phi tham số, nhân khẩu học và lọc tài khoản cực đoan
- **Biểu đồ giữ nguyên:** `Slide 28 chart: s28_a6_q4_demographics_and_d6` (`mediaId=MAHbvjoEHQ4`, khung `1244x820.2 @ (64,162)`)
- **Ghi chú Q&A:**
  > [Phụ lục A6 — Trả lời Q&A (~45 giây khi Hội đồng hỏi về nhân khẩu học và tài khoản bất thường ở Q4)]
  > Thưa thầy cô, nhóm đã kiểm tra hai nguồn gây nhiễu tiềm tàng ở Câu hỏi 4. Thứ nhất, khi phân tầng chéo theo giới tính và 4 nhóm tuổi tính tại năm 2018, nữ giới chấm hào phóng hơn nam giới trung bình khoảng 0,10 đến 0,13 điểm ngay trong cùng bậc kinh nghiệm, và nhóm tuổi lớn hơn chấm khắt khe hơn nhóm 13 đến 20 tuổi, song xu hướng giảm điểm theo thâm niên diễn ra song song ở mọi phân nhóm. Thứ hai, khi loại sạch các tài khoản gắn cờ extreme_user và yêu cầu tối thiểu 30 bộ đã chấm điểm trên 14.845 người dùng, bậc Power vẫn đạt âm 0,149 điểm so với cộng 0,322 điểm ở bậc Casual.

### Trang 29 (`A7`) — Hỗ trợ Q5: Tiền xử lý theo tài khoản, giới hạn hồi cứu và đối chiếu số liệu
- **Biểu đồ giữ nguyên:** `Slide 29 chart: s29_a7_q5_pipeline_and_importance` (`mediaId=MAHbv-Mb8WM`, khung `1244x820.2 @ (64,162)`)
- **Ghi chú Q&A:**
  > [Phụ lục A7 — Hỗ trợ Q5 (Trang 07–09)]
  > - Nhất quán giới hạn thời gian: Tiền xử lý (median imputer, scaler, OneHotEncoder) chỉ khớp trên các tài khoản huấn luyện theo 4-fold GroupKFold, loại bỏ my_score và my_watched_episodes của dòng mục tiêu. Tuy nhiên do bảng tĩnh không có dấu thời gian đầy đủ, đặc trưng lịch sử của từng tài khoản được tính gộp trên các anime còn lại nên đây là đánh giá hồi cứu (retrospective evaluation).
  > - Đối chiếu số liệu: Slide dùng nhất quán kết quả output thực thi trong 04_data_analysis.ipynb (0,3867); nhóm cần xác nhận cập nhật lại bảng tóm tắt cũ trong README.md (0,4197).

### Trang 30 (`A8`) — Hỗ trợ Q6: Danh sách 25 đặc trưng trước phát hành và ca phần dư cực đoan
- **Biểu đồ giữ nguyên:** `Slide 30 chart: s30_a8_q6_tss_and_importance` (`mediaId=MAHbvy2JVR0`, khung `1244x820.2 @ (64,162)`)
- **Ghi chú Q&A:**
  > [Phụ lục A8 — Trả lời Q&A (~50 giây khi Hội đồng hỏi về TimeSeriesSplit & giải thích mô hình Q6)]
  > Thưa Hội đồng, trên 8.214 anime phát hành từ năm 2015 trở về trước, nhóm sắp xếp nghiêm ngặt theo năm khởi chiếu trước khi đưa vào 5-fold TimeSeriesSplit để mọi fold kiểm định đều diễn ra sau fold huấn luyện, đồng thời gộp các studio hiếm có tần suất dưới 15 phim vào nhóm không thường xuyên để chống quá khớp. Kiểm tra Permutation Importance 10 lần lặp trên tập tương lai 2016–2018 xác nhận thời lượng mỗi tập duration_minutes_clean là biến quan trọng nhất vì phân tách rõ phim điện ảnh và TV chuẩn 24 phút với các phim ngắn quảng cáo, theo sau là nguồn nguyên tác, studio sản xuất chính, phân loại độ tuổi, số tập và cờ phần tiếp theo has_prequel.

### Trang 31 (`A9`) — Hỗ trợ toàn đồ án: Quy trình tái lập 3 bước và nhật ký kiểm chứng LLM
- **Biểu đồ giữ nguyên:** `Slide 31 chart: s31_a9_reproducibility_and_llm` (`mediaId=MAHbvuxsjz0`, khung `1244x820.2 @ (64,162)`)
- **Ghi chú Q&A:**
  > [Phụ lục A9 — Trả lời Q&A (~45 giây khi Hội đồng hỏi về khả năng chạy lại dự án & việc sử dụng công cụ AI/LLM)]
  > Thưa thầy cô, toàn bộ dự án được thiết kế tái lập đầu–cuối chỉ với 3 bước: cài đặt môi trường từ environment.yml, tải bộ dữ liệu sạch step4_clean_v1 khoảng 819 megabyte từ Kaggle về thư mục data/processed — hoặc chạy lại từ 3 tệp thô gốc qua chuỗi preprocessing_pipeline — rồi thực thi tuần tự các notebook từ 01 đến 05 với hạt giống ngẫu nhiên cố định bằng 42. Về việc sử dụng AI khai báo trong LLM_USAGE.md, mọi đoạn mã gợi ý đều được nhóm kiểm thử độc lập trên dữ liệu thật, điển hình là nhóm đã tự phát hiện biểu thức chính quy gợi ý ban đầu bỏ sót 313 bộ anime ghi thời lượng bằng giây và tự viết lại hàm xử lý chuẩn xác.

