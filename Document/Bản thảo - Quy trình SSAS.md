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

### 3.5.5\. Xác định Measures và Calculated Members

1. **Thiết lập hàm tổng hợp (Aggregate Function) cho Measures trong Cube Designer:**

  * `total_raised_usd`: Hàm **`SUM`**.
  * `monthly_burn_rate`, `runway_months`, `pivots`, `years_to_outcome`, `product_market_fit_score`, `unit_economics_score`, `marketing_effectiveness`, `cofounder_conflict`, `team_completeness`: Thiết lập hàm **`AVERAGE`**.
  * `failed`, `survived_5y`: Hàm **`SUM`** (dùng làm cờ đếm tính tỷ lệ).
  * `Fact Startup Count`: Hàm **`COUNT`**.
2. **Tạo các Thành viên Tính toán (Calculated Members) trong Tab Calculations:**

  * **Tỷ lệ sống sót 5 năm (`[Survival Rate 5Y %]`):**  
  ```  
  CREATE MEMBER CURRENTCUBE.[Measures].[Survival Rate 5Y %] AS  
  IIF([Measures].[Fact Startup Count] = 0, NULL,  
  [Measures].[survived_5y] / [Measures].[Fact Startup Count]),  
  FORMAT_STRING = "Percent",  
  VISIBLE = 1;  
  ```
  * **Tỷ lệ thất bại (`[Failure Rate %]`):**  
  ```  
  CREATE MEMBER CURRENTCUBE.[Measures].[Failure Rate %] AS  
  IIF([Measures].[Fact Startup Count] = 0, NULL,  
  [Measures].[failed] / [Measures].[Fact Startup Count]),  
  FORMAT_STRING = "Percent",  
  VISIBLE = 1;  
  ```
  * **Tập hợp Đặt tên Rủi ro cao (`[High Risk Startups]`):**  
  ```  
  CREATE SET CURRENTCUBE.[High Risk Startups] AS  
  Filter([Dim Execution].[execution_key].[execution_key].Members, [Measures].[runway_months] &lt; 12);  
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

#### 3.7.1\. MDX 1: Thống kê Vốn gọi và Burn Rate trung bình theo Ngành

* **Mục tiêu nghiệp vụ:** Thống kê tổng vốn huy động lũy kế và tốc độ đốt tiền bình quân mỗi tháng phân bổ theo từng ngành nghề kinh doanh.
* **Đoạn mã truy vấn MDX:**

```
SELECT
NON EMPTY { [Measures].[total_raised_usd], [Measures].[monthly_burn_rate] } ON COLUMNS,
NON EMPTY [Dim Industry].[industry].[industry].Members ON ROWS
FROM [Startup Cube]

```

* **Diễn giải cú pháp:** Mệnh đề `NON EMPTY` loại bỏ triệt tiêu hoàn toàn các ô dữ liệu rỗng (null/empty cells), giúp tối ưu hóa hiệu năng truy vấn và bộ đệm đếm của SSAS Engine.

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