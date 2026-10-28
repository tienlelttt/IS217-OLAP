## Bộ 15 câu truy vấn nghiệp vụ chuẩn (theo Mục 3.10)

Bản này đồng bộ với Mục 3.10 của bản thảo SSAS.

### 3.10.1\. Câu truy vấn 1: So sánh Quy mô Gọi vốn và Burn Rate theo phân cấp Sector → Industry

#### 3.10.1.1\. Sử dụng Cube Browser

* **Mục tiêu:** So sánh tổng vốn lifetime raised và burn rate bình quân từ cấp `Analysis Sector` xuống từng `Industry` trong hierarchy `Industry Breakdown`.
* **Thao tác kéo thả:**  
  * Kéo hierarchy `Dim_Industry` → `Industry Breakdown` vào **Rows**; mở `Analysis Sector` xuống `Industry` khi cần xem chi tiết.
  * Kéo độ đo `total_raised_usd` và `Avg Monthly Burn Rate` (Calculated Member tính bình quân) thả vào vùng **Values** (hoặc kéo `monthly_burn_rate` và thiết lập hàm tổng hợp phù hợp).
  * Bấm **Execute Query** để hiển thị kết quả.

#### 3.10.1.2. Sử dụng Pivot Excel

* **Khởi tạo kết nối tự động:** Tại tab **Browser** trong Cube Designer (Visual Studio), nhấp vào nút **`Analyze in Excel`** (biểu tượng bảng tính Excel màu xanh có chữ X trên thanh công cụ) ➔ Visual Studio tự động sinh tệp kết nối dữ liệu ODC và kích hoạt Excel với danh sách **PivotTable Fields** đã kết nối trực tiếp đến khối `Startup Cube`.
* **Cấu hình PivotTable Fields:**  
  * **Rows:** Kéo `Dim_Industry` → `Industry Breakdown` vào Rows; mở `Analysis Sector` xuống `Industry` để xem cấp chi tiết.
  * **Values:** Mở rộng `Fact Startup` ➔ Kéo **`Total Raised Usd`** (Sum) và Calculated Member **`Avg Monthly Burn Rate`** vào vùng Values.
* **Trực quan hóa (Data Visualization):** Dùng hai biểu đồ riêng: một cho tổng vốn lifetime raised, một cho burn rate bình quân ($/tháng); không dùng chung một trục cho hai đơn vị khác nhau.

#### 3.10.1.3. Sử dụng ngôn ngữ MDX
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

#### 3.10.1.4. Nhận xét & giới hạn diễn giải

Q1 dùng `DrilldownLevel` để hiển thị tổng ở `Analysis Sector` và các ngành con. Tại cấp Sector, measure là tổng hợp các ngành con; tại cấp Industry, kết quả là chi tiết theo ngành. Truy vấn `Descendants` lọc riêng một sector và ví dụ `Generate` lấy Top 2 ngành mỗi sector nằm ở phần biến thể của tài liệu MDX nâng cao. Thứ tự và số liệu cần được đối chiếu trên cube sau Process.

Hai measure có đơn vị và ý nghĩa khác nhau: vốn huy động là tổng lifetime raised của các startup trong ngành, còn burn rate là bình quân theo tháng. Không gọi đây là `Capital Efficiency` nếu chưa chuẩn hóa burn theo doanh thu, mức tăng trưởng hoặc một thước đo hiệu quả vốn. Query cũng không giải thích vì sao các ngành khác nhau về vốn hoặc burn.

### 3.10.2\. Câu truy vấn 2: Đo lường Tỷ lệ Sinh tồn Vượt mốc 5 năm theo Lộ trình Gọi vốn

#### 3.10.2.1. Sử dụng Cube Browser

* **Mục tiêu:** Xếp hạng funding path theo tỷ lệ startup có cờ `Survived 5y = 1`; đây là tỷ lệ đạt mốc 5 năm, không phải tỷ lệ startup hiện còn hoạt động.
* **Thao tác kéo thả:**  
  * Kéo thuộc tính `Dim_Funding` ➔ **`Funding Path`** thả vào vùng **Rows**.
  * Mở rộng `Measures`: Kéo **`Fact Startup Count`**, **`Survived 5y`**, và Calculated Member **`Survival Rate 5Y %`** thả vào vùng **Values**.
  * Bấm **Execute Query** để hiển thị kết quả.

#### 3.10.2.2. Sử dụng Pivot Excel

