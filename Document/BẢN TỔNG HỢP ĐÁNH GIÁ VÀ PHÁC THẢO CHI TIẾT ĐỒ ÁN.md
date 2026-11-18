# 📊 BẢN TỔNG HỢP ĐÁNH GIÁ VÀ PHÁC THẢO CHI TIẾT ĐỒ ÁN

**Đề tài:** *"Xây dựng kho dữ liệu và hệ thống OLAP phân tích khả năng sống sót của Startup"*  
**Môn học:** Kho dữ liệu và OLAP (IS217)

---

## 1. ĐÁNH GIÁ DATASET & QUÁ TRÌNH TÍCH HỢP DỮ LIỆU (SSIS PROCESS)

* **Tiêu chí chọn lựa dữ liệu nguồn (Choosing data for DW):** Dataset chứa 30 thuộc tính bao trùm 4 trụ cột ảnh hưởng đến sự sống còn của Startup: *Hoàn cảnh/Thị trường* (`macro_climate`, `market_size_score`, `competition_intensity`), *Đội ngũ Sáng lập* (`founder_prior_exits`, `domain_experience_years`, `cofounder_conflict`), *Tài chính* (`funding_path`, `total_raised_usd`, `monthly_burn_rate`, `runway_months`), và *Vận hành/Thực thi* (`product_market_fit_score`, `unit_economics_score`, `pivots`, `failure_reason`, `outcome`).
* **Tính biến đổi theo thời gian (Time-Variant):** Chứa thuộc tính `founding_year` (2008–2021) và `years_to_outcome`, đáp ứng điều kiện dựng **Chiều Thời gian (`Dim_Time`)** phục vụ phân tích xu hướng lịch sử.
* **Chiến lược xử lý dữ liệu khuyết (NULL Handling Strategy):**
  * **Đối với các Độ đo tài chính/định lượng (Measures):** Bảo toàn trạng thái `NULL` trong quá trình ETL (SSIS). Không điền bằng `0` hay số trung bình nhân tạo để tránh làm méo mó các chỉ số báo cáo OLAP (`SUM`, `AVG`). Khâu điền khuyết (Imputation) sẽ được thực hiện riêng trong pipeline Data Mining.
  * **Đối với các thuộc tính phân loại (Dimensions):** Ánh xạ giá trị khuyết/rỗng trong SSIS thành khóa mặc định **`SK = -1` (`Unknown / Not Applicable`)** để đảm bảo tính toàn vẹn tham chiếu mà không gây đứt luồng ETL.
* **Quy chuẩn kỹ thuật ETL trên SSIS:**
  * **Cấu hình Connection:** Đảm bảo **Flat File Connection Manager** đồng bộ sang **Code Page 65001 (UTF-8)**.
  * **Ép kiểu chuỗi:** Dùng **Data Conversion** chuyển đổi kiểu dữ liệu sang `DT_WSTR` (Unicode) với độ dài dư dả (ví dụ `NVARCHAR(100)` cho `industry`, `failure_reason`) để loại bỏ triệt me lỗi *"Text was truncated"*.
  * **Thao tác dữ liệu:** Dùng **Derived Column** tính `outcome_year = founding_year + years_to_outcome`, **Conditional Split** phân tách nhóm startup đóng cửa vs hoạt động, và **Lookup Join** để cấp phát/ánh xạ Surrogate Keys (`INT` tự tăng).

---

## 2. QUÁ TRÌNH PHÂN TÍCH DỮ LIỆU ĐA CHIỀU (SSAS PROCESS)

### A. Lược đồ Khối (Star Schema Design)
Sử dụng **Lược đồ Hình sao (Star Schema)** thuần túy với trung tâm là `Fact_Startup` kết nối trực tiếp với 6 bảng chiều (`Dim_Time`, `Dim_Industry`, `Dim_Funding`, `Dim_Founder`, `Dim_Execution`, `Dim_Outcome`). Giữ cấu trúc 1-hop join để tối ưu hiệu năng truy vấn và giúp người dùng kéo thả mượt mà trên SSAS Cube, Power BI và Excel.

