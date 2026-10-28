# QUY TRÌNH XÂY DỰNG LUỒNG ETL TỰ ĐỘNG TRONG SSIS (SQL SERVER INTEGRATION SERVICES)
## DỰ ÁN: KHO DỮ LIỆU PHÂN TÍCH KHẢ NĂNG SỐNG SÓT CỦA STARTUP (STARTUP SURVIVAL DW)

Hướng dẫn cấu hình và chạy package ETL trong **SSIS (Visual Studio)**. Sau khi đã tạo database/schema, cài công cụ, cấu hình connection và hoàn tất package, các bước nạp dữ liệu có thể chạy theo Control Flow; đây là full reload, không phải triển khai hạ tầng hay ETL gia tăng tự động 100%. Hướng dẫn được đúc kết trực tiếp từ quá trình triển khai thực tế trên bộ dữ liệu `startup_survival_cleaned.csv` (48,000 dòng) và CSDL kho dữ liệu `StartupSurvival_DW`.

---

## 🛠️ CHUẨN BỊ CÔNG CỤ & CƠ SỞ DỮ LIỆU

* **Công cụ môi trường:** **Visual Studio 2022** (đã cài đặt extension *SQL Server Integration Services Projects*) và **SQL Server Management Studio (SSMS)**.
* **Dữ liệu nguồn (Source):** Tập tin dữ liệu sạch `startup_survival_cleaned.csv` (48,000 dòng) đặt tại thư mục `Data/Processed/`, mã hóa chuẩn **UTF-8 (Code Page 65001)** hoặc **ANSI (Code Page 1252)**.
* **Cơ sở dữ liệu đích (Destination DW):** Database kho dữ liệu trên SQL Server (`StartupSurvival_DW`) đã được tạo sẵn cấu trúc Bảng Sự kiện `Fact_Startup` và 6 Bảng Chiều (`Dim_Time`, `Dim_Industry`, `Dim_Funding`, `Dim_Founder`, `Dim_Execution`, `Dim_Outcome`) với các khóa thay thế (`INT Identity`) và bảo tồn bản ghi mặc định `SK = -1` thông qua tập lệnh DDL `DDL_Create_Tables.sql`.

---

## 🏗️ I. TỔNG QUAN KIẾN TRÚC VÀ NGUYÊN TẮC CỐT LÕI

Hệ thống ETL được thiết kế tự động hoàn toàn trong **Control Flow** theo sơ đồ dây chuyền 3 giai đoạn nối tiếp bằng **Precedence Constraints (mũi tên màu xanh lá cây - Success)**:

```text
┌─────────────────────────────────────────────────────────────────────────┐
│ GIAI ĐOẠN 1: EXECUTE SQL TASK (XÓA DỌN DẸP DỮ LIỆU CŨ)                   │
│ Task: [SQL_Reset_DW_Data]                                               │
│ Chức năng: TRUNCATE Fact_Startup ➔ DELETE các Dim (giữ SK = -1)         │
└────────────────────────────────────┬────────────────────────────────────┘
                                     │ (Precedence Constraint - Success)
                                     ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ GIAI ĐOẠN 2: 6 DATA FLOW TASKS (NẠP CÁC BẢNG CHIỀU CHẠY SONG SONG)      │
│ ├── DF_Dim_Time        ├── DF_Dim_Industry     ├── DF_Dim_Funding       │
│ ├── DF_Dim_Founder     ├── DF_Dim_Execution    └── DF_Dim_Outcome       │
└────────────────────────────────────┬────────────────────────────────────┘
                                     │ (Gom 6 Precedence Constraints - All Success)
                                     ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ GIAI ĐOẠN 3: DATA FLOW TASK FOR FACT (NẠP BẢNG SỰ KIỆN TRUNG TÂM)        │
│ Task: [DF_Fact_Startup]                                                 │
│ Chức năng: Nối 6 khối Lookup Surrogate Keys liên tiếp ➔ Nạp Fact_Startup│
└─────────────────────────────────────────────────────────────────────────┘
```

### 🎯 2 Nguyên tắc vàng về Thứ tự Thực thi:
1. **Thứ tự dọn dẹp dữ liệu (Giai đoạn 1):** **Bắt buộc phải xóa Bảng Fact trước**, sau đó mới xóa các Bảng Dimension.
   * *Lý do kỹ thuật:* Bảng Fact chứa các Khóa ngoại (`Foreign Keys`) trỏ tới Bảng Dim. Nếu xóa Bảng Dim trước, SQL Server sẽ báo lỗi vi phạm toàn vẹn ràng buộc khóa ngoại (*Foreign Key Constraint Violation*) và ngắt luồng ngay lập tức.
2. **Thứ tự nạp dữ liệu (Giai đoạn 2 & 3):** **Bắt buộc phải nạp đầy đủ 6 Bảng Dim trước**, sau đó mới nạp Bảng Fact.
   * *Lý do kỹ thuật:* Bảng Fact cần các khối **Lookup Transformation** để tra cứu các Khóa thay thế tự tăng (*Surrogate Keys dạng INT*) đã có sẵn trong bảng Dim. Nếu bảng Dim chưa có dữ liệu, bước Lookup sẽ thất bại.

---

## ⚙️ II. CHI TIẾT CÁC BƯỚC THIẾT LẬP (STEP-BY-STEP)

### BƯỚC 1: KHỞI TẠO PROJECT SSIS TRONG VISUAL STUDIO 2022

1. Mở **Visual Studio 2022** ➔ Chọn **Create a new project**.
2. Tại thanh tìm kiếm, gõ từ khóa **"Integration Services Project"** ➔ Chọn template và bấm **Next**.
3. Cấu hình thông số dự án:
   * **Project Name:** `StartupSurvival_SSIS`
   * **Solution Name:** `StartupSurvival_OLAP_Solution` (hoặc để mặc định).
   * **Lưu ý:** Không cần tick vào ô *"Place solution and project in the same directory"*.
4. Bấm **Create**. Giao diện thiết kế gói ETL mặc định **`Package.dtsx`** sẽ tự động được khởi tạo trong cửa sổ Solution Explorer.

---

### BƯỚC 2: CẤU HÌNH CONNECTION MANAGERS (KẾT NỐI NGUỒN & ĐÍCH)

Trong cửa sổ **Connection Managers** ở góc dưới giao diện Visual Studio, khởi tạo 2 kết nối chuẩn:

#### 1. Kết nối Nguồn CSV (`Flat File Connection Manager`):
1. Nhấp chuột phải ➔ Chọn **New Flat File Connection...**
2. **Tab General:**
   * **Connection manager name:** Đặt tên `Source_Startup_CSV`
   * **File name:** Bấm *Browse...* trỏ đến file `startup_survival_cleaned.csv`
   * **Locale:** Chọn **`English (United States)`** *(BẮT BUỘC để SSIS hiểu dấu chấm `.` là dấu thập phân, tránh lỗi nhận nhầm dấu hàng nghìn của tiếng Việt)*.
   * **Code page:** Chọn **`1252 (ANSI - Latin I)`**.
   * **Format:** `Delimited` | **Text qualifier:** nhập `"`
   * Tick chọn ô **`Column names in the first data row`**.
