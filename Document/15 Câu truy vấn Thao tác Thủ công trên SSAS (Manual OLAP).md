## PHÂN TÍCH BẰNG ANALYSIS SERVICES (MANUAL OLAP) – 15 CÂU TRUY VẤN

Bộ truy vấn được đánh số Q1–Q15 theo Mục 3.10 trong bản thảo SSAS.

#### 3.10.1.1\. Sử dụng Cube Browser

* **Mục tiêu:** Thống kê tổng số vốn huy động lũy kế (`total_raised_usd`) và mức đốt tiền ròng trung bình hàng tháng (`monthly_burn_rate`) phân bổ theo từng ngành nghề.
* **Thao tác kéo thả:**  
  * Kéo thuộc tính `Dim_Industry.industry` thả vào vùng **Rows**.
  * Kéo độ đo `total_raised_usd` và `Avg Monthly Burn Rate` (Calculated Member tính bình quân) thả vào vùng **Values** (hoặc kéo `monthly_burn_rate` và thiết lập hàm tổng hợp phù hợp).
  * Bấm **Execute Query** để hiển thị kết quả.

---

#### 3.10.2.1. Sử dụng Cube Browser

* **Mục tiêu:** Tính tỷ lệ phần trăm doanh nghiệp duy trì hoạt động trên 5 năm theo từng kênh huy động vốn.
* **Thao tác kéo thả:**  
  * Kéo thuộc tính `Dim_Funding` ➔ **`Funding Path`** thả vào vùng **Rows**.
  * Mở rộng `Measures`: Kéo **`Fact Startup Count`**, **`Survived 5y`**, và Calculated Member **`Survival Rate 5Y %`** thả vào vùng **Values**.
  * Bấm **Execute Query** để hiển thị kết quả.

---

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

---

#### 3.10.4.1\. Sử dụng Cube Browser

* **Mục tiêu:** Lập ma trận chéo không gian hai chiều giữa danh mục Ngành nghề và Kênh tài trợ để đo lường tổng vốn huy động.
* **Thao tác kéo thả:**  
  * Kéo `Dim_Industry` ➔ `Industry` thả vào vùng **Rows**.
  * Kéo `Dim_Funding` ➔ `Funding Path` thả vào vùng **Columns**.
  * Kéo độ đo `[Total Raised Usd]` thả vào vùng **Values**.

---

#### 3.10.5.1\. Sử dụng Cube Browser

* **Mục tiêu:** Xếp hạng và lọc ra đúng 3 ngành chiếm tổng quy mô vốn tài trợ cao nhất toàn thị trường.
* **Thao tác kéo thả:**  
  * Kéo `Dim_Industry.industry` thả vào vùng **Rows**.
  * Nhấp chuột phải vào tiêu đề cột ➔ Chọn **Filter** ➔ **Top 10...** ➔ Đổi thành **Top 3** theo độ đo `total_raised_usd`.
  * Kéo độ đo `total_raised_usd` thả vào vùng **Values**.

---

#### 3.10.6.1\. Sử dụng Cube Browser

* **Mục tiêu:** Đo lường tỷ trọng phần trăm đóng góp vốn của từng ngành so với giá trị tổng toàn bộ thị trường.
* **Thao tác kéo thả:**  
  * Kéo `Dim_Industry` ➔ `Industry` thả vào vùng **Rows**.
  * Kéo độ đo `[Total Raised Usd]` và Calculated Member `[Capital Share %]` thả vào vùng **Values**.

---

#### 3.10.7.1\. Sử dụng Cube Browser

* **Mục tiêu:** Lọc nhóm startup có điểm mâu thuẫn nội bộ Co-founders vượt ngưỡng 5.0 và kiểm tra điểm số hoàn thiện đội ngũ.
* **Thao tác kéo thả:**  
  * Đưa `cofounder_conflict` vào vùng **Filters**, đặt tiêu chí `&gt; 5.0`.
  * Kéo `Dim_Founder.founder_key` thả vào vùng **Rows**.
  * Kéo độ đo `cofounder_conflict` và `team_completeness` thả vào vùng **Values**.

---

#### 3.10.8.1. Sử dụng Cube Browser

* **Mục tiêu:** Tự động lặp qua từng kịch bản số phận của startup (`acquired`, `closed`, `ipo`, `operating`) và bóc tách **Top 3 Lĩnh vực kinh doanh (`Industry`)** thu hút quy mô dòng vốn đầu tư (`Total Raised Usd`) lớn nhất cho từng kịch bản đó.
* **Thao tác kéo thả chi tiết:**  
  * **Vùng Rows:** Mở `Dim_Outcome` ➔ Kéo thuộc tính **`Outcome`** thả vào vùng Rows. Mở tiếp `Dim_Industry` ➔ Kéo **`Industry`** thả vào vùng Rows ngay bên dưới `Outcome`.
  * **Bộ lọc Top 3 theo nhóm:** Nhấp chuột phải vào trường `Industry` trên vùng Rows ➔ Chọn **Filter** ➔ **Top 10...** ➔ Thiết lập hiển thị **Top 3** theo độ đo `Total Raised Usd`.
  * **Vùng Values:** 
    * Kéo độ đo đếm `Fact Startup Count` (Số lượng startup).
    * Kéo độ đo tổng vốn `Total Raised Usd` (Tổng vốn huy động lũy kế).
  * Nhấn biểu tượng dấu chấm than đỏ **`!` (Execute)** trên thanh công cụ.

---

#### 3.10.9.1. Sử dụng Cube Browser

