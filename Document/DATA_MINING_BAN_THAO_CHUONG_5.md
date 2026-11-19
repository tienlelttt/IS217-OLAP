# Bản thảo Chương 5 — Quá trình khai thác dữ liệu (Data Mining)

Cập nhật 19/11/2026. Đây là **bản thảo để triển khai**: chốt bài toán, dữ liệu, thuộc tính, cách chia dữ liệu, mô hình, độ đo và nội dung từng mục theo đề mục báo cáo. Mọi số là **kết quả chạy thật**:

- Dữ liệu lấy từ **`StartupSurvival_DW`** bằng truy vấn chỉ đọc [`Source/DataMining/dw_features.sql`](../Source/DataMining/dw_features.sql) (JOIN `Fact_Startup` với 5 Dim), 48.000 dòng.
- Mô hình chạy bằng [`Source/DataMining/dm_baseline.py`](../Source/DataMining/dm_baseline.py), `random_state=42`.

Đây vẫn là số sơ bộ: sau khi tinh chỉnh tham số (Phụ lục) phải thay bằng số chính thức.

> Lưu ý: [BÀI TOÁN DATA MINING.md](BÀI%20TOÁN%20DATA%20MINING.md) có các con số chưa từng được chạy ra (XGBoost Accuracy 85,6%, ROC-AUC 0,864; bộ luật "85,4% / 78,2% / 89,1%"; độ quan trọng PMF 28,5%…). Chạy thật cho ROC-AUC khoảng **0,67–0,72** (mục 5.4). Không đưa các số cũ vào báo cáo.

## 0. Đối chiếu với mục tiêu và tiêu chí môn học

| Yêu cầu môn học | Cách đáp ứng trong chương | Mục |
|---|---|---|
| Dùng công cụ khai phá trên nền DW, hỗ trợ ra quyết định | Truy vấn trực tiếp `StartupSurvival_DW` (Fact + Dim), đã đối chiếu từng dòng; mô hình dùng để sàng lọc startup rủi ro cao | 5.1.1, 5.4.3 |
| Bài toán học máy với biến mục tiêu rõ | **Phân loại nhị phân**, target `Fact_Startup.failed` (1 = thất bại, 0 = không thất bại) | 5.1.1 |
| Dữ liệu đầu vào đủ chất lượng | 48.000 dòng, 0 NULL, 0 trùng `startup_id`; loại 4 cột rò rỉ đáp án | 5.1.2, 5.2 |
| Xác định cấu trúc khai phá: kỹ thuật, input, output, train/test | Bảng "Cấu trúc khai phá"; chia 80/20 phân tầng + 5-fold CV | 5.2.3, 5.3 (thiết lập chung) |
| Triển khai thuật toán phù hợp (tối thiểu 2–3) | Logistic Regression, Decision Tree, LightGBM (+ Random Forest, Stacking để so sánh) | 5.3 |
| Mỗi mô hình: lý thuyết, xây dựng, kết quả + biểu đồ, độ quan trọng thuộc tính | Khung 4 phần giống nhau cho mọi mô hình | 5.3.1–5.3.3 |
| Độ đo, so sánh, kết luận chọn mô hình | Accuracy, Precision, Recall, F1, ROC-AUC, PR-AUC, Balanced accuracy, ma trận nhầm lẫn; chọn theo bài toán kinh doanh | 5.4 |

---

## 5.1. Mô tả bộ dữ liệu

### 5.1.1. Tổng quan dữ liệu

**Bài toán kinh doanh.** Nhà đầu tư/vườn ươm cần sàng lọc sớm các startup có nguy cơ thất bại cao để ưu tiên thẩm định sâu hoặc hỗ trợ. Mô hình dự đoán `failed` từ các đặc điểm biết được **tại thời điểm thành lập** (đội ngũ, vốn, thực thi). Đây là phần mở rộng từ OLAP: báo biểu PBI00–03/LS01–03 mô tả "nhóm nào thất bại nhiều", Data Mining trả lời "một startup cụ thể có rủi ro bao nhiêu".

**Nguồn dữ liệu: Data Warehouse.**

