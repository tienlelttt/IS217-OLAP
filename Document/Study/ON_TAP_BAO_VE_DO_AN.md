# Ôn tập bảo vệ đồ án IS217 – Phân tích khả năng sống sót của startup

Tài liệu dành cho người bắt đầu từ số 0: đọc từ đầu đến cuối để hiểu **làm gì, làm thế nào, vì sao làm vậy, kết quả ra sao**, và **tự viết được câu MDX khi giảng viên ra đề tại chỗ**. Đã đối chiếu mã nguồn repo `main` ngày 28/11/2026; các số kết quả bên dưới thuộc lần kiểm chứng được ghi ở từng phần, không phải kết quả chạy lại ngày cập nhật tài liệu.

- Mọi tên bảng, tên cột, tên chiều, tên độ đo trong tài liệu được lấy trực tiếp từ project (`Database/DDL_Create_Tables.sql`, `Source/SSIS_Startup_ETL/.../Package.dtsx`, `Source/SSAS_Startup_Cube/.../*.dim`, `Startup Cube.cube`).
- **Mọi câu MDX và kết quả trong tài liệu đã được chạy thật** trên Cube `StartupSurvival_SSAS` tại máy (localhost) ngày 21/11/2026. Số trong bảng kết quả là số Cube trả về.
- Báo cáo Word tương ứng: `Reports/IS217.R11_24521769_24521776.docx`.

**Cách đọc nhanh nếu chỉ có 1 giờ:** mục 1 → mục 6 (tra cứu tên Cube) → mục 7 (MDX căn bản) → mục 10 (quy trình làm đề MDX tại chỗ) → mục 13 (câu hỏi phản biện).

**Nếu chưa biết gì về môn:** đọc mục 16 (từ điển thuật ngữ) trước, sau đó đi theo ví dụ từ đầu đến cuối ở mục 17; dùng mục 18 để tập nói và tự kiểm. Phần thi viết theo đề cũ nằm trong [bộ ôn thi cuối kỳ](ON_TAP_THI_CUOI_KY_VA_BAO_CAO.md).

---

## Mục lục

