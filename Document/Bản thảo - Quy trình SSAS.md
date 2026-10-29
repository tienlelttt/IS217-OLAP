# CHƯƠNG 3. QUÁ TRÌNH PHÂN TÍCH DỮ LIỆU ĐA CHIỀU (SSAS & OLAP)

## 3.1\. CHUẨN BỊ CÔNG CỤ

Để triển khai hệ thống phân tích dữ liệu đa chiều (Online Analytical Processing - OLAP) cho Kho dữ liệu Phân tích Khả năng Sống sót của Startup, nhóm thực hiện sử dụng bộ công cụ nằm trong hệ sinh thái **Microsoft SQL Server Business Intelligence (MSBI)**.

### 3.1.1\. Cài đặt Microsoft Analysis Services Projects trong Visual Studio

1. **Yêu cầu môi trường:** Đã cài đặt **Microsoft Visual Studio 2022** (phiên bản Community, Professional hoặc Enterprise).
2. **Thao tác cài đặt Extension:**  
  * Mở Visual Studio 2022 ➔ Vào menu **Extensions** ➔ Chọn **Manage Extensions**.
  * Tại ô tìm kiếm, nhập từ khóa **`Microsoft Analysis Services Projects`**.
  * Bấm **Download** để tải gói mở rộng, sau đó đóng tất cả cửa sổ Visual Studio để trình cài đặt VSIX Installer thực thi tự động.
  * Sau khi hoàn tất cài đặt, Visual Studio sẽ sẵn sàng các mẫu Template dành cho thiết kế và quản trị dự án SSAS.

### 3.1.2\. Cài đặt Analysis Services cho Microsoft SQL Server

1. **Cấu hình SQL Server Instance:**  
  * Chạy tệp **`Setup.exe`** của SQL Server 2022 / 2019 ➔ Chọn mục **Installation** ➔ **New SQL Server stand-alone installation or add features to an existing installation**.
  * Tại màn hình **Feature Selection**, tick chọn mục **Analysis Services**.
2. **Lựa chọn Chế độ Server (Server Mode):**  
  * Tại màn hình **Analysis Services Configuration**, tích chọn chế độ **`Multidimensional and Data Mining Mode`** (Chế độ đa chiều mặc định phục vụ xây dựng OLAP Cubes và ngôn ngữ MDX).
  * Tại mục **Specify Server Administrators**, bấm **Add Current User** để cấp quyền quản trị tối cao cho tài khoản Windows hiện tại.
  * Bấm **Next** ➔ **Install** và chờ dịch vụ Analysis Services cài đặt hoàn tất (instance mặc định có tên dịch vụ `MSSQLServerOLAPService`; instance có tên dùng `MSOLAP$<TênInstance>`).
3. **Kiểm tra Dịch vụ (Service Verification):**  
  * Mở **SQL Server Management Studio (SSMS)**, chọn **Server type: Analysis Services**, nhập tên Server **`localhost`** (hoặc `localhost\SQL2022`) và bấm **Connect** để xác nhận dịch vụ SSAS đã khởi chạy thành công.

---

## 3.2. TẠO PROJECT SSAS

1. Mở Visual Studio đã cài extension **Microsoft Analysis Services Projects**.
2. Chọn **Create a new project** → mẫu **Analysis Services Multidimensional and Data Mining Project**.
3. Đặt tên project/solution là **StartupSurvival_SSAS**, chọn thư mục lưu → **Create**.
4. Xác nhận Solution Explorer có Data Sources, Data Source Views, Cubes và Dimensions. Đây là project Multidimensional; quy trình này không tạo Mining Structure.

> Template dùng chung có cụm “Data Mining”; các bước bên dưới chỉ dựng cube đa chiều.

## 3.3. TẠO DATA SOURCE

1. Nhấp phải **Data Sources** → **New Data Source** → **Next**.
2. Chọn **Create a data source based on an existing or new connection** → **New**.
3. Dùng cấu hình của project: provider **Microsoft OLE DB Driver for SQL Server (MSOLEDBSQL)**; Server **localhost**; Windows Authentication; database **StartupSurvival_DW**. Chọn **Test Connection**, chỉ tiếp tục khi thành công.
4. Ở **Impersonation Information**, chọn **Use the service account**. Tài khoản dịch vụ SSAS phải có quyền đọc StartupSurvival_DW.
5. Hoàn tất Wizard, đặt tên Data Source **StartupSurvival_DW**.

Data Source hiện dùng provider MSOLEDBSQL.1, server localhost, Windows Integrated Security và impersonation bằng tài khoản dịch vụ SSAS.

## 3.4. TẠO DATA SOURCE VIEW (DSV)

1. Nhấp phải **Data Source Views** → **New Data Source View**; chọn Data Source **StartupSurvival_DW**.
2. Thêm **Fact_Startup** và sáu dimension: **Dim_Time**, **Dim_Industry**, **Dim_Funding**, **Dim_Founder**, **Dim_Execution**, **Dim_Outcome**.
3. Chọn **Add Related Tables**. Kiểm tra Fact nối trực tiếp tới sáu dimension theo khóa ngoại; không nối Outcome Year với Founding Year.
4. Đặt tên **StartupSurvival_DSV** → **Finish**, lưu project.

### 3.4.1. Named Calculations trong DSV

Named Calculation là cột logic do DSV bổ sung; biểu thức được dùng khi SSAS truy vấn nguồn, không tạo cột vật lý trong SQL. Đây là bước tùy chọn. Chỉ cần tạo các cột được dimension, hierarchy hoặc truy vấn sử dụng. Trong DSV, nhấp phải bảng nguồn → **New Named Calculation** → nhập tên và biểu thức → **OK**. Với các cột dùng trong hierarchy bên dưới, tạo chúng trước khi tạo/cập nhật dimension.

Các cột dưới đây đang có trong DSV và được dùng cho hierarchy chính:

| Bảng | Named Calculation | Quy tắc trong DSV | Vai trò |
|---|---|---|---|
| Dim_Time | `founding_period_code` / `founding_period_name` | `time_key = -1`, `founding_year IS NULL` hoặc `founding_year <= 0` → mã `0`, tên `Unknown`; các khoảng 2008–2012, 2013–2017, 2018–2021 lần lượt → mã 2008, 2013, 2018 và tên khoảng tương ứng; còn lại → mã `9999`, tên `Outside study range`. | Tạo hierarchy Founding Cohorts; mã làm key, tên làm caption. |
| Dim_Industry | `sector_code` / `sector_name` | `industry_key = -1`, `industry IS NULL`, hoặc ngành `Unknown`/`Unknown Industry` → mã `0`, tên `Unknown`. `tech_saas`, `fintech`, `healthtech`, `biotech`, `consumer_app` → `10` / `Technology & Life Sciences`; `ecommerce`, `marketplace` → `20` / `Commerce & Platforms`; `hardware`, `food_bev`, `agriculture`, `services` → `30` / `Physical Industries & Services`; còn lại → `99` / `Unmapped`. | Tạo hierarchy Industry Breakdown; taxonomy nội bộ của đồ án, không phải chuẩn quốc tế. |
| Dim_Outcome | `outcome_status` | `outcome_key = -1`, NULL/rỗng/sau trim hoặc nhãn `Unknown` → `Unknown`; `outcome = 'failed'` sau trim → `Failed`; còn lại → `Survived`. | Cấp cha; chuẩn hóa chuỗi rỗng và khoảng trắng. |
| Dim_Outcome | `outcome_detail` | Cùng điều kiện Unknown → `Unknown`; nhánh Failed lấy `failure_reason` đã trim, NULL/rỗng thành `Unknown`; nhánh khác lấy `outcome` đã trim, NULL/rỗng thành `Unknown`. | Cấp chi tiết, không phát sinh key NULL/rỗng. |

Trong DSV chỉ giữ các Named Calculations phục vụ trực tiếp hierarchy hiện tại: `founding_period_code/name`, `sector_code/name` và `outcome_status/detail`. `time_span_desc` cùng `burn_to_runway_ratio` đã được xóa vì không phục vụ hierarchy, measure hay Q1–Q15; không cần tạo Named Calculation nếu không có yêu cầu phân tích cụ thể.

Các CASE chi tiết đã lưu trong DSV project. Cohort/sector kiểm tra surrogate key `-1` và dữ liệu thiếu; Industry còn nhận diện nhãn Unknown; Outcome trim khoảng trắng, kiểm tra khóa `-1`, NULL, chuỗi rỗng và nhãn `Unknown`. Mã `0` của sector/cohort là mã phân nhóm do Named Calculation trả về, không thay thế surrogate key mặc định `-1` trong dimension nguồn. Sau khi tạo/sửa, kiểm tra cột trong Data Source View Designer và lưu project.