#### 1. Bảng Sự kiện Trung tâm: `Fact_Startup`
* **Khóa liên kết & Khóa thoái hóa:** `startup_id` (`VARCHAR(50)`, Degenerate Key), `time_key`, `industry_key`, `funding_key`, `founder_key`, `execution_key`, `outcome_key` (6 Khóa ngoại `INT`).
* **Measures (12 Độ đo):** `total_raised_usd`, `monthly_burn_rate`, `runway_months`, `n_cofounders`, `pivots`, `years_to_outcome`, `product_market_fit_score`, `unit_economics_score`, `marketing_effectiveness`, `cofounder_conflict`, `team_completeness`.
* **Additive Count Flags (2 Độ đo đếm):** `failed`, `survived_5y` (Dùng để tính toán các công thức % Tỷ lệ sống sót / % Tỷ lệ thất bại).  
  *(Cột `weekly_hours` dư thừa đã được loại bỏ để tối ưu bộ nhớ).*

#### 2. Chi tiết 6 Bảng Chiều (Dimension Tables)
* **`Dim_Time`**: `time_key` (PK), `founding_year`, `outcome_year`.
* **`Dim_Industry`**: `industry_key` (PK), `industry`.
* **`Dim_Funding`**: `funding_key` (PK), `funding_path` (`bootstrapped`, `angel`, `vc_seed`, `vc_series_a_plus`).
* **`Dim_Founder`**: `founder_key` (PK), `founder_prior_exits`, `prior_failures`, `domain_experience_years`, `technical_cofounder`, `age_of_founder`.
* **`Dim_Execution`**: `execution_key` (PK), `did_customer_validation`, `premature_scaling`.
* **`Dim_Outcome`**: `outcome_key` (PK), `outcome` (`failed`, `still_operating`, `acquired`, `ipo`), `failure_reason`.

---

### B. 15 Câu truy vấn Thao tác Thủ công trên SSAS (Manual OLAP)

| Mã | Kịch bản nghiệp vụ chuẩn | Tham chiếu |
|---|---|---|
| Q1 | So sánh Quy mô Gọi vốn và Burn Rate theo phân cấp Sector → Industry | Bản thảo SSAS, Mục 3.10.1.1 |
| Q2 | Đo lường Tỷ lệ Sinh tồn Vượt mốc 5 năm theo Lộ trình Gọi vốn | Bản thảo SSAS, Mục 3.10.2.1 |
| Q3 | So sánh Burn Rate và Runway của nhóm premature_scaling = 1 theo Funding Path (Slice) | Bản thảo SSAS, Mục 3.10.3.1 |
| Q4 | Phân tích Ma trận Tích Cartesian giữa Lĩnh vực Hoạt động và Cấu trúc Nguồn vốn | Bản thảo SSAS, Mục 3.10.4.1 |
| Q5 | Xếp hạng Top 3 Lĩnh vực Kinh doanh Thu hút Dòng vốn Đầu tư Lớn nhất Thị trường | Bản thảo SSAS, Mục 3.10.5.1 |
| Q6 | Tỷ trọng vốn của từng ngành trong Khối ngành trực thuộc (Industry Breakdown) | Bản thảo SSAS, Mục 3.10.6.1 |
| Q7 | Đặc điểm Founder theo Technical Cofounder × Prior Exits | Bản thảo SSAS, Mục 3.10.7.1 |
| Q8 | Drilldown nhánh Survived trong phân cấp Outcome Breakdown (DrilldownMember) | Bản thảo SSAS, Mục 3.10.8.1 |
| Q9 | Xếp hạng nguyên nhân thất bại theo tỷ trọng trong nhóm Failed | Bản thảo SSAS, Mục 3.10.9.1 |
| Q10 | Định vị Lát cắt Phân tích Chuyên sâu (Slice) Chi phí và Runway riêng cho Ngành tech_saas | Bản thảo SSAS, Mục 3.10.10.1 |
| Q11 | Ma trận Did Customer Validation × Premature Scaling | Bản thảo SSAS, Mục 3.10.11.1 |
| Q12 | Vốn huy động lũy kế theo cohort năm thành lập | Bản thảo SSAS, Mục 3.10.12.1 |
| Q13 | Top 3/Bottom 3 tăng trưởng số startup theo năm hợp lệ | Bản thảo SSAS, Mục 3.10.13.1 |
| Q14 | Drilldown Founding Period xuống Founding Year (Founding Cohorts) | Bản thảo SSAS, Mục 3.10.14.1 |
| Q15 | Top 5 ngành có Runway bình quân dưới ngưỡng phân tích, xếp theo Burn Rate (FILTER, ORDER, HEAD) | Bản thảo SSAS, Mục 3.10.15.1 |

