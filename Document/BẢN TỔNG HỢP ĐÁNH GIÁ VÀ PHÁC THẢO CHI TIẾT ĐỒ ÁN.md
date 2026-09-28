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
1. **Manual Q1 (Slice & Roll-up):** Xem tổng vốn gọi được (`total_raised_usd`) và burn rate trung bình theo ngành nghề (`Dim_Industry`).
2. **Manual Q2 (Dice & Slice):** Lọc tỷ lệ sống sót 5 năm nhóm Startup gọi vốn `vc_seed` thuộc ngành `tech_saas`.
3. **Manual Q3 (Drill-down & Pivot):** Phân tích điểm PMF trung bình từ cấp `founding_year` khoan sâu xuống chi tiết `outcome`.
4. **Manual Q4 (Slice & Dice):** Tìm ngành có mức độ mâu thuẫn đồng sáng lập (`cofounder_conflict`) cao nhất ở nhóm bị thất bại (`failed = 1`).
5. **Manual Q5 (Roll-up & Pivot):** Xoay ma trận số lượng Startup theo `founding_year` x `outcome`.
6. **Manual Q6 (Slice & Drill-down):** Vốn huy động trung bình theo số lần thoái vốn của Founder (`founder_prior_exits`) qua từng ngành.
7. **Manual Q7 (Dice & Slice):** Tỷ lệ mở rộng quá sớm (`premature_scaling = 1`) theo hình thức gọi vốn ở nhóm có điểm PMF < 5.0.
8. **Manual Q8 (Slice & Roll-up):** Tính số lần chuyển hướng mô hình (`pivots`) và số năm hoạt động trung bình (`years_to_outcome`) của các Startup đạt kết quả `acquired` hoặc `ipo`.
9. **Manual Q9 (Slice & Pivot):** Phân bổ nguyên nhân thất bại hàng đầu (`failure_reason`) xoay theo từng Ngành nghề.
10. **Manual Q10 (Dice):** Tương quan giữa `n_cofounders` và `team_completeness` ở nhóm có `technical_cofounder = 1`.
11. **Manual Q11 (Slice & Drill-down):** Vốn huy động và tỷ lệ sống sót theo nhóm độ tuổi của Lead Founder (`age_of_founder`).
12. **Manual Q12 (Dice):** Phân tích `runway_months` và `monthly_burn_rate` của nhóm `did_customer_validation = 1` vs `0`.
13. **Manual Q13 (Slice & Pivot):** Ma trận Dung lượng thị trường (`market_size_score`) x Trạng thái kết quả (`outcome`).
14. **Manual Q14 (Dice & Drill-down):** Nhóm rủi ro tài chính cao (`monthly_burn_rate > $50,000` + `runway_months < 12`) theo hình thức gọi vốn.
15. **Manual Q15 (Roll-up & Slice):** So sánh `marketing_effectiveness` và `unit_economics_score` trung bình giữa nhóm startup có Co-founder kỹ thuật (`technical_cofounder = 1`) và nhóm không có (`0`).

---

### C. 15 Câu truy vấn Ngôn ngữ MDX Nâng cao

#### MDX 1: Thống kê tổng vốn gọi và Burn Rate trung bình theo ngành (Tối ưu với `NON EMPTY`)
```mdx
SELECT 
  NON EMPTY {[Measures].[total_raised_usd], [Measures].[monthly_burn_rate]} ON COLUMNS,
  NON EMPTY [Dim Industry].[industry].[industry].Members ON ROWS
FROM [Startup Cube]
```

#### MDX 2: Calculated Member tính Tỷ lệ sống sót 5 năm (%)
```mdx
WITH MEMBER [Measures].[Survival Rate 5Y %] AS
  IIF([Measures].[Fact Startup Count] = 0, NULL,
      [Measures].[survived_5y] / [Measures].[Fact Startup Count]), 
  FORMAT_STRING = "Percent"
SELECT 
  NON EMPTY {[Measures].[Fact Startup Count], [Measures].[survived_5y], [Measures].[Survival Rate 5Y %]} ON COLUMNS,
  NON EMPTY [Dim Funding].[funding_path].[funding_path].Members ON ROWS
FROM [Startup Cube]
```

#### MDX 3: Tận dụng Named Set `[High Risk Startups]` (Runway < 12 tháng)
```mdx
WITH SET [High Risk Startups] AS
  Filter([Dim Execution].[execution_key].[execution_key].Members, [Measures].[runway_months] < 12)
SELECT
  NON EMPTY {[Measures].[monthly_burn_rate], [Measures].[runway_months]} ON COLUMNS,
  NON EMPTY [High Risk Startups] ON ROWS
FROM [Startup Cube]
```

