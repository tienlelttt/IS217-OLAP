# CHƯƠNG 3\. QUÁ TRÌNH PHÂN TÍCH DỮ LIỆU ĐA CHIỀU (SSAS &amp; OLAP)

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
  * Bấm **Next** ➔ **Install** và chờ tiến trình cài đặt dịch vụ `MSOLAP` hoàn tất.
3. **Kiểm tra Dịch vụ (Service Verification):**  
  * Mở **SQL Server Management Studio (SSMS)**, chọn **Server type: Analysis Services**, nhập tên Server **`localhost`** (hoặc `localhost\SQL2022`) và bấm **Connect** để xác nhận dịch vụ SSAS đã khởi chạy thành công.

---

## 3.2\. TẠO MỚI PROJECT SSAS

1. **Thao tác khởi tạo dự án trên Visual Studio:**  
  * Mở Visual Studio 2022 ➔ Chọn **Create a new project**.
  * Chọn Template: **Analysis Services Multidimensional &amp; Data Mining Project**.
  * Đặt tên Project: **`StartupSurvival_SSAS`**.
  * Đặt vị trí lưu trữ dự án (Location) và bấm **Create**.
2. **Cấu trúc thư mục Solution Explorer:**  
  * Thư mục dự án bao gồm 4 thành phần chính: **Data Sources** (Nguồn kết nối), **Data Source Views** (Khung nhìn mô hình dữ liệu), **Cubes** (Khối dữ liệu đa chiều), và **Dimensions** (Các chiều dữ liệu).

---

## 3.3\. XÁC ĐỊNH DỮ LIỆU NGUỒN (DATA SOURCES)

1. Nhấp chuột phải vào thư mục **Data Sources** trong Solution Explorer ➔ Chọn **New Data Source...** ➔ Cửa sổ **Data Source Wizard** xuất hiện.
2. Chọn **Create a data source based on an existing or new connection** ➔ Bấm **New...**
3. Trong cửa sổ **Connection Manager**:  
  * **Provider:** Chọn `Native OLE DB\Microsoft OLE DB Provider for SQL Server` (hoặc `MSOLEDBSQL`).
  * **Server name:** Nhập `localhost` (hoặc tên máy tính local).
  * **Authentication:** Chọn `Use Windows Authentication`.
  * **Connect to a database:** Chọn cơ sở dữ liệu Kho dữ liệu **`StartupSurvival_DW`**.
  * Bấm **Test Connection** để đảm bảo kết nối thành công ➔ Nhấn **OK**.
4. **Cấu hình Impersonation Information (Ủy quyền tài khoản):**  
  * Chọn **Use the service account** (hoặc *Use the credentials of the current user*) để SSAS Engine sử dụng quyền của dịch vụ khi đọc dữ liệu từ CSDL Kho dữ liệu.
5. Bấm **Finish** và đặt tên Data Source là **`StartupSurvival_DW`**.

---

## 3.4\. XÁC ĐỊNH KHUNG NHÌN DỮ LIỆU NGUỒN (DATA SOURCE VIEWS - DSV)

1. Nhấp chuột phải vào thư mục **Data Source Views** ➔ Chọn **New Data Source View...** ➔ Nhấn **Next**.
2. **Select Data Source:** Chọn Nguồn `StartupSurvival_DW` vừa khởi tạo ➔ Nhấn **Next**.
3. **Select Tables and Views:**  
  * Tại ô bên trái (*Available objects*), chọn bảng sự kiện trung tâm **`Fact_Startup`** và bấm nút **`&gt;`** để chuyển sang bên phải (*Included objects*).
  * Chọn tiếp 6 bảng chiều tương ứng:  
    1. **`Dim_Time`**
    2. **`Dim_Industry`**
    3. **`Dim_Funding`**
    4. **`Dim_Founder`**
    5. **`Dim_Execution`**
    6. **`Dim_Outcome`**
  * Bấm nút **Add Related Tables** để hệ thống tự động nhận diện mối quan hệ Khóa ngoại (Foreign Key Relationships) giữa bảng Fact và 6 bảng Dim.
4. Bấm **Next** ➔ Đặt tên DSV là **`StartupSurvival_DSV`** ➔ Nhấn **Finish**.
5. Màn hình thiết kế DSV sơ đồ **Star Schema** với 1-Hop Join giữa `Fact_Startup` và 6 Bảng Chiều sẽ hiển thị trực quan.

---

## 3.5\. MÔ TẢ SCHEMA VÀ XÂY DỰNG CUBE

### 3.5.1\. Mô tả Schema Star Schema Thuần túy

Hệ thống sử dụng **Lược đồ Hình sao (Star Schema thuần túy)** với trung tâm là bảng **`Fact_Startup`** kết nối trực tiếp đến 6 bảng chiều (`Dim_Time`, `Dim_Industry`, `Dim_Funding`, `Dim_Founder`, `Dim_Execution`, `Dim_Outcome`) thông qua quan hệ 1 - N (One-to-Many). Cấu trúc 1-hop join này triệt tiêu hoàn toàn các phép Join phức tạp đa cấp, tối ưu hóa tốc độ truy xuất của SSAS Engine và đem lại trải nghiệm kéo thả mượt mà cho người dùng.

### 3.5.2\. Tạo Cube và Dimensions

1. Nhấp chuột phải vào thư mục **Cubes** ➔ Chọn **New Cube...** ➔ Mở **Cube Wizard**.
2. Chọn **Use existing tables** ➔ Nhấn **Next**.
3. **Select Measure Group Tables:** Tích chọn bảng sự kiện **`Fact_Startup`** ➔ Nhấn **Next**.
4. **Select Measures:** Tích chọn các cột độ đo số học trong `Fact_Startup`:  
  * `total_raised_usd`, `monthly_burn_rate`, `runway_months`, `n_cofounders`, `pivots`, `years_to_outcome`, `product_market_fit_score`, `unit_economics_score`, `marketing_effectiveness`, `cofounder_conflict`, `team_completeness`, `failed`, `survived_5y`.
  * Tích chọn độ đo đếm mặc định: **`Fact Startup Count`**.
5. **Select Existing Dimensions:** Tích chọn 6 Bảng Chiều đã có trong DSV.
6. Đặt tên Cube là **`Startup Cube`** ➔ Nhấn **Finish**.

### 3.5.3\. Thêm thuộc tính vào Dimensions

Nhấp đúp vào từng Bảng Chiều trong thư mục **Dimensions** để kéo các thuộc tính từ khung *Attributes* bên trái vào cây phân cấp:

* **`Dim_Time`:** `time_key`, `founding_year`, `outcome_year`.
* **`Dim_Industry`:** `industry_key`, `industry`.
* **`Dim_Funding`:** `funding_key`, `funding_path`.
* **`Dim_Founder`:** `founder_key`, `founder_prior_exits`, `prior_failures`, `domain_exp_years`, `technical_cofounder`, `age_of_founder`.
* **`Dim_Execution`:** `execution_key`, `did_customer_validation`, `premature_scaling`.
* **`Dim_Outcome`:** `outcome_key`, `outcome`, `failure_reason`.

### 3.5.4\. Tạo Hierarchies và Attribute Relationships

1. **Phân cấp Thời gian (`Dim_Time`):**  
  * Tạo Hierarchy đặt tên là **`Time Hierarchy`**: Cấp cao nhất là `founding_year` ➔ Cấp dưới là `outcome_year`.
  * Thiết lập **Attribute Relationship**: `outcome_year` ➔ `founding_year`.
2. **Phân cấp Ngành &amp; Gọi vốn (`Dim_Industry` &amp; `Dim_Funding`):**  
  * Đảm bảo thuộc tính `industry` và `funding_path` được thiết lập làm Key Attribute hoặc Display Name hiển thị trên giao diện người dùng.

### 3.5.5. Xác định Measures và Calculated Members

1. **Thiết lập hàm tổng hợp (Aggregate Function) cho Measures trong Cube Designer:**

  * **Lưu ý kiến trúc & Giải trình kỹ thuật (Architectural Rationale):** Trong SSAS Multidimensional, thuộc tính `AggregateFunction` của một measure vật lý không có tùy chọn `Average` đơn thuần (chỉ cung cấp `Sum`, `Count`, `Min`, `Max`, `DistinctCount`, và `AverageOfChildren`). Do các chỉ số trung bình mang đặc tính phi cộng dồn (*semi-additive*), nguyên tắc thiết kế tối ưu trong Data Warehouse là **giữ nguyên hàm tổng hợp vật lý `SUM`** cho toàn bộ các độ đo định lượng, và dẫn xuất giá trị trung bình thông qua **Thành viên tính toán (Calculated Members)** hoặc biểu thức MDX. Giải pháp này đảm bảo tính toàn vẹn toán học khi Roll-up / Drill-down qua các cấp phân cấp (Hierarchy).
  * **Cấu hình cụ thể:**
    * `total_raised_usd`: Hàm **`SUM`** (Tổng quy mô vốn đầu tư tích lũy).
    * `monthly_burn_rate`, `runway_months`, `pivots`, `years_to_outcome`, `product_market_fit_score`, `unit_economics_score`, `marketing_effectiveness`, `cofounder_conflict`, `team_completeness`: Giữ nguyên hàm **`SUM`** làm cơ sở dữ liệu nền tảng phục vụ tính toán trung bình.
    * `failed`, `survived_5y`: Hàm **`SUM`** (Cờ nhị phân 0/1 đếm số lượng startup).
    * `Fact Startup Count`: Hàm **`COUNT`** (Tổng số bản ghi startup trong khối).

2. **Tạo các Thành viên Tính toán (Calculated Members) trong Tab Calculations:**

  * **Mức đốt tiền bình quân tháng (`[Avg Monthly Burn Rate]`):**
  ```mdx
  CREATE MEMBER CURRENTCUBE.[Measures].[Avg Monthly Burn Rate] AS
    IIF([Measures].[Fact Startup Count] = 0, NULL,
        [Measures].[monthly_burn_rate] / [Measures].[Fact Startup Count]),
    FORMAT_STRING = "Currency",
    VISIBLE = 1;
  ```
  * **Thời gian duy trì dự phòng bình quân (`[Avg Runway Months]`):**
  ```mdx
  CREATE MEMBER CURRENTCUBE.[Measures].[Avg Runway Months] AS
    IIF([Measures].[Fact Startup Count] = 0, NULL,
        [Measures].[runway_months] / [Measures].[Fact Startup Count]),
    FORMAT_STRING = "#,##0.0",
    VISIBLE = 1;
  ```
  * **Điểm Kinh tế đơn vị bình quân (`[Avg Unit Economics]`):**
  ```mdx
  CREATE MEMBER CURRENTCUBE.[Measures].[Avg Unit Economics] AS
    IIF([Measures].[Fact Startup Count] = 0, NULL,
        [Measures].[unit_economics_score] / [Measures].[Fact Startup Count]),
    FORMAT_STRING = "#,##0.00",
    VISIBLE = 1;
  ```
  * **Tỷ lệ sống sót 5 năm (`[Survival Rate 5Y %]`):**  
  ```mdx
  CREATE MEMBER CURRENTCUBE.[Measures].[Survival Rate 5Y %] AS  
    IIF([Measures].[Fact Startup Count] = 0, NULL,  
        [Measures].[survived_5y] / [Measures].[Fact Startup Count]),  
    FORMAT_STRING = "Percent",  
    VISIBLE = 1;  
  ```
  * **Tỷ lệ thất bại (`[Failure Rate %]`):**  
  ```mdx
  CREATE MEMBER CURRENTCUBE.[Measures].[Failure Rate %] AS  
    IIF([Measures].[Fact Startup Count] = 0, NULL,  
        [Measures].[failed] / [Measures].[Fact Startup Count]),  
    FORMAT_STRING = "Percent",  
    VISIBLE = 1;  
  ```
  * **Tập hợp Đặt tên Rủi ro cao (`[High Risk Startups]`):**  
  ```mdx
  CREATE SET CURRENTCUBE.[High Risk Startups] AS  
    Filter([Dim Execution].[execution_key].[execution_key].Members, [Measures].[runway_months] < 12);  
  ```

### 3.5.6\. Deploy và Process Analysis Services Project

1. **Cấu hình Target Server:**  
  * Nhấp chuột phải vào Project `StartupSurvival_SSAS` ➔ Chọn **Properties**.
  * Mục **Configuration Properties** ➔ **Deployment**:  
    * **Server:** Nhập `localhost` (hoặc tên Instance SSAS).
    * **Database:** Nhập `StartupSurvival_SSAS`.
