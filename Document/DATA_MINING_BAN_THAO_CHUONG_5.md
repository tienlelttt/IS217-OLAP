# Bản thảo Chương 5 — Quá trình khai thác dữ liệu (Data Mining)

Cập nhật 20/11/2026. Bản thảo **đã thu gọn phạm vi** cho vừa một chương của đồ án OLAP. Mọi số là **kết quả chạy thật** trên dữ liệu lấy từ `StartupSurvival_DW` bằng truy vấn chỉ đọc [`dw_features.sql`](../Source/DataMining/dw_features.sql); mô hình chạy bằng [`dm_baseline.py`](../Source/DataMining/dm_baseline.py), hình vẽ bằng [`dm_figures.py`](../Source/DataMining/dm_figures.py), `random_state=42`.

> Không đưa vào báo cáo các số trong [BÀI TOÁN DATA MINING.md](BÀI%20TOÁN%20DATA%20MINING.md) (XGBoost 85,6%, ROC-AUC 0,864…): chưa từng chạy ra.

### Phạm vi chương (ghi chú nội bộ, không đưa vào Word)

Đối chiếu 5 báo cáo đồ án các khóa trước (bỏ qua phần SSRS):

- Chương 5 thường dài **18–31 trang** (khoảng 6–10% báo cáo); hai bài dài 48 và 79 trang là do phân tích từng cột hoặc thêm bài toán phụ, không nên theo.
- Khung chung: **5.1 dữ liệu** (tiền xử lý, thống kê mô tả, trực quan hóa) → **5.2 lựa chọn thuộc tính** → (chia train/test) → **mô hình** (mỗi mô hình: lý thuyết, xây dựng, kết quả + biểu đồ) → **so sánh, kết luận**.
- Dùng **2–4 thuật toán** bằng Python (XGBoost, Random Forest, Decision Tree, LightGBM, Logistic Regression…); không bài nào dùng SSAS Data Mining.

Nên chương này giữ: **1 bài toán, 3 mô hình, 1 bảng so sánh, 12 hình**, mục tiêu khoảng 20–25 trang Word. Đã bỏ khỏi bản trước: Random Forest và Stacking, bảng thử 23 thuộc tính, bảng chọn ngưỡng 4 mức, PR-AUC/balanced accuracy trong bảng so sánh, phần SSAS tùy chọn.

---

## 5.1. Mô tả bộ dữ liệu

### 5.1.1. Tổng quan dữ liệu

**Bài toán.** Nhà đầu tư/vườn ươm cần sàng lọc sớm startup có nguy cơ thất bại cao. Mô hình dự đoán `failed` từ các đặc điểm biết được lúc thành lập (đội ngũ, vốn, thực thi). Đây là bước tiếp theo của OLAP: báo biểu chương 4 cho biết "nhóm nào thất bại nhiều", Data Mining cho biết "một startup cụ thể có rủi ro bao nhiêu".

**Nguồn: Data Warehouse.** Truy vấn JOIN `Fact_Startup` với `Dim_Industry`, `Dim_Time`, `Dim_Funding`, `Dim_Founder`, `Dim_Execution`, mỗi dòng một `startup_id`: **48.000 dòng, 20 thuộc tính + nhãn**. Đối chiếu với file nguồn đã làm sạch: 48.000/48.000 ID khớp, 0 sai khác giá trị. `Dim_Outcome` không JOIN vì chỉ chứa kết cục.

| Bảng | Cột dùng |
|---|---|
| `Fact_Startup` | `total_raised_usd`, `monthly_burn_rate`, `runway_months`, `n_cofounders`, `pivots`, `product_market_fit_score`, `unit_economics_score`, `marketing_effectiveness`, `cofounder_conflict`, `team_completeness`, **`failed` (nhãn)** |
| `Dim_Industry` / `Dim_Time` / `Dim_Funding` | `industry` (11 ngành) / `founding_year` (2008–2021) / `funding_path` (4 nhóm) |
| `Dim_Founder` | `founder_prior_exits`, `prior_failures`, `domain_experience_years`, `technical_cofounder`, `age_of_founder` |
| `Dim_Execution` | `did_customer_validation`, `premature_scaling` |

**Biến mục tiêu.** `failed` (1 = thất bại, 0 = mua lại/IPO/còn hoạt động), nhãn nhất quán với `outcome`. Không dùng `survived_5y` vì nhãn mơ hồ (7.921 startup có `survived_5y = 1` nhưng vẫn thất bại sau năm thứ 5).

### 5.1.2. Tiền xử lý dữ liệu

