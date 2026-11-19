# Bản thảo Chương 5 — Quá trình khai thác dữ liệu (Data Mining)

Cập nhật 19/11/2026. Đây là **bản thảo để triển khai**: chốt bài toán, dữ liệu, thuộc tính, cách chia dữ liệu, mô hình, độ đo và nội dung từng mục theo đề mục báo cáo. Số liệu trong bản thảo là **kết quả chạy thử thật** bằng [`Source/DataMining/dm_baseline.py`](../Source/DataMining/dm_baseline.py) trên `Data/Processed/startup_survival_cleaned.csv` (48.000 dòng, `random_state=42`). Khi chạy bản chính thức từ DW, số có thể lệch nhẹ và phải thay bằng số mới.

> Lưu ý: [BÀI TOÁN DATA MINING.md](BÀI%20TOÁN%20DATA%20MINING.md) có các con số chưa từng được chạy ra (XGBoost Accuracy 85,6%, ROC-AUC 0,864; bộ luật "85,4% / 78,2% / 89,1%"; độ quan trọng PMF 28,5%…). Chạy thật cho ROC-AUC chỉ khoảng **0,73–0,74** (mục 5.4). Không đưa các số cũ vào báo cáo.

## 0. Đối chiếu với mục tiêu và tiêu chí môn học

| Yêu cầu môn học | Cách đáp ứng trong chương | Mục |
|---|---|---|
| Dùng công cụ khai phá trên nền DW, hỗ trợ ra quyết định | Lấy dữ liệu bằng truy vấn JOIN `Fact_Startup` + 6 Dim của `StartupSurvival_DW`; mô hình dùng để sàng lọc startup rủi ro cao cho nhà đầu tư/vườn ươm | 5.1.1, 5.4.3 |
| Bài toán học máy với biến mục tiêu rõ | **Phân loại nhị phân**, target `failed` (1 = thất bại, 0 = không thất bại) | 5.1.1 |
| Dữ liệu đầu vào đủ chất lượng | 48.000 dòng, 0 giá trị thiếu, 0 trùng `startup_id`; loại 4 cột rò rỉ đáp án | 5.1.2, 5.2 |
| Xác định cấu trúc khai phá: kỹ thuật, input, output, train/test | Bảng "Cấu trúc khai phá" và thiết lập chia 80/20 phân tầng + 5-fold CV | 5.2.3, 5.3 (thiết lập chung) |
| Triển khai thuật toán phù hợp (tối thiểu 2–3) | Logistic Regression, Decision Tree, LightGBM (+ Random Forest, Stacking để so sánh) | 5.3 |
| Mỗi mô hình: lý thuyết, xây dựng, kết quả + biểu đồ, độ quan trọng thuộc tính | Khung 4 phần giống nhau cho mọi mô hình | 5.3.1–5.3.3 |
| Độ đo, so sánh, kết luận chọn mô hình | Accuracy, Precision, Recall, F1, ROC-AUC, PR-AUC, Balanced accuracy, ma trận nhầm lẫn; chọn theo bài toán kinh doanh | 5.4 |

---

## 5.1. Mô tả bộ dữ liệu

### 5.1.1. Tổng quan dữ liệu

**Bài toán kinh doanh.** Nhà đầu tư/vườn ươm cần sàng lọc sớm các startup có nguy cơ thất bại cao để ưu tiên thẩm định sâu hoặc hỗ trợ. Mô hình dự đoán `failed` từ các đặc điểm biết được **tại thời điểm thành lập** (đội ngũ, vốn, thực thi, bối cảnh). Đây là phần mở rộng từ OLAP: báo biểu PBI00–03/LS01–03 mô tả "nhóm nào thất bại nhiều", còn Data Mining trả lời "một startup cụ thể có rủi ro bao nhiêu".

**Nguồn dữ liệu (nền DW).**