2. **Triển khai và Xử lý Khối (Deploy &amp; Process):**  
  * Bấm chuột phải vào Project ➔ Chọn **Deploy**.
  * Hệ thống tiến hành biên dịch mã XMLA, gửi cấu trúc Cube lên SSAS Server và thực thi tiến trình **`Process Full`** nạp dữ liệu từ SQL Server Kho dữ liệu vào bộ nhớ đệm RAM đa chiều.
  * Khi cửa sổ thông báo **`Deployment Completed Successfully`** xuất hiện, Cube đã sẵn sàng phục vụ truy vấn.

---

## 3.6\. PHÂN TÍCH BẰNG ANALYSIS SERVICES (MANUAL OLAP) – 15 CÂU TRUY VẤN

Thao tác Manual OLAP được thực hiện trực tiếp trên giao diện **Cube Browser** của SSAS (hoặc SSMS / Visual Studio). Dưới đây là bảng tổng hợp ma trận và hướng dẫn kéo/thả chi tiết cho 15 câu truy vấn nghiệp vụ.

### 📊 BẢNG TỔNG HỢP MA TRẬN 15 CÂU TRUY VẤN MANUAL OLAP

| STT     | Kịch bản Phân tích Nghiệp vụ                    | Thao tác OLAP               | Bảng Fact / Measures Sử dụng                 | Bảng Dim / Attribute Sử dụng                         |
| ------- | ----------------------------------------------- | --------------------------- | -------------------------------------------- | ---------------------------------------------------- |
| **Q1**  | Thống kê Vốn gọi &amp; Burn rate theo Ngành         | Roll-up &amp; Projection        | `total_raised_usd`, `monthly_burn_rate`      | `Dim_Industry.industry`                              |
| **Q2**  | Tỷ lệ sống sót 5 năm theo Nguồn vốn             | Slice &amp; Calculated Member   | `survived_5y`, `Fact Startup Count`          | `Dim_Funding.funding_path`                           |
| **Q3**  | Báo động Rủi ro Tài chính (Runway &lt; 12m)        | Dice &amp; Filter               | `monthly_burn_rate`, `runway_months`         | `Dim_Execution.execution_key`, `Dim_Funding`         |
| **Q4**  | Ma trận Tích Cartesian Ngành nghề x Nguồn vốn   | Pivot &amp; Crossjoin           | `total_raised_usd`                           | `Dim_Industry.industry` x `Dim_Funding.funding_path` |
| **Q5**  | Top 3 Ngành thu hút vốn đầu tư lớn nhất         | Top-N Filter                | `total_raised_usd`                           | `Dim_Industry.industry`                              |
| **Q6**  | Thị phần đóng góp vốn (%) toàn thị trường       | Roll-up &amp; Tuple Comparison  | `total_raised_usd`                           | `Dim_Industry.industry`                              |
| **Q7**  | Rủi ro Mâu thuẫn Co-founder (&gt; 5.0)             | Dice &amp; Filter               | `cofounder_conflict`, `team_completeness`    | `Dim_Founder.founder_key`                            |
| **Q8**  | Pivots &amp; Vòng đời nhóm Exit thành công          | Sub-set Filter              | `pivots`, `years_to_outcome`                 | `Dim_Outcome.outcome` (`acquired`, `ipo`)            |
| **Q9**  | Cơ cấu Tỷ lệ Thất bại theo Nguyên nhân          | Roll-up &amp; Dice              | `failed`, `Fact Startup Count`               | `Dim_Outcome.failure_reason`                         |
| **Q10** | Lát cắt phân tích riêng cho ngành `tech_saas`   | Slice                       | `total_raised_usd`, `burn_rate`, `runway`    | `Dim_Industry.industry` (`tech_saas`)                |
| **Q11** | Tác hại của Mở rộng quy mô quá sớm              | Binary Attribute Comparison | `product_market_fit_score`, `unit_economics` | `Dim_Execution.premature_scaling`                    |
| **Q12** | Vốn gọi dồn tích lũy theo năm (`YTD`)           | Time-Intelligence           | `total_raised_usd`                           | `Dim_Time.founding_year`                             |
| **Q13** | So sánh số Startup thành lập với năm liền trước | Parallel Period Comparison  | `Fact Startup Count`                         | `Dim_Time.founding_year`                             |
| **Q14** | Xếp hạng Nguồn vốn theo Tỷ lệ sống sót          | Order &amp; Rank                | `survived_5y`, `Fact Startup Count`          | `Dim_Funding.funding_path`                           |
| **Q15** | Tác động của Co-founder Kỹ thuật                | Binary Comparison           | `marketing_effectiveness`, `unit_economics`  | `Dim_Founder.technical_cofounder`                    |

---

### HƯỚNG DẪN THAO TÁC KÉO THẢ CHI TIẾT CHO 15 CÂU MANUAL OLAP

#### 3.6.1\. Câu 1: Thống kê Vốn gọi &amp; Burn rate theo Ngành nghề

* **Mục tiêu:** Thống kê tổng số vốn huy động lũy kế (`total_raised_usd`) và mức đốt tiền hàng tháng bình quân (`monthly_burn_rate`) theo từng ngành.
* **Thao tác kéo thả trên SSAS Browser:**  
  1. Kéo thuộc tính `Dim_Industry.industry` thả vào vùng **Rows**.
  2. Kéo độ đo `total_raised_usd` (SUM) và `monthly_burn_rate` (AVG) thả vào vùng **Values**.

#### 3.6.2\. Câu 2: Đo lường Tỷ lệ sống sót 5 năm theo Nguồn vốn

* **Mục tiêu:** Tính tỷ lệ % doanh nghiệp duy trì hoạt động vượt mốc 5 năm phân bổ theo từng lộ trình gọi vốn.
* **Thao tác kéo thả trên SSAS Browser:**  
  1. Kéo thuộc tính `Dim_Funding.funding_path` thả vào vùng **Rows**.
  2. Kéo độ đo đếm `survived_5y` và `Fact Startup Count` (hoặc Calculated Member `[Survival Rate 5Y %]`) thả vào vùng **Values**.

#### 3.6.3\. Câu 3: Báo động Rủi ro Tài chính (Runway &lt; 12 tháng)

* **Mục tiêu:** Trích xuất danh sách và chi phí đốt tiền của nhóm startup có thời gian duy trì còn lại dưới 12 tháng.
* **Thao tác kéo thả trên SSAS Browser:**  
  1. Kéo thuộc tính `runway_months` vào vùng **Filters**, chọn tiêu chí lọc `&lt; 12`.
  2. Kéo `Dim_Funding.funding_path` thả vào vùng **Rows**.
  3. Kéo độ đo `monthly_burn_rate` và `runway_months` vào vùng **Values**.

#### 3.6.4\. Câu 4: Ma trận Tích Cartesian giữa Ngành nghề và Nguồn vốn

* **Mục tiêu:** Lập ma trận chéo hai chiều phân tích quy mô vốn huy động giữa Ngành nghề và Kênh tài trợ.
* **Thao tác kéo thả trên SSAS Browser:**  
  1. Kéo `Dim_Industry.industry` đặt vào vùng **Rows**.
  2. Kéo `Dim_Funding.funding_path` đặt vào vùng **Columns**.
  3. Kéo độ đo `total_raised_usd` thả vào vùng **Values**.

#### 3.6.5\. Câu 5: Lọc Top 3 Ngành thu hút vốn đầu tư lớn nhất

* **Mục tiêu:** Xếp hạng và cắt lấy đúng 3 ngành chiếm tổng số vốn tài trợ cao nhất.
* **Thao tác kéo thả trên SSAS Browser:**  
  1. Kéo `Dim_Industry.industry` thả vào vùng **Rows**.
  2. Nhấp chuột phải vào cột `industry` ➔ Chọn **Filter** ➔ Chọn **Top 10...** ➔ Chỉnh thông số thành **Top 3** theo độ đo `total_raised_usd`.
  3. Kéo độ đo `total_raised_usd` thả vào vùng **Values**.

#### 3.6.6\. Câu 6: Tính Thị phần Vốn đóng góp (%) của từng ngành so với Toàn thị trường

* **Mục tiêu:** Đo lường tỷ trọng vốn (%) của từng lĩnh vực so với giá trị tổng toàn bộ thị trường.
* **Thao tác kéo thả trên SSAS Browser:**  
  1. Kéo `Dim_Industry.industry` vào vùng **Rows**.
  2. Kéo độ đo `total_raised_usd` và Calculated Member `[Capital Share %]` thả vào vùng **Values**.

#### 3.6.7\. Câu 7: Chẩn đoán Rủi ro Mâu thuẫn Co-founder (&gt; 5.0)

* **Mục tiêu:** Lọc nhóm startup chịu điểm mâu thuẫn ban sáng lập vượt ngưỡng 5.0 và xem điểm hoàn thiện đội ngũ.
* **Thao tác kéo thả trên SSAS Browser:**  
  1. Đưa độ đo `cofounder_conflict` vào vùng **Filters**, đặt điều kiện `&gt; 5.0`.
  2. Kéo `Dim_Founder.founder_key` (hoặc `age_of_founder`) thả vào vùng **Rows**.
  3. Kéo độ đo `cofounder_conflict` và `team_completeness` vào vùng **Values**.

#### 3.6.8\. Câu 8: Phân tích Pivots &amp; Vòng đời ở nhóm Exit thành công (`acquired`, `ipo`)

* **Mục tiêu:** Đo lường số lần chuyển hướng mô hình và tuổi đời trung bình của nhóm thoái vốn thành công.
* **Thao tác kéo thả trên SSAS Browser:**  
  1. Kéo `Dim_Outcome.outcome` vào vùng **Filters**, chọn tích `acquired` và `ipo`.
  2. Kéo `Dim_Outcome.outcome` thả vào vùng **Rows**.
  3. Kéo hai độ đo `pivots` (AVG) và `years_to_outcome` (AVG) thả vào vùng **Values**.

#### 3.6.9\. Câu 9: Thống kê Cơ cấu Tỷ lệ Thất bại theo Nguyên nhân Giải thể

* **Mục tiêu:** Thống kê tỷ lệ phần trăm phân bổ số lượng startup thất bại theo từng lý do cụ thể.
* **Thao tác kéo thả trên SSAS Browser:**  
  1. Kéo `Dim_Outcome.failure_reason` thả vào vùng **Rows**.
  2. Kéo độ đo `failed` và Calculated Member `[Failure Rate %]` thả vào vùng **Values**.

#### 3.6.10\. Câu 10: Cắt lát dữ liệu riêng cho ngành `tech_saas`

* **Mục tiêu:** Cô lập dữ liệu riêng cho ngành Software-as-a-Service để phân tích bức tranh tài chính theo nguồn vốn.
* **Thao tác kéo thả trên SSAS Browser:**  
  1. Kéo `Dim_Industry.industry` vào vùng **Filters**, chọn giá trị `'tech_saas'`.
  2. Kéo `Dim_Funding.funding_path` thả vào vùng **Rows**.
  3. Kéo các độ đo `total_raised_usd`, `monthly_burn_rate`, `runway_months` thả vào vùng **Values**.

#### 3.6.11\. Câu 11: So sánh PMF và Unit Economics theo Cờ mở rộng quá sớm

* **Mục tiêu:** Đối chiếu điểm PMF và chỉ số kinh tế đơn vị giữa nhóm vi phạm Premature Scaling (1) và nhóm không vi phạm (0).
* **Thao tác kéo thả trên SSAS Browser:**  
  1. Kéo thuộc tính `Dim_Execution.premature_scaling` thả vào vùng **Rows**.
  2. Kéo độ đo `product_market_fit_score` (AVG) và `unit_economics_score` (AVG) thả vào vùng **Values**.

#### 3.6.12\. Câu 12: Phân tích Vốn gọi dồn tích lũy theo năm thành lập (`YTD`)

* **Mục tiêu:** Đo lường tổng số vốn dồn tích lũy tăng trưởng qua các chu kỳ năm thành lập.
* **Thao tác kéo thả trên SSAS Browser:**  
  1. Kéo `Dim_Time.founding_year` thả vào vùng **Rows**.
  2. Kéo độ đo `total_raised_usd` và Calculated Member `[YTD Total Raised]` thả vào vùng **Values**.

#### 3.6.13\. Câu 13: So sánh quy mô Startup thành lập với năm liền trước