- Truy vấn [`dw_features.sql`](../Source/DataMining/dw_features.sql) JOIN `Fact_Startup` với `Dim_Industry`, `Dim_Time`, `Dim_Funding`, `Dim_Founder`, `Dim_Execution` (khóa thay thế → thuộc tính), một dòng mỗi `startup_id`. `Dim_Outcome` không JOIN vì chỉ chứa kết cục (rò rỉ đáp án).
- Xuất bằng `sqlcmd` (đã chạy 19/11/2026) hoặc `pandas.read_sql` + `pyodbc` (máy hiện chưa cài `pyodbc`; cài bằng `pip install pyodbc`).
- **Đối chiếu với nguồn sau làm sạch** (`Data/Processed/startup_survival_cleaned.csv`): 48.000/48.000 ID khớp, 31.587 failed, 0 NULL, **0 sai khác giá trị** ở cả 20 thuộc tính. Báo cáo ghi kết quả đối chiếu này để chứng minh dữ liệu khai phá lấy từ DW và trung thực với nguồn.

**Thuộc tính có trong DW.** DW thực tế (kiểm `INFORMATION_SCHEMA` ngày 19/11/2026):

| Bảng | Cột dùng cho khai phá |
|---|---|
| `Fact_Startup` | `total_raised_usd`, `monthly_burn_rate`, `runway_months`, `n_cofounders`, `pivots`, `product_market_fit_score`, `unit_economics_score`, `marketing_effectiveness`, `cofounder_conflict`, `team_completeness`, **`failed` (target)**; không dùng `years_to_outcome`, `survived_5y` |
| `Dim_Industry` / `Dim_Time` / `Dim_Funding` | `industry` (11 ngành) / `founding_year` (2008–2021) / `funding_path` (4 nhóm) |
| `Dim_Founder` | `founder_prior_exits` (0/1/2), `prior_failures`, `domain_experience_years`, `technical_cofounder`, `age_of_founder` |
| `Dim_Execution` | `did_customer_validation`, `premature_scaling` |
| `Dim_Outcome` | `outcome`, `failure_reason`: kết cục, không dùng làm input |

**Ba cột nguồn không có trong DW:** `macro_climate`, `market_size_score`, `competition_intensity`. Gói SSIS chỉ đọc chúng ở Flat File Source và chỉ ghi vào 7 bảng DW; không có bảng staging nào lưu chúng. Vì vậy tài liệu [thiết kế DW](BẢN%20TỔNG%20HỢP%20GIẢI%20TRÌNH%20KIẾN%20TRÚC%20KHO%20DỮ%20LIỆU%20&%20LƯỢC%20ĐỒ%20HÌNH%20SAO%20%28STAR%20SCHEMA%29.md) đang lệch thực tế ở hai điểm: ghi `macro_climate`/`competition_intensity` "giữ ở Staging", và ghi `Fact_Startup.market_size_score`. Nhóm ETL chọn một trong hai hướng (Phụ lục, việc 1):

- (A) Sửa tài liệu DW cho khớp thực tế. Chương 5 dùng **20 thuộc tính DW** như bản thảo này.
- (B) Thêm 3 cột vào `Fact_Startup` và mapping SSIS, chạy lại ETL. Chương 5 dùng 23 thuộc tính; phép thử trên CSV cho ROC-AUC cao hơn ≈ 0,019 (mục 5.2.2).

**Chọn biến mục tiêu.** Dùng `failed` vì nhãn nhất quán: `outcome = failed` ⇔ `failed = 1` (31.587 dòng), `acquired`/`ipo`/`still_operating` ⇔ `failed = 0` (16.413). Không dùng `survived_5y`: 3.764 dòng có `survived_5y = 1` nhưng `years_to_outcome < 5`, và 7.921 startup có `survived_5y = 1` vẫn `failed = 1` (thất bại sau năm thứ 5), nên nhãn mơ hồ. `outcome` đa lớp có thể là phần mở rộng, nhưng lớp `ipo` chỉ có 10 dòng nên không đủ để học.

### 5.1.2. Tiền xử lý dữ liệu

