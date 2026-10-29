## 5 CÂU TRUY VẤN EXCEL PIVOTTABLE KẾT NỐI SSAS

5 ví dụ Excel đầu tiên Q1–Q5 của bộ truy vấn chung; Q6–Q15 nằm trong hướng dẫn Excel của bản thảo SSAS.

#### 3.6.1.2. Sử dụng Pivot Excel

* **Khởi tạo kết nối tự động:** Tại tab **Browser** trong Cube Designer (Visual Studio), nhấp vào nút **`Analyze in Excel`** (biểu tượng bảng tính Excel màu xanh có chữ X trên thanh công cụ) ➔ Visual Studio tự động sinh tệp kết nối dữ liệu ODC và kích hoạt Excel với danh sách **PivotTable Fields** đã kết nối trực tiếp đến khối `Startup Cube`.
* **Cấu hình PivotTable Fields:**  
  * **Rows:** Kéo `Dim_Industry` → `Industry Breakdown` vào Rows; mở `Analysis Sector` xuống `Industry` để xem cấp chi tiết.
  * **Values:** Mở rộng `Fact Startup` ➔ Kéo **`Total Raised Usd`** (Sum) và Calculated Member **`Avg Monthly Burn Rate`** vào vùng Values.
* **Trực quan hóa:** Dùng hai biểu đồ riêng, một cho tổng vốn lifetime raised và một cho burn rate bình quân ($/tháng). Hai measure khác đơn vị nên không dùng chung một trục.

---

#### 3.6.2.2. Sử dụng Pivot Excel

* **Thao tác trên Sheet mới:** Tại file Excel báo cáo, tạo Sheet mới mang tên **`Q2_Funding`**.
* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Funding` ➔ Kéo trường **`Funding Path`**.
  * **Values:** Kéo **`Fact Startup Count`**, **`Survived 5y`**, và **`Survival Rate 5Y %`** vào vùng Values (hoặc chỉ lấy `Survival Rate 5Y %`).
* **Trực quan hóa:** Chèn **Bar Chart** (Biểu đồ thanh ngang) sắp xếp tỷ lệ sống sót từ cao xuống thấp giữa 4 lộ trình vốn.

---

#### 3.6.3.2. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Filters / Slicers:** Kéo `Dim_Execution` ➔ `premature_scaling` vào vùng Filters (hoặc chèn **Slicer** cho `premature_scaling`), nhấp chọn giá trị **`1`**.
  * **Rows:** Kéo `Dim_Funding` ➔ **`funding_path`** vào vùng Rows.
  * **Values:** Kéo lần lượt:
    * `Fact Startup Count`
    * `[Avg Monthly Burn Rate]` (Định dạng Currency `$#,##0`)
    * `[Avg Runway Months]` (Định dạng Number `0.00`)
* **Trực quan hóa:** Excel desktop trên Windows hỗ trợ PivotChart Combo. Tạo PivotTable phụ cùng bộ lọc, chỉ chứa Avg Monthly Burn Rate và Avg Runway Months, rồi chọn **Change Chart Type → Combo → Clustered Column - Line on Secondary Axis**. Kiểm tra lại series sau khi refresh:
  * Cột (Primary Axis): `Avg Monthly Burn Rate` để so sánh mức burn bình quân giữa các funding path trong lát cắt này.
  * Đường (Secondary Axis): `Avg Runway Months` vạch rõ mốc dự phòng sinh tồn tương quan giữa các nhóm.

---

#### 3.6.4.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Industry` ➔ `industry`.
  * **Columns:** `Dim_Funding` ➔ `funding_path`.
  * **Values:** `Sum of total_raised_usd` (hoặc `Total Raised Usd`).
* **Trực quan hóa:** Chèn **Heatmap (Color Scale)** để nhận diện ngay các điểm tập trung vốn ròng lớn nhất.

---

#### 3.6.5.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Industry` → `Industry Breakdown` (`Analysis Sector` → `Industry`). Khi cần xếp hạng Top 3, lọc ở cấp Industry theo `Total Raised Usd`.
  * **Values:** `Sum of total_raised_usd`.
* **Trực quan hóa:** Dùng biểu đồ thanh xếp hạng 3 ngành. Chỉ gọi là tỷ trọng toàn thị trường khi mẫu số có tổng vốn của tất cả ngành; riêng ba dòng Top 3 không đủ làm mẫu số thị trường.