### C. 15 Câu truy vấn Ngôn ngữ MDX Nâng cao

| Mã | Kịch bản nghiệp vụ chuẩn | Mã MDX / Tham chiếu |
|---|---|---|
| Q1 | So sánh Quy mô Gọi vốn và Burn Rate theo phân cấp Sector → Industry | `MDXQuery1.mdx` / Mục 3.10.1.3 |
| Q2 | Đo lường Tỷ lệ Sinh tồn Vượt mốc 5 năm theo Lộ trình Gọi vốn | `MDXQuery2.mdx` / Mục 3.10.2.3 |
| Q3 | So sánh Burn Rate và Runway của nhóm premature_scaling = 1 theo Funding Path (Slice) | `MDXQuery3.mdx` / Mục 3.10.3.3 |
| Q4 | Phân tích Ma trận Tích Cartesian giữa Lĩnh vực Hoạt động và Cấu trúc Nguồn vốn | `MDXQuery4.mdx` / Mục 3.10.4.3 |
| Q5 | Xếp hạng Top 3 Lĩnh vực Kinh doanh Thu hút Dòng vốn Đầu tư Lớn nhất Thị trường | `MDXQuery5.mdx` / Mục 3.10.5.3 |
| Q6 | Tỷ trọng vốn của từng ngành trong Khối ngành trực thuộc (Industry Breakdown) | `MDXQuery6.mdx` / Mục 3.10.6.3 |
| Q7 | Đặc điểm Founder theo Technical Cofounder × Prior Exits | `MDXQuery7.mdx` / Mục 3.10.7.2 |
| Q8 | Drilldown nhánh Survived trong phân cấp Outcome Breakdown (DrilldownMember) | `MDXQuery8.mdx` / Mục 3.10.8.3 |
| Q9 | Xếp hạng nguyên nhân thất bại theo tỷ trọng trong nhóm Failed | `MDXQuery9.mdx` / Mục 3.10.9.3 |
| Q10 | Định vị Lát cắt Phân tích Chuyên sâu (Slice) Chi phí và Runway riêng cho Ngành tech_saas | `MDXQuery10.mdx` / Mục 3.10.10.3 |
| Q11 | Ma trận Did Customer Validation × Premature Scaling | `MDXQuery11.mdx` / Mục 3.10.11.2 |
| Q12 | Vốn huy động lũy kế theo cohort năm thành lập | `MDXQuery12.mdx` / Mục 3.10.12.2 |
| Q13 | Top 3/Bottom 3 tăng trưởng số startup theo năm hợp lệ | `MDXQuery13.mdx` / Mục 3.10.13.2 |
| Q14 | Drilldown Founding Period xuống Founding Year (Founding Cohorts) | `MDXQuery14.mdx` / Mục 3.10.14.3 |
| Q15 | Top 5 ngành có Runway bình quân dưới ngưỡng phân tích, xếp theo Burn Rate (FILTER, ORDER, HEAD) | `MDXQuery15.mdx` / Mục 3.10.15.3 |

### D. 5 Câu truy vấn Excel PivotTable kết nối SSAS

5 ví dụ Excel đầu tiên của cùng bộ nghiệp vụ Q1–Q5; hướng dẫn đầy đủ cho Q1–Q15 nằm trong Mục 3.10 của bản thảo SSAS.

| Mã | Kịch bản nghiệp vụ chuẩn | Tham chiếu |
|---|---|---|
| Q1 | So sánh Quy mô Gọi vốn và Burn Rate theo phân cấp Sector → Industry | Bản thảo SSAS, Mục 3.10.1.2 |
| Q2 | Đo lường Tỷ lệ Sinh tồn Vượt mốc 5 năm theo Lộ trình Gọi vốn | Bản thảo SSAS, Mục 3.10.2.2 |
| Q3 | So sánh Burn Rate và Runway của nhóm premature_scaling = 1 theo Funding Path (Slice) | Bản thảo SSAS, Mục 3.10.3.2 |
| Q4 | Phân tích Ma trận Tích Cartesian giữa Lĩnh vực Hoạt động và Cấu trúc Nguồn vốn | Bản thảo SSAS, Mục 3.10.4.2 |
| Q5 | Xếp hạng Top 3 Lĩnh vực Kinh doanh Thu hút Dòng vốn Đầu tư Lớn nhất Thị trường | Bản thảo SSAS, Mục 3.10.5.2 |