* **Thao tác trên Sheet mới:** Tại file Excel báo cáo, tạo Sheet mới mang tên **`Q2_Funding`**.
* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Funding` ➔ Kéo trường **`Funding Path`**.
  * **Values:** Kéo **`Fact Startup Count`**, **`Survived 5y`**, và **`Survival Rate 5Y %`** vào vùng Values (hoặc chỉ lấy `Survival Rate 5Y %`).
* **Trực quan hóa:** Chèn **Bar Chart** (Biểu đồ thanh ngang) sắp xếp tỷ lệ sống sót từ cao xuống thấp giữa 4 lộ trình vốn.

#### 3.10.2.3. Sử dụng ngôn ngữ MDX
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

#### 3.10.2.4. Nhận xét & Data Storytelling

Q2 xếp funding path theo tỷ lệ startup có `survived_5y = 1`; MDX dùng `Order(..., BDESC)` để sắp từ cao xuống thấp. Nếu dùng các số liệu đã ghi từ lần chạy trước, hãy xác nhận lại sau khi Process cube trước khi chốt báo cáo.

Không diễn giải `1 − Survival Rate 5Y %` là tỷ lệ thất bại: cờ `survived_5y` không loại trừ khả năng startup thất bại ở thời điểm sau đó. Câu hỏi thất bại phải dùng measure `Failed` hoặc `[Failure Rate %]` riêng. Các chênh lệch giữa funding path là mô tả; truy vấn này không xác định tác động nhân quả của việc gọi vốn, burn rate hay chiến lược mở rộng.

### 3.10.3. Câu truy vấn 3: So sánh Burn Rate và Runway của nhóm premature_scaling = 1 theo Funding Path (Slice)

#### 3.10.3.1. Sử dụng Cube Browser

* **Mục tiêu:** Đo lường quy mô mẫu, tốc độ "đốt tiền" bình quân hàng tháng (`Avg Monthly Burn Rate`) và thời gian sinh tồn dự phòng bình quân (`Avg Runway Months`) của nhóm startup mắc sai lầm mở rộng quy mô khi chưa đạt chuẩn Product-Market Fit (`premature_scaling = 1`) bóc tách theo từng lộ trình gọi vốn (`funding_path`).
* **Thao tác kéo thả chi tiết:**  
  * **Vùng Filter (Bộ lọc cắt lát):** Mở thư mục `Dim_Execution` ➔ Kéo thuộc tính **`Premature Scaling`** thả vào vùng Filter trên cùng ➔ Thiết lập giá trị lọc: `{ 1 }`.
  * **Vùng Rows (Trục dòng):** Mở `Dim_Funding` ➔ Kéo thuộc tính **`Funding Path`** thả vào vùng Rows.
  * **Vùng Values (Trục giá trị):** 
    * Kéo độ đo đếm `Fact Startup Count` (Quy mô doanh nghiệp mỗi kênh).
    * Mở khung Calculated Members ➔ Kéo **`[Avg Monthly Burn Rate]`** (Tốc độ tiêu hao tiền mặt bình quân hàng tháng).
    * Kéo tiếp **`[Avg Runway Months]`** (Số tháng dự phòng sinh tồn bình quân).
  * Nhấn biểu tượng dấu chấm than đỏ **`!` (Execute)** trên thanh công cụ.

#### 3.10.3.2. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Filters / Slicers:** Kéo `Dim_Execution` ➔ `premature_scaling` vào vùng Filters (hoặc chèn **Slicer** cho `premature_scaling`), nhấp chọn giá trị **`1`**.
  * **Rows:** Kéo `Dim_Funding` ➔ **`funding_path`** vào vùng Rows.
  * **Values:** Kéo lần lượt:
    * `Fact Startup Count`
    * `[Avg Monthly Burn Rate]` (Định dạng Currency `$#,##0`)
    * `[Avg Runway Months]` (Định dạng Number `0.00`)
* **Trực quan hóa (PivotChart):** Có thể dùng biểu đồ kết hợp **Combo Chart (Clustered Column - Line on Secondary Axis)**; ghi rõ đơn vị trên từng trục:
  * Cột (Primary Axis): `Avg Monthly Burn Rate` để so sánh mức burn bình quân giữa các funding path trong lát cắt này.
  * Đường (Secondary Axis): `Avg Runway Months` vạch rõ mốc dự phòng sinh tồn tương quan giữa các nhóm.

#### 3.10.3.3. Sử dụng ngôn ngữ MDX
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

#### 3.10.3.4. Diễn giải và giới hạn (Câu truy vấn 3)

Q3 là phép so sánh mô tả các measure `Fact Startup Count`, `Avg Monthly Burn Rate` và `Avg Runway Months` trong lát cắt `premature_scaling = 1`, chia theo `funding_path`. Tên tập hợp trong truy vấn đã được bỏ vì điều kiện “có startup” không phải tiêu chí rủi ro.

Không kết luận rằng vòng vốn gây ra burn rate/runway quan sát được, hoặc nhóm này chắc chắn mất thanh khoản. Cube không đo số dư tiền mặt theo thời điểm, lịch gọi vốn tiếp theo, doanh thu, chi phí cấu thành, hay xác suất thất bại. So sánh trung bình cũng không cho biết toàn bộ startup trong nhóm có cùng hồ sơ.

