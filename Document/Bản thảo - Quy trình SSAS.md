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

#### 3.10.1.4. Nhận xét & Data Storytelling

##### 1. Phân tích Phân bổ Quy mô Vốn gọi (Total Raised USD)
* **Vị thế dẫn đầu tuyệt đối:** **`tech_saas`** chiếm lượng vốn tài trợ kỷ lục **12.50 tỷ USD** (~16.2% tổng vốn toàn thị trường), cao gấp **1.33 lần** ngành xếp thứ hai là `ecommerce` ($9.42B).
* **Top 3 ngành thu hút vốn lớn nhất:** `tech_saas` ($12.50B) ➔ `ecommerce` ($9.42B) ➔ `services` ($9.20B) — phản ánh sức hút từ mô hình có khả năng mở rộng (scalability) cao.
* **Top 3 ngành nhận ít vốn nhất:** `biotech` ($3.81B), `agriculture` ($3.91B) và `hardware` ($4.86B) do rào cản kỹ thuật lớn, chu kỳ R&D kéo dài và thời gian thương mại hóa lâu.

##### 2. Phân tích Tốc độ Đốt tiền Bình quân (Avg Monthly Burn Rate)
* **Mặt bằng chung:** Mức burn rate bình quân của các ngành dao động ổn định trong biên độ **$93.8K – $104.8K/tháng** (quanh mức trung vị ~$100K/tháng).
* **Đốt tiền cao nhất:** **`marketplace`** (**$104.8K/tháng**) và **`healthtech`** (**$102.7K/tháng**) — chịu áp lực lớn từ chi phí tạo hiệu ứng mạng lưới (Network Effect) và chi phí tuân thủ lâm sàng.
* **Đốt tiền thấp nhất:** **`consumer_app`** (**$93.8K/tháng**) và **`fintech`** (**$94.1K/tháng**) nhờ tối ưu hóa chi phí vận hành dựa trên nền tảng số hóa có sẵn.

##### 3. Bảng Tóm tắt Chỉ số Quản trị Dòng vốn

| Lĩnh vực (Industry) | Tổng vốn gọi | Burn Rate TB ($/tháng) | Đánh giá Hiệu quả Dòng vốn (Capital Efficiency) |
| :--- | :---: | :---: | :--- |
| **`tech_saas`** | **$12.50B** (16.2%) | $100.0K | **Tối ưu nhất:** Hút vốn kỷ lục nhưng kiểm soát burn rate ở mức trung bình. |
| **`marketplace`** | $7.16B (9.3%) | **$104.8K** | **Áp lực nhất:** Quy mô vốn trung bình nhưng tốc độ đốt tiền cao nhất. |
| **`consumer_app`** | $7.50B (9.7%) | **$93.8K** | **Tinh gọn nhất:** Tốc độ đốt tiền thấp nhất nhờ tối ưu hóa hạ tầng app. |

##### 4. Khuyến nghị Nghiệp vụ (Executive Insights)
* **Đối với Quỹ đầu tư (VCs):** Thiết lập định mức chi tiêu chuẩn (**Industry Benchmark**) để kiểm soát chặt chẽ ngân sách (*Burn Multiple*) của các startup nhóm `marketplace` và `healthtech`.
* **Đối với Founder:** Startup nhóm `biotech` và `agriculture` cần ưu tiên chiến lược tài chính tinh gọn (*Bootstrapping*) do dung lượng vốn đầu tư mạo hiểm phân bổ cho nhóm này hạn chế hơn hẳn so với mảng phần mềm.

---

### 3.10.2\. Câu truy vấn 2: Đo lường Tỷ lệ Sinh tồn Vượt mốc 5 năm theo Lộ trình Gọi vốn

#### 3.10.2.1. Sử dụng Cube Browser

* **Mục tiêu:** Tính tỷ lệ phần trăm doanh nghiệp duy trì hoạt động trên 5 năm theo từng kênh huy động vốn.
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
  NON EMPTY [Dim_Funding].[Funding Path].Members ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp:** Mệnh đề `NON EMPTY` triệt tiêu các ô trống. Thuộc tính `[Dim_Funding].[Funding Path].Members` bóc tách 4 hình thức huy động vốn, đối chiếu với số lượng startup, số lượng sống sót và độ đo tính toán `[Survival Rate 5Y %]`.

#### 3.10.2.4. Nhận xét & Data Storytelling

##### 1. Phát hiện Cốt lõi từ Dữ liệu (Key Findings)
* **Tự lực tài chính (`bootstrapped`) có sức sống bền bỉ nhất:** Đạt tỷ lệ sống sót 5 năm cao nhất thị trường (**56.00%**). Việc không phụ thuộc vốn ngoài buộc doanh nghiệp duy trì kỷ luật dòng tiền và sớm tìm điểm hòa vốn.
* **Quy luật nghịch biến:** Tỷ lệ sống sót giảm dần đều theo từng vòng gọi vốn:
  $$\text{bootstrapped (56.00\%)} \rightarrow \text{angel (50.32\%)} \rightarrow \text{vc\_seed (48.09\%)} \rightarrow \text{vc\_series\_a\_plus (37.63\%)}$$
* **Nghịch lý Gọi vốn mạo hiểm (Venture Capital Paradox):** Nhóm nhận vốn vòng sâu (`vc_series_a_plus`) có tỷ lệ giải thể cao nhất (**62.37%**). Áp lực mở rộng quy mô siêu tốc (*Blitzscaling*) và đẩy cao tốc độ đốt tiền (*burn rate*) trước khi hoàn thiện sản phẩm là nguyên nhân chính dẫn đến đổ vỡ.

##### 2. Bảng Tổng hợp Chỉ số Sinh tồn theo Nguồn vốn

| Kênh Gọi vốn (`funding_path`) | Quy mô Mẫu | Số lượng Sống sót | Tỷ lệ Sống sót (`5Y`) | Tỷ lệ Đổ vỡ (`5Y`) | Đánh giá An toàn |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`bootstrapped`** | **20,318** | **11,378** | **56.00%** | 44.00% | 🟢 **Cao nhất** (Tự chủ dòng tiền) |
| **`angel`** | 10,556 | 5,312 | **50.32%** | 49.68% | 🟡 **Khá** (Áp lực vốn vừa phải) |
| **`vc_seed`** | 11,473 | 5,517 | **48.09%** | 51.91% | 🟠 **Trung bình** (Bắt đầu tăng burn rate) |
| **`vc_series_a_plus`** | 5,653 | 2,127 | **37.63%** | **62.37%** | 🔴 **Thấp nhất** (Rủi ro scale-up cao) |

##### 3. Khuyến nghị Thực tiễn (Actionable Insights)
* **Về kỹ thuật OLAP:** Độ đo ảo `[Survival Rate 5Y %]` tính toán động qua Calculated Member giúp phân tích tỷ lệ chính xác trên mọi chiều mà không làm phình kích thước vật lý của Fact table.
* **Cho Founder:** Không nên vội vã gọi vốn lớn ở giai đoạn sớm; cần ưu tiên tối ưu hóa kinh tế đơn vị (*Unit Economics*) và kéo dài đường băng tài chính (*Runway*).
* **Cho Quỹ đầu tư (VCs):** Đổi mới tiêu chí thẩm định ở các vòng Series A+: Chú trọng năng lực kiểm soát chi phí và dòng tiền thực tế thay vì chỉ nhìn vào tăng trưởng người dùng ảo.

---

### 3.10.3. Câu truy vấn 3: Bóc tách Rủi ro Dòng tiền và Tốc độ Đốt tiền của Nhóm Mở rộng Quy mô Sớm (premature_scaling = 1) theo Kênh Huy động Vốn (WITH SET & SLICE)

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
* **Trực quan hóa (PivotChart):** Chèn biểu đồ **Combo Chart (Clustered Column - Line on Secondary Axis)**:
  * Cột (Primary Axis): `Avg Monthly Burn Rate` phản ánh sự leo thang chóng mặt của chi phí đốt tiền qua các vòng vốn.
  * Đường (Secondary Axis): `Avg Runway Months` vạch rõ mốc dự phòng sinh tồn tương quan giữa các nhóm.

#### 3.10.3.3. Sử dụng ngôn ngữ MDX

```mdx
WITH 
SET [HighRiskFundingPaths] AS
  Filter(
    [Dim_Funding].[Funding Path].[Funding Path].Members,
    [Measures].[Fact Startup Count] > 0
  )
SELECT
  { 
    [Measures].[Fact Startup Count],
    [Measures].[Avg Monthly Burn Rate],
    [Measures].[Avg Runway Months] 
  } ON COLUMNS,
  NON EMPTY [HighRiskFundingPaths] ON ROWS
FROM [Startup Cube]
WHERE ([Dim_Execution].[Premature Scaling].[1])
```

* **Diễn giải cú pháp MDX:**
  * **Cú pháp `WITH SET [HighRiskFundingPaths]`**: Khởi tạo Named Set lưu trữ tập hợp các kênh huy động vốn có phát sinh hoạt động trong vùng rủi ro, cho phép tái sử dụng linh hoạt mà không cần lặp lại điều kiện.
  * **Mệnh đề cắt lát `WHERE ([Dim_Execution].[Premature Scaling].[1])`**: Thực hiện kỹ thuật **Slice (Cắt lát)** đa chiều, cô lập toàn bộ các phép tính toán tài chính trong phạm vi nhóm hành vi mở rộng quy mô quá sớm.
  * **Trục cột (COLUMNS) & Dòng (ROWS)**: Đặt bộ 3 chỉ số quản trị cốt lõi (`Count`, `Avg Burn Rate`, `Avg Runway`) lên các kênh tài trợ vốn.

#### 3.10.3.4. Nhận xét & Data Storytelling (Câu truy vấn 3)

##### 1. Phân tích Rủi ro Dòng tiền Nhóm Mở rộng Quy mô Sớm (`premature_scaling = 1`)

* **Tốc độ đốt tiền tăng vọt theo thứ bậc gọi vốn (Burn Rate Escalation):**
  * Ở nhóm startup mở rộng quy mô khi chưa đạt chuẩn Product-Market Fit (`premature_scaling = 1`), mức tiêu hao tiền mặt bình quân toàn hệ sinh thái lên tới **$99,892 / tháng**.
  * Sự chênh lệch chi phí giữa các kênh diễn ra theo cấp số nhân: Nhóm **`bootstrapped`** vận hành siêu tinh gọn với **$1,738 / tháng**; nhóm **`angel`** tăng lên **$12,111 / tháng** (gấp 7 lần). Khi bước vào vòng vốn mạo hiểm, tốc độ đốt tiền bùng nổ lên **$100,844 / tháng** ở **`vc_seed`** (gấp **58 lần** Bootstrapped) và chạm đỉnh kỷ lục **$622,037 / tháng** ở **`vc_series_a_plus`** (gấp **358 lần** Bootstrapped).
* **Nghịch lý Dự phòng Sinh tồn (The Runway Paradox):**
  * Mặc dù tốc độ đốt tiền chênh lệch hàng trăm lần, thời gian sinh tồn dự phòng của cả 3 nhóm nhận vốn ngoài (`angel`, `vc_seed`, `vc_series_a_plus`) đều duy trì đồng đều ở ngưỡng **20.0 – 20.1 tháng**.
  * Ngược lại, nhóm tự thân vận động **`bootstrapped`** có Runway ngắn nhất (**17.2 tháng**, ngắn hơn ~3 tháng so với nhóm nhận vốn đầu tư).
* **Báo động Rủi ro Bốc hơi Thanh khoản ở Series A+:** Việc đốt hơn **$622K / tháng** khi sản phẩm chưa hoàn thiện PMF tạo ra áp lực tài chính cực lớn. Dù có 20 tháng Runway, nhóm Series A+ rất dễ rơi vào tình trạng mất thanh khoản đột ngột nếu thị trường vốn đóng băng hoặc vòng gọi vốn tiếp theo bị đình trệ.

##### 2. Bảng Tổng hợp Chỉ số Quản trị Tài chính Nhóm Mở rộng Quy mô Sớm