| Kiểm tra | Kết quả | Xử lý |
|---|---|---|
| Giá trị thiếu | 0 NULL ở mọi cột trong DW và trong nguồn | Không cần điền khuyết; vẫn để `SimpleImputer(median)` trong pipeline phòng khi lần nạp sau có NULL |
| Trùng khóa | 48.000 `startup_id` duy nhất | Giữ grain một dòng/startup |
| Miền giá trị | Điểm 0–10, `founding_year` 2008–2021, `funding_path` 4 nhãn | Không có giá trị ngoài miền |
| Lệch phân phối | `total_raised_usd` skew 4,22; `monthly_burn_rate` skew 5,66; 0,3% startup vốn 0 | Đã thử `log1p` cho Logistic Regression: không cải thiện AUC, nên chỉ chuẩn hóa |
| Biến phân loại | `industry`, `funding_path` | One-Hot Encoding (`handle_unknown='ignore'`) |
| Thang đo | Tiền tệ và điểm khác thang | `StandardScaler` cho Logistic Regression; mô hình cây không cần |
| Rò rỉ đáp án | `outcome`, `failure_reason` suy ra `failed` 100%; `years_to_outcome`, `survived_5y` chỉ biết sau kết cục | Không đưa vào input (mục 5.2) |

Mọi bước biến đổi đặt trong `Pipeline` + `ColumnTransformer` và **chỉ fit trên tập train**.

Thống nhất với chương DW/ETL: các tài liệu đó nêu **chính sách** "measure được phép NULL, không tự thay bằng 0", không mô tả bước xử lý NULL thực tế. Báo cáo chương 2 và chương 5 cùng ghi: nguồn và DW không có NULL; chính sách giữ NULL chỉ là quy tắc phòng hờ.

### 5.1.3. Thống kê mô tả

- Phân bố nhãn: `failed = 1` 65,81% (31.587), `failed = 0` 34,19% (16.413). Đoán toàn "thất bại" đã đạt Accuracy 65,8%, nên **Accuracy không đủ để đánh giá** (mục 5.4.1).
- Bảng `describe()` cho các cột số: ví dụ PMF trung bình 4,61; runway 18,88 tháng; vốn trung bình 1,61 triệu USD nhưng rất lệch.
- Tương quan với `failed` (point-biserial), mạnh nhất: PMF −0,205; `monthly_burn_rate` +0,151; `total_raised_usd` +0,143; `runway_months` −0,140; `unit_economics_score` −0,123; `cofounder_conflict` +0,105; `team_completeness` −0,085. Gần 0: `founding_year`, `prior_failures`, `age_of_founder`, `n_cofounders`, `pivots`.
- Cặp tương quan cao giữa input: `total_raised_usd` – `monthly_burn_rate` 0,851.
- Tỷ lệ thất bại theo nhóm (khớp báo biểu chương 4): PMF 0–<2 80,63% so với PMF 8–10 46,66%; runway <6 tháng 77,65% so với >12 tháng 63,42%; conflict 8–10 77,63% so với 0–<2 59,19%; E-commerce 69,94% cao nhất, Agriculture 59,59% thấp nhất.

### 5.1.4. Trực quan hóa dữ liệu

Hình cần vẽ (matplotlib/seaborn, chữ tiếng Anh như báo biểu, lưu PNG vào `Reports/DataMining/`):

1. Cột phân bố nhãn `failed`.
2. Histogram/KDE theo `failed` cho PMF, runway, unit economics, conflict.
3. Boxplot `log10(total_raised_usd)` và `log10(monthly_burn_rate)` theo `failed`.
4. Heatmap ma trận tương quan các biến số.
5. Cột tỷ lệ thất bại theo `industry` và `funding_path` (trục 0–100%).
6. Tỷ lệ thất bại theo dải PMF × `premature_scaling` (đối chiếu PBI02).

Mỗi hình có một câu nhận xét kèm số; dùng "đi kèm/liên hệ", không viết "gây ra" (dữ liệu mô phỏng).

---

## 5.2. Lựa chọn thuộc tính / đặc trưng

### 5.2.1. Loại bỏ

| Cột | Lý do |
|---|---|
| `startup_id` | Định danh, không mang thông tin dự báo |
| `outcome`, `failure_reason` | Rò rỉ đáp án: xác định `failed` hoàn toàn |
| `years_to_outcome`, `survived_5y` | Chỉ biết sau kết cục; dùng sẽ cho kết quả ảo không áp dụng được lúc sàng lọc |
| Khóa thay thế (`*_key`) | Chỉ để JOIN; đã thay bằng thuộc tính của Dim |
| `macro_climate`, `market_size_score`, `competition_intensity` | Không có trong DW (5.1.1); chỉ dùng nếu nhóm ETL chọn hướng (B) |

### 5.2.2. Giữ lại: 20 đặc trưng từ DW