| Kiểm tra | Kết quả | Xử lý |
|---|---|---|
| Giá trị thiếu | 0 NULL | Không cần điền; để `SimpleImputer(median)` trong pipeline phòng lần nạp sau |
| Trùng khóa | 48.000 `startup_id` duy nhất | Giữ một dòng/startup |
| Miền giá trị | Điểm 0–10, năm 2008–2021 | Không có giá trị ngoài miền |
| Biến phân loại | `industry`, `funding_path` | One-Hot Encoding |
| Thang đo | Tiền tệ và điểm khác thang; vốn, chi tiêu lệch phải mạnh | `StandardScaler` cho Logistic Regression; mô hình cây không cần |
| Rò rỉ đáp án | `outcome`, `failure_reason`, `years_to_outcome`, `survived_5y` | Loại khỏi input (5.2) |

Mọi bước biến đổi nằm trong `Pipeline` và chỉ fit trên tập train.

### 5.1.3. Thống kê mô tả

- Nhãn lệch: `failed = 1` 65,81% (31.587), `failed = 0` 34,19% (16.413). Đoán toàn "thất bại" đã được Accuracy 65,8%, nên không chọn mô hình theo Accuracy.
- Tương quan với `failed` mạnh nhất: PMF −0,205; `monthly_burn_rate` +0,151; `total_raised_usd` +0,143; `runway_months` −0,140; `unit_economics_score` −0,123; `cofounder_conflict` +0,105.
- Vốn và chi tiêu tương quan 0,851 với nhau.
- Tỷ lệ thất bại theo nhóm (khớp báo biểu chương 4): PMF 0–<2 80,63% so với PMF 8–10 46,66%; runway <6 tháng 77,65% so với >12 tháng 63,42%.

### 5.1.4. Trực quan hóa dữ liệu

| Hình | Nội dung | Nhận xét |
|---|---|---|
| [5.1](../Reports/DataMining/H5_01_phan_bo_nhan.png) | Phân bố nhãn `failed` | 65,81% thất bại so với 34,19% |
| [5.2](../Reports/DataMining/H5_02_phan_phoi_theo_ket_cuc.png) | PMF, runway, unit economics, xung đột theo kết cục | Nhóm thất bại lệch về PMF, runway thấp và xung đột cao |
| [5.3](../Reports/DataMining/H5_03_von_va_chi_tieu.png) | Vốn huy động và chi tiêu hằng tháng (log10) | Nhóm thất bại chi tiêu và gọi vốn nhiều hơn |
| [5.4](../Reports/DataMining/H5_04_ma_tran_tuong_quan.png) | Ma trận tương quan | Vốn – chi tiêu 0,85; PMF với `failed` −0,20 |
| [5.5](../Reports/DataMining/H5_05_ty_le_theo_nganh_nguon_von.png) | Tỷ lệ thất bại theo ngành, nguồn vốn | Thương mại điện tử 69,94% cao nhất; VC Series A+ 82,84% so với tự thân 58,50% |
| [5.6](../Reports/DataMining/H5_06_pmf_va_mo_rong_som.png) | Tỷ lệ thất bại theo PMF × mở rộng sớm | PMF thấp trên 80% ở cả hai nhóm (khớp PBI02) |

Nhận xét dùng "đi kèm/liên hệ", không viết "gây ra" (dữ liệu mô phỏng).

---

## 5.2. Lựa chọn thuộc tính

**Loại bỏ:** `startup_id` (định danh); `outcome`, `failure_reason`, `years_to_outcome`, `survived_5y` (chỉ biết sau kết cục, rò rỉ đáp án); các khóa `*_key` (đã thay bằng thuộc tính Dim).

**Giữ lại 20 thuộc tính** ở bảng 5.1.1, thuộc 4 nhóm: bối cảnh (ngành, năm, nguồn vốn), founder/đội ngũ, tài chính, thực thi. Cột có tương quan đơn biến gần 0 vẫn giữ vì mô hình cây có thể khai thác tương tác. Giữ cả vốn và chi tiêu (tương quan 0,85); với Logistic Regression ghi chú hệ số hai cột này không nên đọc riêng lẻ.

---

## 5.3. Cấu trúc khai phá và phân chia tập dữ liệu

| Thành phần | Thiết lập |
|---|---|
| Kỹ thuật | Phân loại nhị phân có giám sát |
| Case / khóa | `startup_id` (một dòng mỗi startup) |
| Input | 20 thuộc tính ở 5.2 (2 phân loại One-Hot, 18 số) |
| Output | `failed` ∈ {0, 1} và xác suất `P(failed = 1)` |
| Chia Train / Test | `train_test_split(test_size=0.2, stratify=failed, random_state=42)` → train 38.400, test 9.600 |
| Chọn tham số | 5-fold Stratified CV chỉ trên train, độ đo ROC-AUC |
| Công cụ | Python 3.13, scikit-learn |