- Bản chính thức: truy vấn chỉ đọc JOIN `Fact_Startup` với `Dim_Industry`, `Dim_Time`, `Dim_Funding`, `Dim_Founder`, `Dim_Execution`, `Dim_Outcome` của `StartupSurvival_DW` (mở rộng truy vấn ở [PBI01.md](Reporting/PBI01.md) mục 9 để lấy thêm `market_size_score`, `prior_failures`, `age_of_founder`, `n_cofounders`, `pivots`, `marketing_effectiveness`, `unit_economics_score`, `team_completeness`, `cofounder_conflict`). Một dòng mỗi `startup_id`.
- Theo [thiết kế DW](BẢN%20TỔNG%20HỢP%20GIẢI%20TRÌNH%20KIẾN%20TRÚC%20KHO%20DỮ%20LIỆU%20&%20LƯỢC%20ĐỒ%20HÌNH%20SAO%20%28STAR%20SCHEMA%29.md) (bảng ánh xạ, dòng 4 và 6), `macro_climate` và `competition_intensity` **không nạp vào DW**, chỉ giữ ở staging cho Data Mining. **Cần nhóm ETL xác nhận** tên bảng staging để JOIN thêm theo `startup_id`. Nếu không có, chạy bản "chỉ cột DW" (ROC-AUC giảm từ 0,742 xuống 0,726 với Logistic Regression, mục 5.2) và ghi rõ giới hạn.
- Đọc bằng Python: `pandas.read_sql` qua `pyodbc` (máy hiện chưa cài `pyodbc`; cài bằng `pip install pyodbc`) hoặc xuất CSV từ SSMS. Ghi số dòng, SHA-256 file xuất và so tổng với baseline (48.000 / 31.587 failed) trước khi huấn luyện.

**Mô tả cột.** 29 cột sau làm sạch (bỏ `weekly_hours` ở ETL), chia nhóm theo [data dictionary](../Data/Raw/data_dictionary_startup.csv):

| Nhóm | Cột |
|---|---|
| Định danh | `startup_id` |
| Bối cảnh | `industry` (11 ngành), `founding_year` (2008–2021), `macro_climate`, `market_size_score`, `competition_intensity` |
| Founder/đội ngũ | `founder_prior_exits` (0/1/2), `prior_failures`, `domain_experience_years`, `technical_cofounder`, `n_cofounders`, `cofounder_conflict`, `team_completeness`, `age_of_founder` |
| Vốn | `funding_path` (4 nhóm), `total_raised_usd`, `monthly_burn_rate`, `runway_months` |
| Thực thi | `product_market_fit_score`, `did_customer_validation`, `premature_scaling`, `pivots`, `unit_economics_score`, `marketing_effectiveness` |
| Kết cục (không dùng làm input) | `years_to_outcome`, `failure_reason`, `outcome`, `survived_5y`, **`failed` (target)** |

**Chọn biến mục tiêu.** Dùng `failed` vì nhãn nhất quán: `outcome = failed` ⇔ `failed = 1` (31.587 dòng), `acquired`/`ipo`/`still_operating` ⇔ `failed = 0` (16.413). Không dùng `survived_5y` làm target: 3.764 dòng có `survived_5y = 1` nhưng `years_to_outcome < 5`, và 7.921 startup có `survived_5y = 1` vẫn `failed = 1` (thất bại sau năm thứ 5), nên nhãn này mơ hồ. `outcome` đa lớp có thể là phần mở rộng, nhưng lớp `ipo` chỉ có 10 dòng nên không đủ để học.

### 5.1.2. Tiền xử lý dữ liệu

Kết quả kiểm tra trên bản sạch (đã chạy):