### 3.10.4\. Câu truy vấn 4: Phân tích Ma trận Tích Cartesian giữa Lĩnh vực Hoạt động và Cấu trúc Nguồn vốn

#### 3.10.4.1\. Sử dụng Cube Browser

* **Mục tiêu:** Lập ma trận chéo không gian hai chiều giữa danh mục Ngành nghề và Kênh tài trợ để đo lường tổng vốn huy động.
* **Thao tác kéo thả:**  
  * Kéo `Dim_Industry` ➔ `Industry` thả vào vùng **Rows**.
  * Kéo `Dim_Funding` ➔ `Funding Path` thả vào vùng **Columns**.
  * Kéo độ đo `[Total Raised Usd]` thả vào vùng **Values**.

#### 3.10.4.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Industry` ➔ `industry`.
  * **Columns:** `Dim_Funding` ➔ `funding_path`.
  * **Values:** `Sum of total_raised_usd` (hoặc `Total Raised Usd`).
* **Trực quan hóa:** Chèn **Heatmap (Color Scale)** để nhận diện ngay các điểm tập trung vốn ròng lớn nhất.

#### 3.10.4.3\. Sử dụng ngôn ngữ MDX
```mdx
SELECT
  NON EMPTY [Dim_Funding].[Funding Path].[Funding Path].Members ON COLUMNS,
  NON EMPTY Crossjoin(
    [Dim_Industry].[Industry].[Industry].Members, 
    { [Measures].[Total Raised Usd] }
  ) ON ROWS
FROM [Startup Cube]
```

#### 3.10.4.4. Diễn giải và giới hạn (Câu truy vấn 4)

Q4 trả ma trận các giao điểm Industry × Funding Path với `Total Raised Usd`. Mỗi ô là tổng lifetime raised trong nhóm giao điểm đó. Query hiện không đưa member tổng `All` lên hai trục; nếu cần tổng theo funding, industry hoặc toàn cube, chạy truy vấn tổng riêng hoặc thêm member tổng phù hợp.

Kết quả mô tả phân bổ trong dataset, không chứng minh ngành thiếu vốn, định giá thấp/cao, mức sinh lời hay nguyên nhân của chênh lệch. Các số tổng hợp/biểu đồ đã ghi từ lần chạy trước cần được đối chiếu lại với cube sau Process.

### 3.10.5\. Câu truy vấn 5: Xếp hạng Top 3 Lĩnh vực Kinh doanh Thu hút Dòng vốn Đầu tư Lớn nhất Thị trường

#### 3.10.5.1\. Sử dụng Cube Browser

* **Mục tiêu:** Xếp hạng và lọc ra đúng 3 ngành chiếm tổng quy mô vốn tài trợ cao nhất toàn thị trường.
* **Thao tác kéo thả:**  
  * Kéo `Dim_Industry.industry` thả vào vùng **Rows**.
  * Nhấp chuột phải vào tiêu đề cột ➔ Chọn **Filter** ➔ **Top 10...** ➔ Đổi thành **Top 3** theo độ đo `total_raised_usd`.
  * Kéo độ đo `total_raised_usd` thả vào vùng **Values**.

#### 3.10.5.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Industry` → `Industry Breakdown` (`Analysis Sector` → `Industry`). Khi cần xếp hạng Top 3, lọc ở cấp Industry theo `Total Raised Usd`.
  * **Values:** `Sum of total_raised_usd`.
* **Trực quan hóa:** Dùng biểu đồ thanh xếp hạng 3 ngành. Chỉ gọi là tỷ trọng toàn thị trường nếu mẫu số gồm tổng vốn của tất cả ngành.

#### 3.10.5.3\. Sử dụng ngôn ngữ MDX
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

#### 3.10.5.4. Diễn giải và giới hạn (Câu truy vấn 5)

Q5 xếp hạng ba ngành có tổng `Total Raised Usd` cao nhất trong phạm vi dữ liệu và bộ lọc hiện hành. `TopCount` chọn thành viên theo measure được chỉ định; không nên khẳng định trước thứ hạng hoặc số vốn nếu chưa chạy query trên cube đã Process.

Nếu câu hỏi là mức tập trung vốn thay vì Top 3, xem biến thể `TopPercent(50, ...)` trong tài liệu MDX nâng cao; biến thể đó không thay thế kết quả Top 3 của Q5.

Tổng vốn lifetime raised không đo tính thanh khoản, định giá, lợi nhuận, hiệu quả sử dụng vốn hay sức hấp dẫn đầu tư trong tương lai. Biểu đồ Top 3 cũng không nên trình bày tỷ trọng như thể mẫu số là toàn thị trường nếu không có đủ tổng vốn của tất cả ngành.

### 3.10.6. Câu truy vấn 6: Tỷ trọng vốn của từng ngành trong Khối ngành trực thuộc (Industry Breakdown)