3. **Tab Advanced (Bảng Cấu hình Chi tiết Toàn bộ 29 Cột Thuộc tính):**
   Mở tab **Advanced**, nhấp chọn từng cột trong danh sách bên trái và cấu hình chính xác theo bảng chuẩn dưới đây:

| STT | Tên Cột (`Column Name`) | Kiểu dữ liệu SSIS (`DataType`) | Độ rộng / Độ chính xác | Vai trò & Hướng dẫn Cấu hình Chi tiết |
| :---: | :--- | :--- | :---: | :--- |
| **1** | `startup_id` | `string [DT_STR]` | `OutputColumnWidth = 50` | Khóa thoái hóa (Degenerate Key) đại diện định danh Startup trong `Fact_Startup`. |
| **2** | `industry` | `Unicode string [DT_WSTR]` | `OutputColumnWidth = 50` (hoặc 100) | Thuộc tính phân loại ngành ➔ Nạp và làm điều kiện tra cứu cho `Dim_Industry`. |
| **3** | `founding_year` | `four-byte signed integer [DT_I4]` | — | Năm thành lập ➔ Nạp và làm điều kiện Lookup cho `Dim_Time`. |
| **4** | `macro_climate` | `string [DT_STR]` | `OutputColumnWidth = 50` | Điểm khí hậu vĩ mô nguồn (không nạp vào `Fact_Startup` do nằm ngoài phạm vi mô hình Star Schema 20 cột, giữ nguyên `<ignore>` khi map Fact). |
| **5** | `market_size_score` | `string [DT_STR]` | `OutputColumnWidth = 50` | Điểm quy mô thị trường nguồn (không nạp vào `Fact_Startup`, giữ nguyên `<ignore>` khi map Fact). |
| **6** | `competition_intensity` | `string [DT_STR]` | `OutputColumnWidth = 50` | Điểm áp lực cạnh tranh nguồn (không nạp vào `Fact_Startup`, giữ nguyên `<ignore>` khi map Fact). |
| **7** | `founder_prior_exits` | `four-byte signed integer [DT_I4]` | — | Số lần thoái vốn thành công trước ➔ Nạp và Lookup cho `Dim_Founder`. |
| **8** | `prior_failures` | `four-byte signed integer [DT_I4]` | — | Số lần thất bại trước ➔ Nạp và Lookup cho `Dim_Founder`. |
| **9** | `domain_experience_years` | **`numeric [DT_NUMERIC]`** | **`Precision = 5`**, **`Scale = 2`** | **[QUAN TRỌNG]** Thâm niên Founder lẻ thập phân (`5.3`, `1.7`...). Phải để `DT_NUMERIC(5,2)` để khớp `DECIMAL(5,2)` trong SQL Server và cho phép Lookup. |
| **10** | `technical_cofounder` | `four-byte signed integer [DT_I4]` | — | Cờ nhị phân (0/1) có co-founder kỹ thuật ➔ Nạp và Lookup cho `Dim_Founder`. |
| **11** | `n_cofounders` | `string [DT_STR]` | `OutputColumnWidth = 50` | Số lượng thành viên đồng sáng lập ➔ Độ đo định lượng trong `Fact_Startup`. |
| **12** | `cofounder_conflict` | `string [DT_STR]` | `OutputColumnWidth = 50` | Thang điểm mâu thuẫn đội ngũ ➔ Độ đo định lượng trong `Fact_Startup`. |
| **13** | `team_completeness` | `string [DT_STR]` | `OutputColumnWidth = 50` | Điểm độ hoàn thiện ban sáng lập ➔ Độ đo định lượng trong `Fact_Startup`. |
| **14** | `age_of_founder` | `four-byte signed integer [DT_I4]` | — | Độ tuổi lúc thành lập của Founder ➔ Nạp và Lookup cho `Dim_Founder`. |
| **15** | `funding_path` | `Unicode string [DT_WSTR]` | `OutputColumnWidth = 50` | Lộ trình tài trợ vốn ➔ Nạp và Lookup cho `Dim_Funding`. |
| **16** | `total_raised_usd` | `string [DT_STR]` | `OutputColumnWidth = 50` | Tổng vốn huy động lũy kế ➔ Độ đo tài chính trọng yếu trong `Fact_Startup`. |
| **17** | `monthly_burn_rate` | `string [DT_STR]` | `OutputColumnWidth = 50` | Mức chi tiêu dòng tiền bình quân hàng tháng ➔ Độ đo tài chính trong `Fact_Startup`. |
| **18** | `runway_months` | `string [DT_STR]` | `OutputColumnWidth = 50` | Số tháng dự phòng an toàn bằng tiền mặt ➔ Độ đo tài chính trong `Fact_Startup`. |
| **19** | `product_market_fit_score`| `string [DT_STR]` | `OutputColumnWidth = 50` | Điểm phù hợp sản phẩm - thị trường (PMF) ➔ Độ đo định lượng trong `Fact_Startup`. |
| **20** | `did_customer_validation` | `four-byte signed integer [DT_I4]` | — | Cờ nhị phân (0/1) đã khảo sát khách hàng ➔ Nạp và Lookup cho `Dim_Execution`. |
| **21** | `premature_scaling` | `four-byte signed integer [DT_I4]` | — | Cờ nhị phân (0/1) mở rộng vội vã ➔ Nạp và Lookup cho `Dim_Execution`. |
| **22** | `pivots` | `string [DT_STR]` | `OutputColumnWidth = 50` | Số lần chuyển hướng mô hình kinh doanh ➔ Độ đo định lượng trong `Fact_Startup`. |
| **23** | `unit_economics_score` | `string [DT_STR]` | `OutputColumnWidth = 50` | Điểm sức khỏe kinh tế đơn vị ➔ Độ đo định lượng trong `Fact_Startup`. |
| **24** | `marketing_effectiveness`| `string [DT_STR]` | `OutputColumnWidth = 50` | Thang điểm hiệu quả tiếp thị ➔ Độ đo định lượng trong `Fact_Startup`. |
| **25** | `years_to_outcome` | `four-byte signed integer [DT_I4]` | — | Số năm hoạt động đến khi có kết quả ➔ Dùng tính `outcome_year` trong `Dim_Time` và làm độ đo trong `Fact_Startup`. |
| **26** | `failure_reason` | `Unicode string [DT_WSTR]` | `OutputColumnWidth = 50` (hoặc 100) | Nguyên nhân thất bại cụ thể ➔ Nạp và Lookup cho `Dim_Outcome`. |
| **27** | `outcome` | `Unicode string [DT_WSTR]` | `OutputColumnWidth = 50` | Trạng thái kết quả chung cuộc ➔ Nạp và Lookup cho `Dim_Outcome`. |
| **28** | `survived_5y` | `string [DT_STR]` | `OutputColumnWidth = 50` | Cờ nhị phân sống sót > 5 năm ➔ Độ đo đếm cộng dồn trong `Fact_Startup`. |
| **29** | `failed` | `string [DT_STR]` | `OutputColumnWidth = 50` | Cờ nhị phân thất bại ➔ Độ đo đếm cộng dồn trong `Fact_Startup`. |