* **Mục tiêu:** Thống kê tỷ lệ phần trăm cơ cấu đóng góp của từng nguyên nhân thất bại cụ thể trên tổng số lượng các doanh nghiệp giải thể (Tổng cộng = 100%).
* **Thao tác kéo thả:**  
  * Kéo `Dim_Outcome.failure_reason` thả vào vùng **Rows**.
  * Kéo độ đo `Failed` và Calculated Member `[Failure Reason Share %]` thả vào vùng **Values** (hoặc vùng trung tâm).
  * *(Tùy chọn)* Thêm bộ lọc tại vùng Filter: `Dim_Outcome.failure_reason` bỏ chọn mục `[Not Applicable]` nếu chỉ muốn tập trung hoàn toàn vào nhóm 8 nguyên nhân giải thể.

---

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

---

#### 3.10.11.1. Sử dụng Cube Browser

* **Mục tiêu:** Đối chiếu điểm PMF (`Avg PMF Score`) và chỉ số kinh tế đơn vị (`Avg Unit Economics Score`) giữa nhóm vi phạm mở rộng quy mô quá sớm (`premature_scaling = 1`) và nhóm vận hành kỷ luật (`0`).
* **Thao tác kéo thả chi tiết:**  
  * **Vùng Rows:** Mở `Dim_Execution` ➔ Kéo thuộc tính **`Premature Scaling`** thả vào vùng Rows (hiển thị 2 dòng giá trị `0` và `1`).
  * **Vùng Values:** 
    * Kéo độ đo `Fact Startup Count` (Số lượng startup mỗi nhóm).
    * Mở khung Calculated Members ➔ Kéo **`[Avg PMF Score]`** (Điểm PMF bình quân).
    * Kéo **`[Avg Unit Economics Score]`** (Điểm Kinh tế đơn vị bình quân).
  * Nhấn biểu tượng dấu chấm than đỏ **`!` (Execute)** trên thanh công cụ.

---

#### 3.10.12.1. Sử dụng Cube Browser

* **Mục tiêu:** Đo lường dòng vốn tài trợ huy động dồn tích lũy tăng trưởng (`YTD Total Raised`) qua từng chu kỳ năm thành lập (2008–2021).
* **Thao tác kéo thả chi tiết:**  
  * **Vùng Rows:** Mở `Dim_Time` ➔ Kéo thuộc tính **`Founding Year`** thả vào vùng Rows.
  * **Vùng Values:** 
    * Kéo độ đo `Total Raised Usd` (Tổng vốn huy động riêng trong năm đó).
    * Mở khung Calculated Members ➔ Kéo **`[YTD Total Raised]`** (Tổng vốn lũy kế dồn tích từ đầu chu kỳ).
  * Nhấn biểu tượng dấu chấm than đỏ **`!` (Execute)** trên thanh công cụ.

---

#### 3.10.13.1. Sử dụng Cube Browser

* **Mục tiêu:** Bóc tách và so sánh trực diện hai thái cực của làn sóng khởi nghiệp: 3 chu kỳ năm có tốc độ tăng trưởng gia nhập thị trường nóng nhất (Bùng nổ) và 3 chu kỳ năm có tốc độ suy giảm sâu nhất (Tự thanh lọc/Hạ nhiệt).
* **Thao tác kéo thả chi tiết:**  
  * **Vùng Rows:** Mở `Dim_Time` ➔ Kéo thuộc tính **`Founding Year`** thả vào vùng Rows.
  * **Vùng Values:** 
    * Kéo độ đo đếm `Fact Startup Count` (Số lượng startup gia nhập năm hiện hành).
    * Mở khung Calculated Members ➔ Kéo **`[Prev Year Startups]`** (Số lượng startup năm liền trước).
    * Kéo tiếp Calculated Member **`[YoY Growth %]`** (Tốc độ tăng trưởng cùng kỳ %).
  * Nhấn biểu tượng dấu chấm than đỏ **`!` (Execute)** trên thanh công cụ để tải bảng đối soát. Các cột mốc cực trị nổi bật nhất toàn bảng sẽ tương ứng với các năm 2015, 2011, 2019 (tăng mạnh nhất) và 2016, 2018, 2012 (giảm sâu nhất).

---

#### 3.10.14.1. Sử dụng Cube Browser

* **Mục tiêu:** Phân tích chi tiết vòng đời hoạt động của các thế hệ startup bằng cách thực hiện thao tác **Drill-down (Khoan xuống)** từ năm thành lập (`Founding Year`) xuống chi tiết từng năm thoái vốn/giải thể (`Outcome Year`) để theo dõi tốc độ thoái vốn và dòng vốn giải ngân tích lũy.
* **Thao tác kéo thả chi tiết:**  
  * **Phân tích chéo hai mốc:** Kéo attribute **Founding Year** vào Rows và **Outcome Year** vào Columns (hoặc lồng hai attribute trong Rows).
  * **Phân cấp tự nhiên mới:** Nếu cần drill-down Period → Year, dùng **Founding Cohorts**. Phân tích Founding Year × Outcome Year là phân tích chéo hai mốc; Time Hierarchy cũ chỉ giữ ẩn để MDX/Excel cũ tiếp tục truy vấn.
  * **Vùng Values:** 
    * Kéo độ đo đếm `Fact Startup Count` (Số lượng startup).
    * Kéo độ đo tổng vốn `Total Raised Usd` (Tổng vốn đầu tư đã huy động).
    * Mở khung Calculated Members ➔ Kéo **`[Avg Years To Outcome]`** (Vòng đời hoạt động trung bình).
  * Nhấn biểu tượng dấu chấm than đỏ **`!` (Execute)** trên thanh công cụ.

---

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