| Lộ trình Gọi vốn (`funding_path`) | Quy mô Startup | Tỷ trọng Mẫu (%) | Burn Rate TB ($/tháng) | Runway TB (Tháng) | Đánh giá Mức độ Rủi ro Thanh khoản |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`bootstrapped`** | **10,134** | **42.38%** | **$1,738** | **17.2** | 🟢 **Tự lực tinh gọn:** Runway ngắn nhất nhưng kiểm soát chi phí cực tốt, tự chủ cao. |
| **`angel`** | 5,208 | 21.78% | $12,111 | 20.1 | 🟡 **Rủi ro thấp:** Chi tiêu vừa phải để thử nghiệm mô hình và sản phẩm. |
| **`vc_seed`** | 5,798 | 24.25% | $100,844 | 20.1 | 🟠 **Tăng tốc chi tiêu:** Bắt đầu đốt tiền nhanh để mở rộng thị phần. |
| **`vc_series_a_plus`** | **2,770** | **11.59%** | **$622,037** | **20.0** | 🔴 **Báo động đỏ:** Chi tiêu kỷ lục, nguy cơ sụp đổ dòng tiền nếu đứt gãy vòng vốn. |
| **Toàn nhóm (`premature_scaling = 1`)** | **23,910** | **100.00%** | **$99,892** | **18.9** | ⚠️ **Chiếm 49.81% quy mô toàn bộ hệ sinh thái (48,000 startup)** |

##### 3. Ý nghĩa Nghiệp vụ & Khuyến nghị Quản trị (Executive Insights)

* **Về kỹ thuật OLAP:** Phép cắt lát (*Slice*) theo thuộc tính `[Premature Scaling] = 1` kết hợp phân cấp `[Dim_Funding].[Funding Path]` và các Calculated Members (`Avg Monthly Burn Rate`, `Avg Runway Months`) giúp bóc tách chính xác hệ quả tài chính của từng kênh tài trợ vốn mà không làm xáo trộn cấu trúc phân cấp đa chiều.
* **Cho Founder:** Nhận vốn lớn ở vòng Series A+ không đồng nghĩa với an toàn. Đốt hơn $600K/tháng khi chưa đạt PMF là "con dao hai lưỡi". Founder cần duy trì kỷ luật dòng tiền, ưu tiên tối ưu hóa *Unit Economics* và kiểm soát hệ số *Burn Multiple* (< 1.5x - 2.0x).
* **Cho Quỹ đầu tư (VCs):** Đưa chỉ số kiểm định kỷ luật mở rộng quy mô (*Premature Scaling Check*) vào điều kiện thẩm định và giám sát sau đầu tư; thiết lập kịch bản phòng vệ thanh khoản khẩn cấp cho các startup Series A+ ngay khi Runway chạm mốc dưới 12 tháng.

---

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

* **Diễn giải cú pháp:** Hàm `Crossjoin()` thực hiện phép nhân tích Cartesian không gian hai chiều giữa các thành viên của thuộc tính Ngành nghề (`Dim_Industry`) và Nguồn vốn (`Dim_Funding`) kết hợp với độ đo tổng vốn `[Total Raised Usd]`.

#### 3.10.4.4. Nhận xét & Data Storytelling

##### 1. Phát hiện Cốt lõi từ Dữ liệu (Key Findings)
* **Sự thống trị tuyệt đối của Quỹ đầu tư mạo hiểm (VCs):**
  * Nhóm VCs kiểm soát tới **96.63%** tổng lượng vốn trên toàn thị trường ($74.57B / $77.16B).
  * Trong đó, riêng vòng **`vc_series_a_plus`** độc chiếm tới **56.07 tỷ USD** (**72.66%**), cao gấp 3 lần vòng `vc_seed` ($18.50B ~ 23.97%).
  * Các nguồn vốn nội lực/giai đoạn đầu như `angel` ($2.07B ~ 2.68%) và `bootstrapped` ($0.53B ~ 0.69%) chiếm tỷ trọng không đáng kể về mặt quy mô tài chính.
* **Giao điểm Kỷ lục ("Điểm nóng tài chính"):** Cặp tích Cartesian **`tech_saas` $\times$ `vc_series_a_plus`** đạt mức vốn tài trợ kỷ lục toàn thị trường với **9.26 tỷ USD** (chiếm 12.0% tổng vốn của toàn bộ 44 giao điểm), xếp sau là `ecommerce` ($6.88B) và `services` ($6.64B).
* **Giao điểm Thấp nhất ("Vùng trũng tài chính"):** Cặp **`agriculture` $\times$ `bootstrapped`** chỉ đạt **25.32 triệu USD** (thấp hơn giao điểm kỷ lục tới **365 lần**). Ngành công nghệ sinh học (`biotech` $\times$ `bootstrapped`) cũng chỉ đạt 27.01 triệu USD do rào cản nghiên cứu R&D quá lớn, không thể tự thân nuôi sống nếu thiếu vốn mạo hiểm.

##### 2. Bảng Tổng hợp Ma trận Phân bổ Dòng vốn (Crossjoin Summary)

| Kênh Gọi vốn (`funding_path`) | Quy mô Vốn (USD) | Tỷ trọng % | Ngành Thu hút Vốn Cao nhất | Ngành Thu hút Vốn Thấp nhất |
| :--- | :---: | :---: | :--- | :--- |
| **`vc_series_a_plus`** | **$56.07B** | **72.66%** | `tech_saas` ($9.26B) | `biotech` ($2.77B) |
| **`vc_seed`** | **$18.50B** | **23.97%** | `tech_saas` ($2.82B) | `agriculture` ($0.90B) |
| **`angel`** | **$2.07B** | **2.68%** | `tech_saas` ($0.33B) | `agriculture` ($0.098B) |
| **`bootstrapped`** | **$0.53B** | **0.69%** | `tech_saas` ($0.087B) | `agriculture` ($0.025B) |
| **Tổng cộng (Grand Total)** | **$77.16B** | **100.0%** | **`tech_saas` ($12.50B)** | **`biotech` ($3.81B)** |

##### 3. Khuyến nghị Thực tiễn (Actionable Insights)
* **Về kỹ thuật OLAP:** Phép nhân tích Cartesian (`Crossjoin`) trong MDX tạo ra không gian 2 chiều ($11 \times 4 = 44$ giao điểm), giúp trực quan hóa cấu trúc vốn vi mô mà không bị sai lệch bởi các giá trị tổng gộp bán phần.
* **Cho Quỹ đầu tư (VCs):** Định vị các cơ hội "định giá hấp dẫn" (Undervalued) tại các ngành công nghệ nền tảng thuộc vùng trũng như `healthtech` hoặc `hardware` ở vòng Seed, tránh tâm lý bầy đàn đổ xô cạnh tranh định giá cao ở mảng `tech_saas` Series A+.
* **Cho Founder:** Doanh nghiệp trong các lĩnh vực thâm dụng vốn R&D (`biotech`, `agriculture`, `hardware`) không nên chọn con đường Bootstrapping thuần túy; cần chủ động chuẩn bị hồ sơ gọi vốn VC Seed/Series A ngay từ giai đoạn nghiên cứu ban đầu.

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

#### 3.10.5.4. Nhận xét & Data Storytelling

##### 1. Phát hiện Cốt lõi từ Dữ liệu (Key Findings)
* **Sự tập trung dòng vốn vào Top 3:** Tổng lượng vốn rót vào 3 ngành dẫn đầu đạt **31.13 tỷ USD**, chiếm tới **40.34%** tổng quy mô vốn của toàn bộ 11 ngành nghề trên thị trường ($77.16 tỷ USD).
* **`tech_saas` giữ vị thế ngôi vương tuyệt đối:**
  * Thu hút kỷ lục **12.50 tỷ USD**, chiếm **40.17%** tổng vốn Top 3 và **16.20%** toàn thị trường.
  * Vốn của `tech_saas` vượt xa ngành xếp thứ hai (`ecommerce`) tới **32.66%** (~3.08 tỷ USD) nhờ khả năng mở rộng quy mô siêu tốc (*Scalability*) và mô hình doanh thu định kỳ hấp dẫn (*Recurring Revenue*).
* **Cuộc đua bám đuổi sát sao giữa `ecommerce` và `services`:**
  * `ecommerce` xếp thứ 2 với **9.42 tỷ USD** (12.21% thị trường).
  * `services` xếp thứ 3 với **9.20 tỷ USD** (11.92% thị trường).
  * Chênh lệch giữa vị trí thứ 2 và thứ 3 chỉ là **223.8 triệu USD** (~2.4%), phản ánh sức hút đầu tư ngang ngửa của hai mô hình thâm dụng thị trường tiêu dùng.

##### 2. Bảng Tổng hợp Chỉ số Quản trị Top 3 Lĩnh vực

| Hạng | Lĩnh vực (`industry`) | Vốn Huy động (USD) | Tỷ trọng Top 3 (%) | Tỷ trọng Thị trường (%) | Đánh giá Vị thế Thị trường |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **1** | **`tech_saas`** | **$12.50B** | **40.17%** | **16.20%** | 🟢 **Hotspot số 1:** Khả năng scale-up toàn cầu, biên lợi nhuận cao. |
| **2** | **`ecommerce`** | **$9.42B** | **30.28%** | **12.21%** | 🟡 **Quy mô lớn:** Nhu cầu tiêu dùng cao, thâm dụng vốn logistics. |
| **3** | **`services`** | **$9.20B** | **29.56%** | **11.92%** | 🟡 **Thực tiễn:** Thị trường rộng lớn, dòng tiền vận hành liên tục. |
| **-** | **Tổng Top 3 (Grand Total)** | **$31.13B** | **100.00%** | **40.34%** | 🏆 **Trọng tâm Dòng vốn:** Chiếm hơn 2/5 tổng nguồn lực toàn thị trường. |

##### 3. Khuyến nghị Thực tiễn (Actionable Insights)
* **Về kỹ thuật OLAP:** Hàm `TopCount()` trong MDX tối ưu hóa thời gian xử lý đa chiều bằng cách tự động sắp xếp giảm dần và cắt lấy đúng $N$ phần tử đầu tiên trực tiếp từ khối Cube, loại bỏ hoàn toàn chi phí quét toàn bảng thủ công.
* **Cho Quỹ đầu tư (VCs):** Nhóm Top 3 có tính thanh khoản cao nhất nhưng đối mặt với rủi ro "thổi phồng định giá" (*Valuation Bubble*). Quỹ cần thẩm định kỹ hiệu quả sử dụng vốn (*Capital Efficiency*) thay vì chỉ chạy theo hiệu ứng đám đông.
* **Cho Founder:** Khởi nghiệp trong Top 3 ngành mang lại cơ hội tiếp cận dòng vốn dồi dào, nhưng đi kèm mức độ đào thải khốc liệt; đòi hỏi startup phải có năng lực tạo hào lũy công nghệ (*Moat*) để bảo vệ thị phần.

---

### 3.10.6\. Câu truy vấn 6: Xác định Thị phần Huy động Vốn (%) của Từng Ngành so với Tổng Quy mô Thị trường

#### 3.10.6.1\. Sử dụng Cube Browser

* **Mục tiêu:** Đo lường tỷ trọng phần trăm đóng góp vốn của từng ngành so với giá trị tổng toàn bộ thị trường.
* **Thao tác kéo thả:**  
  * Kéo `Dim_Industry` ➔ `Industry` thả vào vùng **Rows**.
  * Kéo độ đo `[Total Raised Usd]` và Calculated Member `[Capital Share %]` thả vào vùng **Values**.

#### 3.10.6.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Industry` ➔ `industry`.
  * **Values:** `Sum of total_raised_usd` (Show Values As -&gt; `% of Grand Total`).
* **Trực quan hóa:** Chèn **Treemap Chart** biểu diễn tỷ trọng diện tích đóng góp vốn của các ngành.

#### 3.10.6.3\. Sử dụng ngôn ngữ MDX