#### 2. Kết nối Đích Kho dữ liệu (`OLE DB Connection Manager`):
1. Nhấp chuột phải ➔ Chọn **New OLE DB Connection...** ➔ Bấm **New...**
2. **Provider:** Microsoft OLE DB Driver for SQL Server. 
2. **Server name:** Nhập **`.`** *(dấu chấm)* hoặc `localhost` (tương ứng với Instance SQL Server cục bộ).
3. **Log on to the server:** Chọn **`Use Windows NT Integrated Security`** (Windows Authentication).
4. **Initial catalog (Database):** Chọn CSDL **`StartupSurvival_DW`**.
5. Nhấn **Test Connection** để đảm bảo báo *"Test connection succeeded"* ➔ Đổi tên kết nối thành `StartupSurvival_DW`.

---

### BƯỚC 3: GIAI ĐOẠN 1 — DỌN DỮ LIỆU CŨ CHO LẦN NẠP LẠI (`Execute SQL Task`)

1. Từ **SSIS Toolbox**, kéo công cụ **Execute SQL Task** vào màn hình Control Flow. Đổi tên thành **`SQL_Reset_DW_Data`**.
2. Nhấp đúp chuột vào task để cấu hình:
   * **Connection:** Chọn `StartupSurvival_DW`.
   * **SQLStatement:** Dán toàn bộ nội dung kịch bản tối ưu từ file `Database/Reset_DW_Data.sql`:
     ```sql
     USE StartupSurvival_DW;

     BEGIN TRY
         BEGIN TRANSACTION;

         -- 1. Xóa Fact trước; TRUNCATE vẫn được ghi log và có thể rollback trong transaction này
         TRUNCATE TABLE dbo.Fact_Startup;

         -- 2. Xóa các Dim, bảo toàn bản ghi mặc định SK = -1 (Unknown Members)
         DELETE FROM dbo.Dim_Time WHERE time_key <> -1;
         DELETE FROM dbo.Dim_Industry WHERE industry_key <> -1;
         DELETE FROM dbo.Dim_Funding WHERE funding_key <> -1;
         DELETE FROM dbo.Dim_Founder WHERE founder_key <> -1;
         DELETE FROM dbo.Dim_Execution WHERE execution_key <> -1;
         DELETE FROM dbo.Dim_Outcome WHERE outcome_key <> -1;

         -- 3. Reset lại số tự tăng Identity về 0 (nạp mới sẽ bắt đầu đẹp từ 1)
         DBCC CHECKIDENT ('dbo.Dim_Time', RESEED, 0);
         DBCC CHECKIDENT ('dbo.Dim_Industry', RESEED, 0);
         DBCC CHECKIDENT ('dbo.Dim_Funding', RESEED, 0);
         DBCC CHECKIDENT ('dbo.Dim_Founder', RESEED, 0);
         DBCC CHECKIDENT ('dbo.Dim_Execution', RESEED, 0);
         DBCC CHECKIDENT ('dbo.Dim_Outcome', RESEED, 0);

         COMMIT TRANSACTION;
         PRINT N'[Thành công] Đã dọn dẹp dữ liệu và bảo tồn bản ghi mặc định SK = -1!';
     END TRY
     BEGIN CATCH
         IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
         PRINT N'[Lỗi] Quá trình dọn dẹp thất bại: ' + ERROR_MESSAGE();
         THROW;
     END CATCH;
     ```
3. Nhấn **OK**.
   * `Database/Reset_DW_Data.sql` được giữ là một batch không có `GO`, nên có thể dùng trong Execute SQL Task. Nếu Initial Catalog của Connection Manager đã là `StartupSurvival_DW`, có thể bỏ dòng `USE` và để database trên connection làm ngữ cảnh thực thi.

---

### BƯỚC 4: GIAI ĐOẠN 2 — NẠP DỮ LIỆU VÀO 6 BẢNG CHIỀU (`Data Flow Tasks`)

1. Kéo 6 công cụ **Data Flow Task** vào Control Flow, đặt tên:
   * `DF_Dim_Time`
   * `DF_Dim_Industry`
   * `DF_Dim_Funding`
   * `DF_Dim_Founder`
   * `DF_Dim_Execution`
   * `DF_Dim_Outcome`
2. Kéo **mũi tên màu xanh lá cây** từ `SQL_Reset_DW_Data` trỏ đồng thời tới cả 6 Data Flow Task này *(cho phép 6 bảng chạy song song)*.

#### 🛠️ CHI TIẾT CẤU HÌNH CHO TỪNG DATA FLOW TASK (6 BẢNG CHIỀU)

---

### 1. Cấu hình `DF_Dim_Time` (Chiều Thời gian)
* **Mục tiêu:** Trích xuất các cặp năm (`founding_year`, `outcome_year`) duy nhất nạp vào `dbo.Dim_Time`.
* Nhấp đúp chuột vào **`DF_Dim_Time`** trong màn hình Control Flow.
* **Kéo `Flat File Source`:**
  * Connection Manager: Chọn `Source_Startup_CSV`.
  * Vào tab **Columns**: Chỉ tích chọn 2 cột `founding_year` và `years_to_outcome`.
* **Kéo `Derived Column` (Tính `outcome_year`):**
  * Nối mũi tên xanh từ Flat File Source sang Derived Column.
  * Đổi tên: `DC_Calc_OutcomeYear`.
  * Cấu hình cột mới:
    * **Derived Column Name:** `outcome_year`
    * **Derived Column:** `Add as new column`
    * **Expression:** `(DT_I4)(founding_year + years_to_outcome)`
* **Kéo `Sort Transformation` (Lọc lấy cặp năm duy nhất):**
  * Nối từ `Derived Column` sang `Sort`.
  * Click chọn 2 cột: `founding_year` và `outcome_year`.
  * **Tick chọn ô ở góc dưới bên trái:** **`Remove rows with duplicate sort values`**.
* **Kéo `OLE DB Destination` (Đổ vào Kho):**
  * Nối từ `Sort` sang `OLE DB Destination`.
  * Connection: `StartupSurvival_DW`.
  * Table: `[dbo].[Dim_Time]`.
  * Vào tab **Mappings**: Map `founding_year` ➔ `founding_year`, `outcome_year` ➔ `outcome_year`. *(Bỏ qua `time_key` vì là Identity PK tự tăng)*.

---

### 2. Cấu hình `DF_Dim_Industry` (Chiều Ngành nghề)
* **Mục tiêu:** Trích xuất 11 ngành nghề duy nhất nạp vào `dbo.Dim_Industry`.
* Nhấp đúp chuột vào **`DF_Dim_Industry`**.
* **Flat File Source:** Chọn duy nhất cột `industry`.
* **Sort Transformation:**
  * Nối từ Source sang Sort.
  * Tick chọn cột `industry`.
  * **Tick chọn:** **`Remove rows with duplicate sort values`**.