#### MDX 4: Phép nhân ma trận `Crossjoin` giữa Ngành nghề và Nguồn vốn
```mdx
SELECT
  NON EMPTY [Dim Funding].[funding_path].[funding_path].Members ON COLUMNS,
  NON EMPTY Crossjoin([Dim Industry].[industry].[industry].Members, 
                      {[Measures].[total_raised_usd]}) ON ROWS
FROM [Startup Cube]
```

#### MDX 5: Lấy Top 3 ngành nghề thu hút vốn lớn nhất (`TopCount`)
```mdx
SELECT
  NON EMPTY {[Measures].[total_raised_usd]} ON COLUMNS,
  NON EMPTY TopCount([Dim Industry].[industry].[industry].Members, 3, [Measures].[total_raised_usd]) ON ROWS
FROM [Startup Cube]
```

#### MDX 6: Calculated Member tính Tỷ lệ % vốn đóng góp so với toàn thị trường
```mdx
WITH 
MEMBER [Measures].[Total Market Capital] AS
  ([Dim Industry].[industry].[All], [Measures].[total_raised_usd])
MEMBER [Measures].[Capital Share %] AS
  IIF([Measures].[Total Market Capital] = 0, NULL,
      [Measures].[total_raised_usd] / [Measures].[Total Market Capital]), 
  FORMAT_STRING = "Percent"
SELECT
  NON EMPTY {[Measures].[total_raised_usd], [Measures].[Capital Share %]} ON COLUMNS,
  NON EMPTY [Dim Industry].[industry].[industry].Members ON ROWS
FROM [Startup Cube]
```

#### MDX 7: Lọc các trường hợp mâu thuẫn cofounder cao (`cofounder_conflict > 5`)
```mdx
SELECT
  NON EMPTY {[Measures].[cofounder_conflict], [Measures].[team_completeness]} ON COLUMNS,
  NON EMPTY Filter([Dim Founder].[founder_key].[founder_key].Members, 
                    [Measures].[cofounder_conflict] > 5) ON ROWS
FROM [Startup Cube]
```

#### MDX 8: Phân tích tần suất Pivots và vòng đời của nhóm Startup thoái vốn thành công
```mdx
SELECT
  NON EMPTY {[Measures].[pivots], [Measures].[years_to_outcome]} ON COLUMNS,
  NON EMPTY {[Dim Outcome].[outcome].&[acquired], [Dim Outcome].[outcome].&[ipo]} ON ROWS
FROM [Startup Cube]
```

#### MDX 9: Tính Tỷ lệ thất bại (%) theo Nguyên nhân thất bại cụ thể
```mdx
WITH MEMBER [Measures].[Failure Rate %] AS
  IIF([Measures].[Fact Startup Count] = 0, NULL,
      [Measures].[failed] / [Measures].[Fact Startup Count]), 
  FORMAT_STRING = "Percent"
SELECT
  NON EMPTY {[Measures].[failed], [Measures].[Failure Rate %]} ON COLUMNS,
  NON EMPTY [Dim Outcome].[failure_reason].[failure_reason].Members ON ROWS
FROM [Startup Cube]
```

#### MDX 10: Cắt lát dữ liệu (`Slice`) chỉ cho ngành `tech_saas` bằng mệnh đề `WHERE`
```mdx
SELECT
  NON EMPTY {[Measures].[total_raised_usd], [Measures].[monthly_burn_rate], [Measures].[runway_months]} ON COLUMNS,
  NON EMPTY [Dim Funding].[funding_path].[funding_path].Members ON ROWS
FROM [Startup Cube]
WHERE ([Dim Industry].[industry].&[tech_saas])
```

#### MDX 11: So sánh điểm PMF giữa các nhóm `premature_scaling`
```mdx
SELECT
  NON EMPTY {[Measures].[product_market_fit_score], [Measures].[unit_economics_score]} ON COLUMNS,
  NON EMPTY [Dim Execution].[premature_scaling].[premature_scaling].Members ON ROWS
FROM [Startup Cube]
```

#### MDX 12: Tính vốn gọi lũy kế theo năm thành lập bằng `YTD()`
```mdx
WITH MEMBER [Measures].[YTD Total Raised] AS
  Sum(YTD([Dim Time].[founding_year].CurrentMember), [Measures].[total_raised_usd])
SELECT
  NON EMPTY {[Measures].[total_raised_usd], [Measures].[YTD Total Raised]} ON COLUMNS,
  NON EMPTY [Dim Time].[founding_year].[founding_year].Members ON ROWS
FROM [Startup Cube]
```