```mdx
WITH 
  MEMBER [Measures].[Total Market Capital] AS
    ( [Dim_Industry].[Industry].[All], [Measures].[Total Raised Usd] )
  MEMBER [Measures].[Capital Share %] AS
    IIF([Measures].[Total Market Capital] = 0, NULL,
        [Measures].[Total Raised Usd] / [Measures].[Total Market Capital]),
    FORMAT_STRING = "0.00%"
SELECT
  NON EMPTY { 
    [Measures].[Total Raised Usd], 
    [Measures].[Capital Share %] 
  } ON COLUMNS,
  NON EMPTY Order(
    [Dim_Industry].[Industry].[Industry].Members,
    [Measures].[Total Raised Usd],
    BDESC
  ) ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp:**
  * **Khái niệm Tuple `([Dim_Industry].[Industry].[All], [Measures].[Total Raised Usd])`:** Truy xuất trực tiếp giá trị vốn tổng ở nút gốc `[All]` của chiều ngành nghề làm mẫu số cố định cho phép chia tính thị phần `%`.
  * **Hàm `Order(..., BDESC)`:** Sắp xếp danh sách 11 ngành (`[Dim_Industry].[Industry].[Industry].Members`) theo thứ tự giảm dần tuyệt đối (`BDESC` - Break Hierarchy Descending) theo tổng vốn huy động `[Total Raised Usd]`, đồng bộ tuyệt đối với bảng xếp hạng phân tích thị phần.

#### 3.10.6.4. Nhận xét & Data Storytelling

##### 1. Phát hiện Cốt lõi từ Dữ liệu (Key Findings)
* **Cực tăng trưởng của Nhóm Dẫn đầu (> 10%):** Top 3 ngành đứng đầu (**`tech_saas`**, **`ecommerce`**, **`services`**) chi phối tới **40.34%** tổng thị phần vốn toàn thị trường (**31.13 tỷ USD** / $77.16B). Trong đó, `tech_saas` độc chiếm **16.20%** thị phần (**12.50 tỷ USD**).
* **Trụ cột của Nhóm Tăng trưởng (8% – 10%):** 5 ngành phục vụ nhu cầu đại chúng (**`consumer_app`** 9.72%, **`marketplace`** 9.28%, **`fintech`** 8.30%, **`food_bev`** 8.04%, **`healthtech`** 8.02%) đóng góp tới **43.36%** thị phần vốn (**33.47 tỷ USD**), giữ vai trò bệ đỡ thanh khoản ổn định nhất hệ sinh thái.
* **Sự lép vế của Nhóm Công nghệ sâu (< 7%):** 3 ngành có rào cản R&D cao (**`hardware`** 6.29%, **`agriculture`** 5.07%, **`biotech`** 4.94%) gom lại chỉ chiếm **16.30%** thị phần (**12.58 tỷ USD**). Ngành **`biotech`** rơi vào đáy bảng thị phần với chỉ **4.94%** do chu kỳ thử nghiệm lâm sàng kéo dài và rủi ro thất bại cao.

##### 2. Bảng Tổng hợp Phân nhóm Thị phần Vốn Toàn Thị trường

| Phân nhóm Thị phần | Lĩnh vực Kinh doanh (`industry`) | Quy mô Vốn (USD) | Tỷ trọng Thị phần (%) | Đánh giá Sức hút Dòng vốn |
| :--- | :--- | :---: | :---: | :--- |
| **Nhóm Dẫn đầu (> 10%)** | `tech_saas`, `ecommerce`, `services` | **$31.13B** | **40.34%** | 🟢 **Thống trị:** Khả năng mở rộng quy mô (scalability) cao, thanh khoản vốn lớn. |
| **Nhóm Tăng trưởng (8–10%)** | `consumer_app`, `marketplace`, `fintech`, `food_bev`, `healthtech` | **$33.47B** | **43.36%** | 🟡 **Ổn định:** Dung lượng người dùng lớn, dòng vốn duy trì liên tục. |
| **Nhóm Công nghệ sâu (< 7%)** | `hardware`, `agriculture`, `biotech` | **$12.58B** | **16.30%** | 🔴 **Vùng trũng:** Rủi ro kỹ thuật cao, chu kỳ R&D dài, khó tiếp cận vốn VC. |
| **Tổng cộng (Grand Total)** | **Toàn bộ 11 Lĩnh vực Hoạt động** | **$77.16B** | **100.00%** | 🏆 **Quy mô Toàn Thị trường** |

##### 3. Khuyến nghị Thực tiễn (Actionable Insights)
* **Về kỹ thuật OLAP:** Phép toán **Tuple** `([Dim_Industry].[Industry].[All], [Measures].[Total Raised Usd])` kết hợp hàm `Order(..., BASC/BDESC)` trong MDX cho phép bóc tách tỷ lệ đóng góp của từng thành viên so với toàn bộ không gian đa chiều trực tiếp trong bộ nhớ đệm, tối ưu hiệu năng vượt bậc so với các câu truy vấn con lồng nhau (Subquery) trong RDBMS.
* **Cho Quỹ đầu tư (VCs):** Việc hơn 40% dòng vốn đổ dồn vào 3 ngành phổ thông tạo ra rủi ro bão hòa thị trường. Các quỹ theo đuổi tỷ suất sinh lời vượt trội (Alpha) nên cân nhắc dịch chuyển sang nhóm Deep Tech (`biotech`, `healthtech`) khi mức định giá tại các nhóm này đang ở vùng đáy hấp dẫn.
* **Cho Founder:** Founder mảng `biotech` và `agriculture` cần xác định chiến lược tài chính phòng thủ, ưu tiên tìm kiếm các khoản tài trợ không hoàn lại (Grants), vốn viện trợ nghiên cứu và liên doanh chiến lược thay vì chỉ dựa vào các quỹ đầu tư mạo hiểm thông thường.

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

#### 3.10.7.4. Nhận xét & Data Storytelling

##### 1. Phát hiện Cốt lõi từ Dữ liệu (Key Findings)
* **Quy mô lan rộng của Rủi ro Nhân sự:** Kết quả lọc bằng hàm `Filter()` trên tập `[Dim_Founder].[Founder Key]` ghi nhận **13,509 ban sáng lập** có mức mâu thuẫn vượt ngưỡng báo động (`cofounder_conflict > 5.0`), với tổng điểm xung đột tích lũy lên tới **166,225.7 điểm** (trung bình **~7.0 / 10**).
* **Nghịch lý "Đội ngũ hoàn thiện vẫn vỡ trận":**
  * Nhóm rạn nứt này có điểm hoàn thiện đội ngũ rất cao (**197,601.3 điểm**, trung bình **~8.3 / 10**), chứng minh startup sở hữu đầy đủ các nhân sự chuyên môn (Tech, Product, Business) nhưng vẫn rơi vào bất đồng nội bộ nghiêm trọng.
  * *Bằng chứng điển hình:* **Founder ID 7** (`conflict` = **9.3**, `completeness` = **7.3**) và **Founder ID 19** (`conflict` = **9.6**, `completeness` = **9.3**) phản ánh thực tế: Chuyên môn kỹ thuật xuất sắc không thể bù đắp cho sự lệch pha về tầm nhìn và cái tôi lãnh đạo.
* **Mâu thuẫn Co-founder là "Kẻ hủy diệt thầm lặng":** Dữ liệu đối soát toàn hệ thống cho thấy nhóm có mâu thuẫn cao (> 5.0) gánh chịu tỷ lệ thất bại lên tới **71.52%** (so với 62.95% ở nhóm xung đột thấp), biến rạn nứt nội bộ thành nguyên nhân giải thể hàng đầu trước cả các yếu tố thị trường.

##### 2. Bảng Tổng hợp Chỉ số Quản trị Xung đột Ban Sáng lập

| Chỉ số Đánh giá | Giá trị Nhóm Nguy cơ (`> 5.0`) | Ngưỡng Cảnh báo | Đánh giá Tác động Quản trị |
| :--- | :---: | :---: | :--- |
| **Quy mô Ban Sáng lập Rủi ro** | **13,509 founders** | - | 🔴 **Diện rộng:** Hơn 1/3 hệ sinh thái đối mặt với nguy cơ mâu thuẫn nội bộ. |
| **Điểm Xung đột TB (`cofounder_conflict`)** | **~7.0 / 10** (Tổng: 166,225.7) | `> 5.0 / 10` | 🔴 **Báo động đỏ:** Bất đồng quyền lợi, phân chia cổ phần và định hướng kinh doanh. |
| **Độ Hoàn thiện Đội ngũ TB (`team_completeness`)** | **~8.3 / 10** (Tổng: 197,601.3) | `< 6.0 / 10` | 🟡 **Nghịch lý:** Đội ngũ đủ mảnh ghép chuyên môn nhưng thiếu gắn kết văn hóa. |
| **Tỷ lệ Thất bại Thực tế (`Failure Rate`)** | **71.52%** | `> 65.0%` | ⚠️ **Hệ quả tất yếu:** Đẩy tỷ lệ giải thể cao hơn 8.57% so với nhóm hòa hợp. |

##### 3. Khuyến nghị Thực tiễn (Actionable Insights)
* **Về kỹ thuật OLAP:** Việc áp dụng hàm **`Filter()`** trên thuộc tính chi tiết `Founder Key` cho phép hệ thống OLAP phân tích động các trường hợp cá biệt (Outliers) và khoanh vùng các điểm nóng rủi ro mà các báo cáo tổng hợp cấp cao dễ dàng bỏ sót.
* **Cho Quỹ đầu tư (VCs):** Đổi mới quy trình thẩm định nhân sự (Team Due Diligence): Không chỉ đánh giá qua CV hay độ hoàn thiện kỹ năng (`team_completeness`), mà phải kiểm tra kỹ thỏa thuận cổ đông, lộ trình trao quyền (Vesting Schedule) và cơ chế biểu quyết để phòng ngừa nguy cơ phân rã ban lãnh đạo.
* **Cho Founder:** Thiết lập "Thỏa thuận sáng lập" (Founders' Agreement) và quy trình giải quyết bất đồng (Conflict Resolution Mechanism) ngay từ ngày đầu; sẵn sàng đối thoại về văn hóa làm việc trước khi mở rộng quy mô.

---

### 3.10.8. Câu truy vấn 8: Trích xuất Top 3 Lĩnh vực Kinh doanh Hút vốn Lớn nhất theo Từng Kịch bản Kết quả Hoạt động (GENERATE & TOPCOUNT)

#### 3.10.8.1. Sử dụng Cube Browser

* **Mục tiêu:** Tự động lặp qua từng kịch bản số phận của startup (`acquired`, `closed`, `ipo`, `operating`) và bóc tách **Top 3 Lĩnh vực kinh doanh (`Industry`)** thu hút quy mô dòng vốn đầu tư (`Total Raised Usd`) lớn nhất cho từng kịch bản đó.
* **Thao tác kéo thả chi tiết:**  
  * **Vùng Rows:** Mở `Dim_Outcome` ➔ Kéo thuộc tính **`Outcome`** thả vào vùng Rows. Mở tiếp `Dim_Industry` ➔ Kéo **`Industry`** thả vào vùng Rows ngay bên dưới `Outcome`.
  * **Bộ lọc Top 3 theo nhóm:** Nhấp chuột phải vào trường `Industry` trên vùng Rows ➔ Chọn **Filter** ➔ **Top 10...** ➔ Thiết lập hiển thị **Top 3** theo độ đo `Total Raised Usd`.
  * **Vùng Values:** 
    * Kéo độ đo đếm `Fact Startup Count` (Số lượng startup).
    * Kéo độ đo tổng vốn `Total Raised Usd` (Tổng vốn huy động lũy kế).
  * Nhấn biểu tượng dấu chấm than đỏ **`!` (Execute)** trên thanh công cụ.

#### 3.10.8.2. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** Kéo `Dim_Outcome` ➔ **`outcome`**, sau đó kéo tiếp `Dim_Industry` ➔ **`industry`** vào vùng Rows.
  * **Thiết lập Top 3 lồng nhau:** Nhấp chuột vào mũi tên lọc tại tiêu đề `industry` ➔ Chọn **Value Filters** ➔ **Top 10...** ➔ Chỉnh thành **Top 3** dựa trên cột `Total Raised Usd`.
  * **Values:** Kéo `Fact Startup Count` và `Total Raised Usd`.
* **Trực quan hóa (PivotChart):** Chèn biểu đồ **Grouped Bar Chart (Thanh ngang đa cụm)** phân nhóm theo từng trạng thái `outcome` để so sánh trực diện quy mô dòng vốn của các ngành dẫn đầu.

#### 3.10.8.3. Sử dụng ngôn ngữ MDX

```mdx
SELECT
  { 
    [Measures].[Fact Startup Count], 
    [Measures].[Total Raised Usd] 
  } ON COLUMNS,
  NON EMPTY 
    GENERATE(
      [Dim_Outcome].[Outcome Group].[Outcome Group].Members,
      TOPCOUNT(
        [Dim_Outcome].[Outcome Group].CurrentMember * [Dim_Industry].[Industry].[Industry].Members,
        3,
        [Measures].[Total Raised Usd]
      )
    ) ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp MDX:**
  * **Hàm `GENERATE()`**: Thực hiện cơ chế duyệt lặp (Looping) qua từng thành viên của tập hợp trạng thái kết quả `[Dim_Outcome].[Outcome Group].[Outcome Group].Members`.
  * **Hàm `TOPCOUNT()` kết hợp `CurrentMember`**: Với mỗi vòng lặp tại thành viên hiện hành (`CurrentMember`), hàm tiến hành nhân chéo (Crossjoin) với tập hợp ngành nghề và trích xuất đúng 3 ngành có tổng vốn đầu tư `[Total Raised Usd]` cao nhất, tạo thành tập kết quả đa tầng động mà không cần viết nhiều truy vấn rời rạc.

