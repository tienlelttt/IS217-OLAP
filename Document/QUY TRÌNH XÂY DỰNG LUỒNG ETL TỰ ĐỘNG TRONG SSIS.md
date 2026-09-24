# QUY TRÌNH XÂY DỰNG LUỒNG ETL TỰ ĐỘNG TRONG SSIS (SQL SERVER INTEGRATION SERVICES)

Để xây dựng một luồng ETL hoàn chỉnh và tự động trong **SSIS (SQL Server Integration Services)**, sao cho mỗi lần thực thi (Run/Execute Project) hệ thống sẽ **tự động xóa dọn dẹp dữ liệu cũ** và **đổ dữ liệu mới tự động theo đúng trình tự**, bạn cần thiết kế cấu trúc **Control Flow** chặt chẽ kết hợp các mũi tên ràng buộc ưu tiên (**Precedence Constraints** - mũi tên xanh).

---

### 🔄 QUY TRÌNH THIẾT KẾ LUỒNG THỰC THI TỰ ĐỘNG TRONG CONTROL FLOW

Kiến trúc Control Flow tiêu chuẩn cho đồ án Kho dữ liệu bao gồm **3 giai đoạn nối tiếp nhau**:

```text
 ┌──────────────────────────────────────────────────────────────────┐
 │   GIAI ĐOẠN 1: EXECUTE SQL TASK (XÓA DỌN DẸP DỮ LIỆU CŨ)         │
 │   1. TRUNCATE / DELETE Fact_Startup                              │
 │   2. TRUNCATE / DELETE các bảng Dim (Dim_Time, Dim_Industry,...) │
 └────────────────────────────────┬─────────────────────────────────┘
                                  │ (Precedence Constraint - Success)
                                  ▼
 ┌──────────────────────────────────────────────────────────────────┐
 │   GIAI ĐOẠN 2: DATA FLOW TASKS (NẠP CÁC BẢNG DIMENSION)          │
 │   [DF_Dim_Time]   [DF_Dim_Industry]   [DF_Dim_Funding] ...     │
 │   (Các bảng Dim có thể chạy song song hoặc nối tiếp)             │
 └────────────────────────────────┬─────────────────────────────────┘
                                  │ (Precedence Constraint - Success)
                                  ▼
 ┌──────────────────────────────────────────────────────────────────┐
 │   GIAI ĐOẠN 3: DATA FLOW TASK (NẠP BẢNG FACT TRUNG TÂM)          │
 │   [DF_Fact_Startup]                                              │
 │   (Lookup Join ánh xạ Surrogate Keys từ các Bảng Dim đã nạp)     │
 └──────────────────────────────────────────────────────────────────┘
```

---

### 🛠️ CHI TIẾT CÁC BƯỚC TRIỂN KHAI TRONG SSIS

#### 1. Giai đoạn 1: Tự động dọn dẹp dữ liệu cũ (`Execute SQL Task`)
* **Công cụ sử dụng:** Kéo thả công cụ `Execute SQL Task` vào giao diện Control Flow và đặt tên là `SQL_Truncate_All_Tables`.
* **Thứ tự xóa dữ liệu (Rất quan trọng):** Trong ô `SQLStatement`, bạn viết các câu lệnh `TRUNCATE TABLE` hoặc `DELETE FROM` theo đúng thứ tự:
  1. **Xóa Bảng Fact trước:** `TRUNCATE TABLE Fact_Startup;` (hoặc `DELETE FROM Fact_Startup;`).
  2. **Xóa các Bảng Dimension sau:** `TRUNCATE TABLE Dim_Time; TRUNCATE TABLE Dim_Industry; ...`
* **Lý do kỹ thuật:** Bảng Fact chứa các Khóa ngoại (`Foreign Keys`) trỏ tới Bảng Dim. Nếu xóa Bảng Dim trước, SQL Server sẽ báo lỗi vi phạm ràng buộc khóa ngoại (**Foreign Key Constraint Violation**) và dừng chương trình.

---

#### 2. Giai đoạn 2: Nạp dữ liệu vào các Bảng Chiều (`Data Flow Tasks for Dimensions`)
* **Thiết lập luồng:** Kéo mũi tên Precedence Constraint (màu xanh lá) từ `Execute SQL Task` (Giai đoạn 1) nối sang nhóm `Data Flow Task` của các Bảng Chiều.
* **Cơ chế thực thi:** Luồng chỉ chuyển sang Giai đoạn 2 khi Giai đoạn 1 dọn dẹp database thành công (`Success`).
* **Xử lý bên trong từng Data Flow của Bảng Dim:**
  * Đọc dữ liệu từ nguồn `Flat File Source` (file CSV từ thư mục `Data/Processed/startup_survival_cleaned.csv`).
  * Dùng `Derived Column` / `Data Conversion` để xử lý chuẩn hóa dữ liệu, ép kiểu Unicode (`DT_WSTR`) và gán các bản ghi mặc định **`SK = -1` (`Unknown / Not Applicable`)** cho các trường hợp dữ liệu bị khuyết.
  * Nạp dữ liệu vào bảng đích bằng `OLE DB Destination` / `ADO NET Destination`.
  * Các bảng Dimension độc lập có thể cho chạy song song cùng lúc để tối ưu thời gian thực thi.

---

#### 3. Giai đoạn 3: Nạp dữ liệu vào Bảng Sự kiện (`Data Flow Task for Fact Table`)
* **Thiết lập luồng:** Gom tất cả các mũi tên xanh từ nhóm Data Flow Task của các Bảng Chiều (Giai đoạn 2) trỏ về `Data Flow Task` cuối cùng dành cho `Fact_Startup`.
* **Lý do Fact phải chạy cuối cùng:** Bảng Fact cần thực hiện bước `Lookup Join` để tra cứu và gán các Khóa ngoại thay thế (`Surrogate Keys` dạng `INT`) từ các bảng Dimension. Nếu các Bảng Dim chưa được nạp dữ liệu mới đầy đủ, bước Lookup sẽ thất bại hoặc không tìm thấy khóa tương ứng.

---

### 🚀 TỰ ĐỘNG HÓA HOÀN TOÀN BẰNG SQL SERVER AGENT

Sau khi đã build luồng Control Flow nối tiếp chuẩn xác như trên trong Visual Studio:
1. **Deploy Package:** Triển khai (Deploy) SSIS Project/Package lên **SSIS Catalog (SSISDB)** trên SQL Server.
2. **Lập lịch chạy (Scheduling):** Vào **SQL Server Management Studio (SSMS)** → Mở mục **SQL Server Agent** → Tạo mới một **Job**.
3. **Thêm Step call SSIS:** Trong Job Step, chọn Type là *SQL Server Integration Services Package* và trỏ tới SSIS Package đã deploy.
4. **Cấu hình lịch trình (Schedule):** Đặt lịch tự động chạy theo chu kỳ (ví dụ: 00:00 hàng ngày) hoặc kích hoạt chạy On-demand chỉ bằng 1 cú click chuột. Toàn bộ quá trình *Xóa dữ liệu cũ → Nạp Dim → Nạp Fact* sẽ diễn ra hoàn toàn tự động và an toàn.