* **Mục tiêu:** Tương quan số lượng doanh nghiệp gia nhập thị trường giữa năm hiện tại và năm $N-1$.
* **Thao tác kéo thả trên SSAS Browser:**  
  1. Kéo `Dim_Time.founding_year` thả vào vùng **Rows**.
  2. Kéo độ đo đếm `Fact Startup Count` và Calculated Member `[Prev Year Startups]` thả vào vùng **Values**.

#### 3.6.14\. Câu 14: Xếp hạng Nguồn vốn theo Tỷ lệ sống sót 5 năm giảm dần

* **Mục tiêu:** Sắp xếp danh sách kênh gọi vốn theo xác suất giữ chân doanh nghiệp sống sót từ cao xuống thấp.
* **Thao tác kéo thả trên SSAS Browser:**  
  1. Kéo `Dim_Funding.funding_path` thả vào vùng **Rows**.
  2. Bấm chuột phải vào cột `funding_path` ➔ Chọn **Sort** ➔ **Sort Descending** theo độ đo `[Survival Rate 5Y %]`.
  3. Kéo `[Survival Rate 5Y %]` thả vào vùng **Values**.

#### 3.6.15\. Câu 15: Tác động của Co-founder Kỹ thuật đến Hiệu quả Tiếp thị &amp; Unit Economics

* **Mục tiêu:** Đánh giá sự chênh lệch chỉ số vận hành dựa trên sự hiện diện của Founder chuyên môn kỹ thuật.
* **Thao tác kéo thả trên SSAS Browser:**  
  1. Kéo `Dim_Founder.technical_cofounder` thả vào vùng **Rows**.
  2. Kéo độ đo `marketing_effectiveness` (AVG) và `unit_economics_score` (AVG) thả vào vùng **Values**.

---

## 3.7\. PHÂN TÍCH BẰNG NGÔN NGỮ MDX NÂNG CAO (15 CÂU TRUY VẤN)

### 📊 BẢNG TỔNG HỢP ÁNH XẠ KĨ THUẬT 15 CÂU TRUY VẤN MDX

| STT        | Tên câu truy vấn MDX Nâng cao            | Kỹ thuật / Hàm MDX Trọng tâm            | Bảng Fact / Measures                         | Bảng Dim / Attributes                 |
| ---------- | ---------------------------------------- | --------------------------------------- | -------------------------------------------- | ------------------------------------- |
| **MDX 1**  | Vốn gọi &amp; Burn rate theo Ngành           | `NON EMPTY`, `.Members`                 | `total_raised_usd`, `monthly_burn_rate`      | `Dim_Industry.industry`               |
| **MDX 2**  | Tỷ lệ sống sót 5 năm theo Nguồn vốn      | `WITH MEMBER`, `IIF()`, `FORMAT_STRING` | `survived_5y`, `Fact Startup Count`          | `Dim_Funding.funding_path`            |
| **MDX 3**  | Nhóm rủi ro tài chính cao (Named Set)    | `WITH SET`, `Filter()`                  | `monthly_burn_rate`, `runway_months`         | `Dim_Execution.execution_key`         |
| **MDX 4**  | Ma trận Tích Cartesian Ngành x Nguồn vốn | `Crossjoin()` 2 chiều                   | `total_raised_usd`                           | `Dim_Industry`, `Dim_Funding`         |
| **MDX 5**  | Top 3 Ngành thu hút vốn lớn nhất         | `TopCount()`                            | `total_raised_usd`                           | `Dim_Industry.industry`               |
| **MDX 6**  | Thị phần vốn (%) so với Toàn thị trường  | Tuple `([Dim].[All], [Measure])`        | `total_raised_usd`                           | `Dim_Industry.industry`               |
| **MDX 7**  | Lọc mâu thuẫn Co-founder &gt; 5.0           | `Filter()` theo điều kiện logic         | `cofounder_conflict`, `team_completeness`    | `Dim_Founder.founder_key`             |
| **MDX 8**  | Pivots &amp; Vòng đời nhóm Exit thành công   | Set Literal `{ &amp;[acquired], &amp;[ipo] }`   | `pivots`, `years_to_outcome`                 | `Dim_Outcome.outcome`                 |
| **MDX 9**  | Tỷ lệ % Thất bại theo Nguyên nhân        | `WITH MEMBER`, `IIF()`                  | `failed`, `Fact Startup Count`               | `Dim_Outcome.failure_reason`          |
| **MDX 10** | Cắt lát dữ liệu ngành `tech_saas`        | Mệnh đề `WHERE` (Slice)                 | `total_raised_usd`, `burn_rate`, `runway`    | `Dim_Industry.industry` (`tech_saas`) |
| **MDX 11** | So sánh PMF theo Premature Scaling       | Trục `ROWS` nhị phân                    | `product_market_fit_score`, `unit_economics` | `Dim_Execution.premature_scaling`     |
| **MDX 12** | Vốn gọi lũy kế theo năm thành lập        | `YTD()`, `CurrentMember`, `Sum()`       | `total_raised_usd`                           | `Dim_Time.founding_year`              |
| **MDX 13** | So sánh số Startup với năm trước         | `ParallelPeriod()`                      | `Fact Startup Count`                         | `Dim_Time.founding_year`              |
| **MDX 14** | Xếp hạng Nguồn vốn theo Tỷ lệ sống sót   | `Order()`, `BDESC`, `WITH SET`          | `survived_5y`, `Fact Startup Count`          | `Dim_Funding.funding_path`            |
| **MDX 15** | Tác động Co-founder Kỹ thuật             | Trục `ROWS` nhị phân                    | `marketing_effectiveness`, `unit_economics`  | `Dim_Founder.technical_cofounder`     |

---

### MÃ LỆNH MDX VÀ DIỄN GIẢI CÚ PHÁP CHI TIẾT 15 CÂU

#### 3.7.1. MDX 1: Thống kê Vốn gọi và Burn Rate trung bình theo Ngành

* **Mục tiêu nghiệp vụ:** Thống kê tổng vốn huy động lũy kế và tốc độ đốt tiền bình quân mỗi tháng phân bổ theo từng ngành nghề kinh doanh.
* **Đoạn mã truy vấn MDX:**

```mdx
-- Sử dụng Calculated Member [Avg Monthly Burn Rate] để hiển thị mức đốt tiền bình quân:
SELECT
  NON EMPTY { [Measures].[total_raised_usd], [Measures].[Avg Monthly Burn Rate] } ON COLUMNS,
  NON EMPTY [Dim Industry].[industry].[industry].Members ON ROWS
FROM [Startup Cube]

-- (Hoặc truy vấn cùng Measure vật lý [monthly_burn_rate] khi cần đối chiếu tổng ngân sách):
-- SELECT NON EMPTY { [Measures].[total_raised_usd], [Measures].[monthly_burn_rate] } ON COLUMNS,
--        NON EMPTY [Dim Industry].[industry].[industry].Members ON ROWS FROM [Startup Cube]
```

* **Diễn giải cú pháp:** Mệnh đề `NON EMPTY` loại bỏ triệt tiêu hoàn toàn các ô dữ liệu rỗng (null/empty cells). Độ đo `[Avg Monthly Burn Rate]` là Calculated Member được định nghĩa trong Cube (`monthly_burn_rate / Fact Startup Count`) để tính toán giá trị trung bình chính xác ở mọi cấp tổng hợp.

---

#### 3.7.2\. MDX 2: Calculated Member tính Tỷ lệ sống sót 5 năm (%) theo Nguồn vốn

* **Mục tiêu nghiệp vụ:** Khởi tạo độ đo động tính tỷ lệ phần trăm doanh nghiệp duy trì hoạt động trên 5 năm theo từng hình thức gọi vốn.
* **Đoạn mã truy vấn MDX:**

```
WITH MEMBER [Measures].[Survival Rate 5Y %] AS
IIF([Measures].[Fact Startup Count] = 0, NULL,
[Measures].[survived_5y] / [Measures].[Fact Startup Count]),
FORMAT_STRING = "Percent"
SELECT
NON EMPTY { [Measures].[Fact Startup Count], [Measures].[survived_5y], [Measures].[Survival Rate 5Y %] } ON COLUMNS,
NON EMPTY [Dim Funding].[funding_path].[funding_path].Members ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Từ khóa `WITH MEMBER` khởi tạo độ đo ảo trong RAM. Hàm `IIF()` bẫy lỗi chia cho 0 và `FORMAT_STRING = "Percent"` định dạng trực tiếp kết quả hiển thị dạng %.

---

#### 3.7.3\. MDX 3: Tận dụng Named Set `[High Risk Startups]` quản trị rủi ro Runway &lt; 12 tháng

* **Mục tiêu nghiệp vụ:** Trích xuất nhóm startup trong vùng rủi ro tài chính cạn kiệt (Runway &lt; 12 tháng) để theo dõi tốc độ đốt tiền.
* **Đoạn mã truy vấn MDX:**

```
WITH SET [High Risk Startups] AS
Filter([Dim Execution].[execution_key].[execution_key].Members, [Measures].[runway_months] &lt; 12)
SELECT
NON EMPTY { [Measures].[monthly_burn_rate], [Measures].[runway_months] } ON COLUMNS,
NON EMPTY [High Risk Startups] ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Cú pháp `WITH SET` tạo một bí danh tập hợp thỏa mãn điều kiện logic của hàm `Filter()`, hỗ trợ tái sử dụng linh hoạt trong toàn dự án.

---

#### 3.7.4\. MDX 4: Phép nhân Ma trận `Crossjoin` giữa Ngành nghề và Nguồn vốn

* **Mục tiêu nghiệp vụ:** Lập ma trận kết hợp hai chiều giữa danh mục Ngành nghề và Nguồn vốn gọi được.
* **Đoạn mã truy vấn MDX:**

```
SELECT
NON EMPTY [Dim Funding].[funding_path].[funding_path].Members ON COLUMNS,
NON EMPTY Crossjoin([Dim Industry].[industry].[industry].Members,
{ [Measures].[total_raised_usd] }) ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Hàm `Crossjoin()` thực hiện phép nhân tích Cartesian không gian hai chiều, thể hiện sức mạnh xử lý đa chiều của OLAP so với SQL JOIN truyền thống.

---

#### 3.7.5\. MDX 5: Trích xuất Top 3 Ngành nghề thu hút vốn đầu tư lớn nhất (`TopCount`)

* **Mục tiêu nghiệp vụ:** Lọc danh sách 3 ngành có quy mô huy động vốn ròng lũy kế cao nhất thị trường.
* **Đoạn mã truy vấn MDX:**

```
SELECT
NON EMPTY { [Measures].[total_raised_usd] } ON COLUMNS,
NON EMPTY TopCount([Dim Industry].[industry].[industry].Members, 3, [Measures].[total_raised_usd]) ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Hàm `TopCount()` tự động sắp xếp danh sách giảm dần theo tiêu chí độ đo và cắt lấy đúng 3 phần tử đầu tiên.

---

#### 3.7.6\. MDX 6: Tính Tỷ lệ phần trăm Vốn đóng góp (%) so với Tổng Toàn thị trường

* **Mục tiêu nghiệp vụ:** Xác định tỷ trọng thị phần huy động vốn (%) của từng ngành so với quy mô tổng của toàn thị trường (`[All]`).
* **Đoạn mã truy vấn MDX:**

```
WITH
MEMBER [Measures].[Total Market Capital] AS
([Dim Industry].[industry].[All], [Measures].[total_raised_usd])
MEMBER [Measures].[Capital Share %] AS
IIF([Measures].[Total Market Capital] = 0, NULL,
[Measures].[total_raised_usd] / [Measures].[Total Market Capital]),
FORMAT_STRING = "Percent"
SELECT
NON EMPTY { [Measures].[total_raised_usd], [Measures].[Capital Share %] } ON COLUMNS,
NON EMPTY [Dim Industry].[industry].[industry].Members ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Khái niệm **Tuple** `([Dim Industry].[industry].[All], [Measures].[total_raised_usd])` truy cập ngược lên gốc tổng `[All]` của phân cấp chiều để làm mẫu số tính phần trăm.

---

#### 3.7.7\. MDX 7: Lọc tập các trường hợp mâu thuẫn Co-founder nghiêm trọng (`cofounder_conflict &gt; 5.0`)

* **Mục tiêu nghiệp vụ:** Trích xuất các startup có điểm xung đột ban sáng lập vượt ngưỡng 5.0 và đối chiếu với điểm số hoàn thiện đội ngũ.
* **Đoạn mã truy vấn MDX:**

```
SELECT
NON EMPTY { [Measures].[cofounder_conflict], [Measures].[team_completeness] } ON COLUMNS,
NON EMPTY Filter([Dim Founder].[founder_key].[founder_key].Members,
[Measures].[cofounder_conflict] &gt; 5) ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Hàm `Filter()` quét qua tập thành viên chiều `Dim_Founder` và đánh giá biểu thức so sánh điều kiện trên từng ô dữ liệu.