#### 3.10.8.4. Nhận xét & Data Storytelling (Câu truy vấn 8)

##### 1. Phát hiện Cốt lõi từ Dữ liệu (Key Findings)
* **Sự thống trị của bộ ba "tech_saas – services – ecommerce":**
  * Bộ ba này độc chiếm Top 3 thu hút vốn ở 3/4 kịch bản: **`acquired`** ($739.55M), **`still_operating`** ($4.88B) và **`failed`** ($25.49B).
  * Trong đó, **`tech_saas`** là tâm điểm dòng vốn của toàn hệ sinh thái khi dẫn đầu cả ở chiều M&A thành công (**$267.92M** / 316 startup) lẫn chiều giải thể thất bại (**$10.40B** / 5,139 startup).
* **Đặc quyền IPO thuộc về "marketplace" và "healthtech":**
  * Kịch bản niêm yết công chúng (**`ipo`**) ghi nhận sự bứt phá bất ngờ của **`marketplace`** (Top 1: **$62.71M** / 4 startup) và **`healthtech`** (Top 2: **$20.57M** / 2 startup). Điều này minh chứng: Hiệu ứng mạng lưới (*Network Effect*) và công nghệ y tế có lợi thế vượt trội để vượt qua rào cản kiểm toán khắt khe của sàn chứng khoán.
* **Tỷ lệ chênh lệch rủi ro "1 đổi 40":**
  * Tại các ngành thâm dụng vốn (`tech_saas`, `ecommerce`), tổng lượng vốn bị xóa sổ ở nhánh **`failed`** gấp tới **~38–40 lần** so với giá trị vốn thoái lui thành công qua nhánh **`acquired`** (riêng `tech_saas` tổn thất $10.40B so với $267.92M M&A).

##### 2. Bảng Tóm tắt Chỉ số Top 3 Ngành theo Trạng thái Hoạt động

| Trạng thái (`outcome`) | Top 1 Ngành Hút Vốn | Top 2 Ngành Hút Vốn | Top 3 Ngành Hút Vốn | Tổng Vốn Top 3 (USD) | Nhận định Chiến lược Thoái vốn & Rủi ro |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **`acquired` (M&A)** | **`tech_saas`** ($267.9M) | `services` ($264.6M) | `ecommerce` ($207.0M) | **$739.55M** | 🟢 **Thanh khoản cao:** Cửa thoát vốn chính yếu, dễ tích hợp vào tập đoàn lớn. |
| **`failed` (Giải thể)** | **`tech_saas`** ($10.40B) | `ecommerce` ($8.02B) | `services` ($7.07B) | **$25.49B** | 🔴 **Tổn thất lớn:** "Bẫy đốt vốn" chiếm thị phần nhưng hụt hơi dòng tiền. |
| **`ipo` (Lên sàn)** | **`marketplace`** ($62.7M) | `healthtech` ($20.6M) | `services` ($7.0M) | **$90.28M** | 🏆 **Cửa hẹp niêm yết:** Ưu thế tuyệt đối thuộc về Marketplace & Healthtech. |
| **`still_operating`** | **`services`** ($1.85B) | `tech_saas` ($1.83B) | `ecommerce` ($1.20B) | **$4.88B** | 🟡 **Duy trì tăng trưởng:** Nguồn dự trữ tiềm năng cho các chu kỳ thoái vốn tới. |

##### 3. Khuyến nghị Thực tiễn & Ý nghĩa Quản trị (Executive Insights)
* **Về kỹ thuật OLAP:** Việc kết hợp hàm **`GENERATE()`** và **`TOPCOUNT()`** cho phép khối Cube bóc tách độc lập Top 3 ngành dẫn đầu cho từng kịch bản mà không bị cào bằng dữ liệu giữa các nhánh.
* **Cho Quỹ đầu tư (VCs):** Nếu quỹ nhắm tới mục tiêu M&A ngắn-trung hạn (5–7 năm), `tech_saas` và `services` là danh mục cốt lõi; nếu săn tìm các thương vụ IPO kỳ lân, cần tập trung nguồn lực vào `marketplace` và `healthtech`.
* **Cho Founder:** `tech_saas` mở ra nhiều cơ hội M&A nhất nhưng cũng là "nghĩa địa" chôn vùi vốn lớn nhất ($10.4B). Nhà sáng lập SaaS bắt buộc phải kiểm soát chặt chẽ tỷ lệ đốt tiền (*Burn Multiple*) song song với tăng trưởng doanh thu.

---

### 3.10.9\. Câu truy vấn 9: Thống kê Cơ cấu Tỷ lệ Thất bại theo Nhóm Nguyên nhân Giải thể Cụ thể

#### 3.10.9.1. Sử dụng Cube Browser

* **Mục tiêu:** Thống kê tỷ lệ phần trăm cơ cấu đóng góp của từng nguyên nhân thất bại cụ thể trên tổng số lượng các doanh nghiệp giải thể (Tổng cộng = 100%).
* **Thao tác kéo thả:**  
  * Kéo `Dim_Outcome.failure_reason` thả vào vùng **Rows**.
  * Kéo độ đo `Failed` và Calculated Member `[Failure Reason Share %]` thả vào vùng **Values** (hoặc vùng trung tâm).
  * *(Tùy chọn)* Thêm bộ lọc tại vùng Filter: `Dim_Outcome.failure_reason` bỏ chọn mục `[Not Applicable]` nếu chỉ muốn tập trung hoàn toàn vào nhóm 8 nguyên nhân giải thể.

#### 3.10.9.2. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Outcome.failure_reason`.
  * **Values:** `Failed` (Số lượng ca thất bại) và `[Failure Reason Share %]` (Tỷ trọng cơ cấu %).
  * *(Lưu ý Excel)*: Do đã có sẵn độ đo `[Failure Reason Share %]` từ Cube SSAS, trường này sẽ tự động hiển thị tỷ lệ % cơ cấu (39.18%, 28.43%...) mà không cần phải vào *Value Field Settings -> Show Values As -> % of Grand Total*.
* **Trực quan hóa:** Chèn **Horizontal Bar Chart** (Biểu đồ thanh ngang) sắp xếp giảm dần, hoặc **Pareto Chart** (Cột kết hợp đường tích lũy %) để làm nổi bật 2 nguyên nhân cốt tử chiếm tới ~68% tổng số ca giải thể.

#### 3.10.9.3. Sử dụng ngôn ngữ MDX