* **Data Conversion (Ép kiểu Unicode nếu cần):**
  * Nối từ Sort sang Data Conversion.
  * Select cột `industry`.
  * **Data Type:** `Unicode string [DT_WSTR]`, **Length:** `100` (Output Alias: `industry_Unicode`).
* **OLE DB Destination:**
  * Table: `[dbo].[Dim_Industry]`.
  * Tab **Mappings**: Map `industry_Unicode` (hoặc `industry`) ➔ `industry`.

---

### 3. Cấu hình `DF_Dim_Funding` (Chiều Lộ trình Vốn)
* **Mục tiêu:** Trích xuất 4 hình thức gọi vốn duy nhất nạp vào `dbo.Dim_Funding`.
* Nhấp đúp chuột vào **`DF_Dim_Funding`**.
* **Flat File Source:** Chọn duy nhất cột `funding_path`.
* **Sort Transformation:**
  * Nối từ Source sang Sort.
  * Tick chọn cột `funding_path`.
  * **Tick chọn:** **`Remove rows with duplicate sort values`**.
* **Data Conversion (Ép kiểu Unicode nếu cần):**
  * Nối mũi tên xanh từ `Sort` sang `Data Conversion`.
  * Select cột `funding_path`.
  * **Data Type:** `Unicode string [DT_WSTR]`, **Length:** `50` (Output Alias: `funding_path_Unicode`).
* **OLE DB Destination:**
  * Nối từ `Data Conversion` sang `OLE DB Destination`.
  * Table: `[dbo].[Dim_Funding]`.
  * Tab **Mappings**: Map `funding_path_Unicode` (hoặc `funding_path`) ➔ `funding_path`.

---

### 4. Cấu hình `DF_Dim_Founder` (Chiều Hồ sơ Founder)
* **Mục tiêu:** Trích xuất các tổ hợp thông tin Founder duy nhất nạp vào `dbo.Dim_Founder`.
* Nhấp đúp chuột vào **`DF_Dim_Founder`**.
* **Flat File Source:** 
  * Tab **Columns**: Select 5 cột: `founder_prior_exits`, `prior_failures`, `domain_experience_years`, `technical_cofounder`, `age_of_founder`.
  * Để lỗi chuyển kiểu dừng component; không dùng `Ignore failure` cho trường tham gia khóa. Xác nhận `domain_experience_years` có kiểu `DT_NUMERIC(5,2)` và không có giá trị ngoài precision/scale trước khi nạp.
* **Sort Transformation:**
  * Nối từ Source sang Sort.
  * Tick chọn cả **5 cột** ở trên.
  * **Tick chọn:** **`Remove rows with duplicate sort values`**.
* **OLE DB Destination:**
  * Nối từ `Sort` sang `OLE DB Destination`.
  * Table: `[dbo].[Dim_Founder]`.
  * Tab **Mappings**: Ánh xạ tương ứng 5 cột từ `Sort` sang 5 cột trong Database.

---

### 5. Cấu hình `DF_Dim_Execution` (Chiều Sai lầm Vận hành)
* **Mục tiêu:** Trích xuất các tổ hợp cờ thực thi duy nhất nạp vào `dbo.Dim_Execution`.
* Nhấp đúp chuột vào **`DF_Dim_Execution`**.
* **Flat File Source:** Select 2 cột: `did_customer_validation`, `premature_scaling`.
* **Sort Transformation:**
  * Nối từ Source sang Sort.
  * Tick chọn cả **2 cột**.
  * **Tick chọn:** **`Remove rows with duplicate sort values`**.
* **OLE DB Destination:**
  * Nối từ `Sort` sang `OLE DB Destination`.
  * Table: `[dbo].[Dim_Execution]`.
  * Tab **Mappings**: Map `did_customer_validation` ➔ `did_customer_validation`, `premature_scaling` ➔ `premature_scaling`.

---

### 6. Cấu hình `DF_Dim_Outcome` (Chiều Kết quả & Lý do Thất bại)
* **Mục tiêu:** Trích xuất các tổ hợp diễn biến kết quả duy nhất nạp vào `dbo.Dim_Outcome`.
* Nhấp đúp chuột vào **`DF_Dim_Outcome`**.
* **Flat File Source:** Select 2 cột: `outcome`, `failure_reason`.
* **Sort Transformation:**
  * Nối từ Source sang Sort.
  * Tick chọn cả **2 cột** (`outcome` và `failure_reason`).
  * **Tick chọn:** **`Remove rows with duplicate sort values`**.
* **Data Conversion (Ép kiểu Unicode nếu cần):**
  * Nối mũi tên xanh từ `Sort` sang `Data Conversion`.
  * Cột `outcome`: `Unicode string [DT_WSTR]`, **Length:** `50` (Alias: `outcome_Unicode`).
  * Cột `failure_reason`: `Unicode string [DT_WSTR]`, **Length:** `100` (Alias: `failure_reason_Unicode`).
* **OLE DB Destination:**
  * Nối từ `Data Conversion` sang `OLE DB Destination`.
  * Table: `[dbo].[Dim_Outcome]`.
  * Tab **Mappings**: Map `outcome_Unicode` ➔ `outcome`, `failure_reason_Unicode` ➔ `failure_reason`.

---

### 💡 BẢNG TÓM TẮT CÁC BẢNG DIM SAU KHI CẤU HÌNH THỰC THI THÀNH CÔNG

| Tên Data Flow Task | Thuộc tính Trích xuất từ Nguồn | Số lượng dòng Nguồn | Số lượng dòng sau Sort (Unique) | Bảng Đích trong DW |
| :--- | :--- | :---: | :---: | :--- |
| **`DF_Dim_Time`** | `founding_year`, `years_to_outcome` ➔ tính `outcome_year` | 48,000 | **266** dòng | `[dbo].[Dim_Time]` |
| **`DF_Dim_Industry`** | `industry` | 48,000 | **11** dòng | `[dbo].[Dim_Industry]` |
| **`DF_Dim_Funding`** | `funding_path` | 48,000 | **4** dòng | `[dbo].[Dim_Funding]` |
| **`DF_Dim_Founder`** | `founder_prior_exits`, `prior_failures`, `domain_experience_years`, `technical_cofounder`, `age_of_founder` | 48,000 | **23,693** dòng | `[dbo].[Dim_Founder]` |
| **`DF_Dim_Execution`** | `did_customer_validation`, `premature_scaling` | 48,000 | **4** dòng | `[dbo].[Dim_Execution]` |
| **`DF_Dim_Outcome`** | `outcome`, `failure_reason` | 48,000 | **11** dòng | `[dbo].[Dim_Outcome]` |

> 💡 **Giải thích kỹ thuật về số dòng `Dim_Time` (266 dòng):**
> Đồ án thống nhất đọc `years_to_outcome` bằng **`DT_I4` ngay tại Flat File Connection Manager**. Cả luồng Dim và luồng Fact dùng cùng giá trị thời lượng nguyên đó để tính `outcome_year` bằng `(DT_I4)(founding_year + years_to_outcome)`. Sort giữ các cặp `(founding_year, outcome_year)` khác nhau; lần chạy được ghi nhận trước đây có **266 cặp**. Năm thành lập nằm trong 2008–2021; năm kết quả có thể lớn hơn 2021. Cần kiểm tra lại số dòng và khóa ánh xạ sau mỗi lần nạp, thay vì chỉ dựa vào số dòng kỳ vọng.