#### 3.10.6.1. Sử dụng Cube Browser

* **Mục tiêu:** So sánh vốn huy động của mỗi `Industry` với tổng vốn của `Analysis Sector` cha trong phân cấp nội bộ của đồ án.
* **Thao tác:** Đưa `Industry Breakdown` vào Rows; mở `Analysis Sector` xuống `Industry`; đưa `Total Raised Usd` vào Values. Tỷ trọng có thể tính bằng **Show Values As → % of Parent Row Total** trong Excel hoặc bằng MDX bên dưới.
* **Lưu ý:** `Analysis Sector` là taxonomy nội bộ của đồ án, không phải phân loại GICS hay chuẩn ngành quốc tế.

#### 3.10.6.2. Sử dụng Pivot Excel

* **Rows:** `Dim_Industry` → `Industry Breakdown` (`Analysis Sector` → `Industry`).
* **Values:** `Total Raised Usd`.
* **Hiển thị tỷ trọng:** **Value Field Settings → Show Values As → % of Parent Row Total**; giữ cả `Total Raised Usd` để người đọc thấy tử số và mẫu số.

#### 3.10.6.3. Sử dụng ngôn ngữ MDX

```mdx
WITH
  MEMBER [Measures].[Sector Total Capital] AS
    ([Dim_Industry].[Industry Breakdown].CurrentMember.Parent,
     [Measures].[Total Raised Usd])
  MEMBER [Measures].[Share In Sector %] AS
    IIF([Measures].[Sector Total Capital] = 0, NULL,
        [Measures].[Total Raised Usd] / [Measures].[Sector Total Capital]),
    FORMAT_STRING = "0.00%"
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

* **Diễn giải:** `CurrentMember.Parent` lấy sector cha của từng industry; `Order(..., BDESC)` xếp các ngành theo tỷ trọng trong sector của chính ngành đó. Danh sách được sắp chung theo tỷ lệ, không chia thành nhiều vùng kết quả theo sector.

#### 3.10.6.4. Nhận xét & Data Storytelling

* Tính từ `startup_survival_cleaned.csv`, sector **Technology & Life Sciences** có tổng vốn khoảng **36,41 tỷ USD**; `tech_saas` có khoảng **12,50 tỷ USD**, tương đương **34,34%** vốn của sector này.
* Đây là tỷ trọng nội bộ theo taxonomy của đồ án. Cần đọc cùng tên sector và tổng vốn cha; tỷ lệ cao không tự nó chứng minh ngành có hiệu quả đầu tư cao hơn.
* Các con số trên là đối chiếu từ CSV, chưa phải kết quả truy vấn trực tiếp trên SSAS sau Deploy/Process.

---

### 3.10.7. Câu truy vấn 7: Hồ sơ Founder có xung đột bình quân cao

#### 3.10.7.1. Cube Browser và Pivot Excel

* **Mục tiêu:** Tìm các hồ sơ `Founder Key` có điểm `cofounder_conflict` bình quân trên 5.0; so sánh quy mô mẫu và điểm `team_completeness` bình quân.
* **Thao tác:** Đưa `Founder Key` vào Rows; đưa `Fact Startup Count`, `[Avg Cofounder Conflict]`, `[Avg Team Completeness]` vào Values; lọc theo `[Avg Cofounder Conflict] > 5.0`.
* Nếu cần giới hạn danh sách ở 100 dòng, sắp xếp giảm dần theo bình quân xung đột rồi giữ Top 100. Kết quả đó là Top 100 hồ sơ trong tập đạt ngưỡng, không phải toàn bộ hồ sơ.

#### 3.10.7.2. MDX

```mdx
WITH
  SET [HighConflictProfiles] AS
    Filter(
      [Dim_Founder].[Founder Key].[Founder Key].Members,
      [Measures].[Fact Startup Count] > 0
      AND [Measures].[Avg Cofounder Conflict] > 5.0
    )
SELECT
  {
    [Measures].[Fact Startup Count],
    [Measures].[Avg Cofounder Conflict],
    [Measures].[Avg Team Completeness]
  } ON COLUMNS,
  NON EMPTY TopCount(
    [HighConflictProfiles], 100,
    [Measures].[Avg Cofounder Conflict]
  ) ON ROWS