## 3.5. MÔ TẢ SCHEMA VÀ XÂY DỰNG CUBE

### 3.5.1. Mô tả Star Schema

`Fact_Startup` có grain một dòng cho một startup. Bảng fact nối trực tiếp (1-Hop) tới sáu dimension qua `time_key`, `industry_key`, `funding_key`, `founder_key`, `execution_key` và `outcome_key`; các Named Calculations trong DSV chỉ bổ sung thuộc tính phân nhóm, không thay đổi grain. Mô hình này cho phép cắt lát theo các chiều và tổng hợp measures ở grain startup.

`total_raised_usd` là measure cộng được theo các nhóm startup. Hai cờ nhị phân `failed` và `survived_5y` được cộng để đếm số startup mang cờ 1. Các chỉ số như burn rate, runway và điểm số được trình bày dưới dạng trung bình đã tính trong Cube; không diễn giải tổng thô của chúng như một chỉ số trung bình.

**Hình 3.x. Lược đồ Star Schema trong Data Source View.** Chèn ảnh chụp cửa sổ `StartupSurvival_DSV` trong Visual Studio, thấy `Fact_Startup` nối trực tiếp với sáu dimension. Trước khi chụp, kiểm tra khóa nối và bảo đảm các quan hệ không nhân bản dòng fact.

### 3.5.2. Tạo Dimensions và Cube

#### 3.5.2.1. Tạo sáu Dimensions

Làm lần lượt: nhấp phải **Dimensions** → **New Dimension** → **Use an existing table** → chọn **StartupSurvival_DSV** và bảng dimension → chọn key, name column và thuộc tính mô tả → **Finish**. Trong Dimension Designer, kéo thêm cột từ Data Source View vào vùng Attributes khi cần.

| Dimension | Bảng / Key | Thuộc tính chính |
|---|---|---|
| Dim_Time | Dim_Time / Time Key (time_key) | Founding Year, Outcome Year, Founding Period |
| Dim_Industry | Key Attribute: ID=`Industry Key`, Name=`Industry`, KeyColumn=`industry_key`, NameColumn=`industry` | Analysis Sector; hierarchy dùng thuộc tính khóa ở cấp Industry |
| Dim_Funding | Dim_Funding / Funding Key (funding_key) | Funding Path |
| Dim_Founder | Dim_Founder / Founder Key (founder_key) | Founder Prior Exits, Prior Failures, Domain Experience Years, Technical Cofounder, Age Of Founder |
| Dim_Execution | Dim_Execution / Execution Key (execution_key) | Did Customer Validation, Premature Scaling |
| Dim_Outcome | Dim_Outcome / Outcome Key (outcome_key) | Outcome, Failure Reason, Outcome Group, Outcome Status, Outcome Detail |

Trong `Dim_Industry`, Key Attribute có ID `Industry Key`, thuộc tính Name là `Industry`, KeyColumn là `industry_key` và NameColumn là `industry`; vì vậy MDX tham chiếu `[Dim_Industry].[Industry]` là đúng tên thuộc tính. Hierarchy dùng thuộc tính khóa này ở cấp Industry. Với `Dim_Outcome`, hierarchy phân tích dùng `Outcome Status` và `Outcome Detail`.

#### 3.5.2.2. Tạo Cube

1. Nhấp phải **Cubes** → **New Cube** → **Use existing tables**.
2. Chọn **Fact_Startup** làm measure group table.
3. Chọn measures số: total_raised_usd, monthly_burn_rate, runway_months, n_cofounders, pivots, years_to_outcome, product_market_fit_score, unit_economics_score, marketing_effectiveness, cofounder_conflict, team_completeness, failed và survived_5y. Giữ **Fact Startup Count**.
4. Chọn sáu dimension vừa tạo; đặt tên cube **Startup Cube** → **Finish**.

### 3.5.3. Dimension Usage, Hierarchies và Attribute Relationships

Trong Cube Designer → **Dimension Usage**, xác nhận sáu dimension có quan hệ **Regular** với Fact Startup; khóa nối lần lượt là `time_key`, `industry_key`, `funding_key`, `founder_key`, `execution_key` và `outcome_key`.

Trong Dimension Designer, tạo ba hierarchy theo thứ tự cấp cha → con:

| Dimension | Hierarchy |
|---|---|
| Dim_Industry | Industry Breakdown: Analysis Sector → Industry |
| Dim_Outcome | Outcome Breakdown: Outcome Status → Outcome Detail |
| Dim_Time | Founding Cohorts: Founding Period → Founding Year |

Ở tab **Attribute Relationships**, kiểm tra: `Industry` (ID=`Industry Key`) → `Analysis Sector`; Outcome Key → Outcome Detail → Outcome Status; Time Key → Founding Year → Founding Period. `Founding Year` có `OrderBy=Key` và Key kiểu Integer; đây là thứ tự dùng cho prefix sum và member liền trước. Time Key → Outcome Year là nhánh riêng; không nối Outcome Year → Founding Year. Funding, Founder và Execution giữ phẳng vì thuộc tính không tạo quan hệ cha-con tự nhiên.

Quan hệ dựa trên phân nhóm trong DSV được cấu hình `Flexible`. Dùng hierarchy `Founding Cohorts` cho phân tích cohort. Unknown và Unmapped là nhóm kỹ thuật, không phải ngành thực.

### 3.5.4. Measures và Calculated Members

Trong **Cube Structure**, kiểm tra measure group Fact Startup. Total Raised Usd và measure số nền dùng **Sum**; Failed và Survived 5y là cờ 0/1 nên Sum để đếm cờ; Fact Startup Count dùng **Count** trên dòng fact.

Các Calculated Members được khai báo trong tab **Calculations** của `Startup Cube.cube`. Khai báo một lần trong Cube; truy vấn gọi trực tiếp các member đã lưu, không lặp lại công thức bằng `WITH MEMBER`. Trong snapshot `startup_survival_cleaned.csv` hiện tại (48.000 dòng), các cột dùng cho những measure average dưới đây không có giá trị rỗng; vì vậy `SUM(metric) / Fact Startup Count` cho trung bình chính xác trên snapshot này. DDL vẫn cho phép NULL ở các cột metric; nếu dữ liệu nạp sau này có NULL, phải đổi mẫu số sang số giá trị không NULL để tránh coi NULL như 0.

Các measure vật lý dùng mặc định **Sum**. Sum phù hợp với `Total Raised Usd`, `Failed` và `Survived 5y`; tổng thô của burn rate, runway, số pivot, thời gian, điểm số và `n Cofounders` không phải chỉ số tổng hợp có ý nghĩa. Đã đặt `Visible=False` cho các measure vật lý không cộng được; người dùng dùng calculated averages tương ứng. `n Cofounders` chưa có calculated average và không thuộc Q1–Q15.

| Calculated Member | Công thức / ngữ nghĩa |
|---|---|
| Avg Monthly Burn Rate | Monthly Burn Rate / Fact Startup Count |
| Avg Runway Months | Runway Months / Fact Startup Count |
| Avg Years To Outcome | Years To Outcome / Fact Startup Count |
| Avg PMF Score | Product Market Fit Score / Fact Startup Count |
| Avg Unit Economics Score | Unit Economics Score / Fact Startup Count |
| Avg Cofounder Conflict | Cofounder Conflict / Fact Startup Count |
| Avg Team Completeness | Team Completeness / Fact Startup Count |
| Survival Rate 5Y % | Survived 5y / Fact Startup Count |
| Failure Rate % | `Failed / Fact Startup Count` trong filter context hiện hành; mẫu số không đổi sang parent. Không thay cho Survival Rate 5Y %. |
| Cumulative Capital by Founding Cohort | Prefix sum Total Raised Usd từ năm đầu đến Founding Year hiện tại; All trả tổng trong ngữ cảnh. |
| Sector Total Capital | Total Raised Usd tại parent Analysis Sector của Industry; NULL ngoài cấp Industry. |
| Share In Sector % | Total Raised Usd / Sector Total Capital; NULL nếu mẫu số rỗng hoặc bằng 0. |
| Prev Year Startups | Fact Startup Count tại `Founding Year.CurrentMember.PrevMember`; `Founding Year` được sắp theo Key Integer |
| YoY Growth % | (Fact Startup Count − Prev Year Startups) / Prev Year Startups; NULL nếu prior rỗng/0. |
| Outcome Share of Parent % | Fact Startup Count hiện tại / Fact Startup Count tại member cha; All không có tỷ trọng cha. |