---

### BƯỚC 5: GIAI ĐOẠN 3 — NẠP BẢNG SỰ KIỆN TRUNG TÂM (`DF_Fact_Startup`)

1. Kéo thêm 1 **Data Flow Task** đặt tên là **`DF_Fact_Startup`**.
2. Kéo **mũi tên xanh lá cây** từ **tất cả 6 Data Flow Task (`DF_Dim_*`)** hội tụ về `DF_Fact_Startup`.
3. Nhấp đúp mở `DF_Fact_Startup` để thiết kế luồng tra cứu khóa:

```text
[Flat File Source: Source_Startup_CSV]
       │
       ▼
[Derived Column: DC_Calc_OutcomeYear]
       │
       ▼
[Data Conversion: measures dạng chuỗi sang kiểu số]
       │
       ▼
[Lookup Time] ────────────────► Output: Lookup Match Output
       │ 
       ▼
[Lookup Industry] ────────────► Output: Lookup Match Output
       │ 
       ▼
[Lookup Funding] ─────────────► Output: Lookup Match Output
       │ 
       ▼
[Lookup Founder] ─────────────► Output: Lookup Match Output
       │ 
       ▼
[Lookup Execution] ───────────► Output: Lookup Match Output
       │ 
       ▼
[Lookup Outcome] ─────────────► Output: Lookup Match Output
       │ 
       ▼
[OLE DB Destination: Fact_Startup]
```

### 📌 QUY TRÌNH NỐI MŨI TÊN GIỮA CÁC KHỐI LOOKUP (LỰA CHỌN OUTPUT)

Khi bạn kéo mũi tên màu xanh từ một khối Lookup thả vào khối tiếp theo:
1. Một cửa sổ nhỏ tên là **Input Output Selection** sẽ tự động bật ra.
2. Tại mục **Output** (bên trên), chọn chính xác: **`Lookup Match Output`**.
3. Nhấn **OK**.

---

### ⚙️ CẤU HÌNH CHI TIẾT TỪNG TAB CHO LUỒNG DỮ LIỆU FACT

---

#### 0️⃣ Khởi tạo Nguồn `Flat File Source` (Source_Startup_CSV)

1. Từ **SSIS Toolbox**, kéo khối **Flat File Source** vào màn hình Data Flow `DF_Fact_Startup`.
2. Nhấp đúp chuột vào khối để cấu hình:
   * **Flat file connection manager:** Chọn `Source_Startup_CSV`.
   * **Tab Columns:** Giữ nguyên tích chọn toàn bộ các cột nguồn.
   * Giữ xử lý lỗi mặc định `Fail Component` cho trường khóa. Không bỏ qua lỗi chuyển kiểu vì khóa Founder không khớp sẽ làm dòng Fact không tra được dimension.
3. Nhấn **OK**.
4. Thêm khối **Derived Column**, đặt tên **`DC_Calc_OutcomeYear`**, tạo cột mới **`outcome_year`** kiểu `DT_I4` với biểu thức **`(DT_I4)(founding_year + years_to_outcome)`**, giống luồng `DF_Dim_Time`.
5. Thêm **Data Conversion** cho các cột measure có metadata nguồn là `DT_STR` (đặt component sau Derived Column và trước các Lookup/OLE DB Destination). Chuyển `total_raised_usd`, `monthly_burn_rate`, `runway_months`, `years_to_outcome`, `product_market_fit_score`, `unit_economics_score`, `marketing_effectiveness`, `cofounder_conflict`, `team_completeness` sang `DT_R8`; chuyển `n_cofounders`, `pivots`, `failed`, `survived_5y` sang `DT_I4`. Đặt alias riêng (ví dụ hậu tố `_num`) và map các output này vào cột Fact tương ứng. Giữ `years_to_outcome` gốc kiểu `DT_I4` để tính `outcome_year`; dùng output `DT_R8` cho cột Fact SQL `FLOAT`.
6. Nối **`Flat File Source → DC_Calc_OutcomeYear → Data Conversion → Lookup_Time`**. Cột `domain_experience_years` dùng cùng kiểu/precision `DT_NUMERIC(5,2)` ở nguồn lookup và Dim_Founder. Kiểm tra mapping sau khi thêm conversion; không mặc định metadata cũ tự cập nhật.

---

#### 1️⃣ Khối `Lookup_Time` (Tra cứu Khóa Thời gian)

Nhấp đúp chuột vào khối **`Lookup_Time`**:

* **Tab General:**
  * Mục *Cache mode*: Giữ mặc định **Full cache**.
  * Mục *Connection type*: Giữ mặc định **OLE DB connection manager**.
  * Mục *Specify how to handle rows with no matching entries*: chọn **`Fail Component`** cho lần nạp chuẩn để không âm thầm bỏ dòng. Chỉ chọn Redirect khi No Match Output đã nối đến nơi lưu lỗi/đối soát và có tiêu chí xử lý rõ ràng.
* **Tab Connection:**
  * **OLE DB connection manager:** Chọn `StartupSurvival_DW`.
  * **Use a table or a view:** Chọn bảng **`[dbo].[Dim_Time]`**.
* **Tab Columns:**
  * Ở bảng bên trái (*Available Input Columns*), dùng chuột kéo cột **`founding_year`** thả nối trực tiếp sang cột **`founding_year`** ở bảng bên phải (*Available Lookup Columns*).
  * Nối thêm cột **`outcome_year`** vừa tính sang **`outcome_year`** bên phải. Phải có **hai điều kiện bằng nhau đồng thời** để xác định đúng cặp năm.
  * Ở bảng bên phải (*Available Lookup Columns*), **tick chọn ô `time_key`**.
  * *(Hàng vừa tích ở bảng bên dưới sẽ tự động hiển thị Lookup Column: `time_key`, Output Alias: `time_key`)*.
* **Kiểm tra tính duy nhất:** bật `TreatDuplicateKeysAsError=True` trong Advanced Editor. Nhiều dòng Dim có cùng `founding_year` là hợp lệ; cặp `(founding_year, outcome_year)` phải duy nhất để Lookup trả đúng `time_key`.
* **Kiểm tra No Match:** mặc định dùng `Fail Component` để dừng khi khóa không khớp. Nếu chuyển sang `Redirect rows to No Match Output`, phải nối nhánh đó vào nơi lưu lỗi, ghi số dòng, sửa nguyên nhân và chạy lại; Lookup không tự gán khóa Unknown `-1`. Chỉ hoàn tất khi số dòng lỗi đã được đối soát.
* Nhấn **OK**.

---

#### 2️⃣ Khối `Lookup_Industry` (Tra cứu Khóa Ngành nghề)

Nhấp đúp chuột vào khối **`Lookup_Industry`**:

* **Tab General:**
  * *Specify how to handle rows with no matching entries*: chọn **`Fail Component`** cho lần nạp chuẩn. Nếu chủ động Redirect, phải lưu và đối soát toàn bộ dòng No Match.