## 3. BÁO BIỂU VÀ TRỰC QUAN HÓA (REPORTING)

Xây dựng mạch kể chuyện dữ liệu (**Data Storytelling**) qua **3 tầng trải nghiệm**:

Phương án đã triển khai thay cho phác thảo ban đầu; đặc tả chính thức ở `Document/BAO_BIEU.md`. Báo biểu không dùng `survived_5y` làm KPI sống đủ 5 năm và không dùng burn rate.

### A. 3 Báo cáo trên Power BI
1. **PBI01 — Startup capital and outcomes:** KPI số startup, tổng/median vốn, số và tỷ lệ thất bại; tỷ lệ thất bại theo nguồn vốn, tỷ trọng startup và vốn, heatmap ngành × nguồn vốn, Matrix Grouping and Totals Sector → Industry → Funding.
2. **PBI02 — Product–market fit and execution:** Tỷ lệ thất bại theo dải PMF, theo premature scaling và customer validation; drill-through Segment details theo PMF band.
3. **PBI03 — Initial runway and unit economics:** Tỷ lệ thất bại theo runway ban đầu (<6, 6–12, >12 tháng) và dải unit economics; heatmap 15 ô; drill-through Segment details theo runway band.

### B. 3 Báo cáo trên Looker Studio
1. **LS01 — Industry outcomes and recorded failure reasons:** Tỷ lệ thất bại theo ngành, Pareto 8 lý do thất bại, cơ cấu lý do trong từng ngành.
2. **LS02 — Founder experience and outcomes:** Tỷ lệ thất bại theo hồ sơ khởi nghiệp (`founder_prior_exits`) và số năm kinh nghiệm ngành; pivot 3 × 3.
3. **LS03 — Team conflict and completeness:** Tỷ lệ thất bại theo mức xung đột đồng sáng lập và mức hoàn thiện đội ngũ; pivot 5 × 5.

---

## 4. KHAI PHÁ DỮ LIỆU (DATA MINING)

* **Bài toán:** Dự đoán khả năng Thất bại / Sống sót của Startup (**Classification Problem**).
* **Biến mục tiêu (Target):** Biến nhị phân `failed` (1: Thất bại, 0: Sống sót) / `survived_5y` hoặc biến đa lớp `outcome`.
* **Chiến thuật Mô hình đôi (Ensemble Strategy):**
  * **Decision Tree Classifier:** Trích xuất các bộ luật kinh doanh `IF...THEN...` trực quan phục vụ giải thích góc nhìn nghiệp vụ cho Hội đồng chấm thi (ví dụ: *Nếu product_market_fit_score < 4.5 VÀ runway_months < 6 tháng → Xác suất thất bại 85%*).
  * **Random Forest / XGBoost / Logistic Regression:** Gánh vác hiệu năng mô hình, tối ưu các chỉ số `Accuracy`, `F1-Score`, `ROC-AUC` và đánh giá độ quan trọng thuộc tính (Feature Importance).

---

## 5. RÀ SOÁT VÀ ĐÁNH GIÁ CUỐI CÙNG (FINAL SCHEMA AUDIT)

| Tiêu chí | Trạng thái | Đánh giá thực tế |
| :--- | :---: | :--- |
| **Tính đáp ứng đề tài** | **100%** | Bao phủ đầy đủ 4 chân kiềng: Thời gian/Thị trường, Nguồn vốn, Con người, Thực thi và đo lường bằng Kết quả. |
| **Bảng Fact gọn nhẹ** | **Tối ưu** | Chứa 1 Khóa thoái hóa `VARCHAR(50)`, 6 Khóa ngoại `INT` và 11 Độ đo `Measures` + 2 Cờ đếm. Cột không dùng (`weekly_hours`) đã loại bỏ. |
| **Bao phủ 35 Queries & 6 Reports** | **100%** | Toàn bộ các thuộc tính dùng trong 35 queries và 6 reports đều hiện diện chính xác trong Lược đồ Hình sao. |
| **Tính toàn vẹn cho Data Mining** | **100%** | Giữ nguyên trạng thái `NULL` cho Measures trong DW, phục vụ khâu Imputation linh hoạt trong pipeline ML. |