`industry`, `founding_year`, `funding_path`, `founder_prior_exits`, `prior_failures`, `domain_experience_years`, `technical_cofounder`, `age_of_founder`, `did_customer_validation`, `premature_scaling`, `total_raised_usd`, `monthly_burn_rate`, `runway_months`, `n_cofounders`, `pivots`, `product_market_fit_score`, `unit_economics_score`, `marketing_effectiveness`, `cofounder_conflict`, `team_completeness`.

Lý do giữ: mỗi cột là thông tin có lúc thành lập, thuộc 4 nhóm yếu tố đề tài phân tích (bối cảnh ngành/năm, founder/đội ngũ, vốn, thực thi). Cột có tương quan đơn biến gần 0 vẫn giữ ở vòng đầu vì mô hình cây có thể khai thác tương tác. Sau khi có độ quan trọng (permutation importance), báo cáo **thử bỏ các cột quan trọng ≈ 0** và so ROC-AUC để chứng minh lựa chọn.

Cặp `total_raised_usd` – `monthly_burn_rate` tương quan 0,851: giữ cả hai cho mô hình cây; với Logistic Regression ghi chú đa cộng tuyến làm hệ số khó đọc riêng lẻ.

Phép thử độ nhạy (Logistic Regression, cùng cách chia):

| Bộ đặc trưng | Nguồn | Test ROC-AUC | Balanced accuracy (`class_weight='balanced'`) |
|---|---|---:|---:|
| 20 thuộc tính DW | DW | 0,7233 | 0,6620 |
| 23 thuộc tính (thêm 3 cột bối cảnh) | CSV làm sạch | 0,7421 | 0,6785 |

### 5.2.3. Cấu trúc khai phá (mining structure)

| Thành phần | Thiết lập |
|---|---|
| Kỹ thuật | Phân loại có giám sát (supervised classification), nhị phân |
| Nguồn | `StartupSurvival_DW`, truy vấn `dw_features.sql` |
| Case / khóa | `startup_id` (một dòng mỗi startup) |
| Input | 20 đặc trưng ở 5.2.2 (2 phân loại One-Hot, 18 số) |
| Output (Predict) | `failed` ∈ {0, 1} và xác suất `P(failed = 1)` |
| Train / Test | 80% / 20% phân tầng theo `failed`, `random_state = 42` → 38.400 / 9.600 dòng |
| Chọn tham số | 5-fold Stratified CV trên tập train, scoring ROC-AUC |
| Công cụ | Python 3.13, scikit-learn 1.9 (có sẵn); LightGBM cần `pip install lightgbm` |

Tùy chọn gắn công cụ SSAS: dựng Mining Structure trên cùng truy vấn DW trong SSDT với **Microsoft Decision Trees** và **Microsoft Logistic Regression**, `HoldoutMaxPercent = 20`, xem Mining Model Viewer, Lift Chart và Classification Matrix. Phần này chỉ minh họa công cụ; kết quả chính và so sánh vẫn lấy từ Python.

---

## 5.3. Ứng dụng mô hình thuật toán

**Thiết lập chung (phân chia dữ liệu và quy trình).**

1. `train_test_split(test_size=0.2, stratify=y, random_state=42)`: tỷ lệ thất bại ở train và test đều ≈ 65,8%.
2. Tiền xử lý trong Pipeline, fit trên train.
3. Tinh chỉnh tham số bằng `GridSearchCV` + `StratifiedKFold(5)` chỉ trên train; ghi lưới và tham số tốt nhất.
4. Đánh giá **một lần** trên test; báo cả CV ROC-AUC để thấy độ ổn định.
5. Do lệch lớp, chạy thêm `class_weight='balanced'` hoặc chọn ngưỡng xác suất theo mục tiêu kinh doanh (5.4.3).

Mô hình trình bày (đủ 3, đúng danh sách gợi ý của môn): **Logistic Regression** (mốc so sánh, giải thích bằng hệ số), **Decision Tree** (luật IF–THEN), **LightGBM** (gradient boosting). Random Forest và Stacking chạy thêm cho bảng so sánh 5.4.

Mỗi mô hình viết theo **khung 4 phần**: (a) cơ sở lý thuyết, (b) quá trình xây dựng, (c) kết quả và biểu đồ (ma trận nhầm lẫn, ROC, PR), (d) độ quan trọng thuộc tính.

### 5.3.1. Mô hình 1: Logistic Regression