```mdx
SELECT
    { [Measures].[Failed], [Measures].[Failure Reason Share %] } ON COLUMNS,
    NON EMPTY 
    Filter(
        [Dim_Outcome].[Failure Reason].[Failure Reason].ALLMEMBERS,
        [Measures].[Failed] > 0
    ) ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp:**
  * `[Measures].[Failure Reason Share %]`: Được định nghĩa chuẩn trong Cube với công thức:
    $$\text{Failure Reason Share \%} = \frac{[\text{Failed}]}{([\text{Dim\_Outcome}].[\text{Failure Reason}].[\text{All}], [\text{Failed}])}$$
    chia trực tiếp số ca thất bại của từng nhóm cho tổng số ca thất bại toàn bộ cấp `[All]`, định dạng hiển thị `0.00%`.
  * Hàm `Filter(..., [Measures].[Failed] > 0)`: Loại bỏ tự động các dòng rỗng hoặc không áp dụng, chỉ giữ lại đúng 8 nhóm nguyên nhân giải thể thực tế.

#### 3.10.9.4. Nhận xét & Data Storytelling (Câu truy vấn 9)

##### 1. Phân tích Cơ cấu Tỷ trọng Thất bại (Failure Reason Share %)

* **Quy luật Pareto (80/20) thực chứng:** **Top 3 nguyên nhân hàng đầu** (`no_market_need`, `ran_out_of_cash`, `team_conflict`) chiếm tới **80.30%** tổng số ca giải thể (**25,365 / 31,587** startup).
* **"Sát thủ số 1" – Không có nhu cầu thị trường (`no_market_need`):** Chiếm tỷ trọng áp đảo **39.18%** (12,376 startup). Thiếu hụt Product-Market Fit (PMF) là rủi ro chí mạng lớn nhất khiến startup sụp đổ.
* **"Sát thủ số 2" – Cạn kiệt dòng tiền (`ran_out_of_cash`):** Chiếm **28.43%** (8,981 startup), phản ánh tình trạng "đốt tiền" (Burn Rate) mất kiểm soát khi doanh thu chưa kịp bù đắp chi phí.
* **"Sát thủ số 3" – Mâu thuẫn đội ngũ sáng lập (`team_conflict`):** Chiếm **12.69%** (4,008 startup), khẳng định rạn nứt giữa các Co-founders là rủi ro nội bộ nguy hiểm nhất.
* **Nhóm nguyên nhân phụ (5 lý do còn lại chiếm 19.70%):** Bị cạnh tranh áp đảo (`outcompeted` 7.04%), marketing kém (`poor_marketing` 4.99%), định giá/chi phí sai (`pricing_cost` 3.90%), lỗi sản phẩm (`product_issues` 2.53%) và pháp lý (`legal_regulatory` 1.23%).

##### 2. Bảng Tóm tắt Cơ cấu Nhóm Rủi ro

| Nhóm Rủi ro | Nguyên nhân Cụ thể (`failure_reason`) | Số lượng Startup | Tỷ trọng (`Share %`) | Đánh giá Mức độ Rủi ro Quản trị |
| :--- | :--- | :---: | :---: | :--- |
| **Thị trường & Dòng tiền (Top 2)** | `no_market_need`, `ran_out_of_cash` | **21,357** | **67.61%** | **Cực kỳ nguy hiểm (> 2/3 thị trường):** Thất bại về kiểm chứng PMF và quản trị Runway. |
| **Nhân sự Thượng tầng (Top 3)** | `team_conflict` | **4,008** | **12.69%** | **Báo động đỏ nội bộ:** Mâu thuẫn quyền lợi & tầm nhìn giữa các Co-founders. |
| **Vận hành & Cạnh tranh** | `outcompeted`, `poor_marketing`, `pricing_cost` | **5,034** | **15.94%** | **Trung bình:** Bất lợi cạnh tranh thị trường và hiệu quả tiếp thị. |
| **Kỹ thuật & Pháp trị** | `product_issues`, `legal_regulatory` | **1,188** | **3.76%** | **Thấp:** Rào cản kỹ thuật công nghệ và tuân thủ khung pháp lý. |
| **TỔNG CỘNG** | **8 Nhóm Nguyên nhân** | **31,587** | **100.00%** | **Toàn bộ Quy mô Thất bại** |

##### 3. Khuyến nghị Quản trị (Executive Insights)

* **Đối với Founder:** Bắt buộc phải ưu tiên kiểm chứng khách hàng (`did_customer_validation`) để đạt PMF trước khi tăng tốc chi tiêu; luôn duy trì Runway tối thiểu 12–18 tháng và thiết lập thỏa thuận Co-founder (Founders' Agreement) minh bạch ngay từ ngày đầu.
* **Đối với Nhà đầu tư (VCs):** Khi thẩm định (Due Diligence), trọng tâm thẩm định phải đặt vào: Điểm PMF, kỷ luật chi tiêu (Burn Rate) và mức độ gắn kết của Co-founders — 3 nhân tố kiểm soát hơn 80% rủi ro mất vốn.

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
    * Trục chính bên trái (Primary Axis - Dạng cột Clustered Column): Biểu diễn **`Avg Monthly Burn Rate`** ($/tháng) cho thấy sự gia tăng đột biến của chi phí khi mở rộng quy mô.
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

* **Diễn giải cú pháp MDX:**
  * Trục cột (`COLUMNS`): Lấy ra 3 độ đo tài chính cốt lõi gồm tổng vốn và 2 độ đo tính toán trung bình được định nghĩa trong Cube.
  * Trục dòng (`ROWS`): Gom nhóm theo toàn bộ danh mục kênh huy động vốn `funding_path`.
  * Mệnh đề cắt lát (`WHERE`): Thực hiện thao tác **Slice (Cắt lát)** không gian đa chiều, cô lập toàn bộ phép tính trong phạm vi phân khúc ngành `[tech_saas]`.

#### 3.10.10.4. Nhận xét & Data Storytelling (Câu truy vấn 10)

##### 1. Phân tích Lát cắt Dữ liệu Ngành `tech_saas` (Slice Analysis)

* **Sự tập trung vốn mạo hiểm giai đoạn muộn (`vc_series_a_plus`):** Dù chỉ có **929 startup** (chiếm **12.05%** số lượng), nhóm này huy động tới **9.26 tỷ USD** (chiếm **74.07%** tổng vốn toàn ngành `tech_saas`). Mức burn rate tăng vọt lên **$614,843/tháng** (gấp **345.8 lần** nhóm Bootstrapped).
* **Tính phổ biến của mô hình tự lực tài chính (`bootstrapped`):** Chiếm tỷ trọng số lượng lớn nhất với **3,268 startup** (**42.39%** tổng số doanh nghiệp SaaS), duy trì tốc độ đốt tiền siêu tinh gọn **$1,778/tháng** với Runway **17.1 tháng**.
* **Giai đoạn chuyển tiếp tăng tốc (`angel` & `vc_seed`):**
  * **`angel`**: 1,707 startup ($331.13M vốn), burn rate tăng lên **$12.7K/tháng** để hoàn thiện sản phẩm MVP.
  * **`vc_seed`**: 1,805 startup ($2.82B vốn), burn rate vọt lên **$95.5K/tháng** nhằm tăng tốc doanh thu định kỳ (ARR).
* **Kỷ luật Runway ổn định (17 – 20 tháng):** Mặc dù burn rate chênh lệch hàng trăm lần giữa các kênh vốn, Runway trung bình của ngành `tech_saas` luôn được kiểm soát chặt chẽ quanh mức **18.8 tháng** (dao động hẹp từ 17.1 đến 20.2 tháng), phản ánh tiêu chuẩn an toàn tài chính đặc thù của ngành Phần mềm Dịch vụ trước mỗi vòng gọi vốn mới.

##### 2. Bảng Tóm tắt Chỉ số Quản trị Tài chính Ngành `tech_saas`

| Lộ trình Gọi vốn (`funding_path`) | Số lượng Startup | Tỷ trọng Số lượng | Tổng vốn Gọi (USD) | Tỷ trọng Vốn | Burn Rate TB ($/tháng) | Runway TB (Tháng) | Đánh giá Chiến lược Tài chính SaaS |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`bootstrapped`** | **3,268** | **42.4%** | $86.97M | 0.7% | **$1,778** | **17.1** | 🟢 **Tinh gọn:** Tự trang trải bằng doanh thu, chi phí tối thiểu. |
| **`angel`** | 1,707 | 22.1% | $331.13M | 2.6% | $12,707 | 19.9 | 🟡 **Hoàn thiện MVP:** Tăng chi tiêu để đạt Product-Market Fit. |
| **`vc_seed`** | 1,805 | 23.4% | $2.82B | 22.6% | $95,475 | 20.1 | 🟠 **Tăng tốc ARR:** Đốt tiền xây dựng đội ngũ Sales/Marketing. |
| **`vc_series_a_plus`** | **929** | **12.1%** | **$9.26B** | **74.1%** | **$614,843** | **20.2** | 🔴 **Chiếm lĩnh thị trường:** Chi tiêu kỷ lục để scale-up toàn cầu. |
| **Mặt bằng Ngành (`tech_saas`)** | **7,709** | **100.0%** | **$12.50B** | **100.0%** | **$100,016** | **18.8** | 🏆 **Chuẩn mực tài chính ngành SaaS** |

##### 3. Ý nghĩa Nghiệp vụ & Khuyến nghị Quản trị (Executive Insights)

* **Góc nhìn phân tích OLAP:** Kỹ thuật **Slice (Cắt lát)** qua mệnh đề `WHERE ([Dim_Industry].[Industry].[tech_saas])` cố định góc nhìn tại duy nhất tọa độ ngành Phần mềm Dịch vụ, giúp bóc tách cấu trúc tài chính chuyên sâu mà không bị san bằng hay làm nhiễu bởi các ngành khác.
* **Đối với Founder SaaS:** Cần duy trì Runway tối thiểu 18 tháng ở mọi giai đoạn. Việc chuyển tiếp từ `vc_seed` sang `vc_series_a_plus` đòi hỏi năng lực quản trị rủi ro cao khi burn rate tăng gấp 6.4 lần (từ $95.5K lên $614.8K/tháng).
* **Đối với Quỹ đầu tư (VCs):** Ngành `tech_saas` có tính kỷ luật tài chính cao (Runway bình quân 18.8 tháng). VCs nên sử dụng định mức Burn Multiple và tăng trưởng ARR làm tiêu chuẩn giám sát trọng yếu đối với các khoản đầu tư vòng Series A+.

---

### 3.10.11. Câu truy vấn 11: Đánh giá Tác hại của Mở rộng Quy mô Quá sớm (premature_scaling) đến PMF và Unit Economics

#### 3.10.11.1. Sử dụng Cube Browser

* **Mục tiêu:** Đối chiếu điểm PMF (`Avg PMF Score`) và chỉ số kinh tế đơn vị (`Avg Unit Economics Score`) giữa nhóm vi phạm mở rộng quy mô quá sớm (`premature_scaling = 1`) và nhóm vận hành kỷ luật (`0`).
* **Thao tác kéo thả chi tiết:**  
  * **Vùng Rows:** Mở `Dim_Execution` ➔ Kéo thuộc tính **`Premature Scaling`** thả vào vùng Rows (hiển thị 2 dòng giá trị `0` và `1`).
  * **Vùng Values:** 
    * Kéo độ đo `Fact Startup Count` (Số lượng startup mỗi nhóm).
    * Mở khung Calculated Members ➔ Kéo **`[Avg PMF Score]`** (Điểm PMF bình quân).
    * Kéo **`[Avg Unit Economics Score]`** (Điểm Kinh tế đơn vị bình quân).
  * Nhấn biểu tượng dấu chấm than đỏ **`!` (Execute)** trên thanh công cụ.

#### 3.10.11.2. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** Kéo `Dim_Execution` ➔ **`premature_scaling`** vào vùng Rows.
  * **Values:** Kéo `Fact Startup Count`, `[Avg PMF Score]`, `[Avg Unit Economics Score]`.
* **Trực quan hóa (PivotChart):** Chèn **Clustered Column Chart** (Biểu đồ cột đôi) để đối chiếu trực quan sự sụt giảm nghiêm trọng của cả 2 thang điểm giữa nhóm `0` và nhóm `1`.

#### 3.10.11.3. Sử dụng ngôn ngữ MDX

```mdx
SELECT
  { 
    [Measures].[Fact Startup Count],
    [Measures].[Avg PMF Score], 
    [Measures].[Avg Unit Economics Score] 
  } ON COLUMNS,
  NON EMPTY 
    Union(
      [Dim_Execution].[Premature Scaling].[Premature Scaling].Members,
      { [Dim_Execution].[Premature Scaling].[All] }
    ) ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp MDX:**
  * **Trục cột (COLUMNS):** Gọi trực tiếp 3 độ đo đã được định nghĩa và tính toán sẵn trong Cube gồm `[Fact Startup Count]`, `[Avg PMF Score]` và `[Avg Unit Economics Score]`.
  * **Trục dòng (ROWS):** Sử dụng hàm tập hợp **`Union()`** gộp 2 nhóm chi tiết (`0` và `1`) với thành viên tổng `[All]` để đối chiếu song song với mức trung bình chuẩn mực của toàn thị trường.

#### 3.10.11.4. Nhận xét & Data Storytelling (Câu truy vấn 11)

##### 1. Phân tích Tương quan Mở rộng Quá sớm (`premature_scaling`)

* **Sự cân bằng về quy mô mẫu dữ liệu:** Tỷ lệ startup rơi vào nhóm vội vàng mở rộng quy mô (`premature_scaling = 1`) chiếm **49.81%** (23,910 / 48,000 startup), gần như tương đồng hoàn toàn với nhóm duy trì kỷ luật (`0`) chiếm **50.19%** (24,090 startup).
* **Nghịch lý chỉ số bình quân vĩ mô (Macro Aggregation Paradox):**
  * Điểm PMF trung bình (`Avg PMF Score`) ở nhóm `1` đạt **4.62 / 10**, chỉ nhỉnh hơn **0.02 điểm** so với nhóm `0` (**4.60 / 10**).
  * Điểm Kinh tế đơn vị (`Avg Unit Economics Score`) ở nhóm `1` đạt **5.17 / 10**, chênh lệch không đáng kể **0.01 điểm** so với nhóm `0` (**5.16 / 10**).
* **Bản chất của phép gom nhóm mức cao (High-level Aggregation):** Kết quả bình quân toàn thị trường cho thấy hành vi mở rộng quy mô quá sớm (`premature_scaling`) nếu đứng độc lập ở cấp độ tổng quan thì chưa bộc lộ ngay sự sụt giảm ở các điểm số kỹ thuật chung. Rủi ro của hành vi này chỉ thực sự bùng nổ trở thành "thảm họa giải thể" khi bị tác động đồng thời bởi các yếu tố tài chính nguy hiểm như **Runway cạn kiệt (< 12 tháng)** hay **Burn Rate tăng vọt** (như đã bóc tách ở Câu truy vấn 3 và Câu truy vấn 10).

##### 2. Bảng Tóm tắt Chỉ số Quản trị So sánh Nhóm Vận hành

| Trạng thái Mở rộng (`premature_scaling`) | Số lượng Startup | Tỷ lệ % | PMF TB (`Avg PMF Score`) | Unit Economics TB (`Avg Unit Economics Score`) | Đánh giá Tác động Quản trị |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`0` (Kỷ luật / Chuẩn bị kỹ)** | **24,090** | **50.19%** | **4.60 / 10** | **5.16 / 10** | 🟢 **Cơ sở vận hành:** Duy trì tiến trình kiểm chứng sản phẩm chuẩn mực. |
| **`1` (Mở rộng quá sớm)** | **23,910** | **49.81%** | **4.62 / 10** | **5.17 / 10** | 🔴 **Rủi ro tiềm ẩn:** Bị che khuất khi gom nhóm vĩ mô, cần Cắt lát (Slice) thêm. |
| **Toàn thị trường (Grand Total)** | **48,000** | **100.0%** | **4.61 / 10** | **5.16 / 10** | ⚖️ **Mặt bằng chung toàn hệ thống** |

##### 3. Ý nghĩa Nghiệp vụ & Khuyến nghị Quản trị (Executive Insights)

