# Ôn tập bảo vệ đồ án IS217 – Phân tích khả năng sống sót của startup

Tài liệu dành cho thành viên chưa nắm đồ án: đọc từ đầu đến cuối là hiểu **làm gì, làm thế nào, vì sao làm vậy, kết quả ra sao**, và **tự viết được câu MDX khi giảng viên ra đề tại chỗ**.

- Mọi tên bảng, tên cột, tên chiều, tên độ đo trong tài liệu được lấy trực tiếp từ project (`Database/DDL_Create_Tables.sql`, `Source/SSIS_Startup_ETL/.../Package.dtsx`, `Source/SSAS_Startup_Cube/.../*.dim`, `Startup Cube.cube`).
- **Mọi câu MDX và kết quả trong tài liệu đã được chạy thật** trên Cube `StartupSurvival_SSAS` tại máy (localhost) ngày 21/11/2026. Số trong bảng kết quả là số Cube trả về.
- Báo cáo Word tương ứng: `Reports/IS217.R11_24521769_24521776.docx`.

**Cách đọc nhanh nếu chỉ có 1 giờ:** mục 1 → mục 6 (tra cứu tên Cube) → mục 7 (MDX căn bản) → mục 10 (quy trình làm đề MDX tại chỗ) → mục 13 (câu hỏi phản biện).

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
4. Chính sách giá trị thiếu (để phòng các lần nạp sau): độ đo giữ NULL, không điền 0; thuộc tính chiều ánh xạ về thành viên Unknown (khóa −1).
5. Loại dòng trùng `startup_id`: không có dòng trùng.
6. Chuẩn hóa kiểu: năm là số nguyên, tiền và điểm là số thực.
7. Lọc phạm vi 2008–2021.
8. Xuất `Data/Processed/startup_survival_cleaned.csv` (48.000 dòng) làm đầu vào SSIS.

> Nếu bị hỏi "dữ liệu có NULL không, xử lý thế nào": nguồn **không có NULL**; nhóm vẫn đặt chính sách (độ đo giữ NULL, thuộc tính chiều về Unknown = −1) để ETL không gãy nếu lần sau có dữ liệu thiếu.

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
- Mỗi bảng chiều có sẵn **một dòng khóa −1** (`Unknown Industry`, `Unknown Funding`, …) để dòng Fact không bao giờ mất liên kết khi dữ liệu nguồn thiếu.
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

- **`SQL_Reset_DW_Data` (Execute SQL Task)** chạy `Database/Reset_DW_Data.sql` trong một transaction: `TRUNCATE` Fact, `DELETE` các Dim nhưng **giữ dòng khóa −1**, `DBCC CHECKIDENT … RESEED, 0` để khóa mới bắt đầu lại từ 1. Nhờ vậy package **chạy lại nhiều lần vẫn cho cùng kết quả (idempotent)**, không nhân đôi dữ liệu.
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

**Dữ liệu:** truy vấn chỉ đọc từ kho (`Source/DataMining/dw_features.sql`: JOIN Fact với 5 Dim, không JOIN `Dim_Outcome`) → 48.000 dòng, **20 thuộc tính**. Đối chiếu với file sạch: khớp 100%.

**Loại khỏi đầu vào:** `startup_id` (định danh); `outcome`, `failure_reason`, `years_to_outcome`, `survived_5y` (**rò rỉ đáp án** – chỉ biết sau kết cục); các khóa `*_key`.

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
- Với `class_weight = 'balanced'`, recall lớp không thất bại tăng từ 37,5% lên 68,1%, ROC-AUC gần như không đổi.
- Hạn chế: dữ liệu mô phỏng; kho chưa có 3 biến vĩ mô (thử thêm 3 biến từ file nguồn thì ROC-AUC tăng lên 0,7421).

Code: `Source/DataMining/dm_baseline.py` (mô hình), `dm_figures.py` (12 hình). Chạy lại: xem cuối `Document/DATA_MINING_BAN_THAO_CHUONG_5.md`.

---

## 13. Câu hỏi phản biện thường gặp và cách trả lời

**Về kho dữ liệu**

1. *Grain của Fact là gì?* – Một dòng một startup; có ràng buộc `UNIQUE(startup_id)`.
2. *Vì sao `startup_id` nằm trong Fact mà không có Dim riêng?* – Là khóa suy biến: chỉ để định danh, không có thuộc tính mô tả nào khác để làm bảng chiều.
3. *Vì sao dùng surrogate key?* – Độc lập với mã nguồn, khóa số nhỏ giúp nối nhanh, cho phép có dòng Unknown (−1) và mở rộng sang lưu lịch sử thay đổi (SCD) sau này.
4. *Dòng −1 để làm gì?* – Giữ toàn vẹn tham chiếu: dòng Fact có giá trị thiếu vẫn nối được vào Unknown thay vì bị loại.
5. *Vì sao `Dim_Founder` lớn (23.694 dòng)?* – Là tổ hợp duy nhất của 5 thuộc tính nhà sáng lập; nhiều tuổi và số năm kinh nghiệm khác nhau nên nhiều tổ hợp.
6. *Star hay snowflake?* – Star. Nhóm ngành (sector) không tách bảng riêng mà là Named Calculation trong DSV.
7. *Độ đo nào cộng được, độ đo nào không?* – Xem mục 3.5.

**Về SSIS**

8. *Chạy lại package có bị trùng dữ liệu không?* – Không. `SQL_Reset_DW_Data` xóa Fact, xóa Dim (giữ −1) và reseed trong một transaction trước khi nạp.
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
25. *Rò rỉ dữ liệu (data leakage) là gì, nhóm tránh thế nào?* – Dùng thông tin chỉ có sau kết cục; nhóm loại `outcome`, `failure_reason`, `years_to_outcome`, `survived_5y`.
26. *Vì sao không dùng `survived_5y` làm nhãn?* – Nhãn mơ hồ: 7.921 startup có `survived_5y = 1` nhưng vẫn thất bại sau năm thứ 5.
27. *Mô hình dùng vào ra quyết định thế nào?* – Chấm P(failed) cho startup mới nạp vào kho, xếp hạng rủi ro, xem kèm PBI02/PBI03.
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