FROM [Startup Cube]
```

#### 3.10.7.3. Cách hiểu và giới hạn

`Founder Key` là khóa của tổ hợp thuộc tính hồ sơ trong `Dim_Founder`; nó không định danh startup và cũng không khẳng định là một cá nhân duy nhất. Q7 vì vậy được diễn giải là phân tích hồ sơ founder, không phải lọc từng startup có conflict > 5. Công thức average hiện dùng SUM/Count, phù hợp khi các metric này đầy đủ như trong nguồn hiện tại; nếu DW có NULL, mẫu số phải là số giá trị không NULL. Các số liệu và diễn giải Q7 cũ dựa trên `SUM(cofounder_conflict)>5` không còn dùng cho câu hỏi đã chuẩn hóa; cần chạy lại cube và Pivot sau Deploy/Process.

### 3.10.8. Câu truy vấn 8: Drilldown nhánh Survived trong phân cấp Outcome Breakdown (DrilldownMember)

#### 3.10.8.1. Sử dụng Cube Browser

* **Mục tiêu:** Giữ tổng nhóm `Failed`, đồng thời mở nhánh `Survived` xuống các kết cục `still_operating`, `acquired` và `ipo`.
* **Thao tác:** Đưa `Outcome Breakdown` vào Rows; mở `Survived` xuống `Outcome Detail`, giữ `Failed` ở cấp cha. Đưa `Fact Startup Count`, `Total Raised Usd` và `Outcome Share of Parent %` vào Values.

#### 3.10.8.2. Sử dụng Pivot Excel

* **Rows:** `Dim_Outcome` → `Outcome Breakdown` (`Outcome Status` → `Outcome Detail`).
* **Values:** `Fact Startup Count`, `Total Raised Usd`, `Outcome Share of Parent %`.
* Mở nhánh `Survived`; giữ nhánh `Failed` đóng ở cấp tổng. Tỷ trọng ở các dòng con Survived tính trên tổng Survived.

#### 3.10.8.3. Sử dụng ngôn ngữ MDX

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

#### 3.10.8.4. Nhận xét & Data Storytelling

* Theo số liệu CSV, nhóm Survived có **16.413** startup: `still_operating` **14.432** (**87,93%**), `acquired` **1.971** (**12,01%**) và `ipo` **10** (**0,06%**) trong nhóm Survived.
* Dòng `Failed` cho thấy quy mô nhóm thất bại ở cấp tổng; các chi tiết thất bại không được bung ở câu này. Q9 phân tích riêng các nguyên nhân thất bại.
* Tỷ lệ và số lượng trên là đối chiếu từ CSV, chưa xác nhận bằng truy vấn trực tiếp sau khi Process Cube.

---

### 3.10.9. Câu truy vấn 9: Xếp hạng nguyên nhân thất bại theo tỷ trọng trong nhóm Failed

#### 3.10.9.1. Sử dụng Cube Browser

* **Mục tiêu:** Phân rã nhánh `Failed` thành các nguyên nhân, xếp theo số startup giảm dần và hiển thị tỷ trọng từng nguyên nhân trong nhóm Failed.
* **Thao tác:** Đưa `Outcome Breakdown` vào Rows, mở `Failed` xuống `Outcome Detail`; đưa `Fact Startup Count`, `Total Raised Usd` và `Outcome Share of Parent %` vào Values.

#### 3.10.9.2. Sử dụng Pivot Excel

* **Rows:** `Outcome Breakdown` → chọn nhánh `Failed` → `Outcome Detail`.
* **Values:** `Fact Startup Count`, `Total Raised Usd`, `Outcome Share of Parent %`.
* Sắp xếp giảm dần theo `Fact Startup Count`.

#### 3.10.9.3. Sử dụng ngôn ngữ MDX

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

#### 3.10.9.4. Nhận xét & Data Storytelling

* Đối chiếu CSV: `no_market_need` có **12.376** startup (**39,18%** nhóm Failed); `ran_out_of_cash` có **8.981** (**28,43%**).
* `Total Raised Usd` ở đây là tổng lifetime raised được ghi nhận cho các startup thuộc nguyên nhân đó; không phải khoản lỗ ròng của nhà đầu tư hay số vốn mất trắng. Dataset không cho biết dòng tiền đã chi vào đâu, khoản thanh lý/tài sản thu hồi hay proceeds của nhà đầu tư; không suy diễn các khoản này từ tổng vốn huy động.
* Số liệu là đối chiếu từ CSV, chưa phải kết quả chạy MDX trên SSAS.

---

### 3.10.10. Câu truy vấn 10: Định vị Lát cắt Phân tích Chuyên sâu (Slice) Chi phí và Runway riêng cho Ngành tech_saas

#### 3.10.10.1. Sử dụng Cube Browser

* **Mục tiêu:** Cố định góc nhìn phân tích riêng cho ngành Software-as-a-Service (`tech_saas`) bằng thao tác Slice (Cắt lát), nhằm đánh giá quy mô vốn huy động, tốc độ đốt tiền bình quân (`Avg Monthly Burn Rate`) và thời gian dự phòng tài chính bình quân (`Avg Runway Months`) theo từng kênh tài trợ vốn.
* **Thao tác kéo thả chi tiết:**  
  * **Vùng Filter (Phía trên lưới):**
    * Chọn Dimension: `Dim_Industry`
    * Hierarchy: `Industry`
    * Operator: `Equal`
    * Filter Expression: Chọn riêng giá trị `{ tech_saas }`.
  * **Vùng Rows (Trục dòng):**
    * Mở thư mục `Dim_Funding` $\rightarrow$ Kéo thuộc tính **`Funding Path`** thả vào vùng Rows (cột đầu tiên).
  * **Vùng Values (Trục cột giá trị):**
    * Kéo độ đo `Total Raised Usd` (Tổng vốn huy động).
    * Kéo Calculated Member **`[Avg Monthly Burn Rate]`** (Mức đốt tiền bình quân hàng tháng).
    * Kéo Calculated Member **`[Avg Runway Months]`** (Số tháng dự phòng tiền mặt bình quân).
    * *(Tùy chọn)* Kéo thêm `Fact Startup Count` để quan sát quy mô mẫu.
  * Nhấn biểu tượng dấu chấm than đỏ **`!` (Execute)** trên thanh công cụ.

#### 3.10.10.2. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Filters:** Kéo `Dim_Industry` $\rightarrow$ `Industry` vào vùng Filters. Nhấp vào ô Filter trên bảng tính, chọn giá trị **`tech_saas`**.
  * **Rows:** Kéo `Dim_Funding` $\rightarrow$ **`funding_path`** vào vùng Rows.
  * **Values:** Kéo các trường:
    * `Total Raised Usd`
    * `[Avg Monthly Burn Rate]`
    * `[Avg Runway Months]`
* **Trực quan hóa (PivotChart):**
  * Do chi phí đốt tiền (`Avg Monthly Burn Rate` tính bằng hàng chục đến hàng trăm nghìn USD) và thời gian dự phòng (`Avg Runway Months` tính bằng tháng: ~17–20 tháng) có đơn vị đo lường và thang đo chênh lệch rất lớn:
  * **Giải pháp trực quan tối ưu:** Chèn biểu đồ kết hợp **Combo Chart (Clustered Column - Line on Secondary Axis)**:
    * Trục chính bên trái (Primary Axis - Dạng cột Clustered Column): Biểu diễn **`Avg Monthly Burn Rate`** ($/tháng) để so sánh giữa các funding path.
    * Trục phụ bên phải (Secondary Axis - Dạng đường Line with Markers): Biểu diễn **`Avg Runway Months`** (tháng) để theo dõi thời gian sinh tồn dự phòng của từng nhóm.

#### 3.10.10.3. Sử dụng ngôn ngữ MDX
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

#### 3.10.10.4. Diễn giải và giới hạn (Câu truy vấn 10)

Q10 cố định ngành `tech_saas` rồi so sánh vốn lifetime raised, burn rate bình quân và runway bình quân theo funding path. Các con số trong bảng/kết quả client cần được refresh và đối chiếu sau Process trước khi trích dẫn.

Không suy từ các measure này ra ARR, CAC, trợ giá, thanh khoản khả dụng, kỷ luật tài chính hoặc nguyên nhân của mức chi tiêu. `Runway` ở đây là giá trị trong nguồn dữ liệu được tổng hợp theo mô hình; không thay thế số dư tiền mặt và dự báo dòng tiền tại một ngày cụ thể.

### 3.10.11. Câu truy vấn 11: So sánh PMF và Unit Economics theo Premature Scaling

#### 3.10.11.1. Cube Browser / Pivot Excel

* **Rows:** Premature Scaling với hai nhóm 0 và 1.
* **Values:** Fact Startup Count, [Avg PMF Score], [Avg Unit Economics Score].
* Diễn giải 0 và 1 theo đúng cờ nguồn; không đổi nhãn 0 thành “nhóm vận hành kỷ luật” nếu chưa có định nghĩa độc lập hỗ trợ.

#### 3.10.11.2. MDX

```mdx
SELECT
  {
    [Measures].[Fact Startup Count],
    [Measures].[Avg PMF Score],
    [Measures].[Avg Unit Economics Score]
  } ON COLUMNS,
  NON EMPTY
    { [Dim_Execution].[Premature Scaling].[Premature Scaling].&[0], [Dim_Execution].[Premature Scaling].[Premature Scaling].&[1], [Dim_Execution].[Premature Scaling].[All] } ON ROWS