| Kiểm tra | Kết quả | Xử lý |
|---|---|---|
| Giá trị thiếu | 0 ở cả 29 cột (bản raw cũng 0) | Không cần điền khuyết; vẫn để `SimpleImputer(median)` trong pipeline phòng khi DW có NULL |
| Trùng khóa | 48.000 `startup_id` duy nhất | Giữ grain một dòng/startup |
| Miền giá trị | Điểm 0–10, `founding_year` 2008–2021, `funding_path` 4 nhãn | Không có giá trị ngoài miền |
| Lệch phân phối | `total_raised_usd` skew 4,22; `monthly_burn_rate` skew 5,66; 0,3% startup vốn 0 | Thử `log1p` cho Logistic Regression (không cải thiện AUC: 0,7405 so với 0,7420), nên có thể giữ nguyên và chỉ chuẩn hóa |
| Biến phân loại | `industry`, `funding_path` | One-Hot Encoding (`handle_unknown='ignore'`) |
| Thang đo | Số liệu tiền tệ và điểm khác thang | `StandardScaler` cho Logistic Regression; mô hình cây không cần |
| Rò rỉ đáp án | `outcome`, `failure_reason` suy ra `failed` 100%; `years_to_outcome`, `survived_5y` chỉ biết sau kết cục | Loại khỏi input (mục 5.2) |

Mọi bước biến đổi đặt trong `sklearn.pipeline.Pipeline` + `ColumnTransformer` và **chỉ fit trên tập train**, để tập test không rò thông tin.

Lưu ý thống nhất với chương DW: tài liệu thiết kế nói "giữ NULL trong DW, điền khuyết ở pipeline ML". Dữ liệu thực tế không có NULL, nên ghi đúng như vậy, không mô tả bước điền khuyết đã "xử lý" dữ liệu.

### 5.1.3. Thống kê mô tả

Số cần đưa vào báo cáo (đã tính):

- Phân bố nhãn: `failed = 1` 65,81% (31.587), `failed = 0` 34,19% (16.413). Lệch lớp vừa phải; mô hình đoán toàn "thất bại" đã đạt Accuracy 65,8%, nên **Accuracy không đủ để đánh giá** (mục 5.4.1).
- Bảng `describe()` cho các cột số: mean, std, min, max (ví dụ PMF trung bình 4,61, runway 18,88 tháng, vốn trung bình 1,61 triệu USD nhưng rất lệch).
- Tương quan với `failed` (Pearson/point-biserial), mạnh nhất: `product_market_fit_score` −0,205; `monthly_burn_rate` +0,151; `total_raised_usd` +0,143; `runway_months` −0,140; `unit_economics_score` −0,123; `macro_climate` −0,107; `cofounder_conflict` +0,105. Gần 0: `founding_year`, `prior_failures`, `age_of_founder`, `n_cofounders`, `pivots`.
- Cặp tương quan cao giữa input: `total_raised_usd` – `monthly_burn_rate` 0,851.
- Tỷ lệ thất bại theo nhóm (khớp báo biểu, dẫn về chương 4): PMF 0–<2 80,63% so với PMF 8–10 46,66%; runway <6 tháng 77,65% so với >12 tháng 63,42%; conflict 8–10 77,63% so với 0–<2 59,19%; ngành: E-commerce 69,94% cao nhất, Agriculture 59,59% thấp nhất.

### 5.1.4. Trực quan hóa dữ liệu

Hình cần vẽ (matplotlib/seaborn, chữ tiếng Anh như báo biểu, lưu PNG vào `Reports/DataMining/`):

1. Cột phân bố nhãn `failed`.
2. Histogram/KDE theo `failed` cho PMF, runway, unit economics, conflict.
3. Boxplot `log10(total_raised_usd)` và `log10(monthly_burn_rate)` theo `failed`.
4. Heatmap ma trận tương quan các biến số.
5. Cột tỷ lệ thất bại theo `industry` và `funding_path` (trục 0–100%).
6. Tỷ lệ thất bại theo dải PMF × `premature_scaling` (đối chiếu PBI02).

Mỗi hình có một câu nhận xét kèm số. Dùng "đi kèm/liên hệ", không viết "gây ra" (dữ liệu mô phỏng).

---

## 5.2. Lựa chọn thuộc tính / đặc trưng

### 5.2.1. Loại bỏ

| Cột | Lý do |
|---|---|
| `startup_id` | Định danh, không mang thông tin dự báo |
| `outcome`, `failure_reason` | Rò rỉ đáp án: xác định `failed` hoàn toàn |
| `years_to_outcome`, `survived_5y` | Chỉ biết sau kết cục; dùng sẽ cho kết quả ảo không áp dụng được lúc sàng lọc |
| `weekly_hours` | Đã bỏ ở ETL theo thiết kế DW |