Lý do chia như vậy: chia **phân tầng** để tỷ lệ thất bại ở train và test đều ≈ 65,8% như toàn bộ dữ liệu; `random_state=42` để kết quả tái lập được; tập test chỉ dùng **một lần** ở bước đánh giá, còn chọn tham số dùng CV trên train để không "nhìn trộm" test.

---

## 5.4. Ứng dụng mô hình thuật toán

Ba mô hình, mỗi mô hình viết theo 4 phần: (a) cơ sở lý thuyết, (b) xây dựng, (c) kết quả, (d) độ quan trọng thuộc tính. Tiền xử lý và chọn tham số chỉ dùng tập train; đánh giá một lần trên test.

### 5.4.1. Logistic Regression

(a) Mô hình tuyến tính trên log-odds, `P(failed=1) = σ(β₀ + Σβᵢxᵢ)`, regularization L2. Nhanh, hệ số dễ giải thích; không tự học tương tác phi tuyến.

(b) One-Hot + StandardScaler, `C = 1`, `max_iter = 2000`.

(c) CV ROC-AUC 0,7310; test ROC-AUC 0,7233, Accuracy 70,27%, Precision 72,88%, Recall 87,32%, F1 79,45%. Ma trận nhầm lẫn [[1230, 2053], [801, 5516]]: ở ngưỡng 0,5 chỉ nhận đúng 37,5% startup không thất bại do nhãn lệch. Bật `class_weight='balanced'` thì Recall lớp 0 tăng lên 68,1%, Recall lớp 1 còn 64,3%, ROC-AUC không đổi. Đường ROC/PR ở [Hình 5.7](../Reports/DataMining/H5_07_roc_pr.png), ma trận nhầm lẫn ở [Hình 5.8](../Reports/DataMining/H5_08_ma_tran_nham_lan.png)).

(d) Hệ số chuẩn hóa (dấu + là tăng rủi ro): PMF −0,486; burn rate +0,467; `funding_path = vc_series_a_plus` +0,396; runway −0,371; `industry = ecommerce` +0,315; conflict +0,264 ([Hình 5.9](../Reports/DataMining/H5_09_he_so_logistic.png)).

### 5.4.2. Decision Tree

(a) Chia đệ quy theo Gini, mỗi lá là một luật IF–THEN; chống quá khớp bằng `max_depth`, `min_samples_leaf`.

(b) GridSearchCV với `max_depth ∈ {3, 4, 5, 6, 8}`, `min_samples_leaf ∈ {50, 200}`; tốt nhất `max_depth = 8`, `min_samples_leaf = 200` (CV ROC-AUC 0,6824). Vẽ thêm cây độ sâu 3 để đọc luật ([Hình 5.11](../Reports/DataMining/H5_11_cay_quyet_dinh.png)).

(c) Test ROC-AUC 0,6747, Accuracy 67,33%, Recall 86,96%, F1 77,79%; đường ROC/PR ở [Hình 5.7](../Reports/DataMining/H5_07_roc_pr.png). Luật tiêu biểu (tỷ lệ thất bại trong tập train):

| Luật | Startup | Tỷ lệ thất bại |
|---|---:|---:|
| PMF ≤ 4,65 và burn > 243.550 USD/tháng | 2.055 | 91,8% |
| PMF ≤ 4,65, burn ≤ 103.750, runway ≤ 20,55 tháng | 9.075 | 75,2% |
| PMF > 4,65, burn ≤ 175.500, conflict ≤ 5,25 | 11.423 | 50,7% (rủi ro thấp nhất) |

(d) Gini importance ([Hình 5.12](../Reports/DataMining/H5_12_do_quan_trong_cay.png)): PMF 0,330; burn rate 0,266; runway 0,128; conflict 0,099; unit economics 0,081.

### 5.4.3. Gradient Boosting dạng histogram (họ LightGBM)

(a) Boosting cộng dồn nhiều cây nông, mỗi cây học phần sai số của tổ hợp trước; bản histogram chia giá trị liên tục thành bin để tìm điểm chia nhanh (cùng ý tưởng LightGBM).

(b) `HistGradientBoostingClassifier`, `learning_rate = 0,05`, tối đa 400 vòng, early stopping.

(c) CV ROC-AUC 0,7223; test ROC-AUC 0,7144, Accuracy 69,80%, Precision 72,29%, Recall 87,75%, F1 79,27%; đường ROC/PR ở [Hình 5.7](../Reports/DataMining/H5_07_roc_pr.png).

(d) Permutation importance (mức giảm ROC-AUC, [Hình 5.10](../Reports/DataMining/H5_10_do_quan_trong_thuoc_tinh.png)): PMF 0,066; burn rate 0,037; runway 0,034; conflict 0,017; unit economics 0,013.

---

## 5.5. Đánh giá và so sánh các mô hình

### 5.5.1. Độ đo

