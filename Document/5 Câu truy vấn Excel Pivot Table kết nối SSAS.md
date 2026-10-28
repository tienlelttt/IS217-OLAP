## 5 CÂU TRUY VẤN EXCEL PIVOTTABLE KẾT NỐI SSAS

Tài liệu này trình bày 5 ví dụ Excel đầu tiên của cùng bộ nghiệp vụ Q1–Q5; hướng dẫn MDX tương ứng nằm trong tài liệu 15 câu truy vấn MDX.

#### 3.10.1.2. Sử dụng Pivot Excel

* **Khởi tạo kết nối tự động:** Tại tab **Browser** trong Cube Designer (Visual Studio), nhấp vào nút **`Analyze in Excel`** (biểu tượng bảng tính Excel màu xanh có chữ X trên thanh công cụ) ➔ Visual Studio tự động sinh tệp kết nối dữ liệu ODC và kích hoạt Excel với danh sách **PivotTable Fields** đã kết nối trực tiếp đến khối `Startup Cube`.
* **Cấu hình PivotTable Fields:**  
  * **Rows:** Mở rộng `Dim_Industry` ➔ Kéo thuộc tính **`Industry`** vào vùng Rows.
  * **Values:** Mở rộng `Fact Startup` ➔ Kéo **`Total Raised Usd`** (Sum) và Calculated Member **`Avg Monthly Burn Rate`** vào vùng Values.
* **Trực quan hóa (Data Visualization):** Chèn biểu đồ **Clustered Column Chart** so sánh tổng vốn huy động và tốc độ đốt tiền bình quân giữa các ngành.

---

#### 3.10.2.2. Sử dụng Pivot Excel

* **Thao tác trên Sheet mới:** Tại file Excel báo cáo, tạo Sheet mới mang tên **`Q2_Funding`**.
* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Funding` ➔ Kéo trường **`Funding Path`**.
  * **Values:** Kéo **`Fact Startup Count`**, **`Survived 5y`**, và **`Survival Rate 5Y %`** vào vùng Values (hoặc chỉ lấy `Survival Rate 5Y %`).
* **Trực quan hóa:** Chèn **Bar Chart** (Biểu đồ thanh ngang) sắp xếp tỷ lệ sống sót từ cao xuống thấp giữa 4 lộ trình vốn.

---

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

---

#### 3.10.4.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Industry` ➔ `industry`.
  * **Columns:** `Dim_Funding` ➔ `funding_path`.
  * **Values:** `Sum of total_raised_usd` (hoặc `Total Raised Usd`).
* **Trực quan hóa:** Chèn **Heatmap (Color Scale)** để nhận diện ngay các điểm tập trung vốn ròng lớn nhất.

---

#### 3.10.5.2\. Sử dụng Pivot Excel

* **Cấu hình PivotTable Fields:**  
  * **Rows:** `Dim_Industry.industry` (Áp dụng Value Filter -&gt; Top 3 by `total_raised_usd`).
  * **Values:** `Sum of total_raised_usd`.
* **Trực quan hóa:** Chèn **Pie Chart** hoặc **Donut Chart** thể hiện thị phần của Top 3 ngành dẫn đầu.