### 5.2.2. Giữ lại: 23 đặc trưng

`industry`, `founding_year`, `macro_climate`, `market_size_score`, `competition_intensity`, `founder_prior_exits`, `prior_failures`, `domain_experience_years`, `technical_cofounder`, `n_cofounders`, `cofounder_conflict`, `team_completeness`, `age_of_founder`, `funding_path`, `total_raised_usd`, `monthly_burn_rate`, `runway_months`, `product_market_fit_score`, `did_customer_validation`, `premature_scaling`, `pivots`, `unit_economics_score`, `marketing_effectiveness`.

Lý do giữ: mỗi cột là thông tin có lúc thành lập, thuộc 4 nhóm yếu tố mà đề tài phân tích (bối cảnh, founder/đội ngũ, vốn, thực thi). Các cột có tương quan đơn biến gần 0 vẫn giữ ở vòng đầu vì mô hình cây có thể khai thác tương tác. Sau khi có độ quan trọng (permutation importance), báo cáo **thử bỏ các cột quan trọng ≈ 0** và so ROC-AUC để chứng minh lựa chọn, thay vì loại theo cảm tính.

Cặp `total_raised_usd` – `monthly_burn_rate` tương quan 0,851: giữ cả hai cho mô hình cây; với Logistic Regression ghi chú đa cộng tuyến làm hệ số khó đọc riêng lẻ (có thể thử bỏ một cột và so AUC).

Kiểm tra tác động của nguồn DW (Logistic Regression, test 20%):

| Bộ đặc trưng | ROC-AUC | Balanced accuracy (class_weight balanced) |
|---|---:|---:|
| 23 đặc trưng | 0,7421 | 0,6785 |
| Chỉ cột có trong DW (bỏ `macro_climate`, `competition_intensity`) | 0,7259 | 0,6631 |

### 5.2.3. Cấu trúc khai phá (mining structure)

| Thành phần | Thiết lập |
|---|---|
| Kỹ thuật | Phân loại có giám sát (supervised classification), nhị phân |
| Case / khóa | `startup_id` (một dòng mỗi startup) |
| Input | 23 đặc trưng ở 5.2.2 (2 phân loại One-Hot, 21 số) |
| Output (Predict) | `failed` ∈ {0, 1} và xác suất `P(failed = 1)` |
| Train / Test | 80% / 20% phân tầng theo `failed`, `random_state = 42` → 38.400 / 9.600 dòng |
| Chọn tham số | 5-fold Stratified CV trên tập train, scoring ROC-AUC |
| Công cụ | Python 3.13, scikit-learn 1.9 (có sẵn); LightGBM cần `pip install lightgbm` |

Tùy chọn gắn công cụ SSAS: dựng Mining Structure trên cùng view DW trong SSDT với **Microsoft Decision Trees** và **Microsoft Logistic Regression**, `HoldoutMaxPercent = 20`, xem Mining Model Viewer, Lift Chart và Classification Matrix. Phần này chỉ để minh họa công cụ; kết quả chính và so sánh vẫn lấy từ Python.

---

## 5.3. Ứng dụng mô hình thuật toán

**Thiết lập chung (phân chia dữ liệu và quy trình).**

1. `train_test_split(test_size=0.2, stratify=y, random_state=42)`: tỷ lệ thất bại ở train và test đều ≈ 65,8%.
2. Tiền xử lý trong Pipeline, fit trên train.
3. Tinh chỉnh tham số bằng `GridSearchCV`/`StratifiedKFold(5)` chỉ trên train; ghi lưới tham số và tham số tốt nhất.
4. Đánh giá **một lần** trên test; báo cả CV ROC-AUC (trung bình ± độ lệch) để thấy độ ổn định.
5. Do lệch lớp, chạy thêm `class_weight='balanced'` (hoặc chọn ngưỡng xác suất theo mục tiêu kinh doanh ở 5.4.3).