---

#### 3.7.8\. MDX 8: Phân tích Pivots và Vòng đời của nhóm Startup Exit Thành công (`acquired`, `ipo`)

* **Mục tiêu nghiệp vụ:** Thống kê số lần chuyển hướng mô hình và tuổi đời trung bình của các doanh nghiệp thoái vốn M&amp;A hoặc lên sàn chứng khoán.
* **Đoạn mã truy vấn MDX:**

```
SELECT
NON EMPTY { [Measures].[pivots], [Measures].[years_to_outcome] } ON COLUMNS,
NON EMPTY { [Dim Outcome].[outcome].&amp;[acquired], [Dim Outcome].[outcome].&amp;[ipo] } ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Cú pháp khóa `&amp;[key]` định vị trực tiếp hai phần tử cụ thể trên trục dòng, cô lập tập kết quả nhanh chóng.

---

#### 3.7.9\. MDX 9: Tính Tỷ lệ thất bại (%) theo Nguyên nhân Giải thể Cụ thể

* **Mục tiêu nghiệp vụ:** Thống kê tỷ lệ phần trăm đóng góp của từng nguyên nhân thất bại trên tổng quy mô các doanh nghiệp giải thể.
* **Đoạn mã truy vấn MDX:**

```
WITH MEMBER [Measures].[Failure Rate %] AS
IIF([Measures].[Fact Startup Count] = 0, NULL,
[Measures].[failed] / [Measures].[Fact Startup Count]),
FORMAT_STRING = "Percent"
SELECT
NON EMPTY { [Measures].[failed], [Measures].[Failure Rate %] } ON COLUMNS,
NON EMPTY [Dim Outcome].[failure_reason].[failure_reason].Members ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Kết hợp Calculated Member tính tỷ lệ phần trăm với việc gom nhóm theo các giá trị của `Dim_Outcome.failure_reason`.

---

#### 3.7.10\. MDX 10: Thực hiện Cắt lát Dữ liệu (`Slice`) riêng cho ngành `tech_saas` bằng mệnh đề `WHERE`

* **Mục tiêu nghiệp vụ:** Cố định góc nhìn phân tích riêng cho ngành Software-as-a-Service để đánh giá quy mô vốn, tốc độ đốt tiền và Runway.
* **Đoạn mã truy vấn MDX:**

```
SELECT
NON EMPTY { [Measures].[total_raised_usd], [Measures].[monthly_burn_rate], [Measures].[runway_months] } ON COLUMNS,
NON EMPTY [Dim Funding].[funding_path].[funding_path].Members ON ROWS
FROM [Startup Cube]
WHERE ([Dim Industry].[industry].&amp;[tech_saas])

```

* **Diễn giải cú pháp:** Mệnh đề `WHERE` thực hiện thao tác **Slice (Cắt lát)** tọa độ đa chiều cố định tại phần tử `[tech_saas]`.

---

#### 3.7.11\. MDX 11: So sánh điểm PMF và Unit Economics theo Cờ Mở rộng Quy mô Quá sớm

* **Mục tiêu nghiệp vụ:** Khảo sát tác hại của việc mở rộng quy mô khi chưa đạt Product-Market Fit (`premature_scaling`) đối với sức khỏe kinh tế đơn vị.
* **Đoạn mã truy vấn MDX:**

```
SELECT
NON EMPTY { [Measures].[product_market_fit_score], [Measures].[unit_economics_score] } ON COLUMNS,
NON EMPTY [Dim Execution].[premature_scaling].[premature_scaling].Members ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Chiếu 2 giá trị nhị phân `0` và `1` của thuộc tính `premature_scaling` lên trục dòng để so sánh chênh lệch độ đo.

---

#### 3.7.12\. MDX 12: Tính Vốn gọi lũy kế từ Đầu năm theo Mốc thành lập bằng `YTD()`

* **Mục tiêu nghiệp vụ:** Phân tích quy mô dòng vốn tài trợ cộng dồn dồn tích lũy tăng trưởng qua các giai đoạn năm thành lập (2008–2021).
* **Đoạn mã truy vấn MDX:**

```
WITH MEMBER [Measures].[YTD Total Raised] AS
Sum(YTD([Dim Time].[founding_year].CurrentMember), [Measures].[total_raised_usd])
SELECT
NON EMPTY { [Measures].[total_raised_usd], [Measures].[YTD Total Raised] } ON COLUMNS,
NON EMPTY [Dim Time].[founding_year].[founding_year].Members ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Hàm `YTD()` tự động xác định tập hợp từ năm đầu tiên đến `CurrentMember`, kết hợp hàm `Sum()` để tính tổng tích lũy dồn.

---

#### 3.7.13\. MDX 13: So sánh Số lượng Startup thành lập với Năm liền trước bằng `ParallelPeriod()`

* **Mục tiêu nghiệp vụ:** Đo lường mức độ gia nhập thị trường của startup năm nay so với quy mô của năm $N-1$.
* **Đoạn mã truy vấn MDX:**

```
WITH MEMBER [Measures].[Prev Year Startups] AS
([Measures].[Fact Startup Count],
ParallelPeriod([Dim Time].[founding_year].[founding_year], 1, [Dim Time].[founding_year].CurrentMember))
SELECT
NON EMPTY { [Measures].[Fact Startup Count], [Measures].[Prev Year Startups] } ON COLUMNS,
NON EMPTY [Dim Time].[founding_year].[founding_year].Members ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Hàm `ParallelPeriod()` lùi lại đúng 1 chu kỳ thời gian ở cấp `founding_year` so với con trỏ hiện tại để lấy giá trị đối ứng.

---

#### 3.7.14\. MDX 14: Sắp xếp Nguồn vốn theo Tỷ lệ sống sót 5 năm giảm dần (`Order` &amp; `BDESC`)

* **Mục tiêu nghiệp vụ:** Lập danh sách xếp hạng các kênh gọi vốn mang lại xác suất sinh tồn cao nhất cho doanh nghiệp.
* **Đoạn mã truy vấn MDX:**

```
WITH
MEMBER [Measures].[Survival Rate %] AS
IIF([Measures].[Fact Startup Count] = 0, NULL,
[Measures].[survived_5y] / [Measures].[Fact Startup Count]),
FORMAT_STRING = "Percent"
SET [OrderedFunding] AS
Order([Dim Funding].[funding_path].[funding_path].Members, [Measures].[Survival Rate %], BDESC)
SELECT
NON EMPTY { [Measures].[Fact Startup Count], [Measures].[Survival Rate %] } ON COLUMNS,
NON EMPTY [OrderedFunding] ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Hàm `Order()` đi kèm cờ `BDESC` (Break Hierarchy Descending) thực hiện sắp xếp giảm dần trên toàn bộ tập hợp không phụ thuộc phân cấp.

---

#### 3.7.15\. MDX 15: Phân tích Tác động của Co-founder Kỹ thuật đến Tiếp thị &amp; Unit Economics

* **Mục tiêu nghiệp vụ:** Đối chiếu sự chênh lệch chỉ số hiệu quả tiếp thị và kinh tế đơn vị theo sự có mặt của Co-founder kỹ thuật.
* **Đoạn mã truy vấn MDX:**