FROM [Startup Cube]
```

#### 3.10.11.3. Diễn giải và giới hạn nhân quả

Đây là so sánh mô tả giữa hai nhóm theo cờ premature_scaling. Luôn trình bày cỡ mẫu cùng hai điểm bình quân. Không kết luận mức chênh lệch là đáng kể về thống kê; query này không phải kiểm định thống kê và không kết luận premature scaling gây ra kết quả. Cần phân tích thêm yếu tố gây nhiễu, thiết kế nghiên cứu và kiểm định phù hợp trước khi phát biểu nhân quả. premature_scaling = 0 chỉ là giá trị 0 của biến nguồn, không tự chứng minh nhóm đó “kỷ luật”.

### 3.10.12. Câu truy vấn 12: Vốn huy động lũy kế theo Cohort năm thành lập

#### 3.10.12.1. Cube Browser / Pivot Excel

* **Rows:** Founding Year.
* **Values:** Total Raised Usd và [Cumulative Capital by Founding Cohort].
* Total Raised Usd tại một năm là tổng lifetime raised được ghi nhận cho các startup thuộc cohort thành lập năm đó; measure lũy kế cộng các cohort từ đầu tập năm đến cohort hiện tại.

#### 3.10.12.2. MDX: toàn bộ năm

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
    LastPeriods(5, [Dim_Time].[Founding Year].[Founding Year].[2021]) ON ROWS
FROM [Startup Cube]
```