Mô hình chọn trình bày (đủ 3, đúng danh sách gợi ý của môn): **Logistic Regression** (mốc so sánh, giải thích bằng hệ số), **Decision Tree** (luật IF–THEN cho người ra quyết định), **LightGBM** (gradient boosting hiệu năng cao). Random Forest và Stacking chạy thêm để bảng so sánh ở 5.4 đầy đủ.

Mỗi mô hình viết theo **khung 4 phần**: (a) cơ sở lý thuyết, (b) quá trình xây dựng (tham số, lưới tìm kiếm, thời gian), (c) kết quả và biểu đồ (ma trận nhầm lẫn, ROC, PR), (d) độ quan trọng thuộc tính.

### 5.3.1. Mô hình 1: Logistic Regression

(a) Lý thuyết: mô hình tuyến tính trên log-odds, `P(failed=1) = σ(β₀ + Σβᵢxᵢ)`, tối ưu log-loss với regularization L2 (tham số `C`). Ưu điểm: nhanh, xác suất được hiệu chỉnh tốt, hệ số dễ giải thích; nhược: không tự học tương tác phi tuyến.

(b) Xây dựng: One-Hot + StandardScaler; lưới `C ∈ {0.01, 0.1, 1, 10}`, so sánh `class_weight ∈ {None, 'balanced'}`; `max_iter=2000`.

(c) Kết quả sơ bộ (C = 1): CV ROC-AUC 0,7475; test ROC-AUC 0,7420, PR-AUC 0,8411, Accuracy 71,22%, Precision 73,93%, Recall 86,91%, F1 79,90%. Ma trận nhầm lẫn [[1347, 1936], [827, 5490]]: chỉ nhận đúng 41% startup không thất bại ở ngưỡng 0,5; với `class_weight='balanced'` con số này lên 69,7% (balanced accuracy 0,6785).

(d) Thuộc tính (hệ số chuẩn hóa, dấu + là tăng rủi ro): PMF −0,477; burn rate +0,474; `funding_path = vc_series_a_plus` +0,422; runway −0,379; `industry = ecommerce` +0,319; `agriculture` −0,273; `macro_climate` −0,269; conflict +0,268; unit economics −0,248; team completeness −0,223. Vẽ biểu đồ thanh hệ số và giải thích bằng odds ratio `exp(β)`.

### 5.3.2. Mô hình 2: Decision Tree

(a) Lý thuyết: chia đệ quy không gian thuộc tính theo tiêu chí Gini/Entropy, mỗi lá là một luật IF–THEN; kiểm soát quá khớp bằng `max_depth`, `min_samples_leaf`.

(b) Xây dựng: lưới `max_depth ∈ {3, 4, 5, 6, 8}`, `min_samples_leaf ∈ {50, 200}`; tốt nhất `max_depth = 8`, `min_samples_leaf = 200` (CV ROC-AUC 0,6816). Để trình bày luật, vẽ thêm cây `max_depth = 3` bằng `plot_tree`.

(c) Kết quả sơ bộ: test ROC-AUC 0,6753, PR-AUC 0,7941, Accuracy 67,31%, Recall 85,31%, F1 77,45%, thấp nhất trong các mô hình.

Luật từ cây độ sâu 3 (tỷ lệ thất bại trong tập train ở mỗi lá; dùng để giải thích, không phải độ chính xác mô hình):

| Luật | Startup (train) | Tỷ lệ thất bại |
|---|---:|---:|
| PMF ≤ 4,65 và burn > 243.550 USD/tháng | 2.055 | 91,8% |
| PMF > 4,65 và burn > 509.500 USD/tháng | 1.001 | 89,8% |
| PMF ≤ 4,65 và burn 103.750–243.550 | 1.616 | 82,2% |
| PMF ≤ 4,65, burn ≤ 103.750, runway ≤ 20,55 tháng | 9.075 | 75,2% |
| PMF > 4,65, burn ≤ 175.500, conflict ≤ 5,25 | 11.423 | 50,7% |