```
SELECT
NON EMPTY { [Measures].[marketing_effectiveness], [Measures].[unit_economics_score] } ON COLUMNS,
NON EMPTY [Dim Founder].[technical_cofounder].[technical_cofounder].Members ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** So sánh trực tiếp chất lượng vận hành giữa nhóm `technical_cofounder = 1` và nhóm `0`.

---

## 3.8\. PHÂN TÍCH BẰNG PIVOT TABLE TRONG EXCEL KẾT NỐI SSAS CUBE (5 CÂU TRUY VẤN)

Bên cạnh giao diện Cube Browser và câu lệnh MDX, công cụ **Microsoft Excel** kết nối với SSAS Cube qua cổng MSOLAP mang lại môi trường phân tích trực quan, linh hoạt cho nhà quản trị và người dùng cuối.

### 🔌 HƯỚNG DẪN THIẾT LẬP KẾT NỐI EXCEL VỚI SSAS CUBE

1. Mở Microsoft Excel ➔ Vào tab **Data** ➔ Chọn **Get Data** ➔ **From Database** ➔ **From SQL Server Analysis Services Database (MSOLAP)**.
2. Tại ô **Server name**, nhập `localhost` (hoặc tên Server SSAS). Select **Use Windows Authentication** ➔ Nhấn **Next**.
3. **Select Database and Cube:** Chọn CSDL **`StartupSurvival_SSAS`** ➔ Chọn Cube **`Startup Cube`** ➔ Nhấn **Next** ➔ Nhấn **Finish**.
4. Chọn định dạng hiển thị là **PivotTable Report** trên Worksheet mới.

---

### DETAILED 5 PIVOT TABLE ANALYSIS SCENARIOS

#### 3.8.1\. Excel Pivot 1: Ma trận Ngành nghề x Nguồn vốn phân tích Tỷ lệ sống sót 5 năm (`Survival Rate 5Y %`)

* **Mục tiêu nghiệp vụ:** Đánh giá ma trận tỷ lệ sống sót (%) giữa các ngành kinh doanh và kênh huy động vốn, trực quan hóa bằng biểu đồ cột chồng (Stacked Column Pivot Chart).
* **Thiết lập trường trong PivotTable Fields:**  
  * **Rows:** `Dim_Industry.industry`.
  * **Columns:** `Dim_Funding.funding_path`.
  * **Values:** Calculated Member `[Survival Rate 5Y %]` (định dạng `Percentage`).
  * **Filters / Slicers:** Chèn Slicers cho `founding_year`.
* **Trực quan hóa:** Chèn **Stacked Column Pivot Chart** thể hiện sự đóng góp tỷ lệ sống sót của các hình thức vốn trong từng ngành.

#### 3.8.2\. Excel Pivot 2: Chẩn đoán Burn Rate &amp; Runway theo Nguyên nhân Thất bại

* **Mục tiêu nghiệp vụ:** Phân tích mức độ chi tiêu hàng tháng (`monthly_burn_rate`) và số tháng tiền mặt còn lại (`runway_months`) phân rã theo từng lý do giải thể (`failure_reason`).
* **Thiết lập trường trong PivotTable Fields:**  
  * **Rows:** `Dim_Outcome.failure_reason`.
  * **Values:** `Average of monthly_burn_rate`, `Average of runway_months`.
  * **Filters / Slicers:** Slicer cho `Dim_Industry.industry`.
* **Trực quan hóa:** Chèn **Dual-axis Combo Chart** (Biểu đồ cột cho Burn rate trên trục tung chính, đường line cho Runway trên trục tung phụ).

#### 3.8.3\. Excel Pivot 3: Tác động của Kinh nghiệm Founder &amp; Co-founder Kỹ thuật đến Số vốn Gọi và PMF Score

* **Mục tiêu nghiệp vụ:** Khảo sát mối tương quan giữa lịch sử thoái vốn của Founder (`founder_prior_exits`) và sự hiện diện của kỹ thuật viên đối với tổng lượng vốn tài trợ và điểm PMF.
* **Thiết lập trường trong PivotTable Fields:**  
  * **Rows:** `Dim_Founder.founder_prior_exits`.
  * **Columns:** `Dim_Founder.technical_cofounder` (0 vs 1).
  * **Values:** `Sum of total_raised_usd`, `Average of product_market_fit_score`.
* **Trực quan hóa:** Sử dụng **Clustered Column Chart** để so sánh đối ứng lượng vốn thu hút được.

#### 3.8.4\. Excel Pivot 4: Ma trận Rủi ro Vận hành Validation Khách hàng x Premature Scaling

* **Mục tiêu nghiệp vụ:** Xây dựng ma trận rủi ro kiểm chứng khách hàng (`did_customer_validation`) kết hợp vi phạm mở rộng quá sớm (`premature_scaling`), theo dõi điểm sức khỏe kinh tế đơn vị.
* **Thiết lập trường trong PivotTable Fields:**  
  * **Rows:** `Dim_Execution.did_customer_validation` (0 vs 1).
  * **Columns:** `Dim_Execution.premature_scaling` (0 vs 1).
  * **Values:** `Average of unit_economics_score`, `Fact Startup Count`.
* **Trực quan hóa:** Áp dụng **Conditional Formatting Color Scales (Heatmap)** đánh dấu ô có điểm Unit Economics nguy hiểm (màu đỏ) và an toàn (màu xanh).

#### 3.8.5\. Excel Pivot 5: Xu hướng Kết quả Startup qua các Mốc Năm Thành lập (2008–2021)

* **Mục tiêu nghiệp vụ:** Theo dõi diễn biến phân bổ trạng thái chung cuộc (`outcome`: `failed`, `still_operating`, `acquired`, `ipo`) theo mốc năm thành lập của doanh nghiệp.
* **Thiết lập trường trong PivotTable Fields:**  
  * **Rows:** `Dim_Time.founding_year`.
  * **Columns:** `Dim_Outcome.outcome`.
  * **Values:** `Fact Startup Count` (Show Values As: `% of Row Total`).
* **Trực quan hóa:** Chèn **100% Stacked Area Chart** thể hiện sự chuyển dịch tỷ trọng cơ thành công / thất bại của các lứa startup theo thời gian.

---
## 3.1\. TẠO PROJECT SSAS MỚI (StartupSurvival\_SSAS)

Để khởi tạo dự án phân tích dữ liệu đa chiều (Online Analytical Processing - OLAP) phục vụ nghiên cứu khả năng sinh tồn của doanh nghiệp khởi nghiệp, quy trình thiết lập được thực hiện trên môi trường **Microsoft Visual Studio 2022** kết hợp Extension **Microsoft Analysis Services Projects**:

1. **Thao tác khởi tạo dự án:**  
  * Mở Visual Studio 2022 ➔ Chọn **Create a new project**.
  * Tại ô tìm kiếm Template, nhập từ khóa `Analysis Services` và chọn mẫu dự án **Analysis Services Multidimensional &amp; Data Mining Project**.
  * Đặt tên dự án (Project Name): **`StartupSurvival_SSAS`**.
  * Chọn đường dẫn lưu trữ dự án (Location) và đặt tên Solution: `StartupSurvival_OLAP_Solution`.
  * Bấm **Create** để hệ thống khởi tạo cấu trúc thư mục làm việc.
2. **Cấu trúc quản trị dự án trong Solution Explorer:**  
  * **Data Sources:** Nơi quản lý các chuỗi kết nối (Connection Strings) đến Cơ sở dữ liệu Kho dữ liệu đích.
  * **Data Source Views (DSV):** Khung nhìn trừu tượng hóa mô hình dữ liệu (Star Schema) rút trích từ Kho dữ liệu.
  * **Cubes:** Đối tượng khối đa chiều chứa các nhóm độ đo (Measure Groups) và kết nối không gian.
  * **Dimensions:** Các trục chiều không gian phân tích phục vụ thao tác cắt lát, đào sâu dữ liệu.

---

## 3.2\. TẠO DATA SOURCE (StartupSurvival\_DW)

Thao tác cấu hình kết nối từ dự án SSAS đến CSDL Kho dữ liệu SQL Server:

1. Nhấp chuột phải vào thư mục **Data Sources** trong Solution Explorer ➔ Chọn **New Data Source...** ➔ Mở cửa sổ **Data Source Wizard**.
2. Tại màn hình **Select how to define the connection**, chọn **Create a data source based on an existing or new connection** ➔ Bấm **New...**
3. Trong cửa sổ **Connection Manager**:  
  * **Provider:** Chọn `Native OLE DB\Microsoft OLE DB Provider for SQL Server` (hoặc `MSOLEDBSQL`).
  * **Server name:** Nhập `localhost` (hoặc tên SQL Server Instance local).
  * **Authentication:** Chọn `Use Windows Authentication`.
  * **Connect to a database:** Chọn cơ sở dữ liệu Kho dữ liệu đã ETL hoàn chỉnh **`StartupSurvival_DW`**.
  * Bấm **Test Connection** để xác nhận thông tin kết nối thành công ➔ Nhấn **OK**.
4. **Cấu hình Impersonation Information (Ủy quyền bảo mật):**  
  * Tích chọn **Use the service account** để SSAS Engine tự động sử dụng quyền dịch vụ mặc định khi truy vấn đọc dữ liệu từ CSDL Kho dữ liệu.
5. Bấm **Finish** và đặt tên cho Data Source là **`StartupSurvival_DW`**.

---

## 3.3\. TẠO KHUNG DATA SOURCE VIEW (StartupSurvival\_DSV)

Khung nhìn Data Source View (DSV) đóng vai trò định hình mô hình dữ liệu quan hệ trước khi đưa vào cấu trúc đa chiều:

1. Nhấp chuột phải vào thư mục **Data Source Views** ➔ Chọn **New Data Source View...** ➔ Nhấn **Next**.
2. **Select Data Source:** Chọn Nguồn dữ liệu `StartupSurvival_DW` vừa khởi tạo ➔ Nhấn **Next**.
3. **Select Tables and Views:**  
  * Tại bảng *Available objects*, chọn bảng sự kiện trung tâm **`Fact_Startup`** ➔ Bấm nút **`&gt;`** để đưa vào danh sách *Included objects*.
  * Tiếp tục chọn 6 bảng chiều vệ tinh: **`Dim_Time`**, **`Dim_Industry`**, **`Dim_Funding`**, **`Dim_Founder`**, **`Dim_Execution`**, và **`Dim_Outcome`**.
  * Bấm nút **Add Related Tables** để SSAS Engine tự động quét và nhận diện mối quan hệ Khóa ngoại (Foreign Keys) đã được thiết lập trong SQL Server.
4. Đặt tên DSV là **`StartupSurvival_DSV`** ➔ Nhấn **Finish**.
5. Giao diện thiết kế hiển thị trực quan sơ đồ **Star Schema thuần túy** với 1-Hop Join kết nối giữa `Fact_Startup` và 6 Bảng Chiều.

---

## 3.4\. TẠO CÁC DIMENSION

Tiến hành thiết lập 6 Dimension từ các bảng chiều trong DSV:

1. Nhấp chuột phải vào thư mục **Dimensions** ➔ Chọn **New Dimension...** ➔ Mở **Dimension Wizard**.
2. Tại mục **Select Creation Method**, chọn **Use an existing table** ➔ Nhấn **Next**.
3. Lần lượt khởi tạo 6 Dimension tương ứng với 6 Bảng Chiều:  
  * **`Dim_Time`:** Chọn Key Column là `time_key`, thêm các thuộc tính `founding_year`, `outcome_year`.
  * **`Dim_Industry`:** Chọn Key Column là `industry_key`, thêm thuộc tính `industry`.
  * **`Dim_Funding`:** Chọn Key Column là `funding_key`, thêm thuộc tính `funding_path`.
  * **`Dim_Founder`:** Chọn Key Column là `founder_key`, thêm các thuộc tính `founder_prior_exits`, `prior_failures`, `domain_experience_years`, `technical_cofounder`, `age_of_founder`.
  * **`Dim_Execution`:** Chọn Key Column là `execution_key`, thêm các thuộc tính `did_customer_validation`, `premature_scaling`.
  * **`Dim_Outcome`:** Chọn Key Column là `outcome_key`, thêm các thuộc tính `outcome`, `failure_reason`.
4. Đảm bảo thuộc tính **`NameColumn`** hoặc **`AttributeHierarchyEnabled`** được cấu hình hiển thị nhãn văn bản thân thiện với người dùng thay vì mã ID số thô.

---

## 3.5\. TẠO CUBE (Startup Cube)

### 3.5.1\. Tạo Cube và Dimension

1. Nhấp chuột phải vào thư mục **Cubes** trong Solution Explorer ➔ Chọn **New Cube...** ➔ Mở **Cube Wizard**.
2. Chọn **Use existing tables** ➔ Nhấn **Next**.
3. **Select Measure Group Tables:** Tích chọn bảng sự kiện **`Fact_Startup`** làm Bảng chứa Nhóm Độ đo (Measure Group Table).
4. **Select Existing Dimensions:** Tích chọn đầy đủ 6 Dimension đã khởi tạo ở Bước 3.4.
5. Đặt tên Cube là **`Startup Cube`** ➔ Nhấn **Finish**.

### 3.5.2. Xác định các độ đo (Measure)

Tại giao diện Cube Designer, thiết lập các hàm tổng hợp (Aggregate Functions) cho danh sách các độ đo:

* **Lưu ý thiết kế kiến trúc (Architectural Rationale):** Trong SSAS Multidimensional, các Measure vật lý lưu trữ ở tầng Fact không có tùy chọn hàm `Average` đơn thuần (chỉ hỗ trợ `Sum`, `Count`, `Min`, `Max`, `DistinctCount`, và `AverageOfChildren`). Do các chỉ số trung bình mang tính chất phi cộng dồn (*semi-additive*), việc giữ nguyên hàm tổng hợp vật lý **`SUM`** cho các measure và tính toán giá trị Trung bình thông qua **Thành viên tính toán (Calculated Members)** (chia cho `[Measures].[Fact Startup Count]`) hoặc hàm `AVG()` của MDX là **chuẩn thiết kế kiến trúc khuyến nghị (Best Practice)** của Microsoft. Điều này đảm bảo tính đúng đắn toán học ở mọi cấp độ Roll-up / Drill-down của Hierarchy.
* **Cấu hình độ đo trong Fact_Startup:**
  * **`total_raised_usd`:** Hàm **`SUM`** (Đo lường tổng quy mô vốn tài trợ).
  * **`monthly_burn_rate`:** Hàm **`SUM`** (Tổng mức chi tiêu hàng tháng; giá trị bình quân được tính qua Calculated Member `[Avg Monthly Burn Rate]`).
  * **`runway_months`:** Hàm **`SUM`** (Tổng số tháng dự phòng; giá trị bình quân tính qua Calculated Member `[Avg Runway Months]`).
  * **`n_cofounders`:** Hàm **`SUM`** (Tổng số Co-founder; bình quân tính qua Calculated Member).
  * **`pivots`:** Hàm **`SUM`** (Tổng số lần chuyển hướng; bình quân tính qua Calculated Member).
  * **`years_to_outcome`:** Hàm **`SUM`** (Tổng số năm hoạt động; bình quân tính qua Calculated Member).
  * **`product_market_fit_score`:** Hàm **`SUM`** (Tổng điểm PMF; bình quân tính qua Calculated Member).
  * **`unit_economics_score`:** Hàm **`SUM`** (Tổng điểm kinh tế đơn vị; bình quân tính qua Calculated Member).
  * **`marketing_effectiveness`:** Hàm **`SUM`** (Tổng điểm tiếp thị; bình quân tính qua Calculated Member).
  * **`cofounder_conflict`:** Hàm **`SUM`** (Tổng điểm xung đột nội bộ; bình quân tính qua Calculated Member).
  * **`team_completeness`:** Hàm **`SUM`** (Tổng điểm hoàn thiện đội ngũ; bình quân tính qua Calculated Member).
  * **`failed`:** Hàm **`SUM`** (Cờ đếm số lượng startup thất bại).
  * **`survived_5y`:** Hàm **`SUM`** (Cờ đếm số lượng startup sống sót mốc 5 năm).
  * **`Fact Startup Count`:** Hàm **`COUNT`** (Mặc định đếm tổng số bản ghi startup trong khối).

---

## 3.6. TẠO CÁC CỘT TÍNH TOÁN ẢO (NAMED CALCULATIONS TRONG DSV)

Để tối ưu hóa trải nghiệm truy vấn mà không làm thay đổi cấu trúc vật lý của Kho dữ liệu, các cột tính toán ảo (Named Calculations) được thêm trực tiếp vào khung nhìn DSV:

1. Trong giao diện thiết kế **`StartupSurvival_DSV`**, nhấp chuột phải vào tiêu đề bảng `Dim_Time` ➔ Chọn **New Named Calculation...**  
  * **Column Name:** `time_span_desc`.
  * **Expression:** `CAST(founding_year AS VARCHAR(4)) + ' - ' + CAST(outcome_year AS VARCHAR(4))`.
2. Nhấp chuột phải vào bảng `Fact_Startup` ➔ Chọn **New Named Calculation...**  
  * **Column Name:** `burn_to_runway_ratio`.
  * **Expression:** `CASE WHEN runway_months = 0 THEN 0 ELSE monthly_burn_rate / runway_months END`.

---

## 3.7. THIẾT LẬP QUAN HỆ CHIỀU (DIMENSION USAGE TRONG CUBE)

Mở Tab **Dimension Usage** trong giao diện thiết kế `Startup Cube` để kiểm tra và cấu hình các mối quan hệ giữa Nhóm độ đo `Fact_Startup` và các Dimension:

1. **Loại quan hệ (Relationship Type):** Tất cả 6 Dimension đều liên kết với Nhóm độ đo `Fact_Startup` theo kiểu quan hệ **`Regular`** (Quan hệ trực tiếp 1-N).
2. **Cấu hình Khóa liên kết:**  
  * `Dim_Time`: Linked via `time_key` = `Fact_Startup.time_key`.
  * `Dim_Industry`: Linked via `industry_key` = `Fact_Startup.industry_key`.
  * `Dim_Funding`: Linked via `funding_key` = `Fact_Startup.funding_key`.
  * `Dim_Founder`: Linked via `founder_key` = `Fact_Startup.founder_key`.
  * `Dim_Execution`: Linked via `execution_key` = `Fact_Startup.execution_key`.
  * `Dim_Outcome`: Linked via `outcome_key` = `Fact_Startup.outcome_key`.

---

## 3.8. PHÂN CẤP DỮ LIỆU (HIERARCHIES), MEMBER TÍNH TOÁN & NAMED SETS

1. **Tạo Cây Phân cấp (Hierarchies):**  
  * Mở `Dim_Time`: Tạo Hierarchy **`Time Hierarchy`** gồm 2 cấp bậc: Cấp trên `founding_year` ➔ Cấp dưới `outcome_year`.
  * Cấu hình Attribute Relationships: `outcome_year` ➔ `founding_year` để tối ưu hóa khả năng Aggregation dồn của SSAS.
2. **Tạo Thành viên Tính toán (Calculated Members) trong Tab Calculations:**  
  * **Mức đốt tiền bình quân tháng (`[Avg Monthly Burn Rate]`):**
  ```mdx
  CREATE MEMBER CURRENTCUBE.[Measures].[Avg Monthly Burn Rate] AS
    IIF([Measures].[Fact Startup Count] = 0, NULL,
        [Measures].[monthly_burn_rate] / [Measures].[Fact Startup Count]),
    FORMAT_STRING = "Currency",
    VISIBLE = 1;
  ```
  * **Thời gian duy trì dự phòng bình quân (`[Avg Runway Months]`):**
  ```mdx
  CREATE MEMBER CURRENTCUBE.[Measures].[Avg Runway Months] AS
    IIF([Measures].[Fact Startup Count] = 0, NULL,
        [Measures].[runway_months] / [Measures].[Fact Startup Count]),
    FORMAT_STRING = "#,##0.0",
    VISIBLE = 1;
  ```
  * **Tỷ lệ sống sót 5 năm (`[Survival Rate 5Y %]`):**  
  ```mdx
  CREATE MEMBER CURRENTCUBE.[Measures].[Survival Rate 5Y %] AS  
    IIF([Measures].[Fact Startup Count] = 0, NULL,  
        [Measures].[survived_5y] / [Measures].[Fact Startup Count]),  
    FORMAT_STRING = "Percent",  
    VISIBLE = 1;  
  ```
  * **Tỷ lệ thất bại (`[Failure Rate %]`):**  
  ```mdx
  CREATE MEMBER CURRENTCUBE.[Measures].[Failure Rate %] AS  
    IIF([Measures].[Fact Startup Count] = 0, NULL,  
        [Measures].[failed] / [Measures].[Fact Startup Count]),  
    FORMAT_STRING = "Percent",  
    VISIBLE = 1;  
  ```
3. **Tạo Tập hợp Đặt tên (Named Sets):**  
  * **Tập hợp Startup Rủi ro cao (`[High Risk Startups]`):**  
  ```mdx
  CREATE SET CURRENTCUBE.[High Risk Startups] AS  
    Filter([Dim Execution].[execution_key].[execution_key].Members, [Measures].[runway_months] < 12);  
  ```

---

## 3.9\. THỰC HIỆN DEPLOY PROJECT SSAS

1. **Cấu hình thuộc tính Deployment:**  
  * Nhấp chuột phải vào Project `StartupSurvival_SSAS` ➔ Chọn **Properties**.
  * Chọn mục **Configuration Properties** ➔ **Deployment**:  
    * **Target Server:** Điền `localhost` (hoặc tên Server SSAS local).
    * **Target Database:** Điền `StartupSurvival_SSAS`.
    * **Processing Option:** Chọn `Do Full`.
2. **Thực thi Deploy và Process:**  
  * Nhấp chuột phải vào Project ➔ Chọn **Deploy**.
  * Trình biên dịch VSIX kiểm tra lỗi cú pháp mã XMLA, biên dịch sơ đồ mô hình và gửi gói triển khai lên SSAS Engine.
  * Cửa sổ **Process Progress** tự động kích hoạt tiến trình **`Process Full`**, nạp dữ liệu từ SQL Server `StartupSurvival_DW` vào các chỉ mục đệm RAM đa chiều.
  * Khi xuất hiện thông báo **`Deployment Completed Successfully`**, Cube đã sẵn sàng phục vụ các tác vụ truy vấn đa chiều.

---

## 3.10\. THỰC HIỆN CÁC CÂU TRUY VẤN SỬ DỤNG SSAS, PIVOT TABLE, NGÔN NGỮ MDX

Dưới đây là chi tiết quy trình thực thi 15 câu truy vấn nghiệp vụ chuẩn hóa được trình bày theo cấu trúc 4 tiểu mục thống nhất: **Cube Browser**, **Pivot Excel**, **Ngôn ngữ MDX**, và **Nhận xét &amp; Data Storytelling**.

---

### 3.10.1\. Câu truy vấn 1: Phân tích Quy mô Gọi vốn và Tốc độ Đốt tiền (Burn Rate) theo Lĩnh vực Kinh doanh

#### 3.10.1.1\. Sử dụng Cube Browser

* **Mục tiêu:** Thống kê tổng số vốn huy động lũy kế (`total_raised_usd`) và mức đốt tiền ròng trung bình hàng tháng (`monthly_burn_rate`) phân bổ theo từng ngành nghề.
* **Thao tác kéo thả:**  
  * Kéo thuộc tính `Dim_Industry.industry` thả vào vùng **Rows**.
  * Kéo độ đo `total_raised_usd` và `Avg Monthly Burn Rate` (Calculated Member tính bình quân) thả vào vùng **Values** (hoặc kéo `monthly_burn_rate` và thiết lập hàm tổng hợp phù hợp).
  * Bấm **Execute Query** để hiển thị kết quả.

#### 3.10.1.2. Sử dụng Pivot Excel

* **Khởi tạo kết nối tự động:** Tại tab **Browser** trong Cube Designer (Visual Studio), nhấp vào nút **`Analyze in Excel`** (biểu tượng bảng tính Excel màu xanh có chữ X trên thanh công cụ) ➔ Visual Studio tự động sinh tệp kết nối dữ liệu ODC và kích hoạt Excel với danh sách **PivotTable Fields** đã kết nối trực tiếp đến khối `Startup Cube`.
* **Cấu hình PivotTable Fields:**  
  * **Rows:** Mở rộng `Dim_Industry` ➔ Kéo thuộc tính **`Industry`** vào vùng Rows.
  * **Values:** Mở rộng `Fact Startup` ➔ Kéo **`Total Raised Usd`** (Sum) và Calculated Member **`Avg Monthly Burn Rate`** vào vùng Values.
* **Trực quan hóa (Data Visualization):** Chèn biểu đồ **Clustered Column Chart** so sánh tổng vốn huy động và tốc độ đốt tiền bình quân giữa các ngành.

#### 3.10.1.3. Sử dụng ngôn ngữ MDX

```mdx
SELECT
  NON EMPTY { 
    [Measures].[Total Raised Usd], 
    [Measures].[Avg Monthly Burn Rate] 
  } ON COLUMNS,
  NON EMPTY [Dim_Industry].[Industry].Members ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp:** Mệnh đề `NON EMPTY` triệt tiêu các ô dữ liệu rỗng trên cả 2 trục, giúp tối ưu hóa tốc độ truy vấn của SSAS Engine. Độ đo `[Avg Monthly Burn Rate]` đảm bảo hiển thị giá trị trung bình chính xác không bị cộng dồn sai lệch.