#### 3.10.12.3. Ngữ nghĩa và giới hạn

Measure này là tổng lifetime raised của các startup trong các cohort founding year đã đi qua theo thứ tự member; nó không phải YTD theo lịch giao dịch. Dữ liệu hiện không có ngày/sự kiện gọi vốn để xác định vốn thực nhận trong từng năm. Vì vậy không suy ra dòng tiền giải ngân, thanh khoản thị trường, VC dry powder hay quan hệ với chu kỳ kinh tế từ đường lũy kế này. Ở All, measure trả tổng vốn trong phạm vi lọc hiện tại.

### 3.10.13. Câu truy vấn 13: Top 3 và Bottom 3 tăng trưởng số startup theo năm

#### 3.10.13.1. Cube Browser / Pivot Excel

* **Rows:** Founding Year; **Values:** Fact Startup Count, [Prev Year Startups], [YoY Growth %].
* Loại năm không có số startup năm trước hoặc có mẫu số bằng 0 trước khi xếp hạng.
* Chỉ so năm liền kề lịch khi các member năm liên tục và đúng year key. PrevMember lùi một member theo thứ tự Key; nếu lịch có khoảng trống thì member đó không nhất thiết là năm lịch N-1.

#### 3.10.13.2. MDX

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

#### 3.10.13.3. Diễn giải và điều kiện

Năm đầu không có năm liền trước và các năm có prior count rỗng/0 bị loại trước Top/Bottom. Với lịch đủ, liên tục từ 2008 đến 2021, tập hợp hợp lệ dự kiến là 2009–2021; cần xác minh các year key sau Process. Không khẳng định trước những năm nào đứng Top/Bottom nếu chưa chạy lại truy vấn trên cube hiện tại. Tăng/giảm số startup theo cohort chỉ là biến động của tập dữ liệu, không tự chứng minh “bùng nổ”, “suy giảm thị trường” hay quan hệ nhân quả kinh tế.

### 3.10.14. Câu truy vấn 14: Drilldown Founding Period xuống Founding Year (Founding Cohorts)

#### 3.10.14.1. Sử dụng Cube Browser

* **Mục tiêu:** So sánh quy mô startup, vốn huy động và `Avg Years To Outcome` theo ba giai đoạn thành lập, sau đó mở từng giai đoạn xuống các năm.
* **Thao tác:** Dùng hierarchy `Founding Cohorts`; đưa `Founding Period` vào Rows rồi drill-down xuống `Founding Year`. Đưa `Fact Startup Count`, `Total Raised Usd`, `Avg Years To Outcome` vào Values.
* **Lưu ý:** Dùng hierarchy mới `Founding Cohorts`. `Time Hierarchy` cũ vẫn được giữ ẩn trong Cube để tương thích, nhưng không còn là đường phân cấp chính cho câu này.

#### 3.10.14.2. Sử dụng Pivot Excel

* **Rows:** `Dim_Time` → `Founding Cohorts` (`Founding Period` → `Founding Year`).
* **Values:** `Fact Startup Count`, `Total Raised Usd`, `Avg Years To Outcome`.
* Dùng nút mở rộng/thu gọn để xem tổng theo cohort hoặc chi tiết theo năm.

#### 3.10.14.3. Sử dụng ngôn ngữ MDX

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

#### 3.10.14.4. Nhận xét & Data Storytelling

* Đối chiếu CSV, `2015` có tổng vốn huy động khoảng **5,89 tỷ USD**; `2017` có `Avg Years To Outcome` khoảng **5,30 năm**, thấp nhất trong các năm thành lập ở dữ liệu hiện tại.
* Đây là vòng đời trung bình ghi nhận trên toàn bộ startup trong năm đó; truy vấn không lọc riêng `Failed`, nên không thể kết luận rằng startup năm 2017 “thất bại nhanh nhất”.
* Các con số trên là đối chiếu CSV, chưa xác nhận bằng kết quả SSAS sau Deploy/Process.

---