* **Tab Connection:**
  * **OLE DB connection manager:** Chọn `StartupSurvival_DW`.
  * **Use a table or a view:** Chọn bảng **`[dbo].[Dim_Industry]`**.
* **Tab Columns:**
  * Dùng chuột kéo nối cột **`industry`** (Bên trái) ➔ sang cột **`industry`** (Bên phải).
  * **Tick chọn ô `industry_key`** ở bảng bên phải.
* Nhấn **OK**.

---

#### 3️⃣ Khối `Lookup_Funding` (Tra cứu Khóa Lộ trình Vốn)

Nhấp đúp chuột vào khối **`Lookup_Funding`**:

* **Tab General:**
  * *Specify how to handle rows with no matching entries*: chọn **`Fail Component`** cho lần nạp chuẩn. Nếu chủ động Redirect, phải lưu và đối soát toàn bộ dòng No Match.
* **Tab Connection:**
  * **OLE DB connection manager:** Chọn `StartupSurvival_DW`.
  * **Use a table or a view:** Chọn bảng **`[dbo].[Dim_Funding]`**.
* **Tab Columns:**
  * Dùng chuột kéo nối cột **`funding_path`** (Bên trái) ➔ sang cột **`funding_path`** (Bên phải).
  * **Tick chọn ô `funding_key`** ở bảng bên phải.
* Nhấn **OK**.

---

#### 4️⃣ Khối `Lookup_Founder` (Tra cứu Khóa Hồ sơ Founder)

Nhấp đúp chuột vào khối **`Lookup_Founder`**:

* **Tab General:**
  * *Specify how to handle rows with no matching entries*: chọn **`Fail Component`** cho lần nạp chuẩn. Nếu chủ động Redirect, phải lưu và đối soát toàn bộ dòng No Match.
* **Tab Connection:**
  * **OLE DB connection manager:** Chọn `StartupSurvival_DW`.
  * **Use a table or a view:** Chọn bảng **`[dbo].[Dim_Founder]`**.
* **Tab Columns:**
  * Dùng chuột kéo nối **lần lượt 5 cặp cột** từ bảng bên trái sang bảng bên phải:
    1. `founder_prior_exits` ➔ `founder_prior_exits`
    2. `prior_failures` ➔ `prior_failures`
    3. `domain_experience_years` ➔ `domain_experience_years` *(Cả 2 bên đều là `numeric [DT_NUMERIC]`)*
    4. `technical_cofounder` ➔ `technical_cofounder`
    5. `age_of_founder` ➔ `age_of_founder`
  * **Tick chọn ô `founder_key`** ở bảng bên phải.
* Nhấn **OK**.

---

#### 5️⃣ Khối `Lookup_Execution` (Tra cứu Khóa Sai lầm Vận hành)

Nhấp đúp chuột vào khối **`Lookup_Execution`**:

* **Tab General:**
  * *Specify how to handle rows with no matching entries*: chọn **`Fail Component`** cho lần nạp chuẩn. Nếu chủ động Redirect, phải lưu và đối soát toàn bộ dòng No Match.
* **Tab Connection:**
  * **OLE DB connection manager:** Chọn `StartupSurvival_DW`.
  * **Use a table or a view:** Chọn bảng **`[dbo].[Dim_Execution]`**.
* **Tab Columns:**
  * Dùng chuột kéo nối **2 cặp cột**:
    1. `did_customer_validation` ➔ `did_customer_validation`
    2. `premature_scaling` ➔ `premature_scaling`
  * **Tick chọn ô `execution_key`** ở bảng bên phải.
* Nhấn **OK**.

---

#### 6️⃣ Khối `Lookup_Outcome` (Tra cứu Khóa Kết quả & Lý do Thất bại)

Nhấp đúp chuột vào khối **`Lookup_Outcome`**:

* **Tab General:**
  * *Specify how to handle rows with no matching entries*: chọn **`Fail Component`** cho lần nạp chuẩn. Nếu chủ động Redirect, phải lưu và đối soát toàn bộ dòng No Match.
* **Tab Connection:**
  * **OLE DB connection manager:** Chọn `StartupSurvival_DW`.
  * **Use a table or a view:** Chọn bảng **`[dbo].[Dim_Outcome]`**.
* **Tab Columns:**
  * Dùng chuột kéo nối **2 cặp cột**:
    1. `outcome` ➔ `outcome`
    2. `failure_reason` ➔ `failure_reason`
  * **Tick chọn ô `outcome_key`** ở bảng bên phải.
* Nhấn **OK**.

---

### 🏁 ĐÍCH ĐẾN CUỐI CÙNG: NỐI SANG `OLE DB DESTINATION` (FACT_STARTUP)

1. Kéo mũi tên xanh từ `Lookup_Outcome` thả vào khối **OLE DB Destination** (đặt tên là `OLE_DB_Fact_Startup`).
2. Chọn Output: **`Lookup Match Output`** ➔ Nhấn **OK**.
3. **Cấu hình chống lỗi xung đột mã trang (BẮT BUỘC):**
   * Bấm chuột trái chọn khối `OLE_DB_Fact_Startup` ➔ Mở bảng **Properties (F4)**:
   * **`AlwaysUseDefaultCodePage`**: Đổi sang **`True`**.
   * **`DefaultCodePage`**: Đổi sang **`1252`** *(khớp với CodePage 1252 của Flat File Source)*.
4. Nhấp đúp chuột vào khối **`OLE_DB_Fact_Startup`**:
   * **Connection Manager:** Chọn `StartupSurvival_DW`.
   * **Data access mode:** Chọn **`Table or view - fast load`** *(để tối ưu hóa tốc độ ghi dữ liệu)*.
   * **Name of the table or the view:** Chọn **`[dbo].[Fact_Startup]`**.
   * Chuyển sang **Tab Mappings**: Sau khi cấu hình Data Conversion, map rõ ràng từng output số đã convert vào cột đích tương ứng; không mặc định SSIS tự chuyển kiểu chỉ dựa trên tên cột:
     * **Khóa thoái hóa (1):** `startup_id` ➔ `startup_id`.
     * **6 Khóa ngoại:** `time_key`, `industry_key`, `funding_key`, `founder_key`, `execution_key`, `outcome_key`.
     * **11 Độ đo định lượng:** `total_raised_usd`, `monthly_burn_rate`, `runway_months`, `n_cofounders`, `pivots`, `years_to_outcome`, `product_market_fit_score`, `unit_economics_score`, `marketing_effectiveness`, `cofounder_conflict`, `team_completeness`.
     * **2 Cờ đếm cộng dồn:** `failed`, `survived_5y`.
     * *(Lưu ý: 3 cột nguồn `macro_climate`, `market_size_score`, `competition_intensity` không có trong `Fact_Startup` sẽ tự động hiển thị `<ignore>`, đây là điều hoàn toàn chính xác)*.
5. Nhấn **OK**.

---

## 🚨 III. TỔNG HỢP CÁC LỖI THỰC TẾ & BẢNG TRA CỨU GIẢI PHÁP TRIỆT ĐỂ