(d) Thuộc tính (Gini importance, cây tốt nhất): PMF 0,301; burn rate 0,243; runway 0,122; conflict 0,085; macro_climate 0,063; unit economics 0,063.

### 5.3.3. Mô hình 3: LightGBM (gradient boosting)

(a) Lý thuyết: boosting cộng dồn nhiều cây nông, mỗi cây học phần sai số (gradient) của tổ hợp trước; LightGBM dùng histogram, phát triển cây theo lá (leaf-wise), có regularization L1/L2 và early stopping.

(b) Xây dựng: cài `lightgbm`; lưới gợi ý `num_leaves ∈ {15, 31}`, `learning_rate ∈ {0.03, 0.05}`, `n_estimators` với early stopping, `min_child_samples ∈ {50, 200}`. Nếu không cài được, dùng `HistGradientBoostingClassifier` của scikit-learn (cùng thuật toán histogram-based boosting) và ghi rõ trong báo cáo.

(c) Kết quả sơ bộ (HistGradientBoosting, learning_rate 0,05, 400 vòng, early stopping): CV ROC-AUC 0,7374; test ROC-AUC 0,7335, PR-AUC 0,8346, Accuracy 70,68%, F1 79,71%.

(d) Thuộc tính (permutation importance, mức giảm ROC-AUC trên test): PMF 0,058; burn rate 0,036; runway 0,033; macro_climate 0,017; conflict 0,016; unit economics 0,013; competition 0,010. Có thể thêm SHAP (`pip install shap`) cho biểu đồ beeswarm.

Mô hình bổ sung cho bảng so sánh: **Random Forest** (300 cây, `min_samples_leaf=5`): test ROC-AUC 0,7314; **Stacking** (LR + RF + HGB → LR): test ROC-AUC 0,7421.

---

## 5.4. Đánh giá và so sánh các mô hình

### 5.4.1. Các độ đo đánh giá

- **Ma trận nhầm lẫn** (TP, FP, TN, FN), lớp dương là `failed = 1`.
- **Accuracy**: chỉ tham khảo, vì đoán toàn "thất bại" đã được 65,8%.
- **Precision / Recall / F1** cho lớp thất bại; thêm **Recall lớp 0 (specificity)** và **Balanced accuracy** để thấy mô hình có bỏ qua startup tốt hay không.
- **ROC-AUC**: khả năng xếp hạng rủi ro, không phụ thuộc ngưỡng; **độ đo chính** để chọn mô hình.
- **PR-AUC**: bổ sung cho lớp dương chiếm đa số.
- Biểu đồ: ROC và PR của mọi mô hình trên cùng hình; ma trận nhầm lẫn từng mô hình.

### 5.4.2. So sánh kết quả (sơ bộ, test 9.600 dòng, ngưỡng 0,5)

| Mô hình | CV ROC-AUC | Test ROC-AUC | PR-AUC | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Đoán đa số (mốc) | 0,5000 | 0,5000 | 0,6580 | 65,80% | 65,80% | 100% | 79,37% |
| Logistic Regression | 0,7475 | 0,7420 | 0,8411 | 71,22% | 73,93% | 86,91% | 79,90% |
| Decision Tree | 0,6816 | 0,6753 | 0,7941 | 67,31% | 70,92% | 85,31% | 77,45% |
| Random Forest | 0,7331 | 0,7314 | 0,8313 | 70,35% | 71,78% | 90,53% | 80,08% |
| HistGradientBoosting (thay LightGBM) | 0,7374 | 0,7335 | 0,8346 | 70,68% | 73,16% | 87,56% | 79,71% |
| Stacking (LR + RF + HGB → LR) | — | 0,7421 | 0,8411 | 71,24% | 74,01% | 86,77% | 79,88% |

Nhận xét cần viết:

- Mọi mô hình vượt mốc đoán đa số (ROC-AUC 0,68–0,74 so với 0,50), nhưng mức phân tách chỉ **trung bình**: dữ liệu mô phỏng có thành phần ngẫu nhiên/"may rủi" (`macro_climate` được mô tả là CIRCUMSTANCE/LUCK), nên không mô hình nào đạt 0,85+.
- F1 lớp thất bại gần như bằng nhau (≈ 0,80) và không phân biệt được mô hình, vì lớp dương chiếm đa số. ROC-AUC và balanced accuracy mới cho thấy khác biệt.
- Mô hình phức tạp (RF, boosting, stacking) **không vượt** Logistic Regression: quan hệ giữa thuộc tính và rủi ro trong dữ liệu này gần tuyến tính, đơn điệu.
- Ba thuộc tính đứng đầu ở cả ba mô hình là PMF, burn rate và runway. Điều này khớp chương 4 (PBI02, PBI03), nên kết quả khai phá và OLAP nhất quán.

### 5.4.3. Kết luận và lựa chọn mô hình (đề xuất, xác nhận lại sau khi chạy chính thức)

- **Chọn Logistic Regression** (có `class_weight='balanced'` hoặc ngưỡng đã chọn): ROC-AUC 0,7420, ngang Stacking (0,7421, chênh 0,0001) và cao hơn các mô hình còn lại, nhanh, ổn định giữa CV và test, và giải thích được bằng hệ số/odds ratio cho người ra quyết định. Stacking không đổi lại được độ phức tạp.
- **Decision Tree giữ vai trò giải thích**: luật như "PMF ≤ 4,65 và burn > 243.550 USD/tháng → 91,8% thất bại" dùng làm checklist sàng lọc, không dùng làm mô hình dự báo chính.
- **Chọn ngưỡng theo mục tiêu kinh doanh**: nếu bỏ sót startup sắp thất bại tốn kém hơn, giữ Recall lớp 1 cao; nếu không muốn loại nhầm startup tốt, dùng `class_weight='balanced'` (Recall lớp 0 tăng từ 41% lên 70%). Báo cáo nên có bảng Precision/Recall ở 3–4 ngưỡng (0,4/0,5/0,6/0,7).
- **Ứng dụng vào DSS**: chấm điểm `P(failed)` cho startup mới, xếp hạng rủi ro, kết hợp báo biểu (PBI02/03) để xem nhóm PMF/runway của startup đó.
- **Giới hạn**: dữ liệu mô phỏng; liên hệ không phải nhân quả; nếu chỉ dùng cột DW thì AUC thấp hơn ≈ 0,016.

---

## Phụ lục — Việc cần làm để hoàn thiện chương

| # | Việc | Đầu ra |
|---|---|---|
| 1 | Nhóm ETL xác nhận bảng staging có `macro_climate`, `competition_intensity`; viết view/truy vấn DW cho Data Mining | SQL + số dòng/tổng khớp baseline |
| 2 | Cài `pyodbc`, `lightgbm` (tùy chọn `shap`); tạo notebook `Source/DataMining/chapter5.ipynb` từ `dm_baseline.py` | Notebook chạy lại từ đầu được |
| 3 | Vẽ 6 hình EDA (5.1.4) và hình ROC/PR/ma trận nhầm lẫn/importance | PNG trong `Reports/DataMining/` |
| 4 | Tinh chỉnh tham số LR/DT/LightGBM bằng 5-fold CV; thử bỏ thuộc tính importance ≈ 0 | Bảng tham số tốt nhất + bảng so sánh mới |
| 5 | Bảng ngưỡng 0,4–0,7 cho mô hình chọn | Bảng Precision/Recall/Balanced accuracy |
| 6 | Thay số sơ bộ trong bản thảo bằng số chính thức; viết Word chương 5 theo đề mục | Chương 5 hoàn chỉnh |
| 7 | (Tùy chọn) Mining Structure SSAS: Decision Trees + Logistic Regression, holdout 20% | Ảnh Viewer/Lift chart |
| 8 | Đánh dấu `BÀI TOÁN DATA MINING.md` là bản cũ hoặc thay bằng nội dung chính thức | Không còn số chưa kiểm chứng |

Tái lập số sơ bộ:

```powershell
python Source/DataMining/dm_baseline.py Data/Processed/startup_survival_cleaned.csv dm_baseline.json
```