Các phép chia trả NULL khi mẫu số rỗng hoặc bằng 0; định dạng theo MDX script. `Failure Rate %` luôn là Failed / Fact Startup Count trong filter context hiện hành. Khi lát cắt Outcome ở detail, cả tử số và mẫu số cùng chịu filter đó; tỷ trọng nhánh con trên cấp cha dùng `Outcome Share of Parent %`.

### 3.5.5. Build, Deploy và Process

1. Chọn cấu hình **Development**. Mở **Project → Properties → Configuration Properties → Deployment**; xác nhận Server=localhost, Database=StartupSurvival_SSAS, Processing Option=Full theo project hiện tại. Đổi Server nếu SSAS nằm ở instance khác.
2. Lưu project → **Build → Build Solution**; sửa lỗi build trước khi deploy.
3. Nhấp phải project StartupSurvival_SSAS → **Deploy**. Theo dõi Output/Deployment Progress. Với Processing Option=Full, Deploy bao gồm Process Full.
4. Chỉ chạy query sau khi Deploy và processing hoàn tất. Nếu chọn Do Not Process, phải Process riêng Dimension/Cube sau đó.
5. Xác nhận đúng instance, database và quyền đọc của tài khoản dịch vụ. Chỉ chuyển sang truy vấn khi Deployment Progress xác nhận deploy và Process Full thành công.