#### 3.10.1.4\. Nhận xét &amp; Data Storytelling

* **Góc nhìn nghiệp vụ:** Cung cấp định mức tiêu chuẩn chi tiêu (Industry Benchmark) cho các nhà đầu tư mạo hiểm (VCs). Giúp phát hiện các ngành có hiện tượng thâm dụng vốn và tốc độ đốt tiền cao để cân đối lại tỷ trọng giải ngân.

---

### 3.10.2\. Câu truy vấn 2: Đo lường Tỷ lệ Sinh tồn Vượt mốc 5 năm theo Lộ trình Gọi vốn

#### 3.10.2.1\. Sử dụng Cube Browser

* **Mục tiêu:** Tính tỷ lệ phần trăm doanh nghiệp duy trì hoạt động trên 5 năm theo từng kênh huy động vốn.
* **Thao tác kéo thả:**  
  * Kéo thuộc tính `Dim_Funding.funding_path` thả vào vùng **Rows**.
  * Kéo độ đo đếm `survived_5y`, `Fact Startup Count`, và Calculated Member `[Survival Rate 5Y %]` thả vào vùng **Values**.

#### 3.10.2.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Funding.funding_path`.
  * **Values:** Calculated Member `[Survival Rate 5Y %]` (định dạng `Percentage`).
* **Trực quan hóa:** Chèn **Bar Chart** biểu diễn tỷ lệ sống sót 5 năm từ cao xuống thấp giữa các nguồn vốn.

#### 3.10.2.3\. Sử dụng ngôn ngữ MDX

```
WITH MEMBER [Measures].[Survival Rate 5Y %] AS
IIF([Measures].[Fact Startup Count] = 0, NULL,
[Measures].[survived_5y] / [Measures].[Fact Startup Count]),
FORMAT_STRING = "Percent"
SELECT
NON EMPTY { [Measures].[Fact Startup Count], [Measures].[survived_5y], [Measures].[Survival Rate 5Y %] } ON COLUMNS,
NON EMPTY [Dim Funding].[funding_path].[funding_path].Members ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** `WITH MEMBER` khởi tạo độ đo ảo tính tỷ lệ %, kết hợp hàm `IIF()` bẫy lỗi chia cho 0 và `FORMAT_STRING = "Percent"`.

#### 3.10.2.4\. Nhận xét &amp; Data Storytelling

* **Góc nhìn nghiệp vụ:** Đánh giá hiệu quả "giữ chân" doanh nghiệp của từng hình thức tài trợ (Bootstrapped, Angel, VC Seed, Series A+), giúp Founder lựa chọn lộ trình huy động vốn giảm thiểu rủi ro giải thể trước mốc 5 năm.

---

### 3.10.3\. Câu truy vấn 3: Bóc tách Nhóm Startup thuộc Vùng Báo động Rủi ro Tài chính (Runway &lt; 12 tháng)

#### 3.10.3.1\. Sử dụng Cube Browser

* **Mục tiêu:** Trích xuất danh sách và chi phí đốt tiền của nhóm startup có thời gian duy trì tiền mặt dự phòng dưới 12 tháng.
* **Thao tác kéo thả:**  
  * Đưa thuộc tính `runway_months` vào vùng **Filters**, chọn tiêu chí lọc `&lt; 12`.
  * Kéo `Dim_Funding.funding_path` thả vào vùng **Rows**.
  * Kéo độ đo `monthly_burn_rate` và `runway_months` thả vào vùng **Values**.

#### 3.10.3.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Funding.funding_path`.
  * **Values:** `Average of monthly_burn_rate`, `Average of runway_months`.
  * **Slicers:** Chèn Slicer cho `Dim_Execution.premature_scaling`.
* **Trực quan hóa:** Áp dụng **Conditional Formatting (Red Highlight)** đánh dấu các ô có số tháng Runway dưới 12.

#### 3.10.3.3\. Sử dụng ngôn ngữ MDX