(a) Lý thuyết: mô hình tuyến tính trên log-odds, `P(failed=1) = σ(β₀ + Σβᵢxᵢ)`, tối ưu log-loss với regularization L2 (tham số `C`). Nhanh, xác suất hiệu chỉnh tốt, hệ số dễ giải thích; không tự học tương tác phi tuyến.

(b) Xây dựng: One-Hot + StandardScaler; lưới `C ∈ {0.01, 0.1, 1, 10}`, so sánh `class_weight ∈ {None, 'balanced'}`; `max_iter=2000`.

(c) Kết quả sơ bộ (C = 1): CV ROC-AUC 0,7310; test ROC-AUC 0,7233, PR-AUC 0,8291, Accuracy 70,27%, Precision 72,88%, Recall 87,32%, F1 79,45%. Ma trận nhầm lẫn [[1230, 2053], [801, 5516]]: ở ngưỡng 0,5 chỉ nhận đúng 37,5% startup không thất bại. Với `class_weight='balanced'` (ROC-AUC 0,7234), bảng ngưỡng:

| Ngưỡng | Precision lớp 1 | Recall lớp 1 | Recall lớp 0 | Balanced accuracy |
|---:|---:|---:|---:|---:|
| 0,4 | 75,23% | 80,29% | 49,13% | 0,6471 |
| 0,5 | 79,50% | 64,32% | 68,08% | 0,6620 |
| 0,6 | 83,50% | 45,67% | 82,64% | 0,6415 |
| 0,7 | 87,96% | 27,86% | 92,66% | 0,6026 |

(d) Thuộc tính (hệ số chuẩn hóa, dấu + là tăng rủi ro): PMF −0,486; burn rate +0,467; `funding_path = vc_series_a_plus` +0,396; runway −0,371; `industry = ecommerce` +0,315; conflict +0,264; `agriculture` −0,254; unit economics −0,241. Vẽ biểu đồ thanh hệ số, giải thích bằng odds ratio `exp(β)`.

### 5.3.2. Mô hình 2: Decision Tree

(a) Lý thuyết: chia đệ quy không gian thuộc tính theo Gini/Entropy, mỗi lá là một luật IF–THEN; kiểm soát quá khớp bằng `max_depth`, `min_samples_leaf`.

(b) Xây dựng: lưới `max_depth ∈ {3, 4, 5, 6, 8}`, `min_samples_leaf ∈ {50, 200}`; tốt nhất `max_depth = 8`, `min_samples_leaf = 200` (CV ROC-AUC 0,6824). Để trình bày luật, vẽ thêm cây `max_depth = 3` bằng `plot_tree`.

(c) Kết quả sơ bộ: test ROC-AUC 0,6747, PR-AUC 0,7945, Accuracy 67,33%, Recall 86,96%, F1 77,79%, thấp nhất trong các mô hình.

Luật từ cây độ sâu 3 (tỷ lệ thất bại trong tập train ở mỗi lá; dùng để giải thích, không phải độ chính xác mô hình):

| Luật | Startup (train) | Tỷ lệ thất bại |
|---|---:|---:|
| PMF ≤ 4,65 và burn > 243.550 USD/tháng | 2.055 | 91,8% |
| PMF > 4,65 và burn > 509.500 USD/tháng | 1.001 | 89,8% |
| PMF ≤ 4,65 và burn 103.750–243.550 | 1.616 | 82,2% |
| PMF ≤ 4,65, burn ≤ 103.750, runway ≤ 20,55 tháng | 9.075 | 75,2% |
| PMF > 4,65, burn ≤ 175.500, conflict > 5,25 | 4.881 | 63,1% |
| PMF > 4,65, burn ≤ 175.500, conflict ≤ 5,25 | 11.423 | 50,7% (nhóm rủi ro thấp nhất) |

(d) Thuộc tính (Gini importance, cây tốt nhất): PMF 0,330; burn rate 0,266; runway 0,128; conflict 0,099; unit economics 0,081; team completeness 0,039.

### 5.3.3. Mô hình 3: LightGBM (gradient boosting)

(a) Lý thuyết: boosting cộng dồn nhiều cây nông, mỗi cây học phần sai số (gradient) của tổ hợp trước; LightGBM dùng histogram, phát triển cây theo lá (leaf-wise), có regularization L1/L2 và early stopping.

