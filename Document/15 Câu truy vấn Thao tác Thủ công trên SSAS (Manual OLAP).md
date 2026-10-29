## PHÂN TÍCH BẰNG ANALYSIS SERVICES (MANUAL OLAP) – 15 CÂU TRUY VẤN

Bộ Q1–Q15 lấy từ Mục 3.10 của bản thảo SSAS.

#### 3.6.1.1\. Sử dụng Cube Browser

* **Mục tiêu:** So sánh tổng vốn lifetime raised và burn rate bình quân từ cấp `Analysis Sector` xuống từng `Industry` trong hierarchy `Industry Breakdown`.
* **Thao tác kéo thả:**  
  * Kéo hierarchy `Dim_Industry` → `Industry Breakdown` vào **Rows**; mở `Analysis Sector` xuống `Industry` khi cần xem chi tiết.
  * Kéo `Total Raised Usd` và Calculated Member `Avg Monthly Burn Rate` vào vùng **Values**. Không đổi aggregation của measure vật lý `Monthly Burn Rate` trong Cube Browser; với nguồn OLAP, dùng Calculated Member do Cube cung cấp để xem bình quân.
  * Bấm **Execute Query** để hiển thị kết quả.

---

#### 3.6.2.1. Sử dụng Cube Browser

* **Mục tiêu:** Tính tỷ lệ startup có cờ `Survived 5y = 1` theo từng kênh huy động vốn. Phần bù của tỷ lệ này không phải tỷ lệ thất bại; muốn phân tích thất bại phải dùng `Failed`/`Failure Rate %` riêng.
* **Thao tác kéo thả:**  
  * Kéo thuộc tính `Dim_Funding` ➔ **`Funding Path`** thả vào vùng **Rows**.
  * Mở rộng `Measures`: Kéo **`Fact Startup Count`**, **`Survived 5y`**, và Calculated Member **`Survival Rate 5Y %`** thả vào vùng **Values**.
  * Sắp xếp `Survival Rate 5Y %` giảm dần để xếp hạng các funding path.
  * Bấm **Execute Query** để hiển thị kết quả.

---

#### 3.6.3.1. Sử dụng Cube Browser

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

#### 3.6.4.1\. Sử dụng Cube Browser

* **Mục tiêu:** Lập ma trận chéo không gian hai chiều giữa danh mục Ngành nghề và Kênh tài trợ để đo lường tổng vốn huy động.
* **Thao tác kéo thả:**  
  * Kéo `Dim_Industry` ➔ `Industry` thả vào vùng **Rows**.
  * Kéo `Dim_Funding` ➔ `Funding Path` thả vào vùng **Columns**.
  * Kéo độ đo `[Total Raised Usd]` thả vào vùng **Values**.

---

#### 3.6.5.1\. Sử dụng Cube Browser

* **Mục tiêu:** Xếp hạng và lọc ra đúng 3 ngành chiếm tổng quy mô vốn tài trợ cao nhất toàn thị trường.
* **Thao tác kéo thả:**  
  * Kéo `Dim_Industry.industry` thả vào vùng **Rows**.
  * Kéo `Total Raised Usd` vào vùng **Values**, sắp xếp giảm dần và ghi nhận ba ngành đầu. Cube Browser mặc định không có Value Filter Top N theo measure; dùng MDX `TopCount` để trả đúng tập Top 3.

---

#### 3.6.6.1. Sử dụng Cube Browser

* **Mục tiêu:** So sánh vốn huy động của mỗi `Industry` với tổng vốn của `Analysis Sector` cha trong phân cấp nội bộ của đồ án.
* **Thao tác:** Đưa `Industry Breakdown` vào Rows; mở `Analysis Sector` xuống `Industry`; đưa `Total Raised Usd`, `Sector Total Capital` và `Share In Sector %` từ Cube vào Values. MDX tương ứng gọi trực tiếp hai calculated measures đã khai báo trong Cube.
* **Lưu ý:** `Analysis Sector` là taxonomy nội bộ của đồ án, không phải phân loại GICS hay chuẩn ngành quốc tế.

---

### 3.6.7. Câu truy vấn 7: Đặc điểm Founder theo Technical Cofounder × Prior Exits

#### 3.6.7.1. Cube Browser và Pivot Excel

* **Mục tiêu:** So sánh Avg Cofounder Conflict, Avg Team Completeness và Survival Rate 5Y % theo Technical Cofounder × Founder Prior Exits.
* **Thao tác:** Đưa `Technical Cofounder` vào Rows, `Founder Prior Exits` vào Columns; đưa Count, hai average và Survival Rate 5Y % vào Values.

#### 3.6.7.2. Lưu ý thao tác

Trong Cube Browser, dùng bảng để sắp/rà kết quả; điều kiện measure > 5 và Top 100 được thực hiện chính xác bằng MDX. Trong Excel OLAP, không dựa vào việc chồng hai Value Filter trên cùng trường; có thể sắp xếp rồi rà thủ công, hoặc dùng truy vấn MDX để trả tập đã lọc. Mã MDX và giới hạn grain được trình bày trong tài liệu **15 Câu truy vấn Ngôn ngữ MDX Nâng cao**.

---

#### 3.6.8.1. Sử dụng Cube Browser

* **Mục tiêu:** Giữ tổng nhóm `Failed`, đồng thời mở nhánh `Survived` xuống các kết cục `still_operating`, `acquired` và `ipo`.
* **Thao tác:** Đưa `Outcome Breakdown` vào Rows; mở `Survived` xuống `Outcome Detail`, giữ `Failed` ở cấp cha. Đưa `Fact Startup Count`, `Total Raised Usd` và `Outcome Share of Parent %` vào Values.