```
WITH SET [High Risk Startups] AS
Filter([Dim Execution].[execution_key].[execution_key].Members, [Measures].[runway_months] &lt; 12)
SELECT
NON EMPTY { [Measures].[monthly_burn_rate], [Measures].[runway_months] } ON COLUMNS,
NON EMPTY [High Risk Startups] ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Cú pháp `WITH SET` kết hợp hàm `Filter()` quét qua danh sách phần tử và khởi tạo một Named Set lưu trữ nhóm bản ghi có rủi ro cao.

#### 3.10.3.4\. Nhận xét &amp; Data Storytelling

* **Góc nhìn nghiệp vụ:** Đóng vai trò hệ thống cảnh báo sớm (Early Warning System) cho ban quản trị và các quỹ đầu tư mạo hiểm để kịp thời kích hoạt kịch bản thắt chặt chi phí vận hành.

---

### 3.10.4\. Câu truy vấn 4: Phân tích Ma trận Tích Cartesian giữa Lĩnh vực Hoạt động và Cấu trúc Nguồn vốn

#### 3.10.4.1\. Sử dụng Cube Browser

* **Mục tiêu:** Lập ma trận chéo không gian hai chiều giữa danh mục Ngành nghề và Kênh tài trợ để đo lường tổng vốn huy động.
* **Thao tác kéo thả:**  
  * Kéo `Dim_Industry.industry` thả vào vùng **Rows**.
  * Kéo `Dim_Funding.funding_path` thả vào vùng **Columns**.
  * Kéo độ đo `total_raised_usd` thả vào vùng **Values**.

#### 3.10.4.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Industry.industry`.
  * **Columns:** `Dim_Funding.funding_path`.
  * **Values:** `Sum of total_raised_usd`.
* **Trực quan hóa:** Chèn **Heatmap (Color Scale)** để nhận diện ngay các điểm tập trung vốn ròng lớn nhất.

#### 3.10.4.3\. Sử dụng ngôn ngữ MDX

```
SELECT
NON EMPTY [Dim Funding].[funding_path].[funding_path].Members ON COLUMNS,
NON EMPTY Crossjoin([Dim Industry].[industry].[industry].Members,
{ [Measures].[total_raised_usd] }) ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Hàm `Crossjoin()` thực hiện phép nhân tích Cartesian không gian hai chiều giữa các thành viên của thuộc tính Ngành nghề và Nguồn vốn.

#### 3.10.4.4\. Nhận xét &amp; Data Storytelling

* **Góc nhìn nghiệp vụ:** Bóc tách các "vùng trũng" vốn và sự lệch pha trong phân bổ tài chính, hỗ trợ nhà làm chính sách nhận diện những ngành nghề đang bị thiếu hụt nguồn vốn đầu tư mạo hiểm.

---

### 3.10.5\. Câu truy vấn 5: Xếp hạng Top 3 Lĩnh vực Kinh doanh Thu hút Dòng vốn Đầu tư Lớn nhất Thị trường

#### 3.10.5.1\. Sử dụng Cube Browser

* **Mục tiêu:** Xếp hạng và lọc ra đúng 3 ngành chiếm tổng quy mô vốn tài trợ cao nhất toàn thị trường.
* **Thao tác kéo thả:**  
  * Kéo `Dim_Industry.industry` thả vào vùng **Rows**.
  * Nhấp chuột phải vào tiêu đề cột ➔ Chọn **Filter** ➔ **Top 10...** ➔ Đổi thành **Top 3** theo độ đo `total_raised_usd`.
  * Kéo độ đo `total_raised_usd` thả vào vùng **Values**.

#### 3.10.5.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Industry.industry` (Áp dụng Value Filter -&gt; Top 3 by `total_raised_usd`).
  * **Values:** `Sum of total_raised_usd`.
* **Trực quan hóa:** Chèn **Pie Chart** hoặc **Donut Chart** thể hiện thị phần của Top 3 ngành dẫn đầu.

#### 3.10.5.3\. Sử dụng ngôn ngữ MDX

```
SELECT
NON EMPTY { [Measures].[total_raised_usd] } ON COLUMNS,
NON EMPTY TopCount([Dim Industry].[industry].[industry].Members, 3, [Measures].[total_raised_usd]) ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Hàm `TopCount()` thực hiện đồng thời 2 thao tác: sắp xếp danh sách theo chiều giảm dần của độ đo và cắt lấy 3 phần tử đứng đầu.

#### 3.10.5.4\. Nhận xét &amp; Data Storytelling

* **Góc nhìn nghiệp vụ:** Định hình những "đầu sóng" công nghệ (Hotspots) đang thu hút mạnh mẽ dòng vốn mạo hiểm, hỗ trợ chiến lược rót vốn đón đầu xu hướng của các quỹ đầu tư lớn.

---

### 3.10.6\. Câu truy vấn 6: Xác định Thị phần Huy động Vốn (%) của Từng Ngành so với Tổng Quy mô Thị trường

#### 3.10.6.1\. Sử dụng Cube Browser

* **Mục tiêu:** Đo lường tỷ trọng phần trăm đóng góp vốn của từng ngành so với giá trị tổng toàn bộ thị trường.
* **Thao tác kéo thả:**  
  * Kéo `Dim_Industry.industry` thả vào vùng **Rows**.
  * Kéo độ đo `total_raised_usd` và Calculated Member `[Capital Share %]` thả vào vùng **Values**.

#### 3.10.6.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Industry.industry`.
  * **Values:** `Sum of total_raised_usd` (Show Values As -&gt; `% of Grand Total`).
* **Trực quan hóa:** Chèn **Treemap Chart** biểu diễn tỷ trọng diện tích đóng góp vốn của các ngành.

#### 3.10.6.3\. Sử dụng ngôn ngữ MDX

```
WITH
MEMBER [Measures].[Total Market Capital] AS
([Dim Industry].[industry].[All], [Measures].[total_raised_usd])
MEMBER [Measures].[Capital Share %] AS
IIF([Measures].[Total Market Capital] = 0, NULL,
[Measures].[total_raised_usd] / [Measures].[Total Market Capital]),
FORMAT_STRING = "Percent"
SELECT
NON EMPTY { [Measures].[total_raised_usd], [Measures].[Capital Share %] } ON COLUMNS,
NON EMPTY [Dim Industry].[industry].[industry].Members ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Khái niệm **Tuple** `([Dim Industry].[industry].[All], [Measures].[total_raised_usd])` giúp truy xuất giá trị ở nút gốc `[All]` làm mẫu số cho phép chia tính thị phần %.

#### 3.10.6.4\. Nhận xét &amp; Data Storytelling

* **Góc nhìn nghiệp vụ:** Đo lường mức độ tập trung vốn của hệ sinh thái khởi nghiệp, giúp các nhà nghiên cứu thị trường đánh giá sự cân bằng hoặc rủi ro bong bóng vốn tài chính.

---

### 3.10.7\. Câu truy vấn 7: Chẩn đoán Rủi ro Mâu thuẫn Ban Sáng lập (cofounder\_conflict &gt; 5.0) và Độ Hoàn thiện Đội ngũ

#### 3.10.7.1\. Sử dụng Cube Browser

* **Mục tiêu:** Lọc nhóm startup có điểm mâu thuẫn nội bộ Co-founders vượt ngưỡng 5.0 và kiểm tra điểm số hoàn thiện đội ngũ.
* **Thao tác kéo thả:**  
  * Đưa `cofounder_conflict` vào vùng **Filters**, đặt tiêu chí `&gt; 5.0`.
  * Kéo `Dim_Founder.founder_key` thả vào vùng **Rows**.
  * Kéo độ đo `cofounder_conflict` và `team_completeness` thả vào vùng **Values**.

#### 3.10.7.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Founder.founder_key` (Filter: `cofounder_conflict &gt; 5`).
  * **Values:** `Average of cofounder_conflict`, `Average of team_completeness`.
* **Trực quan hóa:** Chèn **Scatter Plot** thể hiện mối tương quan nghịch giữa xung đột Co-founder và độ hoàn thiện đội ngũ.

#### 3.10.7.3\. Sử dụng ngôn ngữ MDX

```
SELECT
NON EMPTY { [Measures].[cofounder_conflict], [Measures].[team_completeness] } ON COLUMNS,
NON EMPTY Filter([Dim Founder].[founder_key].[founder_key].Members,
[Measures].[cofounder_conflict] &gt; 5) ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Hàm `Filter()` duyệt qua các tập thành viên và lọc lấy danh sách thỏa mãn biểu thức so sánh logic điều kiện `&gt; 5`.

#### 3.10.7.4\. Nhận xét &amp; Data Storytelling

* **Góc nhìn nghiệp vụ:** Bóc tách nguyên nhân gây tan rã thầm lặng về mặt nhân sự ở các đội ngũ thiếu hụt năng lực chuyên môn, giúp VCs đưa ra các khuyến nghị tái cấu trúc bộ máy quản trị.

---

### 3.10.8\. Câu truy vấn 8: Phân tích Tần suất Chuyển hướng Mô hình (Pivots) và Vòng đời Hoạt động nhóm Exit Thành công

#### 3.10.8.1\. Sử dụng Cube Browser

* **Mục tiêu:** Thống kê số lần xoay trục mô hình kinh doanh và số năm hoạt động bình quân của nhóm doanh nghiệp thoái vốn thành công (`acquired`, `ipo`).
* **Thao tác kéo thả:**  
  * Đưa `Dim_Outcome.outcome` vào vùng **Filters**, chọn tích `acquired` và `ipo`.
  * Kéo `Dim_Outcome.outcome` thả vào vùng **Rows**.
  * Kéo hai độ đo `pivots` (AVG) và `years_to_outcome` (AVG) thả vào vùng **Values**.

#### 3.10.8.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Outcome.outcome` (Lọc lấy `acquired` và `ipo`).
  * **Values:** `Average of pivots`, `Average of years_to_outcome`.
* **Trực quan hóa:** Chèn **Grouped Bar Chart** so sánh giữa hai hình thức thoái vốn thành công.

#### 3.10.8.3\. Sử dụng ngôn ngữ MDX

```
SELECT
NON EMPTY { [Measures].[pivots], [Measures].[years_to_outcome] } ON COLUMNS,
NON EMPTY { [Dim Outcome].[outcome].&amp;[acquired], [Dim Outcome].[outcome].&amp;[ipo] } ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Cú pháp tập hợp literal `{ &amp;[acquired], &amp;[ipo] }` định vị chính xác hai phần tử trên trục dòng mà không cần quét toàn bộ chiều.

#### 3.10.8.4\. Nhận xét &amp; Data Storytelling

* **Góc nhìn nghiệp vụ:** Giải mã "công thức thành công": Chứng minh các startup gặt hái quả ngọt thoái vốn rực rỡ thường phải linh hoạt chuyển hướng mô hình bao nhiêu lần và kiên trì trong bao lâu.

---

### 3.10.9\. Câu truy vấn 9: Thống kê Cơ cấu Tỷ lệ Thất bại theo Nhóm Nguyên nhân Giải thể Cụ thể

#### 3.10.9.1\. Sử dụng Cube Browser

* **Mục tiêu:** Thống kê tỷ lệ phần trăm đóng góp của từng nguyên nhân thất bại cụ thể trên tổng số lượng các doanh nghiệp giải thể.
* **Thao tác kéo thả:**  
  * Kéo `Dim_Outcome.failure_reason` thả vào vùng **Rows**.
  * Kéo độ đo `failed` và Calculated Member `[Failure Rate %]` thả vào vùng **Values**.

#### 3.10.9.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Outcome.failure_reason`.
  * **Values:** Calculated Member `[Failure Rate %]`.
* **Trực quan hóa:** Chèn **Pareto Chart** (Biểu đồ cột kết hợp đường tích lũy %) để xác định nhóm nguyên nhân chính gây thất bại.

#### 3.10.9.3\. Sử dụng ngôn ngữ MDX