* **Góc nhìn phân tích OLAP:** Hiện tượng các chỉ số trung bình toàn thị trường không có sự chênh lệch rõ rệt là minh chứng điển hình cho hiện tượng che khuất dữ liệu khi Roll-up ở mức quá cao (tương tự Simpson's Paradox). Điều này khẳng định tầm quan trọng vượt trội của các thao tác **Cắt lát (Slice)** và **Nối ma trận (Crossjoin)** để đào sâu vào các điều kiện kết hợp đa chiều (như `premature_scaling = 1` AND `runway_months < 12`).
* **Đối với Founder:** Không nên ngộ nhận rằng việc mở rộng quy mô sớm (`premature_scaling = 1`) vẫn duy trì được điểm PMF tương đương là an toàn. Việc tăng chi phí vận hành khi chưa vững PMF sẽ rút ngắn Runway nhanh chóng, dẫn tới nguy cơ sụp đổ dòng tiền ròng.
* **Đối với Quỹ đầu tư (VCs):** Khi đánh giá rủi ro `premature_scaling`, không nên chỉ xem xét điểm PMF hay Unit Economics đơn lẻ, mà phải đánh giá trong mối tương quan với tốc độ đốt tiền (`monthly_burn_rate`) và dự phòng tiền mặt (`runway_months`).

---

### 3.10.12. Câu truy vấn 12: Phân tích Chu kỳ Tăng trưởng Vốn Huy động Lũy kế từ Đầu Năm (YTD Total Raised) qua Các Mốc Thành lập

#### 3.10.12.1. Sử dụng Cube Browser

* **Mục tiêu:** Đo lường dòng vốn tài trợ huy động dồn tích lũy tăng trưởng (`YTD Total Raised`) qua từng chu kỳ năm thành lập (2008–2021).
* **Thao tác kéo thả chi tiết:**  
  * **Vùng Rows:** Mở `Dim_Time` ➔ Kéo thuộc tính **`Founding Year`** thả vào vùng Rows.
  * **Vùng Values:** 
    * Kéo độ đo `Total Raised Usd` (Tổng vốn huy động riêng trong năm đó).
    * Mở khung Calculated Members ➔ Kéo **`[YTD Total Raised]`** (Tổng vốn lũy kế dồn tích từ đầu chu kỳ).
  * Nhấn biểu tượng dấu chấm than đỏ **`!` (Execute)** trên thanh công cụ.

#### 3.10.12.2. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** Kéo `Dim_Time` ➔ **`founding_year`** vào vùng Rows.
  * **Values:** Kéo `Total Raised Usd` và `[YTD Total Raised]`.
* **Trực quan hóa (PivotChart):** Chèn **Area Chart (Biểu đồ miền)** hoặc **Combo Chart** (Cột `Total Raised Usd` biểu thị vốn từng năm, Đường `YTD Total Raised` trên trục phụ biểu thị dòng vốn dồn tích).

#### 3.10.12.3. Sử dụng ngôn ngữ MDX

```mdx
SELECT
  { 
    [Measures].[Total Raised Usd], 
    [Measures].[YTD Total Raised] 
  } ON COLUMNS,
  NON EMPTY 
    LastPeriods(10, [Dim_Time].[Founding Year].[Founding Year].[2021]) ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp MDX:**
  * **Trục cột (COLUMNS):** Khai thác độ đo `[Total Raised Usd]` và độ đo dồn tích `[YTD Total Raised]` đã được tính toán sẵn trong khối Cube theo cơ chế cộng dồn lũy kế thời gian `Sum(Head(..., Rank(...)), ...)`.
  * **Trục dòng (ROWS):** Ứng dụng hàm chuỗi thời gian **`LastPeriods(10, ...)`** để trích xuất liên tục 10 chu kỳ năm thành lập gần nhất tính đến năm 2021, tập trung phân tích giai đoạn thị trường bùng nổ.

#### 3.10.12.4. Nhận xét & Data Storytelling (Câu truy vấn 12)

##### 1. Phân tích Dòng vốn Lũy kế qua Các Mốc Thành lập (YTD Total Raised)
* **Dòng vốn bổ sung hàng năm duy trì ổn định cao:**
  * Lượng vốn huy động mới hàng năm (`Total Raised Usd`) duy trì biên độ dao động hẹp quanh ngưỡng **$5.16B – $5.89B/năm** (trung bình toàn chu kỳ đạt **~$5.51B/năm**).
  * Hai năm ghi nhận đỉnh điểm bơm vốn mạnh nhất của toàn hệ sinh thái là năm **2015** (**$5.89 tỷ USD**) và năm **2017** (**$5.81 tỷ USD**), trùng với làn sóng bùng nổ của các mô hình kinh tế nền tảng và điện toán đám mây.
* **Quỹ đạo tăng trưởng tuyến tính của Dòng vốn Lũy kế (`YTD Total Raised`):**
  * **Giai đoạn khởi động (Mốc 2010):** Sau 3 năm đầu, vốn lũy kế cán mốc **$16.00 tỷ USD** (chiếm **20.73%** tổng vốn toàn thị trường).
  * **Cột mốc giữa chu kỳ (Mốc 2015):** Vốn dồn tích đạt **$43.69 tỷ USD**, chính thức vượt mốc **56.62%** dung lượng thị trường.
  * **Hoàn thành chu kỳ (Mốc 2021):** Quy mô vốn huy động lũy kế đạt ngưỡng tối đa **$77.16 tỷ USD**.
* **Tính liên tục của thị trường đầu tư mạo hiểm:**
  * Đường cong vốn dồn tích tăng trưởng đều đặn không có hiện tượng đứt gãy, khẳng định nguồn cung vốn mạo hiểm (VC Dry Powder) luôn được tái bơm vào thị trường bất chấp các biến động chu kỳ kinh tế vĩ mô.

##### 2. Bảng Tóm tắt Cột mốc Tăng trưởng Dòng vốn Lũy kế (YTD Milestones)

| Giai đoạn Thành lập | Vốn Huy động Hàng năm (USD) | Vốn Tích lũy Dồn (`YTD Total Raised`) | Tỷ trọng % / Tổng Thị trường | Đánh giá Tiến trình Tích lũy Vốn |
| :--- | :---: | :---: | :---: | :--- |
| **2008 – 2010 (Khởi động)** | $5.25B – $5.44B | **$15.99B** | **20.73%** | 🟢 **Nền tảng khởi tạo:** Hình thành khung quy mô vốn ban đầu của hệ sinh thái. |
| **2011 – 2015 (Tăng tốc)** | $5.16B – **$5.89B** | **$43.69B** | **56.62%** | 🚀 **Bứt phá giai đoạn giữa:** Vượt ngưỡng 50% tổng dung lượng vốn thị trường. |
| **2016 – 2021 (Trưởng thành)** | $5.37B – $5.81B | **$77.16B** | **100.00%** | 🏆 **Quy mô hoàn chỉnh:** Cán đích tổng giá trị đầu tư $77.16B toàn thị trường. |

##### 3. Khuyến nghị Thực tiễn & Ý nghĩa Quản trị (Executive Insights)
* **Về kỹ thuật OLAP:** Việc cấu hình Calculated Member tích lũy thời gian **`[YTD Total Raised]`** (kết hợp `Sum(Head(..., Rank(...)), ...)`) giúp khối Cube tự động cộng dồn theo dòng thời gian động mà không cần thực hiện các phép Self-join hay Sub-query nặng nề như trong SQL quan hệ.
* **Cho Quỹ đầu tư (VCs):** Tốc độ bơm vốn ổn định (~$5.5B/năm) chứng minh thanh khoản thị trường luôn dồi dào; các quỹ có thể chủ động triển khai kế hoạch giải ngân dài hạn theo chu kỳ 5–10 năm.
* **Cho Founder:** Cơ hội tiếp cận dòng vốn thị trường giữa các năm là tương đối đồng đều (~$5.5B/năm). Thành bại của doanh nghiệp phụ thuộc chủ yếu vào năng lực thực thi nội tại (đạt chuẩn PMF và kiểm soát Burn Rate), thay vì phụ thuộc vào việc cố gắng "canh thời điểm" gia nhập thị trường.

---

### 3.10.13. Câu truy vấn 13: Trích xuất Hai Cực Đoan Chu kỳ Gia nhập Thị trường: Top 3 Năm Bùng nổ vs. Bottom 3 Năm Suy giảm (TOPCOUNT, BOTTOMCOUNT & UNION)

#### 3.10.13.1. Sử dụng Cube Browser

* **Mục tiêu:** Bóc tách và so sánh trực diện hai thái cực của làn sóng khởi nghiệp: 3 chu kỳ năm có tốc độ tăng trưởng gia nhập thị trường nóng nhất (Bùng nổ) và 3 chu kỳ năm có tốc độ suy giảm sâu nhất (Tự thanh lọc/Hạ nhiệt).
* **Thao tác kéo thả chi tiết:**  
  * **Vùng Rows:** Mở `Dim_Time` ➔ Kéo thuộc tính **`Founding Year`** thả vào vùng Rows.
  * **Vùng Values:** 
    * Kéo độ đo đếm `Fact Startup Count` (Số lượng startup gia nhập năm hiện hành).
    * Mở khung Calculated Members ➔ Kéo **`[Prev Year Startups]`** (Số lượng startup năm liền trước).
    * Kéo tiếp Calculated Member **`[YoY Growth %]`** (Tốc độ tăng trưởng cùng kỳ %).
  * Nhấn biểu tượng dấu chấm than đỏ **`!` (Execute)** trên thanh công cụ để tải bảng đối soát. Các cột mốc cực trị nổi bật nhất toàn bảng sẽ tương ứng với các năm 2015, 2011, 2019 (tăng mạnh nhất) và 2016, 2018, 2012 (giảm sâu nhất).

#### 3.10.13.2. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** Kéo `Dim_Time` ➔ **`founding_year`** vào vùng Rows.
  * **Values:** Kéo `Fact Startup Count`, `[Prev Year Startups]`, và `[YoY Growth %]`.
* **Thao tác trích xuất 6 năm cực trị trên Excel (2 cách linh hoạt):**
  * *Cách 1 (Thao tác Pivot chuẩn)*: Nhấp chuột phải vào cột `YoY Growth %` ➔ chọn **Sort** ➔ **Sort Largest to Smallest**. Sau đó nhấp vào nút lọc tại tiêu đề dòng `founding_year`, tích chọn 6 năm cực trị gồm 3 năm dương cao nhất (**2015**, **2011**, **2019**) và 3 năm âm sâu nhất (**2012**, **2018**, **2016**).
  * *Cách 2 (Sử dụng MDX Named Set trực tiếp trong Excel - Chuyên sâu)*: Vào thẻ **PivotTable Analyze** trên Ribbon ➔ Chọn mục **Fields, Items, & Sets** ➔ **Create Set Using MDX...** ➔ Đặt tên Set là `[Top3_Bottom3_Years]` và dán biểu thức:
    ```mdx
    Union(
      TopCount([Dim_Time].[founding_year].[founding_year].Members, 3, [Measures].[YoY Growth %]),
      BottomCount([Dim_Time].[founding_year].[founding_year].Members, 3, [Measures].[YoY Growth %])
    )
    ```
    ➔ Kéo Set vừa tạo vào vùng Rows để bảng chỉ hiển thị đúng 6 năm cực trị.
* **Trực quan hóa (PivotChart):** 
  * Chèn biểu đồ kết hợp **Combo Chart**:
    * Cột cụm (**Clustered Column**): Biểu diễn `Fact Startup Count` và `Prev Year Startups` để so sánh đối chiếu quy mô doanh nghiệp gia nhập giữa hai năm.
    * Đường biểu diễn (**Line on Secondary Axis**): Biểu diễn `YoY Growth %` trên trục phụ (Secondary Axis) hiển thị rõ biên độ tăng trưởng bùng nổ (vùng dương) và hạ nhiệt (vùng âm).
  * **Tên biểu đồ khuyến nghị:** *"Biến động Hai Thái cực Tăng trưởng và Điều chỉnh của Làn sóng Gia nhập Khởi nghiệp"*

#### 3.10.13.3. Sử dụng ngôn ngữ MDX

```mdx
SELECT
  { 
    [Measures].[Fact Startup Count], 
    [Measures].[Prev Year Startups],
    [Measures].[YoY Growth %] 
  } ON COLUMNS,
  NON EMPTY 
    Union(
      TopCount([Dim_Time].[Founding Year].[Founding Year].Members, 3, [Measures].[YoY Growth %]),
      BottomCount([Dim_Time].[Founding Year].[Founding Year].Members, 3, [Measures].[YoY Growth %])
    ) ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp MDX:**
  * **Độ đo tính toán thời gian `[Prev Year Startups]` & `[YoY Growth %]`:** Khai thác độ đo tính toán được định nghĩa sẵn trong kịch bản Cube (sử dụng hàm `ParallelPeriod([Dim_Time].[Time Hierarchy].[Founding Year], 1, ...)` để tự động lùi 1 chu kỳ thời gian).
  * **Hàm `TopCount(..., 3, [Measures].[YoY Growth %])`**: Tự động trích xuất 3 chu kỳ năm thành lập có tốc độ tăng trưởng cùng kỳ cao nhất toàn bộ giai đoạn khảo sát.
  * **Hàm `BottomCount(..., 3, [Measures].[YoY Growth %])`**: Tự động trích xuất 3 chu kỳ năm thành lập có tốc độ sụt giảm số lượng gia nhập sâu nhất. Do năm 2008 không có dữ liệu năm trước ($N-1$) nên giá trị tăng trưởng là `NULL`, hàm `BottomCount` và `TopCount` một cách hoàn toàn tự nhiên sẽ bỏ qua giá trị này mà không cần dùng đến các hàm loại trừ nhân tạo.
  * **Hàm `Union(...)`**: Hợp nhất hai tập con cực đoan lại thành một tập hợp duy nhất gồm 6 dòng trên trục Rows, giúp cô đọng báo cáo vào đúng các bước ngoặt chu kỳ của thị trường.

#### 3.10.13.4. Nhận xét & Data Storytelling (Câu truy vấn 13)

##### 1. Phân tích Phân phối Cực đoan Gia nhập Thị trường (Top 3 Bùng nổ vs. Bottom 3 Suy giảm)

* **Hiệu ứng Tự điều chỉnh sau Đỉnh tăng trưởng (Post-Peak Correction Effect):**
  * **Đỉnh bùng nổ 2015 ➔ Đáy sụt giảm 2016:** Năm **2015** dẫn đầu toàn chu kỳ với mức tăng trưởng gia nhập đạt đỉnh **+4.60%** (**3,594 startup**). Ngay năm tiếp theo (**2016**), thị trường lập tức hạ nhiệt với mức sụt giảm sâu nhất toàn hệ thống **-3.20%** (**3,479 startup**).
  * **Cặp sóng 2011 ➔ 2012:** Quy luật tương tự tái diễn ở giai đoạn trước: Năm **2011** bùng nổ phục hồi công nghệ (**+3.43%** / 3,498 startup), ngay sau đó năm **2012** chững nhịp tự thanh lọc (**-2.89%** / 3,397 startup).
  * *Kết luận quy luật:* Thị trường khởi nghiệp có cơ chế tự cân bằng mang tính chu kỳ; các giai đoạn tăng trưởng nóng luôn được kế tiếp bởi pha hạ nhiệt sàng lọc tự nhiên nhằm hấp thụ và thanh lọc nguồn lực.
* **Biên độ Dao động & Dung lượng Nhóm Cực đoan:**
  * **Khoảng cách biến động:** Chênh lệch tốc độ tăng trưởng giữa đỉnh cao nhất (2015: **+4.60%**) và đáy sâu nhất (2016: **-3.20%**) đạt **7.80%**.
  * **Dung lượng đại diện:** Tổng số lượng doanh nghiệp thành lập trong 6 năm cực đoan đạt **20,726 startup**, chiếm tới **43.18%** tổng quy mô toàn thị trường (48,000 startup), chứng minh đây là các cột mốc chi phối phần lớn động lực biến thiên của toàn hệ sinh thái.

##### 2. Bảng Tóm tắt Chỉ số Hai Cực Đoan Chu kỳ (Top 3 vs. Bottom 3)

| Phân nhóm Cực đoan | Năm Thành lập | Số Startup Hiện tại | Số Startup Năm Trước | Tốc độ YoY (%) | Đánh giá Trạng thái & Động lực Chu kỳ |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Top 1 Bùng nổ** | **2015** | **3,594** | 3,436 | **+4.60%** | 🚀 **Đỉnh bùng nổ:** Làn sóng khởi nghiệp toàn cầu đạt đỉnh hưng phấn. |
| **Top 2 Bùng nổ** | **2011** | **3,498** | 3,382 | **+3.43%** | 🟢 **Tăng tốc công nghệ:** Phục hồi mạnh mẽ nhờ làn sóng Mobile App & Cloud. |
| **Top 3 Bùng nổ** | **2019** | **3,422** | 3,336 | **+2.58%** | 🟢 **Bứt phá tiền Covid:** Tăng tốc chuyển đổi số doanh nghiệp. |
| **Đáy 3 Điều chỉnh** | **2012** | **3,397** | 3,498 | **-2.89%** | 🟡 **Chững nhịp kỹ thuật:** Tái cơ cấu nguồn lực sau làn sóng tăng nóng 2011. |
| **Đáy 2 Điều chỉnh** | **2018** | **3,336** | 3,445 | **-3.16%** | 🟠 **Đáy quy mô:** Tỷ lệ thành lập chạm đáy, quỹ đầu tư siết chặt kỷ luật vốn. |
| **Đáy 1 Điều chỉnh** | **2016** | **3,479** | 3,594 | **-3.20%** | 🔴 **Đáy suy giảm:** Cú sốc điều chỉnh mạnh nhất sau đỉnh sốc của năm 2015. |
| **Tổng Nhóm Cực Đoan** | **6 Chu kỳ** | **20,726** | **—** | **-3.20% ➔ +4.60%** | 🏆 **Chiếm 43.18% tổng quy mô toàn hệ sinh thái (48,000 startup)** |

##### 3. Ý nghĩa Nghiệp vụ & Khuyến nghị Quản trị (Executive Insights)

* **Góc nhìn Phân tích Kỹ thuật OLAP:**  
  Việc lồng ghép linh hoạt bộ đôi hàm **`TopCount()`** và **`BottomCount()`** qua phép hợp **`Union()`** trên trục phân cấp `Dim_Time.founding_year` giúp OLAP Engine trực tiếp cô lập và đối chiếu hai thái cực đối lập, triệt tiêu các vùng dữ liệu trung tính để tạo nên báo cáo quản trị cấp cao (**Executive Briefing**) cực kỳ cô đọng.
* **Đối với Quỹ đầu tư Mạo hiểm (VCs):**  
  Các startup ra đời trong các năm thị trường điều chỉnh sâu (**2016, 2018**) thường sở hữu tính kỷ luật tài chính cao và khả năng sống sót bền bỉ hơn do được thử thách ngay từ giai đoạn "mùa đông gọi vốn". VCs nên chủ động giải ngân định giá hợp lý vào các năm này thay vì tranh mua ở các năm bùng nổ phong trào.
* **Đối với Ban Sáng lập (Founders):**  
  Cần kiểm soát tâm lý FOMO (*Fear of Missing Out*) ở những năm đỉnh sóng (`+4.60%` như 2015) vì nguy cơ thị trường hạ nhiệt ngay năm sau (**2016**) sẽ bóp nghẹt Runway nếu sản phẩm chưa đạt chuẩn Product-Market Fit. Ngược lại, khởi nghiệp trong năm điều chỉnh sẽ giúp tối ưu hóa chi phí tuyển dụng nhân sự và giảm nhiệt cạnh tranh thị phần.

---

### 3.10.14. Câu truy vấn 14: Phân tích Chiều sâu Vòng đời Sinh tồn qua Thao tác Khoan xuống (DrilldownLevel) theo Thứ bậc Thời gian

#### 3.10.14.1. Sử dụng Cube Browser

* **Mục tiêu:** Phân tích chi tiết vòng đời hoạt động của các thế hệ startup bằng cách thực hiện thao tác **Drill-down (Khoan xuống)** từ năm thành lập (`Founding Year`) xuống chi tiết từng năm thoái vốn/giải thể (`Outcome Year`) để theo dõi tốc độ thoái vốn và dòng vốn giải ngân tích lũy.
* **Thao tác kéo thả chi tiết:**  
  * **Vùng Rows:** Mở `Dim_Time` ➔ Kéo cây phân cấp **`Time Hierarchy`** thả vào vùng Rows (mặc định hiển thị danh sách các năm thành lập `Founding Year`).
  * **Thực hiện thao tác Drill-down:** Nhấp chuột vào biểu tượng dấu cộng **`+`** (Expand) trước các năm thành lập (ví dụ năm 2012, 2013, 2014) để mở rộng các năm kết quả (`Outcome Year`) tương ứng bên dưới.
  * **Vùng Values:** 
    * Kéo độ đo đếm `Fact Startup Count` (Số lượng startup).
    * Kéo độ đo tổng vốn `Total Raised Usd` (Tổng vốn đầu tư đã huy động).
    * Mở khung Calculated Members ➔ Kéo **`[Avg Years To Outcome]`** (Vòng đời hoạt động trung bình).
  * Nhấn biểu tượng dấu chấm than đỏ **`!` (Execute)** trên thanh công cụ.

#### 3.10.14.2. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** Kéo `Dim_Time` ➔ cây phân cấp **`Time Hierarchy`** vào vùng Rows.
  * **Thao tác tương tác:** Nhấp đúp chuột vào một năm thành lập bất kỳ (hoặc nhấp chuột phải ➔ chọn **Expand/Collapse** ➔ **Expand to Next Level**) để bung chi tiết các `Outcome Year`.
  * **Values:** Kéo `Fact Startup Count`, `Total Raised Usd`, và `[Avg Years To Outcome]`.
* **Trực quan hóa (PivotChart):** Chèn biểu đồ **Sunburst Chart** hoặc **Stacked Bar Chart** để minh họa trực quan sự phân rã của từng thế hệ startup theo các năm kết thúc hoạt động.

#### 3.10.14.3. Sử dụng ngôn ngữ MDX

```mdx
SELECT
  { 
    [Measures].[Fact Startup Count],
    [Measures].[Total Raised Usd],
    [Measures].[Avg Years To Outcome]
  } ON COLUMNS,
  NON EMPTY 
    DrilldownLevel(
      [Dim_Time].[Time Hierarchy].[Founding Year].Members
    ) ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp MDX:**
  * **Hàm `DrilldownLevel()`**: Đây là hàm thao tác OLAP kinh điển, tự động nhận diện cây phân cấp người dùng `[Dim_Time].[Time Hierarchy]` và bung mở toàn bộ các thành viên thuộc cấp con trực tiếp (`Outcome Year`) ngay bên dưới từng thành viên cấp cha (`Founding Year`).
  * **Cụm từ khóa `NON EMPTY`**: Tự động triệt tiêu các tổ hợp năm thành lập - năm kết quả không có dữ liệu phát sinh (ví dụ startup không thể thoái vốn trước năm thành lập), giữ cho bảng báo cáo luôn cô đọng và chuẩn xác.

#### 3.10.14.4. Nhận xét & Data Storytelling (Câu truy vấn 14)

##### 1. Phân tích Chiều sâu Vòng đời Sinh tồn (DrilldownLevel Analysis)

* **Sự ổn định đáng kinh ngạc của Vòng đời Sinh tồn (~5.3 – 5.6 năm):**
  * Bất chấp năm thành lập trải dài suốt 14 năm (2008–2021), thời gian hoạt động trung bình cho tới khi ghi nhận kết quả chung cuộc (`Avg Years To Outcome`) duy trì cực kỳ đồng đều quanh ngưỡng **5.3 đến 5.6 năm** (mặt bằng chung toàn thị trường đạt **~5.45 năm**).
  * Chu kỳ thực chứng này khẳng định **"Ngưỡng sinh tồn 5 năm" (5-Year Milestone)** khắc nghiệt của giới khởi nghiệp: Đại đa số các startup sẽ đi đến điểm quyết định kết cục (hoàn tất thương vụ M&A/IPO hoặc tuyên bố phá sản giải thể) trong vòng **~5.4 năm** kể từ ngày cấp phép thành lập.
* **Quy mô Thế hệ (Cohort) và Dòng vốn Giải ngân Tích lũy:**
  * Mỗi thế hệ startup có quy mô gia nhập ổn định trong biên độ hẹp từ **3,336 đến 3,594 doanh nghiệp**, thu hút nguồn vốn mạo hiểm từ **$5.16 tỷ đến $5.89 tỷ USD/thế hệ**.
  * **Thế hệ đỉnh cao 2015:** Dẫn đầu toàn thị trường cả về quy mô lẫn dòng vốn với **3,594 startup**, huy động **$5.89 tỷ USD**, duy trì vòng đời trung bình **5.5 năm**.
  * **Thế hệ đào thải nhanh 2017:** Ghi nhận vòng đời trung bình ngắn nhất chu kỳ với **5.3 năm** (3,445 startup, huy động $5.81 tỷ USD), phản ánh mức độ cạnh tranh gay gắt khiến điểm rơi kết quả diễn ra sớm hơn.
* **Bản chất Kỹ thuật của Thao tác `DrilldownLevel`:** 
  * Kỹ thuật khoan sâu phân cấp cho phép điều hướng linh hoạt dọc theo cây thứ bậc `[Dim_Time].[Time Hierarchy]`, mở rộng tức thời từ nút cha (`Founding Year`) xuống các nút con (`Outcome Year`) để kiểm chứng động thái thoái vốn theo từng mốc thời gian thực tế mà không cần viết các câu lệnh truy vấn phức tạp.

##### 2. Bảng Tóm tắt Chỉ số Vòng đời Hoạt động theo Thế hệ (Cohort Lifecycle Summary)

| Thế hệ Thành lập (`founding_year`) | Quy mô Startup | Vốn Huy động Lũy kế | Vòng đời TB (`Avg Years To Outcome`) | Đánh giá Tiến trình Sinh tồn Thế hệ |
| :--- | :---: | :---: | :---: | :--- |
| **2008 – 2011 (Khởi tạo & Định hình)** | 3,332 – 3,498 | $5.25B – $5.68B | **5.4 – 5.5 năm** | 🟢 **Ổn định ban đầu:** Hình thành chu kỳ sinh tồn chuẩn mực 5.4 năm. |
| **2012 – 2015 (Mở rộng & Đỉnh cao)** | 3,397 – **3,594** | $5.16B – **$5.89B** | **5.4 – 5.5 năm** | 🚀 **Quy mô bùng nổ:** Thế hệ 2015 hút $5.89B vốn, về đích sau 5.5 năm. |
| **2016 – 2018 (Thanh lọc & Tái cấu trúc)** | 3,336 – 3,479 | $5.37B – $5.81B | **5.3 – 5.5 năm** | 🔴 **Sàng lọc nhanh:** Thế hệ 2017 rút ngắn vòng đời còn 5.3 năm. |
| **2019 – 2021 (Phục hồi Bền vững)** | 3,422 – 3,482 | $5.54B – $5.63B | **5.4 – 5.5 năm** | 🟢 **Trưởng thành:** Duy trì kỷ luật vận hành ổn định mốc 5.4 năm. |
| **Mặt bằng Toàn Thị trường** | **48,000 Startup** | **$77.16B USD** | **~5.45 năm** | 🏆 **Chuẩn mực chu kỳ sinh tồn toàn hệ sinh thái** |

##### 3. Ý nghĩa Nghiệp vụ & Khuyến nghị Quản trị (Executive Insights)

* **Góc nhìn Phân tích Kỹ thuật OLAP:**  
  Hàm **`DrilldownLevel()`** trên Cây phân cấp Thời gian (`Time Hierarchy`) giúp OLAP Engine chuyển đổi mượt mà từ góc nhìn vĩ mô (tổng quan từng thế hệ) sang góc nhìn vi mô (từng năm thoái vốn cụ thể), tối ưu hóa tài nguyên tính toán trong bộ nhớ RAM mà không làm đứt gãy ngữ cảnh đa chiều.
* **Đối với Ban Sáng lập (Founders):**  
  Cần lập kế hoạch quản trị tài chính và lộ trình phát triển sản phẩm chuẩn bị cho **"Cuộc đua marathon 5 năm"**. Đây là mốc bản lề quyết định startup đạt điểm bứt phá thoái vốn (M&A/IPO) hay đối mặt với nguy cơ cạn kiệt dòng tiền giải thể. Việc chuẩn bị dự phòng tiền mặt dưới 2 năm mà không có chiến lược gọi vốn nối tiếp sẽ đẩy doanh nghiệp vào bẫy đứt gãy thanh khoản.
* **Đối với Quỹ Đầu tư Mạo hiểm (VCs):**  
  Với chu kỳ thoái vốn trung vị đạt **5.4 năm**, VCs cần thiết kế thời hạn quỹ (**Fund Life**) tối thiểu từ **8 đến 10 năm** với mốc kiểm toán hiệu quả danh mục trọng yếu rơi vào **năm thứ 5** sau khi giải ngân vòng Seed/Series A. Việc thoái vốn trước mốc 5 năm thường có nguy cơ "bán non" tiềm năng doanh nghiệp, trong khi giữ vốn quá 7 năm sẽ chịu áp lực suy giảm tỷ suất hoàn vốn nội bộ (IRR).

---

### 3.10.15. Câu truy vấn 15: Định vị Top 5 Lĩnh vực Kinh doanh Đốt tiền Khốc liệt nhất trong Vùng Cảnh báo Đỏ Dòng tiền (HEAD, ORDER & FILTER)

#### 3.10.15.1. Sử dụng Cube Browser

* **Mục tiêu:** Định vị chính xác **Top 5 Lĩnh vực kinh doanh (`Industry`)** có tốc độ "đốt tiền" bình quân hàng tháng (`Avg Monthly Burn Rate`) khốc liệt nhất trong số các ngành có mức dự phòng an toàn dòng tiền chạm ngưỡng báo động đỏ (`Avg Runway Months < 19` tháng).
* **Thao tác kéo thả chi tiết:**  
  * **Vùng Rows:** Mở `Dim_Industry` ➔ Kéo thuộc tính **`Industry`** thả vào vùng Rows.
  * **Bộ lọc điều kiện tài chính:** Thiết lập điều kiện lọc giá trị trên trường `Industry`: `[Avg Runway Months] < 19`.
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
* **Trực quan hóa (PivotChart):** Chèn biểu đồ **Combo Chart (Clustered Column - Line on Secondary Axis)**:
  * Cột (Primary Axis): `Avg Monthly Burn Rate` biểu thị tốc độ đốt tiền khốc liệt.
  * Đường (Secondary Axis): `Avg Runway Months` vạch rõ ngưỡng chịu đựng dòng tiền (Threshold Line).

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

* **Diễn giải cú pháp MDX:**
  * **Khối khai báo `WITH SET [HighBurnIndustries]`**: Xây dựng tập hợp tính toán động lồng ghép 3 cấp độ hàm OLAP:
    1. **Hàm `FILTER(...)`**: Cách ly toàn bộ các ngành rơi vào vùng rủi ro thanh khoản nhạy cảm: `[Measures].[Avg Runway Months] < 19`.
    2. **Hàm `ORDER(..., BDESC)`**: Sắp xếp giảm dần toàn cục theo tốc độ tiêu hao tiền mặt trung bình `[Measures].[Avg Monthly Burn Rate]`. Cờ `BDESC` phá vỡ thứ bậc tự nhiên, đảm bảo xếp hạng tuyệt đối.
    3. **Hàm `HEAD(..., 5)`**: Cắt lấy chính xác 5 ngành đứng đầu danh sách chi tiêu khốc liệt nhất.
  * **Trục cột (COLUMNS) & Dòng (ROWS)**: Đặt bộ tứ chỉ số quản trị rủi ro dòng tiền trực tiếp lên tập hợp 5 ngành vừa lọc được.

#### 3.10.15.4. Nhận xét & Data Storytelling (Câu truy vấn 15)

##### 1. Phân tích Top 5 Ngành Đốt tiền Khốc liệt nhất (Filter & TopCount Analysis)

* **Marketplace dẫn đầu về tốc độ tiêu tốn tiền mặt:**
  * Ngành **`marketplace`** đứng vị trí số 1 toàn hệ sinh thái với mức đốt tiền đạt **$104,841/tháng/startup** (4,249 doanh nghiệp, tổng vốn gọi đạt **$7.16 tỷ USD**). Áp lực tiêu tốn vốn khổng lồ bắt nguồn từ việc trợ giá sàn hai đầu (*Subsidies*), chi phí tiếp thị thu hút người dùng (*CAC*) và cuộc chiến giằng co thị phần khốc liệt.
* **Mặt bằng Top 5 "Sát thủ đốt tiền" (Vượt ngưỡng $99K/tháng):**
  * Theo sau lần lượt là **`healthtech`** (**$102,689/tháng**), **`food_bev`** (**$100,521/tháng**), **`tech_saas`** (**$100,016/tháng**) và **`hardware`** (**$99,256/tháng**).
  * Mức chi tiêu dòng tiền trung bình của cả nhóm Top 5 đạt **$101,360/tháng**, cao hơn hẳn mặt bằng chung toàn thị trường.
* **Rủi ro tập trung dòng tiền ở quy mô lớn:**
  * Top 5 ngành này quy tụ tới **22,648 startup** (chiếm **47.18%** quy mô) và hút tới **$36.91 tỷ USD** (chiếm **47.83%** tổng vốn đầu tư toàn hệ thống).
  * Dự phòng dòng tiền trung bình duy trì sát ngưỡng cảnh báo **18.8 – 19.0 tháng** (trung bình nhóm là **18.9 tháng**). Việc chi tiêu trên $100K/tháng khi Runway dưới 19 tháng đặt nhóm doanh nghiệp này trước nguy cơ đứt gãy thanh khoản (*Refinancing Risk*) nếu thị trường tài chính bước vào "mùa đông gọi vốn" (VC Due Diligence thường kéo dài từ 6–9 tháng).
* **Quy mô vượt trội của Tech SaaS:**
  * Dù xếp thứ 4 về tốc độ đốt tiền trung bình ($100K/tháng), **`tech_saas`** sở hữu quy mô áp đảo với **7,709 startup** và lượng vốn huy động kỷ lục **$12.50 tỷ USD**, chiếm hơn **1/3 tổng vốn của toàn bộ Top 5**.

##### 2. Bảng Tóm tắt Chỉ số Top 5 Lĩnh vực Chi tiêu Dòng tiền Cao nhất

| Hạng | Lĩnh vực Kinh doanh (`industry`) | Số lượng Startup | Tổng Vốn Gọi (USD) | Burn Rate TB ($/tháng) | Runway TB (Tháng) | Đánh giá Sức khỏe Tài chính & Rủi ro |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **1** | **`marketplace`** | 4,249 | $7.16B | **$104,841** | **19.0** | 🔴 **Đốt tiền cao nhất:** Trợ giá sàn và cạnh tranh thị phần gay gắt. |
| **2** | **`healthtech`** | 3,817 | $6.19B | **$102,689** | **18.8** | 🔴 **Thâm dụng vốn R&D:** Chi phí thử nghiệm lâm sàng và pháp lý cao. |
| **3** | **`food_bev`** | 3,922 | $6.20B | **$100,521** | **18.8** | 🟠 **Thâm dụng vận hành:** Chi phí chuỗi cung ứng và Marketing lớn. |
| **4** | **`tech_saas`** | **7,709** | **$12.50B** | **$100,016** | **18.8** | 🟠 **Quy mô lớn nhất:** Chi phí Sales/Marketing mở rộng ARR nhanh. |
| **5** | **`hardware`** | 2,951 | $4.86B | **$99,256** | **18.9** | 🟡 **Chi phí phần cứng:** Đốt tiền tạo mẫu thử (*Prototyping*) và tồn kho. |
| **—** | **Mặt bằng Top 5 (Grand Total)** | **22,648** | **$36.91B** | **$101,360** | **18.9** | 🏆 **Nhóm rủi ro dòng tiền trọng điểm (Gần 50% vốn toàn thị trường)** |

##### 3. Ý nghĩa Nghiệp vụ & Khuyến nghị Quản trị (Executive Insights)

* **Góc nhìn Phân tích Kỹ thuật OLAP:**  
  Việc kết hợp hàm **`FILTER()`** (sàng lọc điều kiện `Avg Runway Months < 19`) với bộ đôi **`HEAD()`** và **`ORDER(..., BDESC)`** giúp OLAP Engine khoanh vùng chính xác 5 "điểm nóng" tiêu tốn dòng tiền, hỗ trợ nhà quản trị chẩn đoán sớm nguy cơ mất khả năng thanh toán mà không bị che khuất bởi các ngành chi tiêu thấp.
* **Đối với Quỹ Đầu tư Mạo hiểm (VCs):**  
  Top 5 ngành này hấp thụ gần một nửa tổng vốn đầu tư toàn thị trường nhưng có tốc độ đốt tiền rất nhanh (> $100K/tháng). VCs cần thiết lập cơ chế giám sát chỉ số Burn Multiple định kỳ và chủ động lên kế hoạch tài trợ cầu nối (*Bridge Round*) ngay khi Runway của startup chạm mốc 12 tháng.
* **Đối với Ban Sáng lập (Founders):**  
  Các startup thuộc nhóm `marketplace` và `healthtech` cần ưu tiên quản trị dòng tiền theo hướng bền vững (*Default Alive*), kiểm soát chặt chẽ chi phí thu hút khách hàng (CAC) và tránh mở rộng quy mô ồ ạt khi chưa đạt điểm hòa vốn hoặc chưa tối ưu hóa được chỉ số kinh tế đơn vị (*Unit Economics*).