(b) Xây dựng: cài `lightgbm`; lưới gợi ý `num_leaves ∈ {15, 31}`, `learning_rate ∈ {0.03, 0.05}`, `n_estimators` với early stopping, `min_child_samples ∈ {50, 200}`. Nếu không cài được, dùng `HistGradientBoostingClassifier` của scikit-learn (cùng thuật toán histogram-based boosting) và ghi rõ trong báo cáo.

(c) Kết quả sơ bộ (HistGradientBoosting, learning_rate 0,05, 400 vòng, early stopping): CV ROC-AUC 0,7223; test ROC-AUC 0,7144, PR-AUC 0,8216, Accuracy 69,80%, F1 79,27%.

(d) Thuộc tính (permutation importance, mức giảm ROC-AUC trên test): PMF 0,066; burn rate 0,037; runway 0,034; conflict 0,017; unit economics 0,013; `funding_path` 0,009; team completeness 0,008. Có thể thêm SHAP (`pip install shap`) cho biểu đồ beeswarm.

Mô hình bổ sung cho bảng so sánh: **Random Forest** (300 cây, `min_samples_leaf=5`): test ROC-AUC 0,7135; **Stacking** (LR + RF + HGB → LR): test ROC-AUC 0,7234.

---

## 5.4. Đánh giá và so sánh các mô hình

### 5.4.1. Các độ đo đánh giá

- **Ma trận nhầm lẫn** (TP, FP, TN, FN), lớp dương là `failed = 1`.
- **Accuracy**: chỉ tham khảo, vì đoán toàn "thất bại" đã được 65,8%.
- **Precision / Recall / F1** cho lớp thất bại; thêm **Recall lớp 0 (specificity)** và **Balanced accuracy** để thấy mô hình có bỏ qua startup tốt hay không.
- **ROC-AUC**: khả năng xếp hạng rủi ro, không phụ thuộc ngưỡng; **độ đo chính** để chọn mô hình.
- **PR-AUC**: bổ sung cho lớp dương chiếm đa số.
- Biểu đồ: ROC và PR của mọi mô hình trên cùng hình; ma trận nhầm lẫn từng mô hình.

### 5.4.2. So sánh kết quả (sơ bộ, 20 thuộc tính DW, test 9.600 dòng, ngưỡng 0,5)

| Mô hình | CV ROC-AUC | Test ROC-AUC | PR-AUC | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Đoán đa số (mốc) | 0,5000 | 0,5000 | 0,6580 | 65,80% | 65,80% | 100% | 79,37% |
| Logistic Regression | 0,7310 | 0,7233 | 0,8291 | 70,27% | 72,88% | 87,32% | 79,45% |
| Decision Tree | 0,6824 | 0,6747 | 0,7945 | 67,33% | 70,38% | 86,96% | 77,79% |
| Random Forest | 0,7195 | 0,7135 | 0,8200 | 69,58% | 71,10% | 90,61% | 79,68% |
| HistGradientBoosting (thay LightGBM) | 0,7223 | 0,7144 | 0,8216 | 69,80% | 72,29% | 87,75% | 79,27% |
| Stacking (LR + RF + HGB → LR) | — | 0,7234 | 0,8289 | 70,35% | 73,01% | 87,16% | 79,46% |

Nhận xét cần viết:

- Mọi mô hình vượt mốc đoán đa số (ROC-AUC 0,67–0,72 so với 0,50), nhưng mức phân tách chỉ **trung bình**: dữ liệu mô phỏng có thành phần ngẫu nhiên, và DW thiếu 3 cột bối cảnh (thêm vào chỉ tăng ≈ 0,019, mục 5.2.2).
- F1 lớp thất bại gần như bằng nhau (≈ 0,78–0,80) và không phân biệt được mô hình, vì lớp dương chiếm đa số. ROC-AUC và balanced accuracy mới cho thấy khác biệt.
- Mô hình phức tạp (RF, boosting, stacking) **không vượt** Logistic Regression: quan hệ giữa thuộc tính và rủi ro gần tuyến tính, đơn điệu.
- Ba thuộc tính đứng đầu ở cả ba mô hình là PMF, burn rate và runway, khớp chương 4 (PBI02, PBI03): kết quả khai phá và OLAP nhất quán.

### 5.4.3. Kết luận và lựa chọn mô hình (đề xuất, xác nhận lại sau khi tinh chỉnh)