```
WITH MEMBER [Measures].[Failure Rate %] AS
IIF([Measures].[Fact Startup Count] = 0, NULL,
[Measures].[failed] / [Measures].[Fact Startup Count]),
FORMAT_STRING = "Percent"
SELECT
NON EMPTY { [Measures].[failed], [Measures].[Failure Rate %] } ON COLUMNS,
NON EMPTY [Dim Outcome].[failure_reason].[failure_reason].Members ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Định nghĩa thành viên tính toán tỷ lệ % thất bại kết hợp gom nhóm theo danh mục các thuộc tính của `failure_reason`.

#### 3.10.9.4\. Nhận xét &amp; Data Storytelling

* **Góc nhìn nghiệp vụ:** Chẩn đoán các nguyên nhân giải thể phổ biến nhất (`ran_out_of_cash`, `no_market_need`, `team_conflict`), hỗ trợ Founder xây dựng bảng kiểm tra (Checklist) quản trị rủi ro.

---

### 3.10.10\. Câu truy vấn 10: Định vị Lát cắt Phân tích Chuyên sâu (Slice) Chi phí và Runway riêng cho Ngành tech\_saas

#### 3.10.10.1\. Sử dụng Cube Browser

* **Mục tiêu:** Cố định góc nhìn phân tích riêng cho ngành Software-as-a-Service (`tech_saas`) để đánh giá tổng vốn, Burn rate và Runway theo nguồn vốn.
* **Thao tác kéo thả:**  
  * Kéo `Dim_Industry.industry` vào vùng **Filters**, chọn giá trị `'tech_saas'`.
  * Kéo `Dim_Funding.funding_path` thả vào vùng **Rows**.
  * Kéo các độ đo `total_raised_usd`, `monthly_burn_rate`, `runway_months` thả vào vùng **Values**.

#### 3.10.10.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Report Filter:** `Dim_Industry.industry` \= `'tech_saas'`.
  * **Rows:** `Dim_Funding.funding_path`.
  * **Values:** `Sum of total_raised_usd`, `Average of monthly_burn_rate`, `Average of runway_months`.
* **Trực quan hóa:** Chèn **Multi-series Line Chart** thể hiện sự chênh lệch chi phí giữa các kênh gọi vốn của ngành SaaS.

#### 3.10.10.3\. Sử dụng ngôn ngữ MDX

```
SELECT
NON EMPTY { [Measures].[total_raised_usd], [Measures].[monthly_burn_rate], [Measures].[runway_months] } ON COLUMNS,
NON EMPTY [Dim Funding].[funding_path].[funding_path].Members ON ROWS
FROM [Startup Cube]
WHERE ([Dim Industry].[industry].&amp;[tech_saas])

```

* **Diễn giải cú pháp:** Mệnh đề `WHERE` thực hiện thao tác **Slice (Cắt lát)** định vị tọa độ đa chiều cố định tại phần tử ngành `[tech_saas]`.

#### 3.10.10.4\. Nhận xét &amp; Data Storytelling

* **Góc nhìn nghiệp vụ:** Phân tích sâu mô hình SaaS — ngành có chi phí tiếp thị ban đầu lớn nhưng biên lợi nhuận mở rộng cao — giúp đưa ra chiến lược gọi vốn thích ứng với từng giai đoạn.

---

### 3.10.11\. Câu truy vấn 11: Đánh giá Tác hại của Mở rộng Quy mô Quá sớm (premature\_scaling) đến PMF và Unit Economics

#### 3.10.11.1\. Sử dụng Cube Browser

* **Mục tiêu:** Đối chiếu điểm PMF và chỉ số kinh tế đơn vị giữa nhóm vi phạm mở rộng quá sớm (`premature_scaling = 1`) và nhóm vận hành chuẩn mực (`0`).
* **Thao tác kéo thả:**  
  * Kéo thuộc tính `Dim_Execution.premature_scaling` thả vào vùng **Rows**.
  * Kéo độ đo `product_market_fit_score` (AVG) và `unit_economics_score` (AVG) thả vào vùng **Values**.

#### 3.10.11.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Execution.premature_scaling`.
  * **Values:** `Average of product_market_fit_score`, `Average of unit_economics_score`.
* **Trực quan hóa:** Chèn **Radar Chart** so sánh điểm tương quan giữa hai nhóm.

#### 3.10.11.3\. Sử dụng ngôn ngữ MDX

```
SELECT
NON EMPTY { [Measures].[product_market_fit_score], [Measures].[unit_economics_score] } ON COLUMNS,
NON EMPTY [Dim Execution].[premature_scaling].[premature_scaling].Members ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Chiếu 2 giá trị nhị phân `0` và `1` của thuộc tính `premature_scaling` lên trục dòng để đo lường chênh lệch độ đo.

#### 3.10.11.4\. Nhận xét &amp; Data Storytelling

* **Góc nhìn nghiệp vụ:** Kiểm chứng cái giá phải trả của sai lầm kinh điển: Mở rộng quy mô khi chưa đạt Product-Market Fit khiến chỉ số kinh tế đơn vị suy giảm nghiêm trọng.

---

### 3.10.12\. Câu truy vấn 12: Phân tích Chu kỳ Tăng trưởng Vốn Huy động Lũy kế từ Đầu Năm (YTD Total Raised) qua Các Mốc Thành lập

#### 3.10.12.1\. Sử dụng Cube Browser

* **Mục tiêu:** Đo lường tổng số vốn tài trợ huy động được dồn tích lũy tăng trưởng qua các chu kỳ năm thành lập (2008–2021).
* **Thao tác kéo thả:**  
  * Kéo `Dim_Time.founding_year` thả vào vùng **Rows**.
  * Kéo độ đo `total_raised_usd` và Calculated Member `[YTD Total Raised]` thả vào vùng **Values**.

#### 3.10.12.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Time.founding_year`.
  * **Values:** `Sum of total_raised_usd` (Show Values As -&gt; `Running Total In` \-&gt; `founding_year`).
* **Trực quan hóa:** Chèn **Area Chart** thể hiện sự tăng trưởng dồn tích lũy dòng vốn qua các năm.

#### 3.10.12.3\. Sử dụng ngôn ngữ MDX

```
WITH MEMBER [Measures].[YTD Total Raised] AS
Sum(YTD([Dim Time].[founding_year].CurrentMember), [Measures].[total_raised_usd])
SELECT
NON EMPTY { [Measures].[total_raised_usd], [Measures].[YTD Total Raised] } ON COLUMNS,
NON EMPTY [Dim Time].[founding_year].[founding_year].Members ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Hàm `YTD()` tự động xác định tập hợp từ năm đầu tiên đến `CurrentMember`, kết hợp hàm `Sum()` để tính tổng tích lũy dồn.

#### 3.10.12.4\. Nhận xét &amp; Data Storytelling

* **Góc nhìn nghiệp vụ:** Phân tích sự bùng nổ của dòng vốn mạo hiểm qua từng chu kỳ lịch sử thị trường, hỗ trợ đánh giá xu hướng dịch chuyển dòng tiền theo năm.

---

### 3.10.13\. Câu truy vấn 13: So sánh Mức độ Gia nhập Thị trường của Startup so với Chu kỳ Năm liền trước (ParallelPeriod)

#### 3.10.13.1\. Sử dụng Cube Browser

* **Mục tiêu:** Đo lường số lượng doanh nghiệp khởi nghiệp mới gia nhập thị trường so với quy mô của năm liền trước ($N-1$).
* **Thao tác kéo thả:**  
  * Kéo `Dim_Time.founding_year` thả vào vùng **Rows**.
  * Kéo độ đo đếm `Fact Startup Count` và Calculated Member `[Prev Year Startups]` thả vào vùng **Values**.

#### 3.10.13.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Time.founding_year`.
  * **Values:** `Fact Startup Count`, `Calculated Field [Prev Year Startups]`.
* **Trực quan hóa:** Chèn **Line Chart with Markers** so sánh 2 đường xu hướng số lượng qua các năm.

#### 3.10.13.3\. Sử dụng ngôn ngữ MDX

```
WITH MEMBER [Measures].[Prev Year Startups] AS
([Measures].[Fact Startup Count],
ParallelPeriod([Dim Time].[founding_year].[founding_year], 1, [Dim Time].[founding_year].CurrentMember))
SELECT
NON EMPTY { [Measures].[Fact Startup Count], [Measures].[Prev Year Startups] } ON COLUMNS,
NON EMPTY [Dim Time].[founding_year].[founding_year].Members ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Hàm `ParallelPeriod()` lùi lại đúng 1 chu kỳ thời gian ở cấp `founding_year` so với con trỏ hiện tại để lấy giá trị số lượng đối ứng.

#### 3.10.13.4\. Nhận xét &amp; Data Storytelling

* **Góc nhìn nghiệp vụ:** Đánh giá tốc độ tăng trưởng hoặc suy thoái về quy mô gia nhập thị trường của hệ sinh thái khởi nghiệp dưới tác động của bối cảnh kinh tế vĩ mô.

---

### 3.10.14\. Câu truy vấn 14: Sắp xếp Tối ưu Lộ trình Gọi vốn (funding\_path) theo Tỷ lệ Sinh tồn 5 năm Giảm dần

#### 3.10.14.1\. Sử dụng Cube Browser

* **Mục tiêu:** Lập danh sách xếp hạng các kênh huy động vốn mang lại xác suất sống sót mốc 5 năm cao nhất từ cao xuống thấp.
* **Thao tác kéo thả:**  
  * Kéo `Dim_Funding.funding_path` thả vào vùng **Rows**.
  * Nhấp chuột phải vào thuộc tính `funding_path` ➔ Chọn **Sort Descending** theo độ đo `[Survival Rate 5Y %]`.
  * Kéo `[Survival Rate 5Y %]` thả vào vùng **Values**.

#### 3.10.14.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Funding.funding_path` (Sort Largest to Smallest by `[Survival Rate 5Y %]`).
  * **Values:** Calculated Member `[Survival Rate 5Y %]`.
* **Trực quan hóa:** Chèn **Horizontal Bar Chart** hiển thị danh sách kênh gọi vốn đã sắp xếp.

#### 3.10.14.3\. Sử dụng ngôn ngữ MDX

```
WITH
MEMBER [Measures].[Survival Rate %] AS
IIF([Measures].[Fact Startup Count] = 0, NULL,
[Measures].[survived_5y] / [Measures].[Fact Startup Count]),
FORMAT_STRING = "Percent"
SET [OrderedFunding] AS
Order([Dim Funding].[funding_path].[funding_path].Members, [Measures].[Survival Rate %], BDESC)
SELECT
NON EMPTY { [Measures].[Fact Startup Count], [Measures].[Survival Rate %] } ON COLUMNS,
NON EMPTY [OrderedFunding] ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Hàm `Order()` đi kèm cờ `BDESC` thực hiện sắp xếp giảm dần trên toàn bộ tập hợp không bị trói buộc bởi cấu trúc phân cấp.

#### 3.10.14.4\. Nhận xét &amp; Data Storytelling

* **Góc nhìn nghiệp vụ:** Tìm kiếm lộ trình gọi vốn tối ưu mang lại khả năng sinh tồn bền vững nhất, hỗ trợ tư vấn cấu trúc vốn cho các Founder giai đoạn đầu.

---

### 3.10.15\. Câu truy vấn 15: Kiểm chứng Tác động của Co-founder Kỹ thuật đến Hiệu quả Tiếp thị và Sức khỏe Kinh tế Đơn vị

#### 3.10.15.1\. Sử dụng Cube Browser

* **Mục tiêu:** Đối chiếu sự chênh lệch chỉ số hiệu quả tiếp thị và sức khỏe kinh tế đơn vị theo sự hiện diện của Co-founder kỹ thuật.
* **Thao tác kéo thả:**  
  * Kéo `Dim_Founder.technical_cofounder` thả vào vùng **Rows**.
  * Kéo độ đo `marketing_effectiveness` (AVG) và `unit_economics_score` (AVG) thả vào vùng **Values**.

#### 3.10.15.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Founder.technical_cofounder` (0 vs 1).
  * **Values:** `Average of marketing_effectiveness`, `Average of unit_economics_score`.
* **Trực quan hóa:** Chèn **Clustered Column Chart** so sánh hai nhóm có và không có Co-founder kỹ thuật.

#### 3.10.15.3\. Sử dụng ngôn ngữ MDX

```
SELECT
NON EMPTY { [Measures].[marketing_effectiveness], [Measures].[unit_economics_score] } ON COLUMNS,
NON EMPTY [Dim Founder].[technical_cofounder].[technical_cofounder].Members ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** So sánh trực tiếp hai giá trị nhị phân trên trục dòng đối ứng với các độ đo đánh giá năng lực vận hành.

#### 3.10.15.4\. Nhận xét &amp; Data Storytelling

* **Góc nhìn nghiệp vụ:** Giải mã tranh luận kinh điển: Kiểm chứng đội ngũ có Founder kỹ thuật có làm tiếp thị kém hơn hay tạo ra nền tảng kinh tế đơn vị vững chắc hơn.