Build thành công riêng lẻ không nạp dữ liệu. Tham khảo [Create an Analysis Services Project](https://learn.microsoft.com/en-us/analysis-services/multidimensional-models/create-an-analysis-services-project-ssdt?view=sql-analysis-services-2025), [Data Source Views](https://learn.microsoft.com/en-us/analysis-services/multidimensional-models/data-source-views-in-multidimensional-models?view=asallproducts-allversions), [Deploy Analysis Services Projects](https://learn.microsoft.com/en-us/analysis-services/multidimensional-models/deploy-analysis-services-projects-ssdt?view=sql-analysis-services-2025) và [Process a multidimensional model](https://learn.microsoft.com/en-us/analysis-services/multidimensional-models/processing-a-multidimensional-model-analysis-services?view=sql-analysis-services-2025).

## 3.6. THỰC HIỆN CÁC CÂU TRUY VẤN

### Phương pháp và công cụ thực hiện truy vấn

Mỗi câu trong 15 câu truy vấn dưới đây được trình bày qua ba phương thức: (1) thao tác trên SSAS Cube Browser, (2) PivotTable trong Excel và (3) MDX trên SSMS. Cấu trúc này gồm 15 hướng dẫn Manual, 15 PivotTable và 15 truy vấn MDX; số PivotTable vượt mức tối thiểu 5 câu.

Các số liệu minh họa trong phần nhận xét được tính từ snapshot `startup_survival_cleaned.csv`; chúng mô tả dữ liệu nguồn và không được trình bày như kết quả đã chạy từ SSAS.

- **Manual trên Visual Studio:** mở `Startup Cube.cube` → tab **Browser** → **Reconnect** nếu cần; kéo các hierarchy/measures vào Rows, Columns, Filter và Data; bấm **Execute Query**.
- **Pivot Excel:** mở workbook `PivotExcelQuery1.xlsx`–`PivotExcelQuery15.xlsx` trong `Source/SSAS_Startup_Cube/Query/Pivot Excel`; chọn **Data → Refresh All**. Các workbook hiện kết nối `localhost / StartupSurvival_SSAS / Startup Cube`.
- **MDX:** mở `MDXQuery1.mdx`–`MDXQuery15.mdx` trong `Source/SSAS_Startup_Cube/Query/MDX`; kết nối SSMS tới đúng Analysis Services instance/database → **New MDX Query** → chạy câu tương ứng.
- Cả ba phương thức chỉ đọc được dữ liệu sau khi cube đã Deploy và Process thành công. Calculated Members đã có trong Cube, gồm hai member dùng ở Q6; `WITH SET` ở Q7, Q13 và Q15 khai báo tập cục bộ cho từng query.
### 3.6.1\. Câu truy vấn 1: So sánh Quy mô Gọi vốn và Burn Rate theo phân cấp Sector → Industry

**Mục tiêu:** So sánh tổng lifetime raised và burn rate bình quân theo Sector rồi tới Industry.

**Công thức / tập hợp dùng:** Avg Monthly Burn Rate = SUM(Monthly Burn Rate) / Fact Startup Count; Calculated Member trong Cube.

#### 3.6.1.1. Manual trên Visual Studio (Cube Browser)

* **Thao tác kéo thả:**  
  * Kéo hierarchy `Dim_Industry` → `Industry Breakdown` vào **Rows**; mở `Analysis Sector` xuống `Industry` khi cần xem chi tiết.
  * Kéo Total Raised Usd và Calculated Member Avg Monthly Burn Rate vào Data.
  * Bấm **Execute Query** để hiển thị kết quả.

#### 3.6.1.2. Pivot Excel

* Mở workbook `PivotExcelQuery1.xlsx` trong thư mục Pivot Excel → **Data → Refresh All**. Nếu cần tạo workbook trên máy khác, dùng **Analyze in Excel** từ Cube Browser để tạo kết nối rồi xác nhận đúng server, database và cube.
* **Cấu hình PivotTable Fields:**  
  * **Rows:** Kéo `Dim_Industry` → `Industry Breakdown` vào Rows; mở `Analysis Sector` xuống `Industry` để xem cấp chi tiết.
  * **Values:** Mở rộng `Fact Startup` ➔ Kéo **`Total Raised Usd`** (Sum) và Calculated Member **`Avg Monthly Burn Rate`** vào vùng Values.
* **Trực quan hóa:** Dùng hai biểu đồ riêng, một cho tổng vốn lifetime raised và một cho burn rate bình quân ($/tháng). Không đặt hai thước đo khác đơn vị trên cùng một trục.

#### 3.6.1.3. MDX
```mdx
SELECT
  NON EMPTY { 
    [Measures].[Total Raised Usd], 
    [Measures].[Avg Monthly Burn Rate] 
  } ON COLUMNS,
  NON EMPTY DrilldownLevel(
    [Dim_Industry].[Industry Breakdown].[Analysis Sector].Members
  ) ON ROWS
FROM [Startup Cube]
```

#### 3.6.1.4. Giải thích MDX

DrilldownLevel hiển thị Sector và các Industry con; NON EMPTY bỏ tổ hợp rỗng.

#### 3.6.1.5. Nhận xét và giới hạn

Q1 dùng `DrilldownLevel` để hiển thị tổng ở `Analysis Sector` và các ngành con. Tại cấp Sector, measure là tổng hợp các ngành con; tại cấp Industry, kết quả là chi tiết theo ngành. Có thể mở rộng phân tích theo từng sector bằng `Descendants`; `Generate` có thể áp dụng cùng thao tác cho nhiều sector.

Hai measure có đơn vị và ý nghĩa khác nhau: vốn huy động là tổng lifetime raised của các startup trong ngành, còn burn rate là bình quân theo tháng. Không gọi đây là `Capital Efficiency` nếu chưa chuẩn hóa burn theo doanh thu, mức tăng trưởng hoặc một thước đo hiệu quả vốn. Query cũng không giải thích vì sao các ngành khác nhau về vốn hoặc burn.

### 3.6.2\. Câu truy vấn 2: Đo lường Tỷ lệ Sinh tồn Vượt mốc 5 năm theo Lộ trình Gọi vốn

**Mục tiêu:** Xếp funding path theo tỷ lệ startup có cờ survived_5y=1.

**Công thức / tập hợp dùng:** Survival Rate 5Y % = SUM(Survived 5y) / Fact Startup Count; Calculated Member trong Cube.

#### 3.6.2.1. Manual trên Visual Studio (Cube Browser)

* **Thao tác kéo thả:**  
  * Kéo thuộc tính `Dim_Funding` ➔ **`Funding Path`** thả vào vùng **Rows**.
  * Mở rộng `Measures`: Kéo **`Fact Startup Count`**, **`Survived 5y`**, và Calculated Member **`Survival Rate 5Y %`** thả vào vùng **Data**.
  * Bấm **Execute Query** để hiển thị kết quả.

#### 3.6.2.2. Pivot Excel

* Mở workbook PivotExcelQuery2.xlsx → Data → Refresh All.
* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Funding` ➔ Kéo trường **`Funding Path`**.
  * **Values:** Kéo **`Fact Startup Count`**, **`Survived 5y`**, và **`Survival Rate 5Y %`** vào vùng Values (hoặc chỉ lấy `Survival Rate 5Y %`).
* **Trực quan hóa:** Chèn **Bar Chart** (Biểu đồ thanh ngang) sắp xếp tỷ lệ sống sót từ cao xuống thấp giữa 4 lộ trình vốn.

#### 3.6.2.3. MDX
```mdx
SELECT
  NON EMPTY { 
    [Measures].[Fact Startup Count], 
    [Measures].[Survived 5y], 
    [Measures].[Survival Rate 5Y %] 
  } ON COLUMNS,
  NON EMPTY Order(
    [Dim_Funding].[Funding Path].[Funding Path].Members,
    [Measures].[Survival Rate 5Y %],
    BDESC
  ) ON ROWS
FROM [Startup Cube]
```

#### 3.6.2.4. Giải thích MDX

Order(..., BDESC) sắp Funding Path giảm dần theo Survival Rate 5Y %.

#### 3.6.2.5. Nhận xét và giới hạn

Kết quả câu này là **tỷ lệ startup có `survived_5y = 1` trong từng funding path**.

Không diễn giải `1 − Survival Rate 5Y %` là tỷ lệ thất bại: cờ `survived_5y` không loại trừ khả năng startup thất bại ở thời điểm sau đó. Câu hỏi thất bại phải dùng measure `Failed` hoặc `[Failure Rate %]` riêng. Các chênh lệch giữa funding path là mô tả; truy vấn này không xác định tác động nhân quả của việc gọi vốn, burn rate hay chiến lược mở rộng.

### 3.6.3. Câu truy vấn 3: So sánh Burn Rate và Runway của nhóm premature_scaling = 1 theo Funding Path (Slice)

**Mục tiêu:** So sánh cỡ mẫu, burn rate bình quân và runway bình quân theo Funding Path trong lát cắt Premature Scaling = 1.

**Công thức / tập hợp dùng:** Avg Monthly Burn Rate và Avg Runway Months = tổng measure nền / Fact Startup Count; đều có trong Cube.

#### 3.6.3.1. Manual trên Visual Studio (Cube Browser)

* **Thao tác kéo thả chi tiết:**  
  * **Vùng Filter (Bộ lọc cắt lát):** Mở thư mục `Dim_Execution` ➔ Kéo thuộc tính **`Premature Scaling`** thả vào vùng Filter trên cùng ➔ Thiết lập giá trị lọc: `{ 1 }`.
  * **Vùng Rows (Trục dòng):** Mở `Dim_Funding` ➔ Kéo thuộc tính **`Funding Path`** thả vào vùng Rows.
  * **Vùng Data (Trục giá trị):**
    * Kéo độ đo đếm `Fact Startup Count` (Quy mô doanh nghiệp mỗi kênh).
    * Mở khung Calculated Members ➔ Kéo **`[Avg Monthly Burn Rate]`** (Tốc độ tiêu hao tiền mặt bình quân hàng tháng).
    * Kéo tiếp **`[Avg Runway Months]`** (Số tháng dự phòng sinh tồn bình quân).
  * Nhấn biểu tượng dấu chấm than đỏ **`!` (Execute)** trên thanh công cụ.

#### 3.6.3.2. Pivot Excel

* Mở `PivotExcelQuery3.xlsx` → **Data → Refresh All**.
* **Cấu hình PivotTable Fields:**  
  * **Filters / Slicers:** Kéo thuộc tính `Premature Scaling` trong `Dim_Execution` vào Filters (hoặc chèn Slicer cho thuộc tính này), chọn member **`1`**.
  * **Rows:** Kéo thuộc tính `Funding Path` trong `Dim_Funding` vào Rows.
  * **Values:** Kéo lần lượt:
    * `Fact Startup Count`
    * `[Avg Monthly Burn Rate]` (Định dạng Currency `$#,##0`)
    * `[Avg Runway Months]` (Định dạng Number `0.00`)
* **Trực quan hóa:** Excel desktop trên Windows hỗ trợ PivotChart Combo. Tạo PivotTable phụ dùng cùng bộ lọc, chỉ thêm `Avg Monthly Burn Rate` và `Avg Runway Months`, rồi chọn **Change Chart Type → Combo → Clustered Column - Line on Secondary Axis**. Kiểm tra series sau khi refresh:
  * Cột (Primary Axis): `Avg Monthly Burn Rate` ($/tháng).
  * Đường (Secondary Axis): `Avg Runway Months` (tháng).

#### 3.6.3.3. MDX
```mdx
SELECT
  { 
    [Measures].[Fact Startup Count],
    [Measures].[Avg Monthly Burn Rate],
    [Measures].[Avg Runway Months] 
  } ON COLUMNS,
  NON EMPTY [Dim_Funding].[Funding Path].[Funding Path].Members ON ROWS
FROM [Startup Cube]
WHERE ([Dim_Execution].[Premature Scaling].&[1])
```

#### 3.6.3.4. Giải thích MDX

WHERE cố định member Premature Scaling=1; Funding Path vẫn là trục Rows.

#### 3.6.3.5. Nhận xét và giới hạn

Q3 là phép so sánh mô tả các measure `Fact Startup Count`, `Avg Monthly Burn Rate` và `Avg Runway Months` trong lát cắt `Premature Scaling = 1`, chia theo `Funding Path`. Tên tập hợp trong truy vấn đã được bỏ vì điều kiện “có startup” không phải tiêu chí rủi ro.

Không kết luận rằng vòng vốn gây ra burn rate/runway quan sát được, hoặc nhóm này chắc chắn mất thanh khoản. Cube không đo số dư tiền mặt theo thời điểm, lịch gọi vốn tiếp theo, doanh thu, chi phí cấu thành, hay xác suất thất bại. So sánh trung bình cũng không cho biết toàn bộ startup trong nhóm có cùng hồ sơ.

### 3.6.4\. Câu truy vấn 4: Phân tích Ma trận Tích Cartesian giữa Lĩnh vực Hoạt động và Cấu trúc Nguồn vốn

**Mục tiêu:** So sánh Total Raised Usd tại từng giao điểm Industry × Funding Path.

**Công thức / tập hợp dùng:** Không có phép tính riêng; dùng Total Raised Usd (Sum).

#### 3.6.4.1. Manual trên Visual Studio (Cube Browser)

* **Thao tác kéo thả:**  
  * Kéo `Dim_Industry` ➔ `Industry` thả vào vùng **Rows**.
  * Kéo `Dim_Funding` ➔ `Funding Path` thả vào vùng **Columns**.
  * Kéo measure `Total Raised Usd` vào Data.

#### 3.6.4.2\. Pivot Excel

* Mở `PivotExcelQuery4.xlsx` → **Data → Refresh All**.
* **Cấu hình PivotTable Fields:**  
  * **Rows:** thuộc tính `Industry` trong `Dim_Industry`.
  * **Columns:** thuộc tính `Funding Path` trong `Dim_Funding`.
  * **Values:** measure `Total Raised Usd`.
* **Trực quan hóa:** Chèn **Heatmap (Color Scale)** để nhận diện ngay các điểm tập trung vốn ròng lớn nhất.

#### 3.6.4.3\. MDX
```mdx
SELECT
  NON EMPTY [Dim_Funding].[Funding Path].[Funding Path].Members ON COLUMNS,
  NON EMPTY [Dim_Industry].[Industry].[Industry].Members ON ROWS
FROM [Startup Cube]
WHERE ([Measures].[Total Raised Usd])
```

#### 3.6.4.4. Giải thích MDX

Industry nằm trên Rows, Funding Path trên Columns; mệnh đề WHERE chọn measure Total Raised Usd cho toàn ma trận.

#### 3.6.4.5. Nhận xét và giới hạn

Q4 trả ma trận các giao điểm Industry × Funding Path với `Total Raised Usd`. Mỗi ô là tổng lifetime raised trong nhóm giao điểm đó. Query hiện không đưa member tổng `All` lên hai trục; nếu cần tổng theo funding, industry hoặc toàn cube, chạy truy vấn tổng riêng hoặc thêm member tổng phù hợp.

Kết quả mô tả phân bổ trong dataset, không chứng minh ngành thiếu vốn, định giá thấp/cao, mức sinh lời hay nguyên nhân của chênh lệch. Đối chiếu số tổng hợp và biểu đồ với kết quả cube sau Process trước khi trích dẫn.

### 3.6.5. Câu truy vấn 5: Top 3 ngành theo vốn huy động trong bộ dữ liệu

**Mục tiêu:** Lấy ba Industry có Total Raised Usd cao nhất trong ngữ cảnh hiện hành.

**Công thức / tập hợp dùng:** Không có Calculated Member; TopCount xếp theo Total Raised Usd.

#### 3.6.5.1. Manual trên Visual Studio (Cube Browser)

* Đưa thuộc tính `Industry` của `Dim_Industry` vào Rows; đưa `Total Raised Usd` vào Data; bấm Execute Query.
* Sắp giảm dần theo `Total Raised Usd` và ghi nhận ba ngành đầu. Đây là xếp hạng thủ công; câu MDX bên dưới giới hạn Top 3 bằng `TopCount`.

#### 3.6.5.2\. Pivot Excel

* Mở `PivotExcelQuery5.xlsx` → **Data → Refresh All**.
* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Industry` → thuộc tính `Industry`, cùng tập member được xếp hạng trong MDX.
  * **Values:** `Total Raised Usd`; dùng **Value Filters → Top 10** để chọn Top 3 theo `Total Raised Usd`.
* **Trực quan hóa:** Dùng biểu đồ thanh xếp hạng 3 ngành. Nếu cần thể hiện tỷ trọng toàn thị trường, phải có mẫu số là tổng của tất cả ngành (thêm member tổng hoặc truy vấn tổng riêng); không dùng riêng Top 3 làm mẫu số rồi gọi đó là thị phần thị trường.

#### 3.6.5.3\. MDX
```mdx
SELECT
  NON EMPTY { [Measures].[Total Raised Usd] } ON COLUMNS,
  NON EMPTY TopCount(
    [Dim_Industry].[Industry].[Industry].Members, 
    3, 
    [Measures].[Total Raised Usd]
  ) ON ROWS
FROM [Startup Cube]
```

#### 3.6.5.4. Giải thích MDX

TopCount chọn tối đa ba member theo measure được chỉ định.

#### 3.6.5.5. Nhận xét và giới hạn

Q5 xếp hạng ba ngành có tổng `Total Raised Usd` cao nhất trong phạm vi dữ liệu và bộ lọc hiện hành. `TopCount` chọn thành viên theo measure được chỉ định; không nên khẳng định trước thứ hạng hoặc số vốn nếu chưa chạy query trên cube đã Process.

Nếu câu hỏi chuyển sang mức tập trung vốn, có thể dùng `TopPercent`; kết quả đó trả lời câu hỏi khác và không thay thế Top 3 của Q5.

Tổng vốn lifetime raised không đo tính thanh khoản, định giá, lợi nhuận, hiệu quả sử dụng vốn hay sức hấp dẫn đầu tư trong tương lai. Biểu đồ Top 3 cũng không nên trình bày tỷ trọng như thể mẫu số là toàn thị trường nếu không có đủ tổng vốn của tất cả ngành.

### 3.6.6. Câu truy vấn 6: Tỷ trọng vốn của từng ngành trong Khối ngành trực thuộc (Industry Breakdown)

**Mục tiêu:** Tính phần vốn của mỗi Industry trên tổng vốn của Analysis Sector cha.

**Công thức / tập hợp dùng:** Hai Calculated Members dưới đây đã được khai báo trong Cube; Manual, Excel và MDX dùng trực tiếp các member này, không khai báo lại bằng `WITH MEMBER`.

| Calculated Member | Định nghĩa |
|---|---|
| Sector Total Capital | Ở cấp Industry: `Total Raised Usd` tại member cha `Analysis Sector`; NULL ở cấp All và Analysis Sector. |
| Share In Sector % | `Total Raised Usd / Sector Total Capital`; NULL khi mẫu số rỗng hoặc bằng 0. |

#### 3.6.6.1. Manual trên Visual Studio (Cube Browser)

* Đưa hierarchy `Industry Breakdown` vào Rows và mở `Analysis Sector` xuống `Industry`.
* Đưa `Total Raised Usd`, `Sector Total Capital` và `Share In Sector %` vào Data; hai Calculated Members đã được lưu trong Cube.
* **Lưu ý:** `Analysis Sector` là taxonomy nội bộ của đồ án, không phải phân loại GICS hay chuẩn ngành quốc tế.

#### 3.6.6.2. Pivot Excel

* Mở `PivotExcelQuery6.xlsx` → **Data → Refresh All**.
* **Rows:** `Dim_Industry` → `Industry Breakdown` (`Analysis Sector` → `Industry`).
* **Values:** `Total Raised Usd`, `Sector Total Capital` và `Share In Sector %` từ danh sách measures của Cube.
* Định dạng `Share In Sector %` dạng phần trăm; `Sector Total Capital` và `Total Raised Usd` dạng tiền tệ để đọc tử số, mẫu số và tỷ trọng cùng nhau.

#### 3.6.6.3. MDX

```mdx
SELECT
  NON EMPTY {
    [Measures].[Total Raised Usd],
    [Measures].[Sector Total Capital],
    [Measures].[Share In Sector %]
  } ON COLUMNS,
  NON EMPTY Order(
    [Dim_Industry].[Industry Breakdown].[Industry].Members,
    [Measures].[Share In Sector %],
    BDESC
  ) ON ROWS
FROM [Startup Cube]
```

* **Diễn giải:** `Sector Total Capital` lấy vốn tại parent sector của Industry hiện tại; `Share In Sector %` chia vốn ngành cho vốn sector cha. `Order(..., BDESC)` xếp chung các ngành theo tỷ trọng, không chia thành từng vùng kết quả theo sector.

#### 3.6.6.4. Giải thích MDX

Calculated Members lấy vốn Sector cha và tỷ trọng của Industry; `Order(..., BDESC)` xếp chung các Industry theo tỷ trọng.

#### 3.6.6.5. Nhận xét và giới hạn

* Tính từ `startup_survival_cleaned.csv`, sector **Technology & Life Sciences** có tổng vốn khoảng **36,41 tỷ USD**; `tech_saas` có khoảng **12,50 tỷ USD**, tương đương **34,34%** vốn của sector này.
* Đây là tỷ trọng nội bộ theo taxonomy của đồ án. Cần đọc cùng tên sector và tổng vốn cha; tỷ lệ cao không tự nó chứng minh ngành có hiệu quả đầu tư cao hơn.

### 3.6.7. Câu truy vấn 7: So sánh đặc điểm Founder theo Technical Cofounder và Prior Exits

**Mục tiêu:** Phân tích mô tả tổ hợp có/không có technical cofounder và số lần thoái vốn trước đây, so sánh Avg Cofounder Conflict, Avg Team Completeness và Survival Rate 5Y %.

**Công thức / tập hợp dùng:** Các calculated measures trong Cube; hai thuộc tính của Dim_Founder tạo nhóm phân tích.

#### 3.6.7.1. Manual trên Visual Studio (Cube Browser)

* Đưa `Technical Cofounder` vào Rows và `Founder Prior Exits` vào Columns.
* Đưa `Fact Startup Count`, `Avg Cofounder Conflict`, `Avg Team Completeness` và `Survival Rate 5Y %` vào Data.

#### 3.6.7.2. Pivot Excel

* Mở `PivotExcelQuery7.xlsx` → **Data → Refresh All**.
* Đặt `Technical Cofounder` vào Rows, `Founder Prior Exits` vào Columns; Values gồm Count, hai average và Survival Rate 5Y %.
* Giữ cỡ mẫu để nhận biết các nhóm nhỏ; Founder Key không dùng làm nhóm phân tích.

#### 3.6.7.3. MDX

```mdx
SELECT
  {
    [Measures].[Fact Startup Count],
    [Measures].[Avg Cofounder Conflict],
    [Measures].[Avg Team Completeness],
    [Measures].[Survival Rate 5Y %]
  } ON COLUMNS,
  NON EMPTY Crossjoin(
    [Dim_Founder].[Technical Cofounder].[Technical Cofounder].Members,
    [Dim_Founder].[Founder Prior Exits].[Founder Prior Exits].Members
  ) ON ROWS
FROM [Startup Cube]
```

#### 3.6.7.4. Giải thích MDX

Crossjoin tạo tổ hợp Technical Cofounder × Founder Prior Exits; measures mô tả cỡ mẫu, điểm nhóm và tỷ lệ sống sót 5 năm.

#### 3.6.7.5. Nhận xét và giới hạn

Kết quả mô tả sự khác biệt giữa các nhóm trong dữ liệu. Truy vấn không chứng minh technical cofounder hoặc prior exits gây ra mức conflict, độ hoàn thiện đội ngũ hay survival; các yếu tố gây nhiễu chưa được kiểm soát.

### 3.6.8. Câu truy vấn 8: Drilldown nhánh Survived trong phân cấp Outcome Breakdown (DrilldownMember)

**Mục tiêu:** Giữ Failed ở cấp tổng và mở nhánh Survived xuống Outcome Detail.

**Công thức / tập hợp dùng:** Outcome Share of Parent % = Fact Startup Count hiện tại / Count tại member cha; Calculated Member trong Cube.

#### 3.6.8.1. Manual trên Visual Studio (Cube Browser)

* Đưa hierarchy `Outcome Breakdown` vào Rows. Mở member `Survived` xuống `Outcome Detail`, để `Failed` ở cấp cha.
* Đưa `Fact Startup Count`, `Total Raised Usd` và `Outcome Share of Parent %` vào Data; bấm Execute Query.

#### 3.6.8.2. Pivot Excel

* Mở `PivotExcelQuery8.xlsx` → **Data → Refresh All**.
* Đặt hierarchy `Outcome Breakdown` vào Rows; mở member `Survived` xuống `Outcome Detail`, giữ `Failed` ở cấp cha.
* Đặt `Fact Startup Count`, `Total Raised Usd` và `Outcome Share of Parent %` vào Values. Tỷ trọng ở dòng con Survived tính trên tổng Survived.

#### 3.6.8.3. MDX

```mdx
SELECT
  {
    [Measures].[Fact Startup Count],
    [Measures].[Total Raised Usd],
    [Measures].[Outcome Share of Parent %]
  } ON COLUMNS,
  NON EMPTY DrilldownMember(
    {
      [Dim_Outcome].[Outcome Breakdown].[Outcome Status].&[Failed],
      [Dim_Outcome].[Outcome Breakdown].[Outcome Status].&[Survived]
    },
    { [Dim_Outcome].[Outcome Breakdown].[Outcome Status].&[Survived] }
  ) ON ROWS
FROM [Startup Cube]
```

* **Diễn giải:** `DrilldownMember` thay dòng `Survived` bằng các member con của nó; dòng `Failed` vẫn ở cấp cha. Vì vậy kết quả có dòng Failed và ba chi tiết của Survived, không hiển thị đồng thời dòng tổng Survived. Tập đầu vào ghi rõ hai status để bỏ qua member Unknown nếu có.

#### 3.6.8.4. Giải thích MDX

DrilldownMember chỉ mở Survived được chỉ định; Failed vẫn ở cấp cha, không hiện tổng Survived cùng các con.

#### 3.6.8.5. Nhận xét và giới hạn

* Trong snapshot dữ liệu, nhóm Survived có **16.413** startup: `still_operating` **14.432** (**87,93%**), `acquired` **1.971** (**12,01%**) và `ipo` **10** (**0,06%**) trong nhóm Survived.
* Dòng `Failed` cho thấy quy mô nhóm thất bại ở cấp tổng; các chi tiết thất bại không được bung ở câu này. Q9 phân tích riêng các nguyên nhân thất bại.

### 3.6.9. Câu truy vấn 9: Xếp hạng nguyên nhân thất bại theo tỷ trọng trong nhóm Failed

**Mục tiêu:** Xếp Outcome Detail thuộc Failed theo số startup, kèm tỷ trọng trong Failed.

**Công thức / tập hợp dùng:** Outcome Share of Parent % = count detail / count Status cha; Calculated Member trong Cube.

#### 3.6.9.1. Manual trên Visual Studio (Cube Browser)

* Đưa hierarchy `Outcome Breakdown` vào Rows rồi mở member `Failed` xuống `Outcome Detail`.
* Đưa `Fact Startup Count`, `Total Raised Usd` và `Outcome Share of Parent %` vào Data; sắp giảm dần theo `Fact Startup Count`.

#### 3.6.9.2. Pivot Excel

* Mở `PivotExcelQuery9.xlsx` → **Data → Refresh All**.
* Đặt hierarchy `Outcome Breakdown` vào Rows, mở member `Failed` xuống các member `Outcome Detail`.
* Đặt `Fact Startup Count`, `Total Raised Usd` và `Outcome Share of Parent %` vào Values; sắp giảm dần theo `Fact Startup Count`.

#### 3.6.9.3. MDX

```mdx
SELECT
  {
    [Measures].[Fact Startup Count],
    [Measures].[Total Raised Usd],
    [Measures].[Outcome Share of Parent %]
  } ON COLUMNS,
  NON EMPTY Order(
    [Dim_Outcome].[Outcome Breakdown].[Outcome Status].&[Failed].Children,
    [Measures].[Fact Startup Count],
    BDESC
  ) ON ROWS
FROM [Startup Cube]
```

* **Diễn giải:** `.Children` lấy các nguyên nhân thuộc đúng member cha `Failed`; measure `[Outcome Share of Parent %]` dùng tổng count của Failed làm mẫu số. Truy vấn không cần `Except()` để loại nhãn `survived`.

#### 3.6.9.4. Giải thích MDX

Children lấy đúng các member con của Failed; Order xếp theo Fact Startup Count giảm dần.

#### 3.6.9.5. Nhận xét và giới hạn

* Trong snapshot dữ liệu, `no_market_need` có **12.376** startup (**39,18%** nhóm Failed); `ran_out_of_cash` có **8.981** (**28,43%**).
* `Total Raised Usd` ở đây là tổng lifetime raised được ghi nhận cho các startup thuộc nguyên nhân đó; không phải khoản lỗ ròng của nhà đầu tư hay số vốn mất trắng. Dataset không cho biết dòng tiền đã chi vào đâu, khoản thanh lý/tài sản thu hồi hay proceeds của nhà đầu tư; không suy diễn các khoản này từ tổng vốn huy động.

### 3.6.10. Câu truy vấn 10: Định vị Lát cắt Phân tích Chuyên sâu (Slice) Chi phí và Runway riêng cho Ngành tech_saas

**Mục tiêu:** Trong tech_saas, so sánh vốn lifetime, burn rate và runway bình quân theo funding path.

**Công thức / tập hợp dùng:** Avg Monthly Burn Rate và Avg Runway Months là Calculated Member trong Cube.

#### 3.6.10.1. Manual trên Visual Studio (Cube Browser)

* **Thao tác kéo thả chi tiết:**  
  * **Vùng Filter (Phía trên lưới):**
    * Chọn Dimension: `Dim_Industry`
    * Hierarchy: `Industry`
    * Operator: `Equal`
    * Filter Expression: Chọn riêng giá trị `{ tech_saas }`.
  * **Vùng Rows (Trục dòng):**
    * Mở thư mục `Dim_Funding` $\rightarrow$ Kéo thuộc tính **`Funding Path`** thả vào vùng Rows (cột đầu tiên).
  * **Vùng Data (Trục cột giá trị):**
    * Kéo độ đo `Total Raised Usd` (Tổng vốn huy động).
    * Kéo Calculated Member **`[Avg Monthly Burn Rate]`** (Mức đốt tiền bình quân hàng tháng).
    * Kéo Calculated Member **`[Avg Runway Months]`** (Số tháng dự phòng tiền mặt bình quân).
    * *(Tùy chọn)* Kéo thêm `Fact Startup Count` để quan sát quy mô mẫu.
  * Nhấn biểu tượng dấu chấm than đỏ **`!` (Execute)** trên thanh công cụ.

#### 3.6.10.2. Pivot Excel

* Mở `PivotExcelQuery10.xlsx` → **Data → Refresh All**.
* **Cấu hình PivotTable Fields:**  
  * **Filters:** Kéo thuộc tính `Industry` trong `Dim_Industry` vào Filters; chọn **`tech_saas`**.
  * **Rows:** Kéo thuộc tính `Funding Path` trong `Dim_Funding` vào Rows.
  * **Values:** Kéo các trường:
    * `Total Raised Usd`
    * `[Avg Monthly Burn Rate]`
    * `[Avg Runway Months]`
* **Trực quan hóa:** Excel desktop trên Windows hỗ trợ PivotChart Combo. Tạo PivotTable phụ cùng bộ lọc, chỉ chứa burn rate và runway, rồi chọn **Change Chart Type → Combo → Clustered Column - Line on Secondary Axis**. Sau refresh, kiểm tra series:
    * Trục chính bên trái (Primary Axis - Dạng cột Clustered Column): Biểu diễn **`Avg Monthly Burn Rate`** ($/tháng) để so sánh giữa các funding path.
    * Trục phụ bên phải (Secondary Axis - Dạng đường Line with Markers): Biểu diễn **`Avg Runway Months`** (tháng) để theo dõi thời gian sinh tồn dự phòng của từng nhóm.

#### 3.6.10.3. MDX
```mdx
SELECT
    { 
        [Measures].[Total Raised Usd], 
        [Measures].[Avg Monthly Burn Rate], 
        [Measures].[Avg Runway Months] 
    } ON COLUMNS,
    NON EMPTY 
    [Dim_Funding].[Funding Path].[Funding Path].ALLMEMBERS ON ROWS
FROM [Startup Cube]
WHERE ([Dim_Industry].[Industry].[tech_saas])
```

#### 3.6.10.4. Giải thích MDX

WHERE cắt lát theo một member Industry; Funding Path tiếp tục phân nhóm trên Rows.

#### 3.6.10.5. Nhận xét và giới hạn

Q10 cố định ngành `tech_saas` rồi so sánh vốn lifetime raised, burn rate bình quân và runway bình quân theo funding path.

Không suy từ các measure này ra ARR, CAC, trợ giá, thanh khoản khả dụng, kỷ luật tài chính hoặc nguyên nhân của mức chi tiêu. `Runway` ở đây là giá trị trong nguồn dữ liệu được tổng hợp theo mô hình; không thay thế số dư tiền mặt và dự báo dòng tiền tại một ngày cụ thể.

### 3.6.11. Câu truy vấn 11: Ma trận xác thực khách hàng × mở rộng sớm

**Mục tiêu:** So sánh Avg PMF Score, Avg Unit Economics Score và Failure Rate % theo tổ hợp Did Customer Validation × Premature Scaling, kèm cỡ mẫu.

**Công thức / tập hợp dùng:** Các calculated measures trong Cube; hai thuộc tính Dim_Execution tạo ma trận nhóm.

#### 3.6.11.1. Manual trên Visual Studio (Cube Browser)

* Đưa `Premature Scaling` vào Rows và `Did Customer Validation` vào Columns.
* Đưa `Fact Startup Count`, `Avg PMF Score`, `Avg Unit Economics Score` và `Failure Rate %` vào Data.

#### 3.6.11.2. Pivot Excel

* Mở `PivotExcelQuery11.xlsx` → **Data → Refresh All**.
* Đặt `Premature Scaling` vào Rows, `Did Customer Validation` vào Columns; Values gồm Count, Avg PMF, Avg Unit Economics và Failure Rate %.
* Giữ cỡ mẫu hiển thị để việc đọc nhóm nhỏ được thận trọng.

#### 3.6.11.3. MDX

```mdx
SELECT
  {
    [Measures].[Fact Startup Count],
    [Measures].[Avg PMF Score],
    [Measures].[Avg Unit Economics Score],
    [Measures].[Failure Rate %]
  } ON COLUMNS,
  NON EMPTY Crossjoin(
    [Dim_Execution].[Premature Scaling].[Premature Scaling].Members,
    [Dim_Execution].[Did Customer Validation].[Did Customer Validation].Members
  ) ON ROWS
FROM [Startup Cube]
```

#### 3.6.11.4. Giải thích MDX

Crossjoin tạo các tổ hợp Premature Scaling × Did Customer Validation. Failure Rate % là Failed / Fact Startup Count trong filter context của từng ô.

#### 3.6.11.5. Nhận xét và giới hạn

Ma trận mô tả liên hệ giữa xác thực khách hàng, mở rộng sớm, các điểm bình quân và tỷ lệ thất bại. Query không chứng minh “không khảo sát + mở rộng sớm” gây thất bại; cần đánh giá cỡ mẫu, yếu tố gây nhiễu và thiết kế phù hợp trước khi kết luận nhân quả.

### 3.6.12. Câu truy vấn 12: Vốn huy động lũy kế theo Cohort năm thành lập

**Mục tiêu:** Đặt vốn lifetime mỗi cohort cạnh tổng lũy kế theo năm thành lập.

**Công thức / tập hợp dùng:** Cumulative Capital by Founding Cohort là prefix sum Total Raised Usd đến Founding Year hiện tại; member Cube, không phải YTD.

#### 3.6.12.1. Manual trên Visual Studio (Cube Browser)

* Đưa `Founding Year` vào Rows.
* Đưa `Total Raised Usd` và Calculated Member `Cumulative Capital by Founding Cohort` vào Data; bấm Execute Query.
* `Total Raised Usd` là tổng lifetime raised của startup thuộc cohort năm đó; measure lũy kế cộng các cohort từ đầu thứ tự năm đến năm hiện tại.

#### 3.6.12.2. Pivot Excel

* Mở `PivotExcelQuery12.xlsx` → **Data → Refresh All**.
* **Rows:** `Dim_Time` → `Founding Year`.
* **Values:** `Total Raised Usd` và `Cumulative Capital by Founding Cohort`.
* Giữ cả hai measure để phân biệt vốn theo từng cohort với tổng lũy kế.

#### 3.6.12.3. MDX

```mdx
SELECT
  {
    [Measures].[Total Raised Usd],
    [Measures].[Cumulative Capital by Founding Cohort]
  } ON COLUMNS,
  NON EMPTY
    [Dim_Time].[Founding Year].[Founding Year].Members ON ROWS
FROM [Startup Cube]
```

Chạy riêng biến thể 5 cohort gần nhất nếu cần:

```mdx
SELECT
  {
    [Measures].[Total Raised Usd],
    [Measures].[Cumulative Capital by Founding Cohort]
  } ON COLUMNS,
  NON EMPTY
    LastPeriods(5, [Dim_Time].[Founding Year].[Founding Year].&[2021]) ON ROWS
FROM [Startup Cube]
```

#### 3.6.12.4. Giải thích MDX

Calculated Member cộng lifetime raised từ đầu thứ tự year members tới năm hiện hành.

#### 3.6.12.5. Nhận xét và giới hạn

Measure này là tổng lifetime raised của các startup trong các cohort founding year đã đi qua theo thứ tự member; nó không phải YTD theo lịch giao dịch. Dữ liệu hiện không có ngày/sự kiện gọi vốn để xác định vốn thực nhận trong từng năm. Vì vậy không suy ra dòng tiền giải ngân, thanh khoản thị trường, VC dry powder hay quan hệ với chu kỳ kinh tế từ đường lũy kế này. Ở All, measure trả tổng vốn trong phạm vi lọc hiện tại.

### 3.6.13. Câu truy vấn 13: Top 3 và Bottom 3 tăng trưởng số startup theo năm

**Mục tiêu:** Xếp các năm có prior-year count hợp lệ theo YoY Growth %, lấy ba cao nhất/thấp nhất.

**Công thức / tập hợp dùng:** Prev Year Startups lấy count tại `Founding Year.CurrentMember.PrevMember`; YoY Growth % = (count hiện tại − count member năm trước)/count member năm trước. `ValidYears` loại prior rỗng/0 trước xếp hạng.

#### 3.6.13.1. Manual trên Visual Studio (Cube Browser)

* Đưa thuộc tính `Founding Year` vào Rows.
* Đưa `Fact Startup Count`, `Prev Year Startups` và `YoY Growth %` vào Data; bấm Execute Query.
* Loại các member không có prior hoặc prior bằng 0 trước khi so sánh Top 3/Bottom 3.

#### 3.6.13.2. Pivot Excel

* Mở `PivotExcelQuery13.xlsx` → **Data → Refresh All**.
* Đặt thuộc tính `Founding Year` (`Dim_Time`) vào Rows; đưa `Fact Startup Count`, `Prev Year Startups` và `YoY Growth %` vào Values.
* Loại năm không có prior count hoặc prior count bằng 0; sắp tăng dần để đọc Bottom 3 và giảm dần để đọc Top 3.

#### 3.6.13.3. MDX

```mdx
WITH
  SET [ValidYears] AS
    Filter(
      [Dim_Time].[Founding Year].[Founding Year].Members,
      NOT ISEMPTY([Measures].[Prev Year Startups])
      AND [Measures].[Prev Year Startups] > 0
    )
SELECT
  {
    [Measures].[Fact Startup Count],
    [Measures].[Prev Year Startups],
    [Measures].[YoY Growth %]
  } ON COLUMNS,
  NON EMPTY Union(
    TopCount([ValidYears], 3, [Measures].[YoY Growth %]),
    BottomCount([ValidYears], 3, [Measures].[YoY Growth %])
  ) ON ROWS
FROM [Startup Cube]
```

#### 3.6.13.4. Giải thích MDX

Filter tạo ValidYears; TopCount/BottomCount xếp theo YoY; Union hợp nhất hai tập.

#### 3.6.13.5. Nhận xét và giới hạn

Năm đầu không có năm liền trước và các năm có prior count rỗng/0 bị loại trước Top/Bottom. Founding Year được sắp theo Key kiểu Integer; với các member năm liên tục từ 2008 đến 2021, năm liền trước là member liền kề trong thứ tự này. Cần xác minh năm và số liệu sau Process. Không khẳng định trước những năm nào đứng Top/Bottom nếu chưa chạy lại truy vấn trên cube hiện tại. Tăng/giảm số startup theo cohort chỉ là biến động của tập dữ liệu, không tự chứng minh “bùng nổ”, “suy giảm thị trường” hay quan hệ nhân quả kinh tế.

### 3.6.14. Câu truy vấn 14: Drilldown Founding Period xuống Founding Year (Founding Cohorts)

**Mục tiêu:** Xem count, vốn lifetime và Avg Years To Outcome theo Founding Period rồi Founding Year.

**Công thức / tập hợp dùng:** Avg Years To Outcome = SUM(Years To Outcome)/Fact Startup Count; Calculated Member trong Cube.

#### 3.6.14.1. Manual trên Visual Studio (Cube Browser)

* **Thao tác:** Dùng hierarchy `Founding Cohorts`; đưa `Founding Period` vào Rows rồi drill-down xuống `Founding Year`. Đưa `Fact Startup Count`, `Total Raised Usd`, `Avg Years To Outcome` vào Data.
* Dùng hierarchy `Founding Cohorts` để giữ đúng quan hệ cohort năm thành lập.

#### 3.6.14.2. Pivot Excel

* Mở `PivotExcelQuery14.xlsx` → **Data → Refresh All**.
* Đặt `Founding Period` rồi `Founding Year` trong hierarchy `Founding Cohorts` vào Rows.
* Đặt `Fact Startup Count`, `Total Raised Usd` và `Avg Years To Outcome` vào Values. Dùng nút mở rộng/thu gọn để chuyển giữa tổng cohort và chi tiết theo năm.

#### 3.6.14.3. MDX

```mdx
SELECT
  {
    [Measures].[Fact Startup Count],
    [Measures].[Total Raised Usd],
    [Measures].[Avg Years To Outcome]
  } ON COLUMNS,
  NON EMPTY DrilldownLevel(
    [Dim_Time].[Founding Cohorts].[Founding Period].Members
  ) ON ROWS
FROM [Startup Cube]
```

* **Diễn giải:** `DrilldownLevel` mở các member `Founding Period` xuống `Founding Year`. Truy vấn giữ nguyên measure trung bình đã định nghĩa trong Cube và hiển thị cấp cohort cùng năm.

#### 3.6.14.4. Giải thích MDX

DrilldownLevel trả Founding Period cùng các Founding Year con.

#### 3.6.14.5. Nhận xét và giới hạn

* Trong snapshot dữ liệu, `2015` có tổng vốn huy động khoảng **5,89 tỷ USD**; `2017` có `Avg Years To Outcome` khoảng **5,30 năm**, thấp nhất trong các năm thành lập.
* Đây là vòng đời trung bình ghi nhận trên toàn bộ startup trong năm đó; truy vấn không lọc riêng `Failed`, nên không thể kết luận rằng startup năm 2017 “thất bại nhanh nhất”.

### 3.6.15. Câu truy vấn 15: Top 5 ngành có Runway bình quân dưới ngưỡng phân tích, xếp theo Burn Rate (FILTER, ORDER, HEAD)

**Mục tiêu:** Lọc ngành có Avg Runway Months < 19, xếp theo Avg Monthly Burn Rate và lấy tối đa năm ngành.

**Công thức / tập hợp dùng:** HighBurnIndustries = Head(Order(Filter(Industry, Avg Runway < 19), Avg Burn DESC), 5); named set chỉ có trong query. Average measures có trong Cube.

#### 3.6.15.1. Manual trên Visual Studio (Cube Browser)

* Đưa `Industry` vào Rows; đưa `Fact Startup Count`, `Avg Monthly Burn Rate`, `Avg Runway Months` và `Total Raised Usd` vào Data; bấm Execute Query.
* Sắp giảm dần theo burn rate, rà các dòng có runway < 19 và ghi nhận năm ngành đủ điều kiện đầu tiên. Cube Browser mặc định không có Value Filter/Top N theo measure; câu MDX bên dưới áp điều kiện và giới hạn chính xác bằng `Filter`, `Order` và `Head`.

#### 3.6.15.2. Pivot Excel

* Mở `PivotExcelQuery15.xlsx` → **Data → Refresh All**.
* **Cấu hình PivotTable Fields:**  
  * **Rows:** Kéo `Dim_Industry` ➔ **`Industry`** vào vùng Rows.
  * **Values:** Kéo lần lượt `Fact Startup Count`, `[Avg Monthly Burn Rate]`, `[Avg Runway Months]`, và `Total Raised Usd`.
  * Nhấp phải một giá trị trong cột `Avg Monthly Burn Rate` → **Sort → Sort Largest to Smallest**. Đọc từ trên xuống, chỉ giữ ngành có `Avg Runway Months < 19` và dừng ở năm ngành đủ điều kiện.
* Workbook dùng nguồn SSAS OLAP; Excel chỉ hỗ trợ **Allow multiple filters per field** cho nguồn non-OLAP. Vì vậy không dựa vào hai Value Filter đồng thời trong PivotTable này; MDX bên dưới lọc và xếp hạng tự động ([Microsoft Support](https://support.microsoft.com/en-us/excel/pivottable-options)).
* **Trực quan hóa:** Excel desktop trên Windows hỗ trợ PivotChart Combo. Sau khi xác định các ngành đủ điều kiện, tạo PivotTable phụ cùng kết nối cube, đặt `Industry` vào Rows và chỉ thêm hai measure burn rate/runway vào Values; tạo Combo PivotChart từ bảng phụ rồi kiểm tra series sau refresh:
  * Cột (Primary Axis): `Avg Monthly Burn Rate` ($/tháng).
  * Đường (Secondary Axis): `Avg Runway Months` (tháng). Đường này chỉ biểu diễn số liệu runway; nếu cần đường tham chiếu 19 tháng, phải thêm và ghi rõ đó là ngưỡng phân tích do người làm chọn.

#### 3.6.15.3. MDX
```mdx
WITH 
SET [HighBurnIndustries] AS
  HEAD(
    ORDER(
      FILTER(
        [Dim_Industry].[Industry].[Industry].Members,
        NOT ISEMPTY([Measures].[Avg Runway Months])
        AND [Measures].[Avg Runway Months] < 19
      ),
      [Measures].[Avg Monthly Burn Rate],
      BDESC
    ),
    5
  )
SELECT
  { 
    [Measures].[Fact Startup Count],
    [Measures].[Avg Monthly Burn Rate],
    [Measures].[Avg Runway Months],
    [Measures].[Total Raised Usd]
  } ON COLUMNS,
  NON EMPTY [HighBurnIndustries] ON ROWS
FROM [Startup Cube]
```

#### 3.6.15.4. Giải thích MDX

Filter áp runway trước, Order sắp burn giảm dần, Head lấy tối đa năm member.

#### 3.6.15.5. Nhận xét và giới hạn

Q15 chọn tối đa năm ngành có `Avg Runway Months < 19`, rồi sắp giảm dần theo `Avg Monthly Burn Rate`. Trong Cube Browser, rà bảng đã sắp xếp bằng thao tác thủ công; trong PivotTable OLAP chỉ dùng một Value Filter nếu muốn lọc, không dựa vào hai Value Filter đồng thời. MDX thực hiện điều kiện và giới hạn tự động bằng `Filter`, `Order` và `Head`. Ngưỡng 19 tháng là **ngưỡng phân tích do người làm chọn**, không phải chuẩn cảnh báo được suy ra từ dữ liệu hay quy định ngành. Query không đặt điều kiện cỡ mẫu tối thiểu, nên cần hiển thị `Fact Startup Count` và thận trọng với ngành có ít quan sát.

Kết quả chỉ mô tả trung bình theo ngành. Nó không xác định nguy cơ mất khả năng thanh toán, nhu cầu bridge round, thời gian thẩm định VC, nguyên nhân của burn rate, hoặc tình trạng của từng startup. Hãy xác nhận thứ hạng sau khi chạy MDX trên cube hiện hành.