- **Chọn Logistic Regression** với `class_weight='balanced'`: ROC-AUC 0,7233, ngang Stacking (0,7234, chênh 0,0001) và cao hơn các mô hình còn lại, nhanh, ổn định giữa CV và test, giải thích được bằng hệ số/odds ratio cho người ra quyết định. Stacking phức tạp hơn mà không tốt hơn.
- **Decision Tree giữ vai trò giải thích**: luật như "PMF ≤ 4,65 và burn > 243.550 USD/tháng → 91,8% thất bại" dùng làm checklist sàng lọc, không dùng làm mô hình dự báo chính.
- **Chọn ngưỡng theo mục tiêu kinh doanh** (bảng ngưỡng 5.3.1): sàng lọc rộng để không bỏ sót startup rủi ro → ngưỡng 0,4 (Recall lớp 1 80%); cân bằng → 0,5 (balanced accuracy cao nhất 0,6620); chỉ cảnh báo khi chắc chắn → 0,6–0,7 (Precision 83,5–88,0%).
- **Ứng dụng vào DSS**: chấm điểm `P(failed)` cho startup mới nạp vào DW, xếp hạng rủi ro, kết hợp báo biểu (PBI02/03) để xem nhóm PMF/runway của startup đó.
- **Giới hạn**: dữ liệu mô phỏng; liên hệ không phải nhân quả; DW thiếu 3 cột bối cảnh.

---

## Phụ lục — Việc cần làm để hoàn thiện chương

| # | Việc | Người làm | Đầu ra |
|---|---|---|---|
| 1 | Chốt hướng (A) sửa tài liệu DW cho khớp thực tế, hoặc (B) thêm `macro_climate`, `market_size_score`, `competition_intensity` vào `Fact_Startup` + SSIS rồi chạy lại ETL | Nhóm ETL/DW | Tài liệu DW khớp DB; nếu (B) thì cập nhật `dw_features.sql` |
| 2 | Chương 2 ghi rõ "nguồn và DW không có NULL; chính sách giữ NULL là quy tắc phòng hờ" | Nhóm ETL | Hai chương không mâu thuẫn |
| 3 | Cài `lightgbm` (tùy chọn `shap`, `pyodbc`); tạo notebook `Source/DataMining/chapter5.ipynb` từ `dm_baseline.py`, đọc thẳng DW | Nhóm DM | Notebook chạy lại từ đầu được |
| 4 | Vẽ 6 hình EDA (5.1.4) và hình ROC/PR/ma trận nhầm lẫn/importance | Nhóm DM | PNG trong `Reports/DataMining/` |
| 5 | Tinh chỉnh tham số LR/DT/LightGBM bằng 5-fold CV; thử bỏ thuộc tính importance ≈ 0 | Nhóm DM | Bảng tham số tốt nhất + bảng so sánh mới |
| 6 | Thay số sơ bộ bằng số chính thức; viết Word chương 5 theo đề mục | Nhóm DM | Chương 5 hoàn chỉnh |
| 7 | (Tùy chọn) Mining Structure SSAS: Decision Trees + Logistic Regression, holdout 20% | Nhóm DM | Ảnh Viewer/Lift chart |
| 8 | Đánh dấu `BÀI TOÁN DATA MINING.md` là bản cũ hoặc thay bằng nội dung chính thức | Nhóm DM | Không còn số chưa kiểm chứng |

Tái lập số sơ bộ (PowerShell, tại thư mục repo). Bước 1 xuất dữ liệu từ DW (chỉ đọc), bước 2 thêm dòng tiêu đề, bước 3 chạy mô hình:

```powershell
sqlcmd -S localhost -E -C -d StartupSurvival_DW -W -s "," -h -1 -i Source\DataMining\dw_features.sql -o dw_dm.csv
```

```powershell
@("startup_id,industry,founding_year,funding_path,founder_prior_exits,prior_failures,domain_experience_years,technical_cofounder,age_of_founder,did_customer_validation,premature_scaling,total_raised_usd,monthly_burn_rate,runway_months,n_cofounders,pivots,product_market_fit_score,unit_economics_score,marketing_effectiveness,cofounder_conflict,team_completeness,failed") + (Get-Content dw_dm.csv) | Set-Content -Encoding utf8 dw_dm_h.csv
```

```powershell
python Source\DataMining\dm_baseline.py dw_dm_h.csv dm_dw.json
```