### 3.10.15. Câu truy vấn 15: Top 5 ngành có Runway bình quân dưới ngưỡng phân tích, xếp theo Burn Rate (FILTER, ORDER, HEAD)

#### 3.10.15.1. Sử dụng Cube Browser

* **Mục tiêu:** Lấy tối đa 5 ngành có `Avg Runway Months < 19`, sau đó xếp giảm dần theo `Avg Monthly Burn Rate`. Ngưỡng 19 tháng là tham số phân tích do người làm chọn, không phải chuẩn rủi ro.
* **Thao tác kéo thả chi tiết:**  
  * **Vùng Rows:** Mở `Dim_Industry` ➔ Kéo thuộc tính **`Industry`** thả vào vùng Rows.
  * **Bộ lọc điều kiện tài chính:** Thiết lập Value Filter trên `Industry`: `[Avg Runway Months] < 19`; hiển thị `Fact Startup Count` cùng kết quả để nhận biết nhóm ít quan sát.
  * **Sắp xếp thứ hạng:** Nhấp chuột phải vào tiêu đề cột `Avg Monthly Burn Rate` ➔ Chọn **Sort Descending** (Sắp xếp giảm dần).
  * **Vùng Values:** 
    * Kéo độ đo đếm `Fact Startup Count` (Quy mô doanh nghiệp).
    * Kéo Calculated Member **`[Avg Monthly Burn Rate]`** (Tốc độ tiêu hao tiền mặt hàng tháng).
    * Kéo Calculated Member **`[Avg Runway Months]`** (Số tháng dự phòng sinh tồn còn lại).
    * Kéo độ đo tổng vốn **`Total Raised Usd`** (Tổng nguồn vốn đầu tư tích lũy).
  * Nhấn biểu tượng dấu chấm than đỏ **`!` (Execute)** trên thanh công cụ và giữ lại 5 dòng đầu tiên.

#### 3.10.15.2. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** Kéo `Dim_Industry` ➔ **`Industry`** vào vùng Rows.
  * **Values:** Kéo lần lượt `Fact Startup Count`, `[Avg Monthly Burn Rate]`, `[Avg Runway Months]`, và `Total Raised Usd`.
  * **Thiết lập bộ lọc kép (Dual Criteria Filtering):**
    * *Bước 1 (Kích hoạt lọc đa tiêu chí):* Nhấp chuột phải vào PivotTable ➔ Chọn **PivotTable Options...** ➔ Thẻ **Totals & Filters** ➔ Tích chọn **"Allow multiple filters per field"** ➔ Nhấn **OK**.
    * *Bước 2 (Lọc ngưỡng an toàn dòng tiền):* Nhấp vào mũi tên lọc tại **Row Labels** ➔ Chọn **Value Filters** ➔ **Less Than...** ➔ Nhập `19` cho trường `Avg Runway Months`.
    * *Bước 3 (Lọc Top chi tiêu):* Tiếp tục nhấp vào mũi tên lọc tại **Row Labels** ➔ Chọn **Top 10...** ➔ Chọn **Top 5** theo trường `Avg Monthly Burn Rate`.
* **Trực quan hóa (PivotChart):** Có thể dùng biểu đồ kết hợp **Combo Chart (Clustered Column - Line on Secondary Axis)**; ghi rõ đơn vị trên từng trục:
  * Cột (Primary Axis): `Avg Monthly Burn Rate` biểu thị tốc độ đốt tiền khốc liệt.
  * Đường (Secondary Axis): `Avg Runway Months` (tháng). Đây là measure runway, không phải đường ngưỡng; nếu cần mốc 19 tháng, thêm đường tham chiếu riêng và ghi rõ đó là tham số phân tích.

#### 3.10.15.3. Sử dụng ngôn ngữ MDX
```mdx
WITH 
SET [HighBurnIndustries] AS
  HEAD(
    ORDER(
      FILTER(
        [Dim_Industry].[Industry].[Industry].Members,
        [Measures].[Avg Runway Months] < 19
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

#### 3.10.15.4. Diễn giải và giới hạn (Câu truy vấn 15)

Q15 chọn tối đa năm ngành có `Avg Runway Months < 19`, rồi sắp giảm dần theo `Avg Monthly Burn Rate`. Ngưỡng 19 tháng là **ngưỡng phân tích do người làm chọn**, không phải chuẩn cảnh báo được suy ra từ dữ liệu hay quy định ngành. Query không đặt điều kiện cỡ mẫu tối thiểu, nên cần hiển thị `Fact Startup Count` và thận trọng với ngành có ít quan sát.

Kết quả chỉ mô tả trung bình theo ngành. Nó không xác định nguy cơ mất khả năng thanh toán, nhu cầu bridge round, thời gian thẩm định VC, nguyên nhân của burn rate, hoặc tình trạng của từng startup. Hãy xác nhận thứ hạng sau khi chạy MDX trên cube hiện hành.