| STT | Tên Lỗi / Thông báo Lỗi | Nguyên nhân Kỹ thuật | Giải pháp Xử lý Triệt để |
| :---: | :--- | :--- | :--- |
| **1** | **Decimal Point Mismatch in Flat File**<br>*(Data conversion failed on row 2, status value 2: potential loss of data)* | Cài đặt `Locale` của Flat File Connection Manager là tiếng Việt (1066/4096), quy ước dấu thập phân là dấu phẩy `,`. Khi gặp số có dấu chấm như `5.3`, SSIS coi dấu chấm là ngăn cách hàng nghìn và báo lỗi tràn dữ liệu. | 1. Mở Connection Manager ➔ Tab **General** ➔ Đổi **Locale** sang **`English (United States)`** (LocaleID = 1033).<br>2. Cột `domain_experience_years` trong Flat File Source đặt **`errorRowDisposition` = `IgnoreFailure`** và **`truncationRowDisposition` = `IgnoreFailure`**. |
| **2** | **Floating Point Data Type in Lookup Key**<br>*(Cannot map lookup column because column is set to floating point)* | Khối SSIS Lookup tạo Hash Table trong RAM để so sánh bằng (`=`), do đó **cấm tuyệt đối** dùng cột kiểu số thực phẩy động (`FLOAT`/`DT_R8`) làm điều kiện tra cứu vì luôn có sai số vi phân nhị phân. | 1. **SQL Server:** Đổi cột `domain_experience_years` trong bảng `Dim_Founder` sang **`DECIMAL(5,2)`**.<br>2. **SSIS:** Đổi DataType của cột này sang **`numeric [DT_NUMERIC]`** (Precision=5, Scale=2) ở cả nguồn và cột lookup. Kiểm tra lỗi/no-match và đối chiếu số dòng; kiểu dữ liệu phù hợp không tự bảo đảm Lookup thành công nếu giá trị khác nhau. |
| **3** | **Code Page Mismatch**<br>*(The column 'startup_id' cannot be processed because more than one code page are specified)* | Xung đột mã trang giữa chuỗi Ansi nguồn (`1252` hoặc `65001`) và mã trang hệ thống mặc định (`1258` hoặc `1252`) tại khối OLE DB Destination. | Chọn khối `OLE DB Destination` ➔ Cửa sổ **Properties (F4)** ➔ Đổi **`AlwaysUseDefaultCodePage` = `True`** và đặt **`DefaultCodePage` = `1252`** (hoặc `65001` khớp với nguồn). |
| **4** | **External Columns Out of Synchronization**<br>*(The external columns for OLE DB Destination are out of synchronization)* | Bảng trong Database SQL Server đã bị `ALTER TABLE` đổi kiểu dữ liệu, nhưng component trong SSIS vẫn giữ cache metadata cũ. | Mở khối `OLE DB Destination` (hoặc Lookup) ➔ Bấm sang tab **Mappings** ➔ Bấm **OK** để SSIS tự động refresh lại metadata mới. |
| **5** | **Nhân bản dữ liệu rác vào Bảng Dim**<br>*(Data Duplication)* | File CSV gốc chứa nhiều dòng lặp lại thuộc tính của Bảng Dim nhưng không được lọc lấy phần tử duy nhất trước khi nạp. | Bắt buộc chèn khối **`Sort Transformation`** trước OLE DB Destination của từng Bảng Dim và **tick chọn ô "Remove rows with duplicate sort values"**. |
| **6** | **Foreign Key Constraint Violation**<br>*(Lỗi vi phạm ràng buộc khóa ngoại)* | Xóa các bảng Dimension trước khi xóa bảng Fact làm đứt liên kết khóa ngoại. | Trong **Execute SQL Task**, luôn thực hiện **`TRUNCATE TABLE Fact_Startup;` trước**, sau đó mới xóa các bảng Dimension. |
| **7** | **Cột đổ vào DB bị NULL hàng loạt**<br>*(Data mapping bị ignore)* | Tên thuộc tính trong luồng không trùng khớp 100% với tên cột trong bảng đích SQL Server. | Mở Tab **Mappings** trong *OLE DB Destination*, dùng chuột kéo nối thủ công Input Column với Destination Column bị đứt. |
| **8** | **Cannot Open Datafile / File Locked**<br>*(The process cannot access the file because it is being used)* | File CSV nguồn đang được mở bằng Excel hoặc phần mềm khác lúc bấm chạy SSIS. | Đóng hoàn toàn file `.csv` trước khi bấm **Start (F5)**. |

---

## 🎯 IV. THỰC THI GÓI SSIS & KIỂM TRA KẾT QUẢ

### 1. Thực thi Project trong Visual Studio
1. Nhấn **Start** (hoặc phím **F5**).
2. Quan sát toàn bộ các Task trong Control Flow và Data Flow chuyển sang **màu xanh lá cây (Checkmark)** báo hiệu thực thi thành công.

---

### 2. Kiểm tra Dữ liệu trực tiếp trên SSMS (Verification Script)

Sau khi toàn bộ các Task trong Control Flow chuyển sang **màu xanh lá cây (Checkmark)**, mở SSMS và thực thi tập lệnh kiểm thử:

```sql
USE StartupSurvival_DW;
GO

-- 1. Kiểm tra tổng số bản ghi Bảng Fact (Kỳ vọng: 48,000 dòng)
SELECT COUNT(*) AS Total_Fact_Rows FROM dbo.Fact_Startup;

-- 2. Kiểm tra số lượng bản ghi các Bảng Chiều (Đã loại trừ bản ghi mặc định SK = -1)
SELECT 'Dim_Industry' AS Dim_Table, COUNT(*) - 1 AS Unique_Profiles FROM dbo.Dim_Industry
UNION ALL
SELECT 'Dim_Funding', COUNT(*) - 1 FROM dbo.Dim_Funding
UNION ALL
SELECT 'Dim_Execution', COUNT(*) - 1 FROM dbo.Dim_Execution
UNION ALL
SELECT 'Dim_Outcome', COUNT(*) - 1 FROM dbo.Dim_Outcome
UNION ALL
SELECT 'Dim_Founder', COUNT(*) - 1 FROM dbo.Dim_Founder
UNION ALL
SELECT 'Dim_Time', COUNT(*) - 1 FROM dbo.Dim_Time;
```

#### 📊 Bảng Kết Quả Kỳ Vọng Hiển Thị Trên Màn Hình SSMS:

| Tên Bảng (Dim / Fact) | Số Lượng Dòng Kỳ Vọng (Rows) | Ghi Chú Ý Nghĩa Nghiệp Vụ |
| :--- | :---: | :--- |
| **`Fact_Startup`** | **48,000** | Kỳ vọng đủ startup; `years_to_outcome` được chuẩn hóa số nguyên theo quy ước `DT_I4`, vẫn cần đối chiếu từng khóa Dim |
| **`Dim_Industry`** | **11** | 11 lĩnh vực kinh doanh độc nhất |
| **`Dim_Funding`** | **4** | 4 lộ trình huy động vốn (`bootstrapped`, `angel`, `vc_seed`, `vc_series_a_plus`) |
| **`Dim_Execution`** | **4** | 4 tổ hợp thực thi (2 cờ nhị phân: validation, premature scaling) |
| **`Dim_Outcome`** | **11** | 11 tổ hợp kết cục vòng đời & nguyên nhân thất bại |
| **`Dim_Founder`** | **23,693** | 23,693 hồ sơ ban sáng lập độc nhất |
| **`Dim_Time`** | **266** | 266 cặp năm thành lập & năm kết thúc (2008 - 2021) |