---

#### 3.6.9.1. Sử dụng Cube Browser

* **Mục tiêu:** Phân rã nhánh `Failed` thành các nguyên nhân, xếp theo số startup giảm dần và hiển thị tỷ trọng từng nguyên nhân trong nhóm Failed.
* **Thao tác:** Đưa `Outcome Breakdown` vào Rows, mở `Failed` xuống `Outcome Detail`; đưa `Fact Startup Count`, `Total Raised Usd` và `Outcome Share of Parent %` vào Values; sắp giảm dần theo `Fact Startup Count` để khớp thứ tự trong MDX.
* Sắp xếp giảm dần theo `Fact Startup Count` để khớp thứ tự trong truy vấn MDX.
* `Total Raised Usd` là tổng lifetime raised được ghi nhận ở các startup thuộc nguyên nhân đó; không phải khoản lỗ ròng hay vốn mất trắng. Dataset không đo proceeds thanh lý, tài sản thu hồi hoặc dòng tiền nhà đầu tư.

---

#### 3.6.10.1. Sử dụng Cube Browser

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

#### 3.6.11.1. Sử dụng Cube Browser

* **Mục tiêu:** So sánh PMF, Unit Economics và Failure Rate % theo Did Customer Validation × Premature Scaling.
* **Rows:** Premature Scaling. **Columns:** Did Customer Validation.
* **Values:** Fact Startup Count, Avg PMF Score, Avg Unit Economics Score, Failure Rate %.
* Hiển thị cỡ mẫu; đây là mô tả liên hệ, không phải kết luận nhân quả.

#### 3.6.12.1. Sử dụng Cube Browser

* **Mục tiêu:** So sánh vốn lifetime được ghi nhận theo founding-year cohort và tổng lũy kế qua các cohort.
* **Rows:** Founding Year.
* **Values:** Total Raised Usd và Cumulative Capital by Founding Cohort.
* Total Raised Usd thuộc startup thành lập trong cohort đó; không phải vốn nhận riêng trong năm lịch. Measure lũy kế không phải YTD theo ngày giao dịch vì mô hình chưa có FactFundingEvent/ngày gọi vốn; tại All, measure trả tổng vốn trong phạm vi lọc hiện tại.

#### 3.6.13.1. Sử dụng Cube Browser

* **Mục tiêu:** Lấy ba năm có YoY Growth cao nhất và ba năm thấp nhất trong các năm đủ điều kiện.
* **Rows:** Founding Year. **Values:** Fact Startup Count, Prev Year Startups, YoY Growth %.
* Loại năm không có prior-year count hoặc prior-year count bằng 0 trước khi xếp hạng; với lịch 2008–2021 liên tục, năm 2008 không có năm trước và bị loại.
* Xác minh các year key liên tục trước khi gọi đây là năm liền kề lịch; `PrevMember` lùi một member theo thứ tự Key, không tự kiểm tra khoảng trống trong lịch.

#### 3.6.14.1. Sử dụng Cube Browser

* **Mục tiêu:** So sánh quy mô startup, vốn huy động và `Avg Years To Outcome` theo ba giai đoạn thành lập, sau đó mở từng giai đoạn xuống các năm.
* **Thao tác:** Dùng hierarchy `Founding Cohorts`; đưa `Founding Period` vào Rows rồi drill-down xuống `Founding Year`. Đưa `Fact Startup Count`, `Total Raised Usd`, `Avg Years To Outcome` vào Values.
* **Lưu ý:** Dùng hierarchy `Founding Cohorts`; Time Hierarchy cũ đã bị xóa. Refresh workbook hiện có để đồng bộ metadata hierarchy.

---

#### 3.6.15.1. Sử dụng Cube Browser

* **Mục tiêu:** Lấy tối đa 5 ngành có `Avg Runway Months < 19`, rồi sắp theo `Avg Monthly Burn Rate` giảm dần. Ngưỡng 19 tháng là tham số phân tích do người làm chọn, không phải chuẩn rủi ro.
* **Thao tác kéo thả chi tiết:**  
  * **Vùng Rows:** Mở `Dim_Industry` ➔ Kéo thuộc tính **`Industry`** thả vào vùng Rows.
  * Cube Browser mặc định không hỗ trợ Value Filter theo measure hoặc Top N theo measure. Sắp giảm dần theo `Avg Monthly Burn Rate`, rà điều kiện `Avg Runway Months < 19` và ghi nhận năm ngành đủ điều kiện đầu tiên; dùng MDX để áp điều kiện và giới hạn chính xác.
  * **Sắp xếp thứ hạng:** Nhấp chuột phải vào tiêu đề cột `Avg Monthly Burn Rate` ➔ Chọn **Sort Descending** (Sắp xếp giảm dần).
  * **Vùng Values:** 
    * Kéo độ đo đếm `Fact Startup Count` (Quy mô doanh nghiệp).
    * Kéo Calculated Member **`[Avg Monthly Burn Rate]`** (Tốc độ tiêu hao tiền mặt hàng tháng).
    * Kéo Calculated Member **`[Avg Runway Months]`** (Số tháng dự phòng sinh tồn còn lại).
    * Kéo độ đo tổng vốn **`Total Raised Usd`** (Tổng nguồn vốn đầu tư tích lũy).
  * Nhấn biểu tượng dấu chấm than đỏ **`!` (Execute)** trên thanh công cụ. Việc rà thủ công có thể khớp kết quả MDX nếu sắp xếp và lọc đủ chính xác.