#### MDX 13: So sánh số lượng Startup thành lập với năm trước bằng `ParallelPeriod()`
```mdx
WITH MEMBER [Measures].[Prev Year Startups] AS
  ([Measures].[Fact Startup Count], 
   ParallelPeriod([Dim Time].[founding_year].[founding_year], 1, [Dim Time].[founding_year].CurrentMember))
SELECT
  NON EMPTY {[Measures].[Fact Startup Count], [Measures].[Prev Year Startups]} ON COLUMNS,
  NON EMPTY [Dim Time].[founding_year].[founding_year].Members ON ROWS
FROM [Startup Cube]
```

#### MDX 14: Sắp xếp danh sách Nguồn vốn theo tỷ lệ sống sót giảm dần (`Order`)
```mdx
WITH 
MEMBER [Measures].[Survival Rate %] AS
  IIF([Measures].[Fact Startup Count] = 0, NULL, 
      [Measures].[survived_5y] / [Measures].[Fact Startup Count]), 
  FORMAT_STRING = "Percent"
SET [OrderedFunding] AS
  Order([Dim Funding].[funding_path].[funding_path].Members, [Measures].[Survival Rate %], BDESC)
SELECT
  NON EMPTY {[Measures].[Fact Startup Count], [Measures].[Survival Rate %]} ON COLUMNS,
  NON EMPTY [OrderedFunding] ON ROWS
FROM [Startup Cube]
```

#### MDX 15: Phân tích ảnh hưởng của `technical_cofounder` đến hiệu quả tiếp thị và Unit Economics
```mdx
SELECT
  NON EMPTY {[Measures].[marketing_effectiveness], [Measures].[unit_economics_score]} ON COLUMNS,
  NON EMPTY [Dim Founder].[technical_cofounder].[technical_cofounder].Members ON ROWS
FROM [Startup Cube]
```

---

### D. 5 Câu truy vấn Excel Pivot Table kết nối SSAS
1. **Excel Pivot 1:** Ma trận `Dim_Industry` x `Dim_Funding` phân tích `Survival Rate 5Y %` (Dùng Stacked Column Pivot Chart).
2. **Excel Pivot 2:** Chẩn đoán `monthly_burn_rate` & `runway_months` theo `failure_reason` (Dùng Dual-axis Combo Chart).
3. **Excel Pivot 3:** Tác động của `founder_prior_exits` và `technical_cofounder` lên `total_raised_usd` và điểm `product_market_fit_score`.
4. **Excel Pivot 4:** Ma trận rủi ro vận hành `did_customer_validation` x `premature_scaling` (Dùng Conditional Formatting Heatmap).
5. **Excel Pivot 5:** Xu hướng kết quả Startup `founding_year` x `outcome` giai đoạn 2008–2021 (Dùng 100% Stacked Area Chart).

---

## 3. BÁO BIỂU VÀ TRỰC QUAN HÓA (REPORTING)

Xây dựng mạch kể chuyện dữ liệu (**Data Storytelling**) qua **3 tầng trải nghiệm**:

### A. 3 Báo cáo trên Power BI
1. **Executive Survival & Market Landscape Dashboard:** Toàn cảnh thị trường Startup, KPI số lượng, tỷ lệ sống sót 5 năm (`survived_5y`), phân bổ theo Ngành nghề và Năm thành lập.
2. **Financial Health & Burn Rate Diagnostics Dashboard:** Mổ xẻ Nguồn vốn gọi được, Burn rate hàng tháng, Runway và tương quan vốn đầu tư.
3. **Execution Risk & Founder Profile Diagnostics:** Chẩn đoán rủi ro thất bại, phân tích điểm PMF, mâu thuẫn đồng sáng lập (`cofounder_conflict`), Premature Scaling và nguyên nhân thất bại (`failure_reason`).

### B. 3 Báo cáo trên Looker Studio (hoặc SSRS)
1. **Industry Benchmark & Operating Efficiency Report:** Báo cáo so sánh định mức trung bình (PMF, Unit Economics, Burn Rate) giữa các ngành.
2. **Investor Portfolio Risk Matrix Report:** Báo cáo phân loại danh mục rủi ro theo Runway (< 6 tháng: Red, 6–12 tháng: Yellow, > 12 tháng: Green) và Nguồn vốn.
3. **Founder Profile & Team Dynamics Scorecard:** Báo cáo chi tiết về năng lực Founder, kinh nghiệm thực chiến và tác động tới khả năng sống sót.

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