---

## 🎬 V. CHECKLIST KIỂM TRA PACKAGE SSIS TRƯỚC KHI GHI NHẬN KẾT QUẢ

Để buổi ghi hình demo đồ án diễn ra trơn tru, không gặp bất kỳ lỗi đỏ bất ngờ nào:

1. **Đóng hoàn toàn file CSV/Excel:** Đảm bảo tập tin `startup_survival_cleaned.csv` không bị Excel hay bất kỳ ứng dụng nào khác mở ngầm (tránh lỗi khóa file *"process cannot access the file"*).
2. **Kiểm tra Locale Connection Manager:** Đảm bảo `Source_Startup_CSV` đang cài đặt **`English (United States)`** (LocaleID = 1033) để dấu chấm thập phân `.` trong các cột như `domain_experience_years` không bị nhận nhầm thành dấu phân cách hàng nghìn.
3. **Kiểm tra thuộc tính OLE DB Fact:** Bấm chọn `OLE DB Destination` trong `DF_Fact_Startup` ➔ mở **Properties (F4)** ➔ xác nhận đã đặt **`AlwaysUseDefaultCodePage = True`** và **`DefaultCodePage = 1252`**.
4. **Kiểm tra ô Sort loại trùng ở cả 6 Bảng Dim:** Đảm bảo ô **`Remove rows with duplicate sort values`** đã được tick chọn ở tất cả 6 khối Sort của 6 Data Flow Dim.
5. **Kiểm tra Output khi nối mũi tên Lookup:** Khi kéo mũi tên từ khối Lookup này sang khối tiếp theo trong `DF_Fact_Startup`, luôn luôn chọn chính xác **`Lookup Match Output`**.

---
Dưới đây là các câu truy vấn SQL được tách riêng biệt cho từng bảng (1 bảng Fact và 6 bảng Dim). Bạn có thể bôi đen từng câu trong SSMS rồi nhấn **F5** để chạy và chụp màn hình kết quả riêng của từng bảng đưa vào báo cáo:

---

```sql
USE StartupSurvival_DW;
GO
```

### 1. Bảng Sự kiện trung tâm: `Fact_Startup`
> **Kỳ vọng:** Đúng **48,000** dòng (khớp 100% dữ liệu gốc).
```sql
-- 1.1. Đếm tổng số dòng
SELECT COUNT(*) AS [Tong_So_Dong_Fact_Startup] 
FROM dbo.Fact_Startup;

-- 1.2. Xem 10 dòng dữ liệu thực tế
SELECT TOP 10 * 
FROM dbo.Fact_Startup;
```

---

### 2. Bảng Chiều Thời gian: `Dim_Time`
> **Kỳ vọng:** **267** dòng (gồm **266** cặp năm từ 2008 đến 2021 + **1** dòng mặc định `SK = -1`).
```sql
-- 2.1. Đếm tổng số dòng
SELECT COUNT(*) AS [Tong_So_Dong_Dim_Time] 
FROM dbo.Dim_Time;

-- 2.2. Xem dữ liệu thực tế (bỏ qua dòng SK = -1)
SELECT TOP 10 * 
FROM dbo.Dim_Time 
WHERE time_key <> -1 
ORDER BY founding_year, outcome_year;
```

---

### 3. Bảng Chiều Ngành nghề: `Dim_Industry`
> **Kỳ vọng:** **12** dòng (gồm **11** lĩnh vực hoạt động + **1** dòng mặc định `SK = -1`).
```sql
-- 3.1. Đếm tổng số dòng
SELECT COUNT(*) AS [Tong_So_Dong_Dim_Industry] 
FROM dbo.Dim_Industry;

-- 3.2. Xem toàn bộ 11 ngành nghề
SELECT * 
FROM dbo.Dim_Industry 
WHERE industry_key <> -1;
```

---

### 4. Bảng Chiều Lộ trình Vốn: `Dim_Funding`
> **Kỳ vọng:** **5** dòng (gồm **4** hình thức gọi vốn + **1** dòng mặc định `SK = -1`).
```sql
-- 4.1. Đếm tổng số dòng
SELECT COUNT(*) AS [Tong_So_Dong_Dim_Funding] 
FROM dbo.Dim_Funding;

-- 4.2. Xem toàn bộ 4 hình thức gọi vốn
SELECT * 
FROM dbo.Dim_Funding 
WHERE funding_key <> -1;
```

---

### 5. Bảng Chiều Ban sáng lập: `Dim_Founder`
> **Kỳ vọng:** **23,694** dòng (gồm **23,693** hồ sơ sáng lập độc nhất + **1** dòng mặc định `SK = -1`).
```sql
-- 5.1. Đếm tổng số dòng
SELECT COUNT(*) AS [Tong_So_Dong_Dim_Founder] 
FROM dbo.Dim_Founder;

-- 5.2. Xem 10 hồ sơ Founder mẫu
SELECT TOP 10 * 
FROM dbo.Dim_Founder 
WHERE founder_key <> -1;
```

---

### 6. Bảng Chiều Thực thi & Rủi ro: `Dim_Execution`
> **Kỳ vọng:** **5** dòng (gồm **4** tổ hợp thực thi cờ nhị phân + **1** dòng mặc định `SK = -1`).
```sql
-- 6.1. Đếm tổng số dòng
SELECT COUNT(*) AS [Tong_So_Dong_Dim_Execution] 
FROM dbo.Dim_Execution;

-- 6.2. Xem toàn bộ 4 tổ hợp thực thi
SELECT * 
FROM dbo.Dim_Execution 
WHERE execution_key <> -1;
```

---

### 7. Bảng Chiều Kết quả & Lý do thất bại: `Dim_Outcome`
> **Kỳ vọng:** **12** dòng (gồm **11** tổ hợp kết quả + **1** dòng mặc định `SK = -1`).
```sql
-- 7.1. Đếm tổng số dòng
SELECT COUNT(*) AS [Tong_So_Dong_Dim_Outcome] 
FROM dbo.Dim_Outcome;

-- 7.2. Xem toàn bộ 11 kết quả & nguyên nhân thất bại
SELECT * 
FROM dbo.Dim_Outcome 
WHERE outcome_key <> -1;
```

---

### 💡 Mẹo chụp ảnh cho báo cáo:
* Với các bảng danh mục ít dòng (**`Dim_Industry`**, **`Dim_Funding`**, **`Dim_Execution`**, **`Dim_Outcome`**), bạn chạy câu lệnh `SELECT *` sẽ hiển thị trọn vẹn toàn bộ các dòng trên cùng 1 khung hình SSMS, chụp vào báo cáo sẽ rất đầy đủ và đẹp mắt!