1. [Đồ án trong một trang](#1-đồ-án-trong-một-trang)
2. [Dữ liệu nguồn và làm sạch (Chương 1)](#2-dữ-liệu-nguồn-và-làm-sạch-chương-1)
3. [Thiết kế kho dữ liệu – lược đồ hình sao (Chương 1)](#3-thiết-kế-kho-dữ-liệu--lược-đồ-hình-sao-chương-1)
4. [ETL bằng SSIS (Chương 2)](#4-etl-bằng-ssis-chương-2)
5. [Cube SSAS (Chương 3)](#5-cube-ssas-chương-3)
6. [Bảng tra cứu tên trong Cube – dùng khi viết MDX](#6-bảng-tra-cứu-tên-trong-cube--dùng-khi-viết-mdx)
7. [MDX từ căn bản đến nâng cao](#7-mdx-từ-căn-bản-đến-nâng-cao)
8. [15 câu truy vấn của đồ án](#8-15-câu-truy-vấn-của-đồ-án)
9. [24 bài luyện MDX đã chạy thử](#9-24-bài-luyện-mdx-đã-chạy-thử)
10. [Quy trình làm đề MDX tại buổi bảo vệ](#10-quy-trình-làm-đề-mdx-tại-buổi-bảo-vệ)
11. [Báo biểu Power BI và Looker Studio (Chương 4)](#11-báo-biểu-power-bi-và-looker-studio-chương-4)
12. [Khai phá dữ liệu (Chương 5)](#12-khai-phá-dữ-liệu-chương-5)
13. [Câu hỏi phản biện thường gặp và cách trả lời](#13-câu-hỏi-phản-biện-thường-gặp-và-cách-trả-lời)
14. [Những chỗ dễ bị bắt lỗi – cần biết trước](#14-những-chỗ-dễ-bị-bắt-lỗi--cần-biết-trước)
15. [Số liệu cần thuộc](#15-số-liệu-cần-thuộc)
16. [Từ điển thuật ngữ bằng lời thường](#16-từ-điển-thuật-ngữ-bằng-lời-thường)
17. [Đi theo một startup từ CSV đến kết luận](#17-đi-theo-một-startup-từ-csv-đến-kết-luận)
18. [Kịch bản báo cáo và tự kiểm từng chương](#18-kịch-bản-báo-cáo-và-tự-kiểm-từng-chương)
19. [Phạm vi đã kiểm và các giới hạn phải nói đúng](#19-phạm-vi-đã-kiểm-và-các-giới-hạn-phải-nói-đúng)

---

## 1. Đồ án trong một trang

**Đề tài:** Phân tích khả năng sống sót của doanh nghiệp khởi nghiệp (startup) – môn IS217 Kho dữ liệu và OLAP.

**Câu hỏi kinh doanh:** Những đặc điểm nào của startup (đội ngũ, vốn, cách thực thi, ngành) đi kèm với tỷ lệ thất bại cao? Nhà đầu tư nên sàng lọc startup thế nào?

**Luồng làm việc (mỗi bước là một chương):**

```
CSV Kaggle (48.000 startup, 30 cột)
  │  Chương 1: làm sạch bằng Python, thiết kế lược đồ hình sao
  ▼
SSIS  ── nạp ──►  SQL Server: StartupSurvival_DW (1 Fact + 6 Dim)      (Chương 2)
                    │
                    ├──► SSAS: Startup Cube → 15 truy vấn (Cube Browser, Excel Pivot, MDX)   (Chương 3)
                    ├──► Power BI (PBI00–PBI03) + Looker Studio (LS01–LS03)                    (Chương 4)
                    └──► Python scikit-learn: dự đoán startup thất bại                          (Chương 5)
```

**Kết quả chính cần nhớ:**

| Chỉ số | Giá trị |
|---|---|
| Số startup | 48.000 (thành lập 2008–2021) |
| Thất bại / không thất bại | 31.587 (65,81%) / 16.413 (34,19%) |
| Nguyên nhân thất bại số 1 | `no_market_need` – 12.376 startup, 39,18% số thất bại |
| Yếu tố liên hệ mạnh nhất với thất bại | PMF thấp: PMF 0–<2 thất bại 80,63% so với 46,66% ở PMF 8–10 |
| Nguồn vốn rủi ro nhất | `vc_series_a_plus` thất bại 82,84%, `bootstrapped` 58,50% |
| Mô hình khai phá được chọn | Logistic Regression, ROC-AUC 0,7233 |

**Lưu ý luôn phải nói khi trình bày:** dữ liệu là dữ liệu **mô phỏng** trên Kaggle, nên mọi nhận xét là **mối liên hệ trong mẫu**, không phải quan hệ nhân quả.

---

## 2. Dữ liệu nguồn và làm sạch (Chương 1)

### 2.1. Bộ dữ liệu

- Tên: *Startup & Founder Survival — Who Makes It, Folds*, tác giả Sergio Nefedov, Kaggle.
- File gốc: `Data/Raw/startup_survival_master.csv` – 48.000 dòng, **30 cột**, mỗi dòng là **một startup** trong cả vòng đời (dữ liệu cắt ngang, không phải giao dịch theo thời gian).
- Từ điển cột: `Data/Raw/data_dictionary_startup.csv`.

30 cột chia theo nhóm:

| Nhóm | Cột |
|---|---|
| Định danh, phân loại | `startup_id`, `industry` (11 ngành), `founding_year` (2008–2021) |
| Bối cảnh vĩ mô (thang 0–10) | `macro_climate`, `market_size_score`, `competition_intensity` |
| Nhà sáng lập | `founder_prior_exits`, `prior_failures`, `domain_experience_years`, `technical_cofounder`, `age_of_founder` |
| Đội ngũ | `n_cofounders`, `cofounder_conflict` (0–10), `team_completeness` (0–10), `weekly_hours` |
| Tài chính | `funding_path`, `total_raised_usd`, `monthly_burn_rate`, `runway_months` |
| Thực thi | `product_market_fit_score` (0–10), `did_customer_validation`, `premature_scaling`, `pivots`, `unit_economics_score` (0–10), `marketing_effectiveness` (0–10) |
| Kết cục | `years_to_outcome`, `failure_reason`, `outcome`, `survived_5y`, `failed` |

Giá trị phân loại quan trọng:

- `funding_path`: `bootstrapped`, `angel`, `vc_seed`, `vc_series_a_plus`.
- `outcome`: `failed`, `still_operating`, `acquired`, `ipo`.
- `failure_reason` (khi thất bại): `no_market_need`, `ran_out_of_cash`, `team_conflict`, `outcompeted`, `poor_marketing`, `pricing_cost`, `product_issues`, `legal_regulatory`.
- `founder_prior_exits` **là mã, không phải số lần**: 0 = sáng lập lần đầu, 1 = đã từng lập công ty, 2 = đã từng thoái vốn **thành công**.

### 2.2. Làm sạch (`Source/Python_Cleansing/data_cleansing.py`)

Các bước (đúng thứ tự trong báo cáo, Hình 1.2–1.9):

1. Đọc CSV gốc bằng pandas, kiểm tra kích thước.
2. Kiểm tra kiểu dữ liệu và giá trị thiếu (`.info()`, `.isnull().sum()`): **không có giá trị thiếu**.
3. Loại cột không dùng: `weekly_hours` (file sạch còn 29 cột).
4. Mã Python giữ NULL ở độ đo và `fillna("Unknown")` cho bốn cột chuỗi `industry`, `funding_path`, `failure_reason`, `outcome`. DDL tạo sẵn dòng Unknown (khóa −1) ở sáu Dim, nhưng **package hiện không chứng minh tự ánh xạ mọi Lookup không khớp sang −1**; cần kiểm hoặc sửa luồng lỗi trước khi dùng với dữ liệu nguồn mới có NULL.
5. Loại dòng trùng `startup_id`: không có dòng trùng.
6. Chuẩn hóa kiểu: năm là số nguyên, tiền và điểm là số thực.
7. Lọc phạm vi 2008–2021.
8. Xuất `Data/Processed/startup_survival_cleaned.csv` (48.000 dòng) làm đầu vào SSIS.

> Nếu bị hỏi "dữ liệu có NULL không, xử lý thế nào": nguồn hiện tại **không có NULL**. Python giữ số thiếu dưới dạng NULL và điền `Unknown` cho bốn cột chuỗi nêu trên; DDL có dòng −1. Chưa được khẳng định toàn bộ luồng ETL xử lý tốt mọi loại NULL ở lần nạp sau.

---

## 3. Thiết kế kho dữ liệu – lược đồ hình sao (Chương 1)

### 3.1. Vì sao chọn lược đồ hình sao (Kimball)

- Một bảng sự kiện ở giữa, sáu bảng chiều nối **trực tiếp** (1 bước nối), dễ hiểu và truy vấn nhanh – phù hợp OLAP.
- Không chuẩn hóa bảng chiều thành bông tuyết (snowflake) vì bảng chiều nhỏ, nối thêm chỉ làm chậm và khó dùng.

### 3.2. Grain (mức chi tiết)

**Một dòng Fact = một startup.** DDL có `UNIQUE (startup_id)` để đảm bảo điều này. `startup_id` là **khóa suy biến (degenerate key)**: nằm trong Fact, không có bảng chiều riêng.

### 3.3. Các bảng (database `StartupSurvival_DW`)

| Bảng | Khóa | Cột | Số dòng thực tế |
|---|---|---|---:|
| `Fact_Startup` | `startup_id` + 6 khóa ngoại | 6 khóa ngoại, 11 độ đo số, 2 cờ `failed`, `survived_5y` | 48.000 |
| `Dim_Time` | `time_key` | `founding_year`, `outcome_year` | 267 |
| `Dim_Industry` | `industry_key` | `industry` | 12 |
| `Dim_Funding` | `funding_key` | `funding_path` | 5 |
| `Dim_Founder` | `founder_key` | `founder_prior_exits`, `prior_failures`, `domain_experience_years`, `technical_cofounder`, `age_of_founder` | 23.694 |
| `Dim_Execution` | `execution_key` | `did_customer_validation`, `premature_scaling` | 5 |
| `Dim_Outcome` | `outcome_key` | `outcome`, `failure_reason` | 12 |

Số dòng bảng chiều **đã gồm 1 dòng Unknown (khóa −1)**. Ví dụ `Dim_Funding` = 4 lộ trình + Unknown = 5; `Dim_Industry` = 11 ngành + Unknown = 12.

Giải thích vài chỗ hay bị hỏi:

- **`Dim_Time` có 267 dòng** vì mỗi dòng là một cặp (`founding_year`, `outcome_year`), với `outcome_year = founding_year + years_to_outcome`. Không phải bảng ngày.
- **`Dim_Founder` có 23.694 dòng** vì là tổ hợp duy nhất của 5 thuộc tính nhà sáng lập (một dạng "junk/profile dimension").
- **`Dim_Execution` có 5 dòng** = 4 tổ hợp của 2 cờ 0/1 + Unknown.

### 3.4. Khóa thay thế (surrogate key) và thành viên Unknown

- Mọi bảng chiều dùng `INT IDENTITY` làm khóa (surrogate key), không dùng giá trị nghiệp vụ làm khóa.
- Mỗi bảng chiều có sẵn **một dòng khóa −1** (`Unknown Industry`, `Unknown Funding`, …) làm vị trí dự phòng. Với dữ liệu hiện tại không có NULL; chưa có bằng chứng mọi nhánh Lookup đều đưa dòng không khớp về khóa −1.
- Hệ quả khi viết MDX: thành viên Unknown xuất hiện trong danh sách thành viên – xem mục 7.4.

### 3.5. Phân loại độ đo

| Loại | Độ đo | Cách tổng hợp đúng |
|---|---|---|
| Cộng dồn (additive) | `total_raised_usd`, `failed`, `survived_5y`, số dòng | Cộng (Sum/Count) |
| Không cộng dồn | `monthly_burn_rate`, `runway_months`, `years_to_outcome`, `pivots`, các điểm 0–10 | **Không được cộng**; phải lấy trung bình = Tổng / Số startup |
| Tỷ lệ | Tỷ lệ thất bại, tỷ lệ sống 5 năm | Tổng cờ / Số startup (không lấy trung bình các tỷ lệ con) |

---

## 4. ETL bằng SSIS (Chương 2)

Project: `Source/SSIS_Startup_ETL/StartupSurvival_SSIS` – một package `Package.dtsx`.

### 4.1. Control Flow

```
SQL_Reset_DW_Data  ──►  DF_Dim_Time, DF_Dim_Industry, DF_Dim_Funding,
                         DF_Dim_Founder, DF_Dim_Execution, DF_Dim_Outcome   ──►  DF_Fact_Startup
```

- **`SQL_Reset_DW_Data` (Execute SQL Task)** chạy SQL reset trong một transaction: `TRUNCATE` Fact, `DELETE` các Dim nhưng **giữ dòng khóa −1**, `DBCC CHECKIDENT … RESEED, 0` để khóa mới bắt đầu lại từ 1. Với cùng CSV và kết nối, package có thể nạp lại mà không nhân đôi dữ liệu; reset **xóa dữ liệu kho đang có**, nên chỉ chạy trên môi trường đúng và sau khi xác nhận dữ liệu cần giữ.
- **Precedence Constraint**: tất cả Dim phải nạp xong mới nạp Fact (Fact cần khóa của Dim).

### 4.2. Data Flow nạp bảng chiều

Khuôn chung: `Flat File Source (Source_Startup_CSV)` → (biến đổi) → `Sort` (tích **Remove rows with duplicate sort values** để lấy giá trị duy nhất) → `OLE DB Destination`.

| Data Flow | Biến đổi riêng |
|---|---|
| `DF_Dim_Time` | `Derived Column` `DC_Calc_OutcomeYear`: `outcome_year = (DT_I4)(founding_year + years_to_outcome)`; Sort theo `founding_year`, `outcome_year` |
| `DF_Dim_Industry` | Sort theo `industry`; `Data Conversion` sang chuỗi Unicode `DT_WSTR` (cột `industry_Unicode`) vì bảng dùng `NVARCHAR` |
| `DF_Dim_Funding` | Sort theo `funding_path`; chuyển Unicode |
| `DF_Dim_Founder` | Sort theo cả 5 cột |
| `DF_Dim_Execution` | Sort theo 2 cờ |
| `DF_Dim_Outcome` | Sort theo `outcome`, `failure_reason`; chuyển Unicode |

### 4.3. Data Flow nạp bảng Fact (`DF_Fact_Startup`)

`Flat File Source` → chuỗi **6 Lookup** → `OLE DB Destination [dbo].[Fact_Startup]`.

Mỗi Lookup: chế độ **Full cache**, khi không tìm thấy thì **Redirect rows to no match output**. Cột dùng để khớp (đã kiểm trong `Package.dtsx`):

| Lookup | Khớp theo cột | Lấy ra |
|---|---|---|
| `Lookup_Time` | `founding_year`, `outcome_year` | `time_key` |
| `Lookup_Industry` | `industry` | `industry_key` |
| `Lookup_Funding` | `funding_path` | `funding_key` |
| `Lookup_Founder` | 5 cột nhà sáng lập | `founder_key` |
| `Lookup_Execution` | `did_customer_validation`, `premature_scaling` | `execution_key` |
| `Lookup_Outcome` | `outcome`, `failure_reason` | `outcome_key` |

Cột ghi vào Fact: `startup_id`; 6 khóa; 10 độ đo `n_cofounders`, `cofounder_conflict`, `team_completeness`, `total_raised_usd`, `monthly_burn_rate`, `runway_months`, `product_market_fit_score`, `pivots`, `unit_economics_score`, `marketing_effectiveness`; 3 cột kết cục `years_to_outcome`, `survived_5y`, `failed`.

**Không nạp:** `macro_climate`, `market_size_score`, `competition_intensity` (3 biến vĩ mô) – được ghi là hạn chế và hướng phát triển ở Chương 6.

Kết quả: Fact 48.000 dòng; kiểm bằng T-SQL `COUNT(*)` từng bảng.

---

## 5. Cube SSAS (Chương 3)

Project: `Source/SSAS_Startup_Cube/StartupSurvival_SSAS`. Database SSAS: **`StartupSurvival_SSAS`**, Cube: **`[Startup Cube]`**.

### 5.1. Các bước dựng

1. **Data Source** `StartupSurvival_DW` – kết nối SQL Server localhost.
2. **Data Source View** `StartupSurvival_DSV` – thêm 7 bảng và **Named Calculations** (cột tính ảo, không sửa bảng SQL):

| Bảng | Named Calculation | Quy tắc |
|---|---|---|
| `Dim_Industry` | `sector_code`, `sector_name` | 10 = Technology & Life Sciences (tech_saas, fintech, healthtech, biotech, consumer_app); 20 = Commerce & Platforms (ecommerce, marketplace); 30 = Physical Industries & Services (hardware, food_bev, agriculture, services); 0 = Unknown |
| `Dim_Time` | `founding_period_code`, `founding_period_name` | 2008 = 2008-2012; 2013 = 2013-2017; 2018 = 2018-2021; 0 = Unknown |
| `Dim_Outcome` | `outcome_status` | `failed` → Failed; còn lại → Survived; khóa −1 → Unknown |
| `Dim_Outcome` | `outcome_detail` | Nếu Failed: lấy `failure_reason`; nếu Survived: lấy `outcome` (still_operating/acquired/ipo) |

3. **Dimensions** (6 chiều), tạo **hierarchy** và **attribute relationships**.
4. **Cube** `Startup Cube`: 1 measure group từ `Fact_Startup`, 14 độ đo, 6 chiều, quan hệ Regular (Dimension Usage).
5. **Calculated Members** trong tab Calculations (MDX Script) – mục 5.4.
6. **Deploy** lên `localhost`, xử lý (Process), kiểm trong tab Browser hoặc SSMS (Server type: Analysis Services).

### 5.2. Hierarchy (phân cấp)

| Chiều | Hierarchy | Cấp (trên → dưới) |
|---|---|---|
| `Dim_Industry` | `Industry Breakdown` | `Analysis Sector` → `Industry` |
| `Dim_Time` | `Founding Cohorts` | `Founding Period` → `Founding Year` |
| `Dim_Outcome` | `Outcome Breakdown` | `Outcome Status` → `Outcome Detail` |

Attribute relationship (hướng chi tiết → tổng hợp): `Industry → Analysis Sector`; `Time Key → Founding Year → Founding Period`; `Outcome → Outcome Detail → Outcome Status`. Khai báo đúng quan hệ này giúp SSAS tổng hợp nhanh và drill-down không sai.

`Outcome Year` là thuộc tính độc lập, **không** nằm trong hierarchy với `Founding Year` (ghép hai mốc thời gian độc lập thành drill path là sai nghĩa).

### 5.3. Độ đo vật lý (14)

| Độ đo | Cột Fact | Hàm | Hiển thị |
|---|---|---|---|
| `Total Raised Usd` | `total_raised_usd` | Sum | Có |
| `Failed` | `failed` | Sum | Có |
| `Survived 5y` | `survived_5y` | Sum | Có |
| `Fact Startup Count` | (số dòng) | Count | Có |
| `Monthly Burn Rate`, `Runway Months`, `Years To Outcome`, `Pivots`, `n Cofounders`, `Product Market Fit Score`, `Unit Economics Score`, `Marketing Effectiveness`, `Cofounder Conflict`, `Team Completeness` | cột tương ứng | Sum | **Ẩn** (Visible = False) |

Vì sao ẩn: tổng thô của burn rate hay điểm số không có ý nghĩa; chúng chỉ dùng làm **tử số** cho các độ đo trung bình. Độ đo ẩn **vẫn gọi được trong MDX** (ví dụ `[Measures].[Monthly Burn Rate]`).

### 5.4. Calculated Members (15) – công thức thật trong Cube

| Tên | Công thức (rút gọn) | Định dạng |
|---|---|---|
| `Survival Rate 5Y %` | `Survived 5y / Fact Startup Count` | Percent |
| `Failure Rate %` | `Failed / Fact Startup Count` | Percent |
| `Avg Monthly Burn Rate` | `Monthly Burn Rate / Fact Startup Count` | Currency |
| `Avg Runway Months` | `Runway Months / Fact Startup Count` | #,##0.0 |
| `Avg Years To Outcome` | `Years To Outcome / Fact Startup Count` | #,##0.0 |
| `Avg PMF Score` | `Product Market Fit Score / Fact Startup Count` | #,##0.00 |
| `Avg Unit Economics Score` | `Unit Economics Score / Fact Startup Count` | #,##0.00 |
| `Avg Cofounder Conflict` | `Cofounder Conflict / Fact Startup Count` | #,##0.00 |
| `Avg Team Completeness` | `Team Completeness / Fact Startup Count` | #,##0.00 |
| `Cumulative Capital by Founding Cohort` | Tổng `Total Raised Usd` từ năm đầu tới năm hiện tại (`Sum(Head(…, Rank(…)))`) | Currency |
| `Prev Year Startups` | `(Fact Startup Count, Founding Year.CurrentMember.PrevMember)` | #,##0 |
| `YoY Growth %` | `(Count − Prev Year Startups) / Prev Year Startups` | 0.00% |
| `Sector Total Capital` | Vốn của nhóm ngành cha – chỉ có giá trị ở cấp `Industry` của `Industry Breakdown` | Currency |
| `Share In Sector %` | `Total Raised Usd / Sector Total Capital` | 0.00% |
| `Outcome Share of Parent %` | Số startup / số startup của thành viên cha trong `Outcome Breakdown` | 0.00% |

Mọi công thức đều bọc `IIF(mẫu số = 0, NULL, …)` để tránh chia cho 0. Ví dụ đầy đủ:

```mdx
CREATE MEMBER CURRENTCUBE.[Measures].[Failure Rate %] AS
  IIF(IsEmpty([Measures].[Fact Startup Count]) OR [Measures].[Fact Startup Count] = 0,
      NULL,
      [Measures].[Failed] / [Measures].[Fact Startup Count]),
  FORMAT_STRING = "Percent", VISIBLE = 1;
```

> Vì sao trung bình = Tổng / Số dòng mà không dùng AggregateFunction = AverageOfChildren? `AverageOfChildren` là hàm bán cộng dồn theo chiều thời gian, không phải trung bình trên mọi dòng Fact. Cách Tổng/Đếm cho trung bình đúng ở **mọi** lát cắt. Giả định: các độ đo này không có NULL (đúng với dữ liệu hiện tại).

---

## 6. Bảng tra cứu tên trong Cube – dùng khi viết MDX

**Mẫu tham chiếu:** `[Tên chiều].[Tên thuộc tính hoặc hierarchy].[Tên cấp].Members` hoặc một thành viên `[Tên chiều].[Thuộc tính].[Tên thành viên]` / `.&[khóa]`.

| Chiều | Thuộc tính / hierarchy | Thành viên (tên) | Tham chiếu mẫu đã chạy |
|---|---|---|---|
| `[Dim_Industry]` | `[Industry]` | 11 ngành: agriculture, biotech, consumer_app, ecommerce, fintech, food_bev, hardware, healthtech, marketplace, services, tech_saas (+ Unknown Industry) | `[Dim_Industry].[Industry].[tech_saas]` |
| | `[Analysis Sector]` | Technology & Life Sciences (&[10]), Commerce & Platforms (&[20]), Physical Industries & Services (&[30]) | `[Dim_Industry].[Industry Breakdown].[Analysis Sector].&[10]` |
| | hierarchy `[Industry Breakdown]` | Analysis Sector → Industry | `[Dim_Industry].[Industry Breakdown].[Industry].Members` |
| `[Dim_Funding]` | `[Funding Path]` | angel, bootstrapped, vc_seed, vc_series_a_plus (+ Unknown Funding) | `[Dim_Funding].[Funding Path].[vc_series_a_plus]` |
| `[Dim_Time]` | `[Founding Year]` | 2008 … 2021 (khóa = năm) (+ 0 là Unknown) | `[Dim_Time].[Founding Year].&[2015]` |
| | `[Founding Period]` | 2008-2012, 2013-2017, 2018-2021 | `[Dim_Time].[Founding Period].[Founding Period].Members` |
| | hierarchy `[Founding Cohorts]` | Founding Period → Founding Year | `[Dim_Time].[Founding Cohorts].[Founding Period].Members` |
| | `[Outcome Year]` | năm kết thúc | `[Dim_Time].[Outcome Year].[Outcome Year].Members` |
| `[Dim_Founder]` | `[Technical Cofounder]` | 0, 1 | `[Dim_Founder].[Technical Cofounder].&[1]` |
| | `[Founder Prior Exits]` | 0, 1, 2 (mã, xem mục 2.1) | `[Dim_Founder].[Founder Prior Exits].[Founder Prior Exits].Members` |
| | `[Prior Failures]` | 0 … 4 | |
| | `[Domain Experience Years]` | 0 … 30 | |
| | `[Age Of Founder]` | 19 … 65 | |
| `[Dim_Execution]` | `[Did Customer Validation]` | 0, 1 | `[Dim_Execution].[Did Customer Validation].&[1]` |
| | `[Premature Scaling]` | 0, 1 | `[Dim_Execution].[Premature Scaling].&[1]` |
| `[Dim_Outcome]` | `[Outcome Status]` | Failed, Survived | `[Dim_Outcome].[Outcome Status].[Outcome Status].Members` |
| | hierarchy `[Outcome Breakdown]` | Outcome Status → Outcome Detail | `[Dim_Outcome].[Outcome Breakdown].[Outcome Status].&[Failed].Children` |
| | `[Outcome Group]` | failed, still_operating, acquired, ipo | `[Dim_Outcome].[Outcome Group].[Outcome Group].Members` |
| | `[Failure Reason]` | 8 lý do | `[Dim_Outcome].[Failure Reason].[Failure Reason].Members` |

**Độ đo hay dùng:** `[Measures].[Fact Startup Count]`, `[Total Raised Usd]`, `[Failed]`, `[Survived 5y]`, `[Failure Rate %]`, `[Survival Rate 5Y %]`, `[Avg Monthly Burn Rate]`, `[Avg Runway Months]`, `[Avg PMF Score]`, `[Avg Unit Economics Score]`, `[Avg Cofounder Conflict]`, `[Avg Team Completeness]`, `[Avg Years To Outcome]`.

**Quy tắc tham chiếu:**

- `[Thuộc tính].[Thuộc tính].Members` (lặp tên hai lần) = chỉ các thành viên ở cấp lá, **không** có dòng `All`. `[Thuộc tính].Members` thì có thêm `All`.
- `[Tên]` tìm theo **tên hiển thị**; `.&[…]` tìm theo **khóa**. Năm, cờ 0/1, mã sector dùng `&[…]` an toàn. Ngành và lộ trình vốn dùng tên (`[tech_saas]`) vì khóa của chúng là số tự tăng.
- Tên có ký tự `%` hoặc khoảng trắng vẫn đặt trong ngoặc vuông: `[Failure Rate %]`.

---

## 7. MDX từ căn bản đến nâng cao

### 7.1. Khung câu lệnh

```mdx
WITH                                   -- (tùy chọn) định nghĩa độ đo / tập tạm
  MEMBER [Measures].[Tên mới] AS <biểu thức>
  SET [Tên tập] AS <biểu thức tập>
SELECT
  { <các độ đo hoặc thành viên> } ON COLUMNS,     -- trục 0
  { <tập thành viên> }            ON ROWS         -- trục 1
FROM [Startup Cube]
WHERE ( <bộ lọc – slicer> )            -- (tùy chọn) cắt lát
```

Khái niệm:

| Khái niệm | Nghĩa | Ví dụ |
|---|---|---|
| Member | Một thành viên của một thuộc tính | `[Dim_Funding].[Funding Path].[angel]` |
| Tuple `( )` | Tọa độ ghép nhiều thành viên từ các chiều khác nhau | `([Measures].[Total Raised Usd], [Dim_Time].[Founding Year].&[2021])` |
| Set `{ }` | Tập nhiều thành viên/tuple cùng cấu trúc | `{[Measures].[Failed], [Measures].[Fact Startup Count]}` |
| Slicer `WHERE` | Lọc toàn bộ kết quả, không hiện lên trục | `WHERE ([Dim_Execution].[Premature Scaling].&[1])` |

### 7.2. Hàm và từ khóa theo thao tác OLAP

| Thao tác OLAP | Cách viết MDX | Ví dụ trong đồ án |
|---|---|---|
| **Slice** (cắt 1 giá trị) | `WHERE (member)` | Q3, Q10, P03 |
| **Dice** (cắt nhiều giá trị/nhiều chiều) | `WHERE ({m1, m2})`, `WHERE (m1, m2)` hoặc tập khoảng `{a : b}` trên trục | P09, P21, P22 |
| **Drill-down** | `DrilldownLevel(...)`, `DrilldownMember(...)`, `.Children` | Q1, Q8, Q14 |
| **Roll-up** | Chọn cấp cao hơn: `[Analysis Sector].Members`, `.Parent` | Q6 (`Parent`), P21 |
| **Pivot** | Đổi tập giữa `ON ROWS` và `ON COLUMNS`, `CROSSJOIN` | Q4, Q7, Q11 |
| Xếp hạng | `ORDER(set, measure, BDESC)`, `TOPCOUNT`, `BOTTOMCOUNT`, `RANK` | Q2, Q5, Q9, P13 |
| Lọc theo điều kiện | `FILTER(set, điều kiện)` | Q15, P07 |
| Tính toán mới | `WITH MEMBER`, `IIF`, `SUM`, phép toán trên tuple | Q13, P11, P20 |

`BDESC`/`BASC` sắp xếp **bỏ qua** phân cấp (xếp phẳng toàn bộ); `DESC`/`ASC` sắp xếp **trong từng nhóm cha**. Khi muốn xếp hạng thật sự, dùng `BDESC`.

### 7.3. Điều hướng phân cấp

| Hàm | Trả về | Ví dụ |
|---|---|---|
| `.Members` | Mọi thành viên của cấp/thuộc tính | `[Dim_Industry].[Industry].[Industry].Members` |
| `.Children` | Con trực tiếp | `[Dim_Industry].[Industry Breakdown].[Analysis Sector].&[10].Children` |
| `.Parent` | Cha | `[Dim_Industry].[Industry Breakdown].CurrentMember.Parent` |
| `.CurrentMember` | Thành viên đang được tính ở ô hiện tại | dùng trong `WITH MEMBER` |
| `.PrevMember` / `.NextMember` | Thành viên liền trước/sau cùng cấp | `Prev Year Startups` |
| `.Level.Ordinal` | Số thứ tự cấp (All = 0) | `Sector Total Capital` |
| `{a : b}` | Khoảng thành viên liên tiếp | `{[Dim_Time].[Founding Year].&[2018] : [Dim_Time].[Founding Year].&[2021]}` |

### 7.4. Bẫy thành viên Unknown – rất quan trọng

Cube có thành viên Unknown (khóa −1) ở mọi chiều. Nếu **không** viết `NON EMPTY`, kết quả có thêm dòng trống `Unknown Industry`, `Unknown Funding`, `-1`, `0`…

- Luôn đặt `NON EMPTY` trước tập trên trục: `NON EMPTY [Dim_Industry].[Industry].[Industry].Members ON ROWS`.
- Với `BOTTOMCOUNT`, `RANK`, `GENERATE`: `NON EMPTY` trên trục **không đủ**, vì dòng Unknown rỗng bị xếp "nhỏ nhất". Phải lọc trước bằng hàm `NONEMPTY(set, measure)`:

```mdx
BOTTOMCOUNT(NONEMPTY([Dim_Industry].[Industry].[Industry].Members, [Measures].[Fact Startup Count]),
            3, [Measures].[Avg PMF Score])
```

(Đã thử: không có `NONEMPTY` thì `BOTTOMCOUNT` trả về `Unknown Industry` ở vị trí đầu.)

---

## 8. 15 câu truy vấn của đồ án

File MDX: `Source/SSAS_Startup_Cube/Query/MDX/MDXQuery1.mdx` … `MDXQuery15.mdx`. Mỗi câu cũng được làm bằng thao tác tay trên Cube Browser và bằng Excel Pivot Table (`Query/Pivot Excel/`).

Cách làm bằng **Excel Pivot**: Data → Get Data → From Database → From Analysis Services → server `localhost` → chọn `Startup Cube` → kéo độ đo vào Values, thuộc tính vào Rows/Columns/Filters.

Cách làm bằng **Cube Browser** (SSDT hoặc SSMS → Browse): kéo độ đo và thuộc tính vào vùng lưới, đặt bộ lọc ở vùng filter phía trên.

### Câu 1 – Thống kê tổng vốn huy động và mức đốt tiền bình quân hằng tháng theo phân cấp Nhóm ngành → Ngành

```mdx
SELECT
  NON EMPTY { [Measures].[Total Raised Usd], [Measures].[Avg Monthly Burn Rate] } ON COLUMNS,
  NON EMPTY DrilldownLevel([Dim_Industry].[Industry Breakdown].[Analysis Sector].Members) ON ROWS
FROM [Startup Cube]
```

Kết quả (trích): Technology & Life Sciences 36.410.382.000 USD, burn 97.802; tech_saas 12.501.780.000. Commerce & Platforms 16.585.978.000; Physical Industries & Services 24.167.513.000.

Giải thích: `DrilldownLevel` trả về mỗi nhóm ngành **kèm** các ngành con ngay dưới nó (drill-down). Burn rate là độ đo không cộng dồn nên dùng `Avg Monthly Burn Rate`.

### Câu 2 – Tính tỷ lệ startup tồn tại từ 5 năm trở lên theo từng lộ trình gọi vốn

```mdx
SELECT
  NON EMPTY { [Measures].[Fact Startup Count], [Measures].[Survived 5y], [Measures].[Survival Rate 5Y %] } ON COLUMNS,
  NON EMPTY Order([Dim_Funding].[Funding Path].[Funding Path].Members, [Measures].[Survival Rate 5Y %], BDESC) ON ROWS
FROM [Startup Cube]
```

| Lộ trình | Số startup | Sống ≥ 5 năm | Tỷ lệ |
|---|---:|---:|---:|
| bootstrapped | 20.318 | 11.378 | 56,00% |
| angel | 10.556 | 5.312 | 50,32% |
| vc_seed | 11.473 | 5.517 | 48,09% |
| vc_series_a_plus | 5.653 | 2.127 | 37,63% |

### Câu 3 – Số lượng startup, burn bình quân, runway bình quân theo lộ trình vốn, với startup mở rộng quy mô sớm

```mdx
SELECT
  { [Measures].[Fact Startup Count], [Measures].[Avg Monthly Burn Rate], [Measures].[Avg Runway Months] } ON COLUMNS,
  NON EMPTY [Dim_Funding].[Funding Path].[Funding Path].Members ON ROWS
FROM [Startup Cube]
WHERE ([Dim_Execution].[Premature Scaling].&[1])
```

Kết quả: angel 5.208 / 12.111 / 20,1; bootstrapped 10.134 / 1.738 / 17,2; vc_seed 5.798 / 100.844 / 20,1; vc_series_a_plus 2.770 / 622.037 / 20,0.

Đây là **Slice**: `WHERE` cố định `premature_scaling = 1`.

### Câu 4 – Tổng vốn huy động theo từng tổ hợp Ngành × Lộ trình gọi vốn

```mdx
SELECT
  NON EMPTY [Dim_Funding].[Funding Path].[Funding Path].Members ON COLUMNS,
  NON EMPTY [Dim_Industry].[Industry].[Industry].Members ON ROWS
FROM [Startup Cube]
WHERE ([Measures].[Total Raised Usd])
```

Ma trận 11 ngành × 4 lộ trình. Ô lớn nhất: tech_saas × vc_series_a_plus = 9.260.103.000. Đây là **Pivot**: hai chiều trên hai trục, độ đo đặt ở `WHERE`.

### Câu 5 – Xác định 3 ngành có tổng vốn huy động lớn nhất

```mdx
SELECT
  NON EMPTY { [Measures].[Total Raised Usd] } ON COLUMNS,
  NON EMPTY TopCount([Dim_Industry].[Industry].[Industry].Members, 3, [Measures].[Total Raised Usd]) ON ROWS
FROM [Startup Cube]
```

Kết quả: tech_saas 12.501.780.000; ecommerce 9.423.610.000; services 9.199.784.000.

### Câu 6 – Tỷ trọng vốn của từng ngành trong tổng vốn của nhóm ngành chứa nó

```mdx
SELECT
  NON EMPTY { [Measures].[Total Raised Usd], [Measures].[Sector Total Capital], [Measures].[Share In Sector %] } ON COLUMNS,
  NON EMPTY Order([Dim_Industry].[Industry Breakdown].[Industry].Members, [Measures].[Share In Sector %], BDESC) ON ROWS
FROM [Startup Cube]
```

Kết quả (trích): ecommerce 56,82% của Commerce & Platforms; marketplace 43,18%; services 38,07%; tech_saas 34,34%; biotech 10,46% (thấp nhất).

Giải thích: `Sector Total Capital` lấy vốn của **thành viên cha** bằng `CurrentMember.Parent` (roll-up), chỉ tính ở cấp `Industry` (`Level.Ordinal = 2`).

### Câu 7 – Đặc điểm đội ngũ theo Có đồng sáng lập kỹ thuật × Kinh nghiệm khởi nghiệp trước đó của nhà sáng lập

```mdx
SELECT
  { [Measures].[Fact Startup Count], [Measures].[Avg Cofounder Conflict],
    [Measures].[Avg Team Completeness], [Measures].[Survival Rate 5Y %] } ON COLUMNS,
  NON EMPTY Crossjoin(
    [Dim_Founder].[Technical Cofounder].[Technical Cofounder].Members,
    [Dim_Founder].[Founder Prior Exits].[Founder Prior Exits].Members) ON ROWS
FROM [Startup Cube]
```

| Tech cofounder / Prior exits | Số startup | Xung đột TB | Hoàn thiện TB | Sống 5 năm |
|---|---:|---:|---:|---:|
| 0 / 0 | 16.870 | 4,09 | 5,02 | 49,77% |
| 0 / 1 | 3.835 | 4,02 | 5,02 | 51,06% |
| 0 / 2 | 839 | 3,93 | 5,01 | 54,95% |
| 1 / 0 | 20.634 | 4,08 | 5,58 | 50,44% |
| 1 / 1 | 4.751 | 4,08 | 5,56 | 53,61% |
| 1 / 2 | 1.071 | 4,06 | 5,62 | 52,57% |

Nhận xét: có đồng sáng lập kỹ thuật thì độ hoàn thiện đội ngũ cao hơn rõ (≈5,6 so với 5,0); xung đột gần như không đổi.

### Câu 8 – Thống kê theo kết cục, chỉ khoan sâu nhóm Survived

```mdx
SELECT
  { [Measures].[Fact Startup Count], [Measures].[Total Raised Usd], [Measures].[Outcome Share of Parent %] } ON COLUMNS,
  NON EMPTY DrilldownMember(
    { [Dim_Outcome].[Outcome Breakdown].[Outcome Status].&[Failed],
      [Dim_Outcome].[Outcome Breakdown].[Outcome Status].&[Survived] },
    { [Dim_Outcome].[Outcome Breakdown].[Outcome Status].&[Survived] }) ON ROWS
FROM [Startup Cube]
```

| Dòng | Số startup | Vốn | Tỷ trọng trong cha |
|---|---:|---:|---:|
| Failed | 31.587 | 63.692.385.000 | 65,81% |
| Survived | 16.413 | 13.471.488.000 | 34,19% |
| acquired | 1.971 | 1.682.775.000 | 12,01% |
| ipo | 10 | 109.009.000 | 0,06% |
| still_operating | 14.432 | 11.679.704.000 | 87,93% |

`DrilldownMember(tập, tập cần mở)` chỉ mở các thành viên nằm trong tập thứ hai.

### Câu 9 – Số lượng, vốn và tỷ trọng của từng nguyên nhân thất bại, xếp giảm dần

```mdx
SELECT
  { [Measures].[Fact Startup Count], [Measures].[Total Raised Usd], [Measures].[Outcome Share of Parent %] } ON COLUMNS,
  NON EMPTY Order([Dim_Outcome].[Outcome Breakdown].[Outcome Status].&[Failed].Children,
                  [Measures].[Fact Startup Count], BDESC) ON ROWS
FROM [Startup Cube]
```

no_market_need 12.376 (39,18%); ran_out_of_cash 8.981 (28,43%); team_conflict 4.008 (12,69%); outcompeted 2.225 (7,04%); poor_marketing 1.577 (4,99%); pricing_cost 1.232 (3,90%); product_issues 799 (2,53%); legal_regulatory 389 (1,23%). Ba lý do đầu chiếm 80,30%.

### Câu 10 – Vốn, burn và runway theo lộ trình vốn, với ngành tech_saas

```mdx
SELECT
  { [Measures].[Total Raised Usd], [Measures].[Avg Monthly Burn Rate], [Measures].[Avg Runway Months] } ON COLUMNS,
  NON EMPTY [Dim_Funding].[Funding Path].[Funding Path].ALLMEMBERS ON ROWS
FROM [Startup Cube]
WHERE ([Dim_Industry].[Industry].[tech_saas])
```

angel 331.129.000 / 12.707 / 19,9; bootstrapped 86.972.000 / 1.778 / 17,1; vc_seed 2.823.576.000 / 95.475 / 20,1; vc_series_a_plus 9.260.103.000 / 614.843 / 20,2.

### Câu 11 – Ma trận Kiểm chứng khách hàng × Mở rộng quy mô sớm

```mdx
SELECT
  { [Measures].[Fact Startup Count], [Measures].[Avg PMF Score],
    [Measures].[Avg Unit Economics Score], [Measures].[Failure Rate %] } ON COLUMNS,
  NON EMPTY Crossjoin(
    [Dim_Execution].[Premature Scaling].[Premature Scaling].Members,
    [Dim_Execution].[Did Customer Validation].[Did Customer Validation].Members) ON ROWS
FROM [Startup Cube]
```

| Scaling / Validation | Số startup | PMF TB | UE TB | Tỷ lệ thất bại |
|---|---:|---:|---:|---:|
| 0 / 0 | 13.788 | 4,37 | 5,16 | 67,13% |
| 0 / 1 | 10.302 | 4,91 | 5,15 | 59,77% |
| 1 / 0 | 13.653 | 4,39 | 5,18 | 70,79% |
| 1 / 1 | 10.257 | 4,94 | 5,17 | 63,46% |

Nhận xét: có kiểm chứng khách hàng thì PMF cao hơn và thất bại ít hơn; mở rộng sớm làm tỷ lệ thất bại tăng khoảng 3,7 điểm phần trăm ở cả hai nhóm.

### Câu 12 – Vốn huy động và vốn lũy kế theo năm thành lập

```mdx
SELECT
  { [Measures].[Total Raised Usd], [Measures].[Cumulative Capital by Founding Cohort] } ON COLUMNS,
  NON EMPTY [Dim_Time].[Founding Year].[Founding Year].Members ON ROWS
FROM [Startup Cube]
```

2008: 5.307.172.000 (lũy kế 5.307.172.000) … 2021: 5.575.028.000 (lũy kế **77.163.873.000** = tổng toàn bộ vốn).

Lưu ý khi bị hỏi: đây là cộng dồn theo **thế hệ năm thành lập**, không phải YTD theo ngày giao dịch (dữ liệu không có ngày gọi vốn).

### Câu 13 – Tốc độ tăng trưởng số startup so với năm trước; 3 năm cao nhất và 3 năm thấp nhất

```mdx
WITH
  SET [ValidYears] AS
    Filter([Dim_Time].[Founding Year].[Founding Year].Members,
           NOT ISEMPTY([Measures].[Prev Year Startups]) AND [Measures].[Prev Year Startups] > 0)
SELECT
  { [Measures].[Fact Startup Count], [Measures].[Prev Year Startups], [Measures].[YoY Growth %] } ON COLUMNS,
  NON EMPTY Union(TopCount([ValidYears], 3, [Measures].[YoY Growth %]),
                  BottomCount([ValidYears], 3, [Measures].[YoY Growth %])) ON ROWS
FROM [Startup Cube]
```

Cao nhất: 2015 (+4,60%), 2011 (+3,43%), 2019 (+2,58%). Thấp nhất: 2016 (−3,20%), 2018 (−3,16%), 2012 (−2,89%).

`[ValidYears]` loại năm 2008 (không có năm trước) để `BottomCount` không chọn nhầm ô rỗng.

### Câu 14 – Số startup, vốn, số năm đến kết cục theo giai đoạn thành lập, khoan sâu xuống từng năm

```mdx
SELECT
  { [Measures].[Fact Startup Count], [Measures].[Total Raised Usd], [Measures].[Avg Years To Outcome] } ON COLUMNS,
  NON EMPTY DrilldownLevel([Dim_Time].[Founding Cohorts].[Founding Period].Members) ON ROWS
FROM [Startup Cube]
```

2008-2012: 16.965 startup; 2013-2017: 17.351; 2018-2021: 13.684 (giai đoạn cuối chỉ 4 năm). Số năm đến kết cục bình quân ≈ 5,3–5,6 năm.

### Câu 15 – 5 ngành có runway bình quân dưới 19 tháng và burn bình quân cao nhất

```mdx
WITH
SET [HighBurnIndustries] AS
  HEAD(ORDER(FILTER([Dim_Industry].[Industry].[Industry].Members,
                    NOT ISEMPTY([Measures].[Avg Runway Months]) AND [Measures].[Avg Runway Months] < 19),
             [Measures].[Avg Monthly Burn Rate], BDESC), 5)
SELECT
  { [Measures].[Fact Startup Count], [Measures].[Avg Monthly Burn Rate],
    [Measures].[Avg Runway Months], [Measures].[Total Raised Usd] } ON COLUMNS,
  NON EMPTY [HighBurnIndustries] ON ROWS
FROM [Startup Cube]
```

marketplace 104.841 / 19,0*; healthtech 102.689 / 18,8; food_bev 100.521 / 18,8; tech_saas 100.016 / 18,8; hardware 99.256 / 18,9.

\* marketplace hiển thị 19,0 do làm tròn một chữ số; giá trị thật nhỏ hơn 19 nên vẫn qua `FILTER`. Nếu bị hỏi, giải thích như vậy.

Thứ tự lồng hàm: `FILTER` (lọc) → `ORDER … BDESC` (xếp) → `HEAD(…, 5)` (lấy 5 đầu).

---

## 9. 24 bài luyện MDX đã chạy thử

Mỗi bài: đề kiểu giảng viên hay ra → MDX → kết quả thật. File gốc của các bài luyện không lưu trong repo; chép từ đây để thử.

**P01. Đếm số startup theo ngành, xếp giảm dần.**

```mdx
SELECT {[Measures].[Fact Startup Count]} ON COLUMNS,
  NON EMPTY ORDER([Dim_Industry].[Industry].[Industry].Members, [Measures].[Fact Startup Count], BDESC) ON ROWS
FROM [Startup Cube]
```
tech_saas 7.709; ecommerce 5.899; services 5.564; consumer_app 4.830; fintech 4.315; marketplace 4.249; food_bev 3.922; healthtech 3.817; hardware 2.951; biotech 2.403; agriculture 2.341.

**P02. Số startup, số thất bại và tỷ lệ thất bại theo lộ trình vốn.**

```mdx
SELECT {[Measures].[Fact Startup Count], [Measures].[Failed], [Measures].[Failure Rate %]} ON COLUMNS,
  NON EMPTY [Dim_Funding].[Funding Path].[Funding Path].Members ON ROWS
FROM [Startup Cube]
```
angel 10.556 / 7.024 / 66,54%; bootstrapped 20.318 / 11.887 / 58,50%; vc_seed 11.473 / 7.993 / 69,67%; vc_series_a_plus 5.653 / 4.683 / 82,84%.

**P03. Tỷ lệ thất bại theo ngành của các startup thành lập năm 2015 (slice).**

```mdx
SELECT {[Measures].[Fact Startup Count], [Measures].[Failure Rate %]} ON COLUMNS,
  NON EMPTY [Dim_Industry].[Industry].[Industry].Members ON ROWS
FROM [Startup Cube]
WHERE ([Dim_Time].[Founding Year].&[2015])
```
Cao nhất hardware 73,19% (235 startup), ecommerce 72,67%; thấp nhất services 60,97%.

**P04. Tổng vốn theo giai đoạn thành lập × trạng thái kết cục (bảng chéo).**

```mdx
SELECT NON EMPTY [Dim_Outcome].[Outcome Status].[Outcome Status].Members ON COLUMNS,
  NON EMPTY [Dim_Time].[Founding Period].[Founding Period].Members ON ROWS
FROM [Startup Cube]
WHERE ([Measures].[Total Raised Usd])
```
2008-2012: Failed 22.424.507.000 / Survived 4.736.775.000; 2013-2017: 22.971.222.000 / 4.731.713.000; 2018-2021: 18.296.656.000 / 4.003.000.000.

**P05. 5 ngành có tỷ lệ thất bại cao nhất.**

```mdx
SELECT {[Measures].[Fact Startup Count], [Measures].[Failure Rate %]} ON COLUMNS,
  TOPCOUNT([Dim_Industry].[Industry].[Industry].Members, 5, [Measures].[Failure Rate %]) ON ROWS
FROM [Startup Cube]
```
ecommerce 69,94%; consumer_app 69,03%; hardware 67,94%; marketplace 67,19%; tech_saas 66,66%.

**P06. 3 ngành có điểm PMF bình quân thấp nhất.**

```mdx
SELECT {[Measures].[Avg PMF Score]} ON COLUMNS,
  BOTTOMCOUNT(NONEMPTY([Dim_Industry].[Industry].[Industry].Members, [Measures].[Fact Startup Count]),
              3, [Measures].[Avg PMF Score]) ON ROWS
FROM [Startup Cube]
```
marketplace 4,57; agriculture 4,57; healthtech 4,58. (Bắt buộc có `NONEMPTY` – mục 7.4.)

**P07. Các ngành có tỷ lệ thất bại trên 66%.**

```mdx
SELECT {[Measures].[Fact Startup Count], [Measures].[Failure Rate %]} ON COLUMNS,
  FILTER([Dim_Industry].[Industry].[Industry].Members, [Measures].[Failure Rate %] > 0.66) ON ROWS
FROM [Startup Cube]
```
biotech 66,17%; consumer_app 69,03%; ecommerce 69,94%; hardware 67,94%; marketplace 67,19%; tech_saas 66,66%. (Ngưỡng phần trăm viết dạng số thập phân: 66% = 0.66.)

**P08. Burn và runway bình quân theo ngành, chỉ xét startup gọi vốn VC Series A trở lên.**

```mdx
SELECT {[Measures].[Fact Startup Count], [Measures].[Avg Monthly Burn Rate], [Measures].[Avg Runway Months]} ON COLUMNS,
  NON EMPTY [Dim_Industry].[Industry].[Industry].Members ON ROWS
FROM [Startup Cube]
WHERE ([Dim_Funding].[Funding Path].[vc_series_a_plus])
```
Ví dụ tech_saas 929 startup, burn 614.843, runway 20,2; healthtech burn cao nhất 635.704.

**P09. Số startup và vốn của từng ngành thuộc nhóm Technology & Life Sciences, giai đoạn 2018–2021 (dice + khoảng năm).**

```mdx
SELECT {[Measures].[Fact Startup Count], [Measures].[Total Raised Usd]} ON COLUMNS,
  NON EMPTY CROSSJOIN(
    [Dim_Industry].[Industry Breakdown].[Analysis Sector].&[10].Children,
    {[Dim_Time].[Founding Year].&[2018] : [Dim_Time].[Founding Year].&[2021]}) ON ROWS
FROM [Startup Cube]
```
20 dòng (5 ngành × 4 năm), ví dụ tech_saas / 2021: 544 startup, 974.671.000.

**P10. Nguyên nhân thất bại của các startup thành lập năm 2020.**

```mdx
SELECT {[Measures].[Fact Startup Count], [Measures].[Outcome Share of Parent %]} ON COLUMNS,
  NON EMPTY ORDER([Dim_Outcome].[Outcome Breakdown].[Outcome Status].&[Failed].Children,
                  [Measures].[Fact Startup Count], BDESC) ON ROWS
FROM [Startup Cube]
WHERE ([Dim_Time].[Founding Year].&[2020])
```
no_market_need 881 (39,45%); ran_out_of_cash 636 (28,48%); team_conflict 277 (12,40%) …

**P11. Vốn bình quân mỗi startup theo lộ trình vốn (tự tạo độ đo).**

```mdx
WITH MEMBER [Measures].[Avg Raised Per Startup] AS
  IIF([Measures].[Fact Startup Count] = 0, NULL, [Measures].[Total Raised Usd] / [Measures].[Fact Startup Count]),
  FORMAT_STRING = "#,##0"
SELECT {[Measures].[Fact Startup Count], [Measures].[Avg Raised Per Startup]} ON COLUMNS,
  NON EMPTY ORDER([Dim_Funding].[Funding Path].[Funding Path].Members, [Measures].[Avg Raised Per Startup], BDESC) ON ROWS
FROM [Startup Cube]
```
vc_series_a_plus 9.918.290; vc_seed 1.612.179; angel 195.992; bootstrapped 26.103.

**P12. Tỷ trọng số startup của từng ngành trên toàn bộ.**

```mdx
WITH MEMBER [Measures].[Share Of All %] AS
  [Measures].[Fact Startup Count] / ([Measures].[Fact Startup Count], [Dim_Industry].[Industry].[All]),
  FORMAT_STRING = "0.00%"
SELECT {[Measures].[Fact Startup Count], [Measures].[Share Of All %]} ON COLUMNS,
  NON EMPTY ORDER([Dim_Industry].[Industry].[Industry].Members, [Measures].[Fact Startup Count], BDESC) ON ROWS
FROM [Startup Cube]
```
tech_saas 16,06%; ecommerce 12,29%; … agriculture 4,88%. Mẫu số là tuple với thành viên `[All]`.

**P13. Xếp hạng ngành theo tổng vốn (hiện số thứ hạng).**

```mdx
WITH SET [Ranked] AS ORDER(NONEMPTY([Dim_Industry].[Industry].[Industry].Members, [Measures].[Total Raised Usd]),
                           [Measures].[Total Raised Usd], BDESC)
MEMBER [Measures].[Capital Rank] AS RANK([Dim_Industry].[Industry].CurrentMember, [Ranked])
SELECT {[Measures].[Total Raised Usd], [Measures].[Capital Rank]} ON COLUMNS,
  [Ranked] ON ROWS
FROM [Startup Cube]
```
1 tech_saas, 2 ecommerce, 3 services, … 11 biotech.

**P14. Tỷ lệ sống 5 năm và tỷ lệ thất bại theo kinh nghiệm của nhà sáng lập.**

```mdx
SELECT {[Measures].[Fact Startup Count], [Measures].[Survival Rate 5Y %], [Measures].[Failure Rate %]} ON COLUMNS,
  NON EMPTY [Dim_Founder].[Founder Prior Exits].[Founder Prior Exits].Members ON ROWS
FROM [Startup Cube]
```
0: 37.504 / 50,14% / 66,54%; 1: 8.586 / 52,47% / 63,70%; 2: 1.910 / 53,61% / 60,84%.

**P15. Trong mỗi nhóm ngành, ngành có tổng vốn lớn nhất.**

```mdx
SELECT {[Measures].[Total Raised Usd]} ON COLUMNS,
  GENERATE(NONEMPTY([Dim_Industry].[Industry Breakdown].[Analysis Sector].Members, [Measures].[Fact Startup Count]),
    TOPCOUNT([Dim_Industry].[Industry Breakdown].CurrentMember.Children, 1, [Measures].[Total Raised Usd])) ON ROWS
FROM [Startup Cube]
```
tech_saas; ecommerce; services. `GENERATE` lặp qua từng nhóm và ghép kết quả `TOPCOUNT` của mỗi nhóm.

**P16. Runway bình quân và tỷ lệ thất bại theo việc có kiểm chứng khách hàng.**

```mdx
SELECT {[Measures].[Fact Startup Count], [Measures].[Avg Runway Months], [Measures].[Failure Rate %]} ON COLUMNS,
  NON EMPTY [Dim_Execution].[Did Customer Validation].[Did Customer Validation].Members ON ROWS
FROM [Startup Cube]
```
0: 27.441 / 18,9 / 68,95%; 1: 20.559 / 18,8 / 61,61%.

**P17. Số startup theo số lần thất bại trước đó × trạng thái kết cục.**

```mdx
SELECT NON EMPTY [Dim_Outcome].[Outcome Status].[Outcome Status].Members ON COLUMNS,
  NON EMPTY [Dim_Founder].[Prior Failures].[Prior Failures].Members ON ROWS
FROM [Startup Cube]
WHERE ([Measures].[Fact Startup Count])
```
0: 21.156 / 11.110; 1: 8.465 / 4.275; 2: 1.705 / 884; 3: 230 / 136; 4: 31 / 8.

**P18. Gắn nhãn rủi ro cho ngành theo tỷ lệ thất bại (IIF lồng nhau).**

```mdx
WITH MEMBER [Measures].[Risk Label] AS
  IIF(ISEMPTY([Measures].[Failure Rate %]), NULL,
      IIF([Measures].[Failure Rate %] >= 0.67, "High", IIF([Measures].[Failure Rate %] >= 0.64, "Medium", "Low")))
SELECT {[Measures].[Failure Rate %], [Measures].[Risk Label]} ON COLUMNS,
  NON EMPTY [Dim_Industry].[Industry].[Industry].Members ON ROWS
FROM [Startup Cube]
```
High: consumer_app, ecommerce, hardware, marketplace; Medium: biotech, fintech, food_bev, tech_saas; Low: agriculture, healthtech, services.

**P19. Số startup lũy kế theo năm thành lập.**

```mdx
WITH MEMBER [Measures].[Cumulative Startups] AS
  SUM({[Dim_Time].[Founding Year].&[2008] : [Dim_Time].[Founding Year].CurrentMember}, [Measures].[Fact Startup Count])
SELECT {[Measures].[Fact Startup Count], [Measures].[Cumulative Startups]} ON COLUMNS,
  {[Dim_Time].[Founding Year].&[2008] : [Dim_Time].[Founding Year].&[2021]} ON ROWS
FROM [Startup Cube]
```
2008: 3.332 → 2021: 48.000. Trục dòng dùng khoảng `&[2008] : &[2021]` để loại thành viên Unknown (năm 0).

**P20. Chênh lệch vốn huy động năm 2021 so với 2020 theo ngành.**

```mdx
WITH MEMBER [Measures].[Diff 2021 vs 2020] AS
  ([Measures].[Total Raised Usd], [Dim_Time].[Founding Year].&[2021])
  - ([Measures].[Total Raised Usd], [Dim_Time].[Founding Year].&[2020])
SELECT {[Measures].[Diff 2021 vs 2020]} ON COLUMNS,
  NON EMPTY [Dim_Industry].[Industry].[Industry].Members ON ROWS
FROM [Startup Cube]
```
tech_saas +136.856.000 (tăng nhiều nhất); services −160.655.000 (giảm nhiều nhất).

**P21. Theo nhóm ngành, chỉ xét startup có đồng sáng lập kỹ thuật VÀ đã kiểm chứng khách hàng (dice nhiều chiều).**

```mdx
SELECT {[Measures].[Fact Startup Count], [Measures].[Failure Rate %]} ON COLUMNS,
  NON EMPTY [Dim_Industry].[Industry Breakdown].[Analysis Sector].Members ON ROWS
FROM [Startup Cube]
WHERE ([Dim_Founder].[Technical Cofounder].&[1], [Dim_Execution].[Did Customer Validation].&[1])
```
Technology & Life Sciences 5.439 / 60,99%; Commerce & Platforms 2.344 / 65,87%; Physical Industries & Services 3.492 / 58,59%. Tuple trong `WHERE` = điều kiện **VÀ**.

**P22. Số startup theo ngành, chỉ xét vc_seed HOẶC vc_series_a_plus.**

```mdx
SELECT {[Measures].[Fact Startup Count]} ON COLUMNS,
  NON EMPTY [Dim_Industry].[Industry].[Industry].Members ON ROWS
FROM [Startup Cube]
WHERE ({[Dim_Funding].[Funding Path].[vc_seed], [Dim_Funding].[Funding Path].[vc_series_a_plus]})
```
tech_saas 2.734; ecommerce 2.076; services 2.019 … Set `{ }` trong `WHERE` = điều kiện **HOẶC** (cộng hai nhóm).

**P23. Tỷ lệ thất bại và PMF theo nhóm ngành × mở rộng quy mô sớm.**

```mdx
SELECT {[Measures].[Fact Startup Count], [Measures].[Failure Rate %], [Measures].[Avg PMF Score]} ON COLUMNS,
  NON EMPTY CROSSJOIN([Dim_Industry].[Industry Breakdown].[Analysis Sector].Members,
                      [Dim_Execution].[Premature Scaling].[Premature Scaling].Members) ON ROWS
FROM [Startup Cube]
```
Ở cả 3 nhóm, mở rộng sớm (1) có tỷ lệ thất bại cao hơn khoảng 3–4 điểm %.

**P24. Số năm bình quân đến kết cục theo nhóm kết cục.**

```mdx
SELECT {[Measures].[Fact Startup Count], [Measures].[Avg Years To Outcome]} ON COLUMNS,
  NON EMPTY [Dim_Outcome].[Outcome Group].[Outcome Group].Members ON ROWS
FROM [Startup Cube]
```
failed 3,7 năm; acquired 8,7; ipo 8,8; still_operating 8,7.

---

## 10. Quy trình làm đề MDX tại buổi bảo vệ

**Bước 1 – Phân tích đề thành 4 phần** (viết nháp ra giấy):

| Phần của đề | Đặt vào đâu | Ví dụ "Tỷ lệ thất bại theo ngành của startup gọi vốn angel năm 2019" |
|---|---|---|
| Cần tính gì (độ đo) | `ON COLUMNS` | `[Failure Rate %]` (thêm `[Fact Startup Count]` để thấy cỡ mẫu) |
| Theo cái gì (nhóm) | `ON ROWS` | `[Dim_Industry].[Industry].[Industry].Members` |
| Với điều kiện gì (lọc) | `WHERE` | `([Dim_Funding].[Funding Path].[angel], [Dim_Time].[Founding Year].&[2019])` |
| Sắp xếp / lấy top | Bọc tập dòng | `ORDER(…, BDESC)`, `TOPCOUNT(…)` |

**Bước 2 – Tra tên ở mục 6**, viết câu lệnh theo khung mục 7.1. Mở sẵn SSMS → kết nối Analysis Services `localhost` → New Query (MDX) → chọn database `StartupSurvival_SSAS`. Mẹo: kéo thả tên chiều/độ đo từ cây Metadata bên trái vào cửa sổ truy vấn để không gõ sai tên.

**Bước 3 – Chạy, rồi tự kiểm:**

- Có dòng Unknown/trống? → thêm `NON EMPTY` hoặc `NONEMPTY()`.
- Tổng có hợp lý không? Tổng số startup luôn là **48.000**; tổng vốn **77.163.873.000**; số thất bại **31.587**.
- Có đúng chiều lọc không? Đổi `WHERE` thử sang giá trị khác xem số có đổi.

**Bước 4 – Giải thích bằng lời:** "Trục cột là …, trục dòng là …, `WHERE` cắt lát theo …, đây là thao tác Slice/Dice/Drill-down/Pivot."

**Đề không có độ đo sẵn?** Tự tạo bằng `WITH MEMBER` (P11, P12, P18, P20). Trung bình của một cột Fact = `[Measures].[Tên cột] / [Measures].[Fact Startup Count]` (độ đo ẩn vẫn gọi được).

**Lỗi hay gặp:**

| Lỗi | Nguyên nhân | Sửa |
|---|---|---|
| "The 'Dim_Industry' dimension contains more than one hierarchy, therefore the hierarchy must be explicitly specified." | Gọi `[Dim_Industry].Members` không rõ thuộc tính | Viết rõ `[Dim_Industry].[Industry].[Industry].Members` |
| Kết quả trống, không báo lỗi | Tên thành viên sai, hoặc dùng `&[tech_saas]` (khóa) thay cho `[tech_saas]` (tên) | Ngành/vốn dùng tên; năm, cờ, sector dùng `&[…]` |
| "The Industry hierarchy already appears in the Axis1 axis." | Cùng một hierarchy vừa ở trục vừa ở `WHERE` | Đưa điều kiện vào tập trên trục, hoặc dùng `FILTER` |
| Tỷ lệ so sánh sai | Viết `> 66` thay vì `> 0.66` | Tỷ lệ lưu dạng 0–1 |
| Sắp xếp bị gom theo nhóm | Dùng `DESC` | Dùng `BDESC` |

---

## 11. Báo biểu Power BI và Looker Studio (Chương 4)

Bảy báo cáo, mỗi báo cáo một câu hỏi phân tích, có ô KEY TAKEAWAY / NEXT CHECK:

| Mã | Công cụ, nguồn | Nội dung | Phát hiện chính |
|---|---|---|---|
| PBI00 | Power BI **Live connection tới Startup Cube** | Tổng quan: card độ đo, Failure Rate % theo nhóm ngành, drill Founding Period → Founding Year, donut Outcome Status | 31.587/48.000 thất bại (65,81%); Commerce & Platforms cao nhất 68,79% |
| PBI01 | Power BI Import (7 bảng, 6 quan hệ) | Vốn và kết cục, heatmap ngành × lộ trình vốn | VC Series A+ thất bại 82,84% so với 58,50% của bootstrapped, đúng ở cả 11 ngành; nắm 72,66% vốn |
| PBI02 | Power BI Import | PMF và thực thi, drill-through Segment details | PMF 0–<2 thất bại 80,63% so với 46,66% ở PMF 8–10 |
| PBI03 | Power BI Import | Runway ban đầu × unit economics, drill-through | Runway < 6 tháng thất bại 77,65%; runway > 12 tháng nhưng economics 0–<2 vẫn 73,91% |
| LS01 | Looker Studio (snapshot CSV từ DW) | Kết cục theo ngành, Pareto 8 lý do thất bại, drill Sector → Industry | 3 lý do đầu chiếm 80,30%; no_market_need 39,18% |
| LS02 | Looker Studio | Hồ sơ nhà sáng lập × kinh nghiệm ngành | Founder từng exit thành công thất bại 60,84% so với 66,54% của founder lần đầu |
| LS03 | Looker Studio | Xung đột × độ hoàn thiện đội ngũ | Xung đột 8–10 thất bại 77,63% so với 59,19% ở xung đột 0–<2 |

Thao tác OLAP trên báo cáo:

| Thao tác | Cách làm | Báo cáo |
|---|---|---|
| Slice / Dice | Slicer Industry, Funding source, Founding year | PBI01–03, LS01–03 |
| Drill down / Roll-up | Founding Period → Founding Year; Sector → Industry | PBI00, PBI01, LS01 |
| Drill-through | Chuột phải một dải PMF/runway → Segment details, nút Back | PBI02, PBI03 |
| Pivot | Đổi Rows ↔ Columns của matrix | PBI03, LS02, LS03 |
| Cross-filter | Bấm cột/ô để lọc các visual khác | PBI00–03 |

Công thức tỷ lệ dùng chung: **tỷ lệ thất bại = SUM(failed) / COUNT(startup_id)**, không lấy trung bình các tỷ lệ con. Số tổng khớp nhau giữa Cube, Power BI và Looker: 48.000 / 31.587 / 65,81%.

Vì sao PBI00 dùng Live connection còn PBI01–03 dùng Import: Live dùng thẳng độ đo của Cube (đảm bảo cùng con số với Chương 3) nhưng chỉ dùng được độ đo có sẵn; Import cho phép tạo cột tính, dải điểm (band) và median bằng DAX.

---

## 12. Khai phá dữ liệu (Chương 5)

**Bài toán:** phân loại nhị phân, dự đoán `failed` (1 = thất bại) để sàng lọc startup rủi ro.

**Dữ liệu:** truy vấn chỉ đọc từ kho (`Source/DataMining/dw_features.sql`: JOIN Fact với 5 Dim, không JOIN `Dim_Outcome`) → 48.000 dòng, **20 thuộc tính**. Đối chiếu với file sạch: khớp 100% trong lần kiểm ghi ở bản thảo Chương 5.

**Loại khỏi đầu vào:** `startup_id` (định danh); `outcome`, `failure_reason`, `years_to_outcome`, `survived_5y` (**rò rỉ đáp án** – chỉ biết sau kết cục); các khóa `*_key`.

**Giới hạn về thời điểm dự đoán:** code vẫn dùng `total_raised_usd`, `monthly_burn_rate`, `runway_months`, `product_market_fit_score` và vài đặc trưng khác. Nguồn không ghi rõ mọi giá trị này được đo **trước** kết cục hay ngay lúc thành lập. Vì thế kết quả 0,7233 chỉ chứng minh hiệu năng trên cách chia dữ liệu hiện tại; **chưa đủ để nói mô hình sàng lọc được một startup ngay lúc mới thành lập ngoài đời**. Muốn tuyên bố dự đoán sớm cần xác định mốc thời gian, chỉ giữ biến có sẵn trước mốc đó và đánh giá theo dữ liệu tương lai.

**Chia dữ liệu:** 80% huấn luyện / 20% kiểm thử, **phân tầng** theo `failed`, `random_state = 42` → 38.400 / 9.600. Chọn tham số bằng 5-fold Stratified CV trên tập huấn luyện. Tiền xử lý (One-Hot cho `industry`, `funding_path`; StandardScaler cho Logistic Regression) nằm trong `Pipeline`, chỉ fit trên tập huấn luyện.

**Kết quả (tập kiểm thử, ngưỡng 0,5):**

| Mô hình | CV ROC-AUC | Test ROC-AUC | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| Đoán toàn "thất bại" (mốc) | 0,5000 | 0,5000 | 65,80% | 65,80% | 100% | 79,37% |
| **Logistic Regression** | 0,7310 | **0,7233** | 70,27% | 72,88% | 87,32% | 79,45% |
| Decision Tree (max_depth 8, min_samples_leaf 200) | 0,6824 | 0,6747 | 67,33% | 70,38% | 86,96% | 77,79% |
| Gradient Boosting dạng histogram | 0,7223 | 0,7144 | 69,80% | 72,29% | 87,75% | 79,27% |

**Ý chính khi trình bày:**

- Accuracy không dùng để chọn mô hình vì đoán toàn "thất bại" đã được 65,8% (dữ liệu lệch lớp). **ROC-AUC** là độ đo chính (khả năng xếp hạng rủi ro, không phụ thuộc ngưỡng).
- Chọn **Logistic Regression**: ROC-AUC cao nhất, ổn định giữa CV và kiểm thử, hệ số giải thích được (odds ratio). PMF tăng một độ lệch chuẩn thì odds thất bại × e^(−0,486) ≈ 0,62 (giảm khoảng 38%).
- **Decision Tree** dùng để rút luật: "PMF ≤ 4,65 và chi tiêu > 243.550 USD/tháng → 91,8% thất bại".
- Ba thuộc tính quan trọng nhất ở cả 3 mô hình: **PMF, chi tiêu hằng tháng, runway** – trùng với báo biểu PBI02/PBI03.
- Thử `class_weight = 'balanced'` được mô tả trong bản thảo Chương 5: recall lớp không thất bại tăng từ 37,5% lên 68,1%, ROC-AUC gần như không đổi. Đây là thử nghiệm bổ sung, không phải cấu hình của ba mô hình trong bảng chính.
- Hạn chế: dữ liệu mô phỏng; kho chưa có 3 biến vĩ mô (thử thêm 3 biến từ file nguồn thì ROC-AUC tăng lên 0,7421).

Code: `Source/DataMining/dm_baseline.py` (mô hình), `dm_figures.py` (12 hình). Chạy lại: xem cuối `Document/DATA_MINING_BAN_THAO_CHUONG_5.md`.

---

## 13. Câu hỏi phản biện thường gặp và cách trả lời

**Về kho dữ liệu**

1. *Grain của Fact là gì?* – Một dòng một startup; có ràng buộc `UNIQUE(startup_id)`.
2. *Vì sao `startup_id` nằm trong Fact mà không có Dim riêng?* – Là khóa suy biến: chỉ để định danh, không có thuộc tính mô tả nào khác để làm bảng chiều.
3. *Vì sao dùng surrogate key?* – Độc lập với mã nguồn, khóa số nhỏ giúp nối nhanh, cho phép có dòng Unknown (−1) và mở rộng sang lưu lịch sử thay đổi (SCD) sau này.
4. *Dòng −1 để làm gì?* – Là dòng dự phòng để Fact có thể nối tới Unknown **nếu ETL được cấu hình ánh xạ lỗi/giá trị thiếu về −1**. Dữ liệu hiện tại không thiếu; chưa chứng minh mọi Lookup đã làm bước ánh xạ đó.
5. *Vì sao `Dim_Founder` lớn (23.694 dòng)?* – Là tổ hợp duy nhất của 5 thuộc tính nhà sáng lập; nhiều tuổi và số năm kinh nghiệm khác nhau nên nhiều tổ hợp.
6. *Star hay snowflake?* – Star. Nhóm ngành (sector) không tách bảng riêng mà là Named Calculation trong DSV.
7. *Độ đo nào cộng được, độ đo nào không?* – Xem mục 3.5.

**Về SSIS**

8. *Chạy lại package có bị trùng dữ liệu không?* – Với cùng đầu vào, bước reset xóa Fact/Dim đã nạp (giữ −1) rồi nạp lại nên không tự nhân đôi. **Phải kiểm đúng database** vì bước reset cũng xóa dữ liệu kho đang có.
9. *Vì sao phải nạp Dim trước Fact?* – Fact cần surrogate key lấy từ Dim qua Lookup; precedence constraint đảm bảo thứ tự.
10. *Sort với "Remove rows with duplicate sort values" để làm gì?* – Lấy giá trị duy nhất cho bảng chiều (mỗi ngành một dòng…).
11. *Vì sao cần Data Conversion sang DT_WSTR?* – Cột bảng là `NVARCHAR` (Unicode), file CSV đọc vào là chuỗi `DT_STR`; SSIS không tự chuyển.
12. *Lookup không khớp thì sao?* – Cấu hình Redirect rows to no match output; với dữ liệu hiện tại mọi dòng đều khớp (Fact đủ 48.000 dòng).
13. *Full cache là gì?* – Nạp toàn bộ bảng tham chiếu vào bộ nhớ một lần, tra cứu nhanh; phù hợp vì các Dim nhỏ.

**Về SSAS / OLAP**

14. *Vì sao nhiều độ đo bị ẩn?* – Tổng thô của burn, runway, điểm số vô nghĩa; chỉ dùng làm tử số cho độ đo trung bình.
15. *Calculated member khác Named Calculation thế nào?* – Named Calculation là cột tính ở mức dòng trong DSV (SQL); Calculated Member là công thức MDX tính trên ô của Cube sau khi tổng hợp.
16. *Attribute relationship để làm gì?* – Cho SSAS biết quan hệ nhiều-một (Industry → Sector) để tổng hợp đúng, nhanh và drill-down đúng.
17. *MOLAP/ROLAP/HOLAP?* – Cube dùng lưu trữ mặc định MOLAP: dữ liệu và tổng hợp được tính sẵn trong SSAS, truy vấn nhanh; cần Process lại khi DW đổi.
18. *Slice khác Dice?* – Slice cố định một giá trị của một chiều (Q3); Dice chọn một khối con theo nhiều giá trị/nhiều chiều (P09, P21, P22).
19. *Drill-down khác drill-through?* – Drill-down đi xuống cấp chi tiết hơn của phân cấp (Sector → Industry); drill-through mở các dòng chi tiết hoặc trang chi tiết phía sau một ô (PBI02/PBI03).
20. *`NON EMPTY` khác `NONEMPTY()`?* – `NON EMPTY` loại dòng/cột rỗng **sau khi** tính kết quả trên trục; `NONEMPTY(set, measure)` là hàm lọc tập **trước** khi đưa vào hàm khác (cần cho BOTTOMCOUNT, RANK).
21. *Vì sao trung bình tính bằng Tổng/Đếm?* – Đúng ở mọi lát cắt; không lấy trung bình của trung bình.
22. *Cumulative Capital có phải YTD không?* – Không. Là cộng dồn theo năm thành lập (prefix sum), vì dữ liệu không có ngày gọi vốn.

**Về báo biểu và khai phá**

23. *Live connection khác Import?* – Mục 11.
24. *Vì sao chọn ROC-AUC mà không chọn Accuracy?* – Lệch lớp 65,8/34,2; mục 12.
25. *Rò rỉ dữ liệu (data leakage) là gì, nhóm tránh thế nào?* – Đó là dùng thông tin chưa thể biết tại lúc dự đoán. Nhóm đã loại bốn cột kết cục `outcome`, `failure_reason`, `years_to_outcome`, `survived_5y`; vẫn cần kiểm thời điểm đo của vốn, burn, runway, PMF trước khi khẳng định dự đoán sớm không bị rò rỉ.
26. *Vì sao không dùng `survived_5y` làm nhãn?* – Nhãn mơ hồ: 7.921 startup có `survived_5y = 1` nhưng vẫn thất bại sau năm thứ 5.
27. *Mô hình dùng vào ra quyết định thế nào?* – Hiện mới là minh họa xếp hạng rủi ro trên dữ liệu kiểm thử. Muốn dùng cho startup mới phải xác minh các biến đầu vào có sẵn trước thời điểm quyết định, hiệu chuẩn xác suất và thử trên dữ liệu ngoài mẫu.
28. *Kết quả có phải nhân quả không?* – Không; dữ liệu mô phỏng, quan sát; chỉ là liên hệ.

---

## 14. Những chỗ dễ bị bắt lỗi – cần biết trước

**Đã sửa trong báo cáo Word (21/11/2026)** – nếu ai còn bản cũ thì cần biết:

| Chỗ | Bản cũ ghi | Bản đã sửa |
|---|---|---|
| Câu 2, mục tiêu nghiệp vụ | Lộ trình vốn *angel_seed, venture_capital, crowd_grant_other* | **bootstrapped, angel, vc_seed, vc_series_a_plus** (đúng tên trong Cube) |
| Câu 2, nhận xét | VC và angel có tỷ lệ sống 5 năm **cao hơn** bootstrapped | Ngược lại: bootstrapped 56,00% cao nhất, vc_series_a_plus 37,63% thấp nhất |
| Câu 4, nhận xét | VC tập trung vào tech_saas, fintech, ecommerce; agriculture/food_bev/services hiếm khi gọi được VC | Ở cả 11 ngành vc_series_a_plus đóng góp vốn lớn nhất; 3 ô lớn nhất là tech_saas, ecommerce, services |
| Câu 7, đề mục và nhận xét | "Số lần thoái vốn thành công"; founder có exit có độ hoàn thiện đội ngũ cao hơn rõ | `founder_prior_exits` là **mã kinh nghiệm**; độ hoàn thiện đội ngũ khác nhau theo **đồng sáng lập kỹ thuật**, không theo kinh nghiệm |
| Chương 1, bảng mô tả `founder_prior_exits` | "Số lần thoái vốn thành công" | Mã kinh nghiệm khởi nghiệp (0/1/2) |
| Chương 2, bước 9.2 Lookup_Time | Khớp theo `founding_year` | Khớp theo `founding_year` và `outcome_year` (đúng như Package; 0 dòng Fact lệch) |

**Còn lại cần biết để giải thích:**

| Chỗ | Thực tế | Cách nói |
|---|---|---|
| Câu 15: marketplace hiện runway 19,0 nhưng điều kiện là < 19 | Do làm tròn hiển thị một chữ số | Mục 8, câu 15 |
| Danh mục bảng có hai bảng Chương 3 hiện số "Bảng 5.1, 5.2" | Lỗi trường đánh số trong Word | Cập nhật trường (Update Field) trước khi nộp |
| Trung bình = Tổng / Số dòng | Đúng khi không có NULL (đúng với dữ liệu hiện tại) | Nếu có NULL cần đếm số dòng khác NULL |
| Thành viên Unknown hiện trong Cube | Thiết kế có chủ ý (khóa −1) | Dùng `NON EMPTY` khi truy vấn |

---

## 15. Số liệu cần thuộc

| Nội dung | Số |
|---|---|
| Startup / thất bại / không thất bại | 48.000 / 31.587 (65,81%) / 16.413 (34,19%) |
| Survived chia ra | still_operating 14.432 (87,93%), acquired 1.971 (12,01%), ipo 10 (0,06%) |
| Tổng vốn huy động | 77.163.873.000 USD |
| Startup theo nhóm ngành (tỷ lệ thất bại) | Technology & Life Sciences 23.074 (66,17%); Commerce & Platforms 10.148 (68,79%); Physical Industries & Services 14.778 (63,20%) |
| Startup theo giai đoạn thành lập | 2008-2012: 16.965; 2013-2017: 17.351; 2018-2021: 13.684 |
| Startup theo lộ trình vốn | bootstrapped 20.318; vc_seed 11.473; angel 10.556; vc_series_a_plus 5.653 |
| Tỷ lệ thất bại theo lộ trình | vc_series_a_plus 82,84%; vc_seed 69,67%; angel 66,54%; bootstrapped 58,50% |
| Ngành đông nhất / thất bại cao nhất / thấp nhất | tech_saas 7.709 / ecommerce 69,94% / agriculture 59,59% |
| Lý do thất bại số 1–3 | no_market_need 39,18%; ran_out_of_cash 28,43%; team_conflict 12,69% (cộng 80,30%) |
| PMF thấp vs cao | 80,63% vs 46,66% thất bại |
| Runway < 6 tháng | 77,65% thất bại |
| Mô hình chọn | Logistic Regression, ROC-AUC 0,7233 |
| Kho dữ liệu | 1 Fact (48.000 dòng) + 6 Dim; Cube 6 chiều, 14 độ đo, 15 calculated members, 3 hierarchy |

---

## 16. Từ điển thuật ngữ bằng lời thường

Đọc cột **hiểu nhanh** trước, sau đó thử tự nói cột **trong đồ án** mà không nhìn. Một thuật ngữ chỉ thật sự thuộc khi bạn giải thích được nó tác động đến con số cuối cùng thế nào.

### 16.1. Dữ liệu và kho dữ liệu

| Thuật ngữ | Hiểu nhanh, dễ nhớ | Trong đồ án này |
|---|---|---|
| Dữ liệu nguồn (raw data) | Bản ghi ban đầu, chưa được nhóm biến đổi. | CSV 48.000 dòng, 30 cột trong `Data/Raw`. Không sửa trực tiếp bản gốc. |
| Data dictionary | “Từ điển” nói mỗi cột là gì, kiểu và giá trị có thể có. | `Data/Raw/data_dictionary_startup.csv`; mở khi không chắc mã 0/1/2 có nghĩa gì. |
| Bản ghi (row/record) | Một hàng dữ liệu. Phải hỏi hàng đó đại diện cho cái gì. | Một hàng CSV và một hàng Fact đều đại diện một startup. |
| Trường (column/field) | Một đặc điểm của hàng. | `funding_path`, `failed`, `monthly_burn_rate`. |
| NULL | Chưa biết hoặc không có giá trị; **không đồng nghĩa số 0**. | Nguồn hiện tại không có NULL; chính sách dự phòng cần phân biệt số đo thiếu và thuộc tính chiều thiếu. |
| Làm sạch (cleansing) | Kiểm và sửa dữ liệu theo quy tắc công khai để có đầu vào nhất quán. | Python kiểm thiếu/trùng, bỏ `weekly_hours`, đổi kiểu và lọc năm. Không “làm đẹp” tỷ lệ thất bại. |
| ETL | Extract = lấy, Transform = đổi, Load = nạp. | Python chuẩn bị CSV sạch; SSIS đọc và nạp vào SQL Server DW. |
| Data warehouse (DW) | Cơ sở dữ liệu được tổ chức cho phân tích nhiều góc nhìn, không phải màn hình nhập liệu hằng ngày. | `StartupSurvival_DW` gồm một Fact và sáu Dim. |
| OLTP / OLAP | OLTP lưu giao dịch; OLAP tổng hợp để trả lời câu hỏi phân tích. | Đồ án đi theo OLAP. Nguồn là bộ dữ liệu startup, không phải hệ thống bán hàng OLTP thật. |
| Grain | “Một dòng Fact nghĩa là gì?”; đây là câu phải chốt trước mọi phép đếm. | Một dòng `Fact_Startup` = một startup trong cả vòng đời. Không phải một lần gọi vốn. |
| Fact table | Bảng ở giữa giữ sự kiện, số đo và khóa nối. | `Fact_Startup` giữ vốn, burn, PMF, cờ thất bại và sáu khóa Dim. |
| Dimension (Dim) | Bảng mô tả góc nhìn để lọc, chia nhóm và đi sâu. | `Dim_Industry` giúp hỏi “ngành nào”; `Dim_Funding` giúp hỏi “lộ trình vốn nào”. |
| Star schema | Fact ở giữa, Dim nối trực tiếp xung quanh như hình sao. | Sáu Dim nối thẳng `Fact_Startup`; không tạo chuỗi nhiều bảng chiều kiểu bông tuyết. |
| Measure | Một con số dùng để tổng hợp ở từng nhóm. | `Fact Startup Count`, `Total Raised Usd`, `Failure Rate %`. |
| Khóa chính / khóa ngoại | Khóa chính nhận diện dòng ở một bảng; khóa ngoại chỉ đến dòng của bảng khác. | `industry_key` là khóa chính ở Dim và khóa ngoại ở Fact. |
| Surrogate key | Mã số nội bộ do kho tạo, không mang nghĩa nghiệp vụ. | `industry_key` là số tự tăng; tên `tech_saas` là giá trị nghiệp vụ. |
| Degenerate key | Mã giao dịch/đối tượng nằm ngay ở Fact vì không có mô tả riêng cần một Dim. | `startup_id` nằm trong Fact và có ràng buộc duy nhất. |
| Unknown member | Dòng dự phòng trong Dim khi không biết giá trị. | DDL có khóa −1. Sự tồn tại của dòng này **không tự động** bảo đảm mọi Lookup lỗi sẽ được gán −1. |
| Cardinality | Quan hệ “một hay nhiều” giữa các bảng. | Một dòng `Dim_Industry` có thể liên hệ nhiều startup; mỗi Fact trỏ đến một dòng ngành. |
| Data lineage | Đường đi của một cột từ nguồn tới con số báo cáo. | `failed` trong CSV → Fact → measure `Failed` → tỷ lệ trên Cube/biểu đồ. |

### 16.2. SSIS, SSAS, MDX và báo biểu

| Thuật ngữ | Hiểu nhanh, dễ nhớ | Trong đồ án này |
|---|---|---|
| SSIS / package | Công cụ / “kịch bản” chuyển dữ liệu của Microsoft. | `Package.dtsx` reset kho, nạp sáu Dim rồi nạp Fact. |
| Control Flow | Lịch các việc lớn và quan hệ trước–sau. | Reset → Dim → Fact. |
| Data Flow | Đường đi của từng dòng dữ liệu trong một việc nạp. | Flat File Source → Sort/Conversion/Lookup → OLE DB Destination. |
| Precedence constraint | Mũi tên nói việc sau chỉ chạy khi điều kiện việc trước đạt. | Fact cần chờ các Dim nạp xong để tra khóa. |
| Lookup | Tra bảng tham chiếu để đổi giá trị nguồn sang khóa kho. | Từ `funding_path = angel` tìm `funding_key` của `Dim_Funding`. |
| Full cache | Nạp trước bảng tra vào bộ nhớ rồi tìm nhiều lần. | Phù hợp bảng Dim nhỏ của đồ án; không phải nạp tất cả Fact vào cache. |
| SSAS / Cube | Công cụ / mô hình đặt measure vào nhiều chiều để hỏi nhanh theo nhóm. | Database `StartupSurvival_SSAS`, Cube `[Startup Cube]`. |
| Data Source / DSV | Kết nối đến DW / sơ đồ nhìn thấy các bảng, quan hệ và cột tính của Cube. | DSV có 7 bảng và Named Calculations cho sector, period, outcome. |
| Named Calculation | Cột tính ở cấp **một dòng** trong DSV. | Từ ngành tạo `sector_name`; không phải tỷ lệ sau tổng hợp. |
| Calculated Member | Công thức tính **một ô sau khi đã tổng hợp** trong Cube. | `Failure Rate % = Failed / Fact Startup Count` tại nhóm đang xem. |
| Process Cube | Đọc lại dữ liệu DW và cập nhật cấu trúc/tổng hợp trong SSAS. | DW đổi thì cần Process trước khi tin số mới trong Cube. |
| Hierarchy | Đường đi từ nhóm rộng xuống nhóm hẹp. | `Analysis Sector → Industry`, `Founding Period → Founding Year`. |
| Attribute relationship | Khai báo quan hệ tự nhiên giữa các cấp để tổng hợp/đi sâu đúng. | Một Industry thuộc một Analysis Sector. |
| MDX | Ngôn ngữ đặt measure lên trục và chọn thành viên chiều của Cube. | 15 file `MDXQuery1.mdx` … `MDXQuery15.mdx`. |
| Member / set / tuple | Một thành viên / một tập / một tọa độ kết hợp nhiều chiều. | `angel` là member; `{angel, vc_seed}` là set; `(angel, 2021)` là tuple. |
| `ON COLUMNS` / `ON ROWS` | Con số nằm ngang / nhóm nằm dọc của bảng kết quả MDX. | Q5 đặt `Total Raised Usd` ở cột, top 3 ngành ở hàng. |
| `WHERE` (slicer) | Giữ một lát Cube cho toàn truy vấn; khác điều kiện SQL trên từng dòng thô. | Xem riêng startup có `Premature Scaling = 1`. |
| `NON EMPTY` | Ẩn hàng/cột không có ô kết quả. | Giúp bỏ Unknown rỗng sau khi tính; không thay cho `FILTER` theo điều kiện nghiệp vụ. |
| Slice / dice | Chọn một giá trị / chọn nhiều điều kiện để nhìn một phần dữ liệu. | Xem một năm / xem năm + ngành + vốn. |
| Drill-down / roll-up | Đi từ nhóm rộng xuống nhỏ / gộp ngược lên. | Sector → Industry / Industry → Sector. |
| Drill-through | Mở các dòng hoặc trang chi tiết đằng sau một số tổng. | PBI02/PBI03 có trang `Segment details`. |
| Pivot | Đổi góc nhìn bằng cách đảo hàng/cột, không đổi dữ liệu gốc. | Đổi Industry từ hàng sang cột trong matrix hoặc Pivot Table. |
| Power BI Live / Import | Live hỏi nguồn mỗi lần; Import giữ bản dữ liệu trong model, phải refresh khi nguồn đổi. | PBI00 Live tới Cube; PBI01–03 Import từ DW. |
| Snapshot | Bản chụp dữ liệu ở một thời điểm. | Looker LS01–03 dùng CSV xuất từ DW; không tự cập nhật khi DW đổi. |

### 16.3. Khai phá dữ liệu và cách đọc kết quả

| Thuật ngữ | Hiểu nhanh, dễ nhớ | Trong đồ án này |
|---|---|---|
| Feature / label | Đặc điểm dùng để dự đoán / đáp án muốn đoán. | 20 feature từ DW; `failed` là label 1/0. |
| Data leakage | Lỡ đưa “đáp án tương lai” vào đầu vào nên điểm đẹp giả. | Loại `outcome`, `failure_reason`, `years_to_outcome`, `survived_5y`; còn phải kiểm **thời điểm đo** các feature khác. |
| Train / test | Phần để học / phần để kiểm độc lập một lần. | 38.400 / 9.600 dòng, chia phân tầng `failed`. |
| Stratified split | Chia sao cho tỷ lệ hai nhãn gần giống ở train và test. | Tránh một phần vô tình có quá ít startup không thất bại. |
| Cross-validation (CV) | Thử nhiều lượt chia trên train để chọn mô hình/siêu tham số. | 5-fold trên train, không dùng test để chọn. |
| Pipeline | Đóng gói bước biến đổi và mô hình để train/test đi đúng cùng luồng. | One-Hot, StandardScaler (với Logistic), rồi mô hình. |
| One-Hot Encoding | Đổi một nhãn chữ thành nhiều cột cờ 0/1. | `funding_path` và `industry` để thuật toán đọc được. |
| Logistic Regression | Mô hình phân loại cho xác suất và hệ số dễ giải thích. | Được chọn trong ba mô hình chính; test ROC-AUC 0,7233 trong lần đánh giá đã ghi. |
| Decision Tree | Chuỗi câu hỏi “nếu… thì…” chia dữ liệu thành nhóm. | Dễ kể luật nhưng test ROC-AUC thấp hơn Logistic ở lần thử này. |
| Gradient Boosting | Nhiều cây nhỏ sửa lỗi dần cho nhau. | Mô hình thứ ba để so sánh, không phải mô hình được chọn. |
| Accuracy | Tỷ lệ dự đoán đúng trên tất cả dòng. | Dễ gây ảo tưởng khi 65,81% mẫu là thất bại. |
| Precision / Recall | Trong các ca báo thất bại, bao nhiêu đúng / trong các ca thật sự thất bại, tìm ra bao nhiêu. | Hai chỉ số thay đổi theo ngưỡng 0,5; cần nói rõ đang xem nhãn `failed=1`. |
| ROC-AUC | Khả năng xếp một ca thất bại cao rủi ro hơn một ca không thất bại qua nhiều ngưỡng. | 0,5 gần đoán ngẫu nhiên, 1,0 lý tưởng; 0,7233 là khả năng vừa phải trên test hiện tại. |
| Tương quan / nhân quả | Hai thứ đi cùng nhau / một thứ làm thứ kia thay đổi. | Báo biểu và mô hình cho **mối liên hệ trong dữ liệu mô phỏng**, chưa chứng minh nguyên nhân. |

**Ba cặp dễ nhầm cần tự nói lại:** Fact khác Dim (đếm cái gì / chia theo gì); SSIS khác SSAS (nạp kho / phân tích kho); accuracy khác ROC-AUC (đúng ở một ngưỡng / khả năng xếp hạng qua nhiều ngưỡng).

---

## 17. Đi theo một startup từ CSV đến kết luận

Phần này dùng một **hàng minh họa giả định** để thấy đường đi; `ST-DEMO` và các số ví dụ **không phải hàng thật của bộ dữ liệu**. Khi báo cáo số liệu thật, dùng các tổng đã đối chiếu ở mục 15.

### 17.1. Câu hỏi nghiệp vụ trước khi mở phần mềm

Giả sử giảng viên hỏi: “Ngành `tech_saas` có bao nhiêu startup, gọi vốn bao nhiêu và tỷ lệ thất bại thế nào?” Ta cần ba con số khác nhau: số startup, tổng vốn, số startup thất bại; sau đó tỷ lệ = số thất bại / số startup. Cần chia theo **ngành**, tức một Dimension. Không thể trả lời bằng cách cộng các tỷ lệ ngành hoặc đếm dòng của một bảng Dim.

### 17.2. Hàng nguồn và làm sạch

Hình dung một hàng CSV: `startup_id=ST-DEMO`, `industry=tech_saas`, `funding_path=angel`, `founding_year=2015`, `years_to_outcome=4`, `total_raised_usd=1000000`, `failed=1`. Các cột còn lại giữ đúng kiểu/miền của nguồn. Python ở [`data_cleansing.py`](../../Source/Python_Cleansing/data_cleansing.py) đọc CSV, in kiểm tra thiếu/trùng, bỏ `weekly_hours`, đổi kiểu năm/vốn/burn, chỉ giữ năm 2008–2021 rồi ghi CSV sạch. Hàng minh họa vẫn là **một** hàng; bỏ một cột không có nghĩa bỏ startup.

Tự hỏi: “Nếu ID `ST-DEMO` xuất hiện hai lần thì sao?” Script giữ một dòng theo `startup_id`. Nếu hai dòng khác nội dung, quy tắc `drop_duplicates` hiện tại giữ dòng đầu; cần xem nguồn để quyết định dòng nào đúng, không mặc định hai dòng là hai startup.

### 17.3. Thiết kế Fact và Dim

Trong [DDL](../../Database/DDL_Create_Tables.sql), `Fact_Startup` có sáu khóa ngoại. `tech_saas` sẽ nằm trong `Dim_Industry`, `angel` trong `Dim_Funding`; Fact lưu **khóa số** trỏ tới hai dòng đó, không lặp lại toàn bộ chữ mô tả ở từng hàng. `Dim_Time` giữ cặp năm thành lập và năm kết cục; với ví dụ trên, biểu thức package tính `outcome_year = 2015 + 4 = 2019` rồi Lookup theo **cả hai năm**. `startup_id` ở Fact có `UNIQUE`, giúp bảo vệ grain một startup.

Đừng gọi `total_raised_usd` là “doanh thu”: đó là **vốn huy động**. `monthly_burn_rate` là mức chi tiền mỗi tháng, `runway_months` là số tháng nguồn tiền còn đủ theo giả định dữ liệu; hai số này không có cùng đơn vị và không được cộng vào nhau.

### 17.4. Nạp bằng SSIS và kiểm số dòng

Trong [`Package.dtsx`](../../Source/SSIS_Startup_ETL/StartupSurvival_SSIS/StartupSurvival_SSIS/Package.dtsx), Control Flow reset dữ liệu nạp cũ rồi tạo các giá trị Dim duy nhất. Data Flow Fact đọc lại CSV sạch; sáu Lookup đổi các thuộc tính của hàng thành sáu khóa Dim và nạp một dòng Fact. Kiểm sau nạp:

```sql
SELECT COUNT(*) AS fact_rows, COUNT(DISTINCT startup_id) AS distinct_startups,
       SUM(failed) AS failed_startups
FROM dbo.Fact_Startup;
```

Ở bộ dữ liệu đã báo cáo: `fact_rows = distinct_startups = 48000`, `failed_startups = 31587`. Nếu `COUNT(*) > COUNT(DISTINCT startup_id)`, grain đã hỏng; nếu Fact ít hơn CSV sạch, kiểm nhánh Lookup không khớp và lỗi nạp. Đây là truy vấn **chỉ đọc** để đối chiếu, không chạy reset kho trong buổi báo cáo nếu không được yêu cầu.

### 17.5. Cube biến dòng Fact thành ô phân tích

SSAS đọc Fact và Dim qua Data Source/DSV. Tại ô “`tech_saas` × `Total Raised Usd`”, Cube cộng `total_raised_usd` của **những Fact có industry_key trỏ tới tech_saas**. Tại ô “`tech_saas` × `Failure Rate %`”, Cube tính `SUM(failed) / COUNT(startup_id)` trên cùng nhóm. Hai ô dùng chung hàng Fact nhưng phép tổng hợp khác nhau.

Ví dụ **toán học giả định**: một nhóm có ba startup, cờ thất bại `1, 0, 1`; `Failed = 2`, `Fact Startup Count = 3`, `Failure Rate % = 2/3 ≈ 66,67%`. Nếu chia nhóm thành A gồm 2/2 và B gồm 0/1, tỷ lệ chung vẫn 2/3, không lấy trung bình `(100% + 0%)/2 = 50%`.

MDX thật ở [Q5](../../Source/SSAS_Startup_Cube/Query/MDX/MDXQuery5.mdx) dùng `TopCount(Industry.Members, 3, [Measures].[Total Raised Usd])`: lấy ba ngành có **tổng vốn** lớn nhất, không phải ba ngành có nhiều startup nhất hay tỷ lệ thất bại cao nhất. Đổi measure xếp hạng thì câu hỏi và kết quả đổi theo.

### 17.6. Báo biểu và mô hình dùng cùng dữ liệu theo cách khác nhau

- [PBI00](../Reporting/PBI00.md) kết nối Live tới Cube: số trên trang phụ thuộc Cube đã Process. PBI01–03 Import các bảng: khi DW đổi cần refresh bản Import. LS01–03 dùng snapshot CSV: phải xuất lại snapshot, kiểm grain và cập nhật nguồn mới có số mới.
- Báo biểu trả lời “**nhóm nào** khác nhau?” bằng tổng/tỷ lệ và bộ lọc. Chương khai phá dữ liệu đưa mỗi startup thành một hàng feature để thử dự đoán `failed`. Đây là câu hỏi khác; ROC-AUC không phải tỷ lệ thất bại và không lấy từ Cube Browser.
- Nếu một biểu đồ hiện 65,81%, hãy lần ngược: `failed` ở CSV → `Fact_Startup.failed` → `SUM(failed)=31587` → mẫu số 48.000 → `31587/48000 ≈ 65,81%`. Nói được chuỗi này là hiểu số, không chỉ nhớ số.

### 17.7. Bài tập tự kiểm có đáp án

1. Một startup có hai lần gọi vốn. Trong thiết kế hiện tại, Fact có mấy hàng? **Một hàng**; `total_raised_usd` là tổng vốn của startup trong dữ liệu nguồn. Muốn phân tích từng vòng gọi vốn phải có nguồn và Fact giao dịch mới.
2. `Dim_Time` có `founding_year=2015` hai lần với `outcome_year=2019` và `2021`. Có phải lỗi trùng? **Không**: Dim này ở grain **cặp hai năm**, nên hai dòng khác nhau.
3. Một ngành có 100 startup, 70 thất bại; ngành khác 10 startup, 1 thất bại. Tỷ lệ chung? **71/110 = 64,55%**, không phải trung bình của 70% và 10%.
4. DW đã nạp lại nhưng Q5 vẫn số cũ. Kiểm gì đầu tiên? **Cube đã Process chưa?** Sau đó kiểm đúng SSAS database/cube và bộ lọc.
5. Q5 top 3 ngành theo vốn có nói ngành đó “sống sót tốt” không? **Không**: vốn và tỷ lệ thất bại là hai measure khác, cần truy vấn/biểu đồ khác để đánh giá liên hệ.

---

## 18. Kịch bản báo cáo và tự kiểm từng chương

### 18.1. Bài trình bày 5–7 phút theo đúng thứ tự

| Thời lượng gợi ý | Nói và chỉ vào đâu | Một câu chuyển ý dễ nhớ |
|---|---|---|
| 0:00–0:40 | Nêu bài toán, dữ liệu mô phỏng 48.000 startup, câu hỏi về đặc điểm đi kèm thất bại. | “Trước khi phân tích, nhóm phải thống nhất một startup là một bản ghi.” |
| 0:40–1:30 | CSV 30 cột → Python kiểm thiếu/trùng, bỏ `weekly_hours`, CSV sạch 29 cột. | “Dữ liệu sạch là đầu vào của kho, không phải kết quả phân tích cuối.” |
| 1:30–2:30 | Sơ đồ sao: một `Fact_Startup`/startup, sáu Dim, khóa nội bộ, số đo và cờ kết cục. | “Khi cấu trúc kho đã rõ, SSIS mới có thể nạp đúng khóa.” |
| 2:30–3:20 | Control Flow reset → nạp Dim → sáu Lookup → Fact; đối chứng 48.000 dòng, 31.587 thất bại. | “Kho giữ dòng chi tiết; Cube tổng hợp chúng theo góc nhìn.” |
| 3:20–4:20 | DSV, ba hierarchy, `Failure Rate %`; mở Q1 hoặc Q5 và giải thích hàng/cột/measure. | “Truy vấn cho số; báo biểu làm số đó dễ so sánh và giải thích.” |
| 4:20–5:20 | Chọn 1–2 trang PBI/LS, nói đúng tử số, mẫu số và một phát hiện kèm phạm vi lọc. | “Phân tích nhóm cho thấy liên hệ; nhóm còn thử mô hình ở cấp startup.” |
| 5:20–6:20 | Ba mô hình, chia train/test, ROC-AUC 0,7233 của Logistic; giới hạn thời điểm feature và dữ liệu mô phỏng. | “Kết luận chỉ đúng trong mẫu và điều kiện đánh giá hiện có.” |

**Bài nói mẫu ngắn:** “Nhóm dùng bộ dữ liệu mô phỏng 48.000 startup để phân tích những đặc điểm đi kèm thất bại. Python kiểm tra và làm sạch CSV; SSIS nạp vào SQL Server theo lược đồ sao với một dòng Fact cho một startup và sáu chiều mô tả. SSAS dựng `Startup Cube` để nhóm theo ngành, năm, vốn, đội ngũ, thực thi và kết cục. Chúng em kiểm số bằng truy vấn MDX, rồi trình bày bằng Power BI và Looker. Trong mẫu có 31.587 startup thất bại, khoảng 65,81%. Chương khai phá so sánh ba mô hình; Logistic Regression có ROC-AUC kiểm thử 0,7233 trong lần đánh giá đã ghi. Vì dữ liệu mô phỏng và thời điểm đo một số biến chưa xác nhận, nhóm xem đây là phân tích liên hệ, chưa khẳng định quan hệ nhân quả hay khả năng triển khai dự đoán sớm ngoài đời.”

### 18.2. Trước buổi báo cáo: tự trả lời theo từng chặng

| Chặng | Tự hỏi thành tiếng | Câu trả lời phải có |
|---|---|---|
| Nguồn | Một hàng CSV là gì, có bao nhiêu cột/dòng, dữ liệu thật hay mô phỏng? | Một startup; 48.000 × 30; mô phỏng. |
| Làm sạch | Bỏ cột nào, vì sao còn 29 cột, xử lý NULL hiện tại ra sao? | `weekly_hours`; không có NULL hiện tại; không nói đã điền mọi số thiếu bằng 0. |
| Kho | Grain Fact, sáu Dim và ý nghĩa `Dim_Time`? | Một startup; Time/Industry/Funding/Founder/Execution/Outcome; Time là cặp năm. |
| SSIS | Vì sao Dim trước Fact, Lookup_Time dùng gì, chạy lại có rủi ro gì? | Fact cần khóa Dim; hai năm; reset kho đang có nên phải đúng môi trường. |
| SSAS | Named Calculation khác Calculated Member? Process khi nào? | Cột cấp dòng khác công thức trên ô tổng hợp; DW đổi thì Process. |
| MDX | Q5 xếp theo gì? `NON EMPTY` và `FILTER` khác gì? | Tổng vốn; bỏ ô rỗng khác lọc điều kiện. |
| Báo biểu | PBI00 khác PBI01–03 và LS01–03 ở nguồn/cập nhật? | Live Cube / Import / snapshot CSV. |
| Mining | Nhãn, feature, chia train/test, chỉ số chọn và giới hạn? | `failed`; 20 feature; 80/20; ROC-AUC; thời điểm feature chưa chắc là trước kết cục. |

### 18.3. Câu hỏi phản biện nâng cao và cách trả lời trung thực

1. **“Vì sao gọi là kho dữ liệu nếu chỉ có một CSV?”** – Nhóm tổ chức dữ liệu theo Fact/Dim, khóa, ETL và Cube để luyện quy trình OLAP. Nguồn chỉ là một CSV mô phỏng; đồ án chưa chứng minh tích hợp nhiều hệ thống thực tế.
2. **“Có phân tích được vốn theo từng năm gọi vốn không?”** – Chưa. `total_raised_usd` là số tổng ở grain startup; `Dim_Time` giữ năm thành lập/kết cục, không có ngày của từng vòng vốn. Q12 cộng theo **năm thành lập**, không phải vốn phát sinh trong năm đó.
3. **“Có dự đoán được startup mới thành lập sẽ thất bại?”** – Chưa thể khẳng định. Cần kiểm thời điểm đo của toàn bộ feature; vốn tổng, burn, runway, PMF có thể xuất hiện sau khi thành lập. Kết quả hiện tại là đánh giá trên tập dữ liệu được chia ngẫu nhiên.
4. **“Dòng Unknown −1 đã xử lý hết NULL chưa?”** – DDL có dòng dự phòng; nguồn hiện không có NULL. Code Python chỉ điền `Unknown` cho bốn cột chuỗi; cần kiểm nhánh Lookup và thử với dữ liệu mới có NULL trước khi khẳng định chống lỗi hoàn chỉnh.
5. **“Vì sao không lấy `AVG(failed)`?”** – Với cờ 0/1 và không NULL, `AVG(failed)` có thể ra cùng tỷ lệ. Nhóm dùng `SUM(failed)/COUNT(startup)` để tử số/mẫu số minh bạch và tái sử dụng nhất quán trên Cube/báo biểu.
6. **“ROC-AUC 0,7233 nghĩa là đúng 72,33% startup?”** – Không. Đó là khả năng xếp hạng cặp ca thất bại/không thất bại, không phải accuracy ở ngưỡng 0,5.
7. **“Nếu lấy trung bình 11 tỷ lệ ngành, có ra 65,81% không?”** – Không nhất thiết; ngành có số startup khác nhau. Phải lấy tổng thất bại chia tổng startup sau khi gộp.
8. **“Một biểu đồ khác số Cube, kiểm theo thứ tự nào?”** – Kiểm cùng phạm vi lọc và định nghĩa measure → grain/ID trùng → thời điểm snapshot/refresh/Process → quan hệ model và phép tính.
9. **“`vc_series_a_plus` thất bại cao hơn, có nên kết luận VC gây thất bại?”** – Không. Startup nhận VC có thể khác về tuổi, ngành, quy mô và rủi ro sẵn có; kết quả là liên hệ trong mẫu, không phải thí nghiệm nhân quả.
10. **“Vì sao không đưa `outcome` vào mô hình?”** – `outcome` chính là trạng thái kết cục; dùng nó để đoán `failed` là lộ đáp án.

### 18.4. Cách trình diễn khi có và khi không có server

- **Có SQL Server và SSAS:** mở sơ đồ sao → chạy truy vấn `COUNT(*)/COUNT(DISTINCT)/SUM(failed)` chỉ đọc → mở Cube Browser hoặc Q5 MDX → mở PBI00 và một báo biểu phân tích → giải thích tử/mẫu. Không reset, deploy hay Process trong lúc báo cáo trừ khi đã chuẩn bị môi trường riêng.
- **Không có server:** mở DDL, package, file `MDXQuery5.mdx`, ảnh/báo cáo đã lưu và tài liệu kết quả kiểm chứng. Nói rõ đang trình bày **bằng chứng đã lưu**, không gọi đó là truy vấn live. Power BI Import có thể mở offline; PBI00 Live cần Cube, Looker cần quyền và kết nối tương ứng.
- **Máy demo khác máy phát triển:** thử trước đường dẫn file, SQL/SSAS instance, quyền mở Looker, refresh/Process và độ phân giải màn hình. Nếu chưa thử, chuẩn bị ảnh/bảng kết quả để trình bày đúng phạm vi bằng chứng.

---

## 19. Phạm vi đã kiểm và các giới hạn phải nói đúng

| Khẳng định | Cơ sở trong repo | Cách nói chính xác |
|---|---|---|
| 48.000 startup, 31.587 thất bại | CSV sạch, Fact/Cube và bảng đối chứng trong mục 15 | “Đây là tổng của bộ dữ liệu đã phân tích.” Không suy rộng thành tỷ lệ thất bại của mọi startup ngoài đời. |
| Fact một dòng/startup | [DDL](../../Database/DDL_Create_Tables.sql) có `UNIQUE(startup_id)`; kết quả nạp đã ghi ở mục 3–4 | “Thiết kế và lần nạp đã kiểm theo grain này.” |
| 15 MDX và 24 bài luyện | File `Source/SSAS_Startup_Cube/Query/MDX`, kết quả kiểm ngày 21/11/2026 ghi ở đầu tài liệu | “Đã chạy trong lần kiểm cũ; hôm nay không tự coi là đã chạy lại trên Cube mới.” |
| Bảy báo biểu | [hồ sơ Reporting](../Reporting/HANDOFF_REPORTING.md) và các file PBI00–03/LS01–03 | “Các phát hiện trong tài liệu thuộc mốc hồ sơ đã ghi.” Ba PBIX PBI01–03 đang có sửa đổi cục bộ chưa được đối chiếu lại trong lượt cập nhật tài liệu này. |
| ROC-AUC 0,7233 | [bản thảo Chương 5](../DATA_MINING_BAN_THAO_CHUONG_5.md), [mã mô hình](../../Source/DataMining/dm_baseline.py) | “Kết quả test trong lần chạy đã ghi”; chưa đánh giá theo thời gian hoặc trên startup ngoài bộ dữ liệu. |
| Dự đoán sớm | Chưa có cột thời điểm đo cho mọi feature | Chỉ nêu như **hướng ứng dụng cần kiểm chứng**, không phải tính năng đã triển khai. |

**Quy tắc trả lời khi không chắc:** chỉ vào file/ô số nguồn, nói phần đã xác nhận, rồi nói phần cần kiểm thêm. Không đoán tên measure, không gộp số của đề thi bất động sản/du lịch/bán sách với số của đồ án Startup Survival.