Ma trận nhầm lẫn (lớp dương `failed = 1`); Accuracy (chỉ tham khảo vì nhãn lệch); Precision, Recall, F1; **ROC-AUC là độ đo chính** vì đo khả năng xếp hạng rủi ro, không phụ thuộc ngưỡng. [Hình 5.7](../Reports/DataMining/H5_07_roc_pr.png) vẽ đường ROC và Precision–Recall của ba mô hình.

### 5.5.2. So sánh kết quả (test 9.600 dòng, ngưỡng 0,5)

| Mô hình | CV ROC-AUC | Test ROC-AUC | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| Đoán đa số (mốc) | 0,5000 | 0,5000 | 65,80% | 65,80% | 100% | 79,37% |
| **Logistic Regression** | 0,7310 | **0,7233** | 70,27% | 72,88% | 87,32% | 79,45% |
| Decision Tree | 0,6824 | 0,6747 | 67,33% | 70,38% | 86,96% | 77,79% |
| Gradient Boosting (histogram) | 0,7223 | 0,7144 | 69,80% | 72,29% | 87,75% | 79,27% |

- Cả ba vượt mốc đoán đa số; ROC-AUC 0,67–0,72 là mức **khá**, do dữ liệu mô phỏng có thành phần ngẫu nhiên.
- F1 gần như bằng nhau vì lớp thất bại chiếm đa số; ROC-AUC mới phân biệt được mô hình.
- Mô hình phức tạp hơn (boosting) không vượt Logistic Regression: quan hệ giữa thuộc tính và rủi ro gần tuyến tính.
- Cả ba mô hình đều xếp PMF, burn rate, runway đứng đầu, khớp báo biểu PBI02/PBI03 ở chương 4.

### 5.5.3. Kết luận

- **Chọn Logistic Regression**: ROC-AUC cao nhất (0,7233), ổn định giữa CV và test, giải thích được bằng hệ số. Khi dùng để sàng lọc, bật `class_weight='balanced'` để không bỏ qua startup tốt.
- **Decision Tree dùng để giải thích**: các luật như "PMF ≤ 4,65 và burn > 243.550 USD/tháng → 91,8% thất bại" làm checklist cho người thẩm định.
- **Ứng dụng**: chấm điểm `P(failed)` cho startup mới nạp vào DW, xếp hạng rủi ro, xem kèm báo biểu PBI02/PBI03.
- **Giới hạn**: dữ liệu mô phỏng; kết quả là liên hệ, không phải nhân quả; DW chưa có 3 biến bối cảnh vĩ mô.

---

## Nội dung dùng cho Chương 6, mục 6.4 (Hướng phát triển)

Mô hình hiện tại dùng 20 biến nội tại của startup từ Data Warehouse và đạt ROC-AUC 0,72. Ba biến bối cảnh vĩ mô (`macro_climate`, `market_size_score`, `competition_intensity`) có trong file nguồn nhưng chưa được nạp vào `Fact_Startup`; thử nhanh trên file nguồn cho thấy thêm ba biến này tăng ROC-AUC khoảng 0,02. Mở rộng ETL để nạp các biến này là hướng phát triển chính.

---

## Phụ lục — Việc còn lại

| # | Việc | Đầu ra |
|---|---|---|
| 1 | Viết Chương 5 trong Word theo đề mục trên, bỏ đoạn đầu file, mục "Phạm vi chương" và phụ lục này | Chương 5 khoảng 20–25 trang |
| 2 | Đưa đoạn hướng phát triển vào Chương 6, mục 6.4 | Chương 6 |
| 3 | Đánh dấu `BÀI TOÁN DATA MINING.md` là bản cũ | Không còn số chưa kiểm chứng |

Tái lập số liệu (PowerShell, tại thư mục repo): xuất dữ liệu từ DW (chỉ đọc), thêm dòng tiêu đề, chạy mô hình, vẽ hình (script dừng nếu ROC-AUC lệch số đã chốt):

```powershell
sqlcmd -S localhost -E -C -d StartupSurvival_DW -W -s "," -h -1 -i Source\DataMining\dw_features.sql -o dw_dm.csv
```

```powershell
@("startup_id,industry,founding_year,funding_path,founder_prior_exits,prior_failures,domain_experience_years,technical_cofounder,age_of_founder,did_customer_validation,premature_scaling,total_raised_usd,monthly_burn_rate,runway_months,n_cofounders,pivots,product_market_fit_score,unit_economics_score,marketing_effectiveness,cofounder_conflict,team_completeness,failed") + (Get-Content dw_dm.csv) | Set-Content -Encoding utf8 dw_dm_h.csv
```

```powershell
python Source\DataMining\dm_baseline.py dw_dm_h.csv dm_dw.json
```

```powershell
python Source\DataMining\dm_figures.py dw_dm_h.csv Reports\DataMining
```
