Dưới đây là **Mục 3.8 – Phân tích bằng Pivot Table trong Excel kết nối SSAS Cube (5 câu truy vấn dự kiến)** được chuyển đổi toàn bộ sang **văn phong báo cáo đồ án chính quy (academic/technical report style)**. Nội dung bám sát các thuộc tính dữ liệu gốc từ `data_dictionary_startup.csv` và thiết kế Lược đồ Hình sao `Fact_Startup`.

---

### 3.8. PHÂN TÍCH BẰNG PIVOT TABLE TRONG EXCEL KẾT NỐI SSAS CUBE (5 CÂU TRUY VẤN DỰ KIẾN)

Bên cạnh việc thao tác trực tiếp trên giao diện Cube Browser của SSAS và viết câu lệnh MDX, công cụ **Microsoft Excel** kết nối với kho dữ liệu SSAS qua cổng OLE DB / MSOLAP cung cấp môi trường phân tích tương tác cực kỳ linh hoạt cho người dùng cuối (End-users) và nhà quản trị. Dưới đây là 5 kịch bản truy vấn phân tích đa chiều được thiết lập bằng **Pivot Table**, **Slicers** và **Pivot Charts**.

---

#### 3.8.1. Câu 1: Ma trận phân tích Tỷ lệ sống sót 5 năm (%) theo Ngành nghề và Nguồn vốn gọi ban đầu
* **Mục tiêu nghiệp vụ:** Đánh giá hiệu quả duy trì hoạt động vượt cột mốc 5 năm của các doanh nghiệp khởi nghiệp dựa trên sự kết hợp chéo giữa từng lĩnh vực kinh doanh (`industry`) và các kênh tài trợ vốn (`funding_path`).
* **Cấu trúc thiết lập Pivot Table trong Excel:**
  * **Rows (Trục hàng):** `[Dim_Industry].[industry]`.
  * **Columns (Trục cột):** `[Dim_Funding].[funding_path]` (`bootstrapped`, `angel`, `vc_seed`, `vc_series_a_plus`).
  * **Values (Giá trị):** Calculated Measure `[Measures].[Survival Rate 5Y %]` (Công thức: `[survived_5y] / [Fact Startup Count]`, định dạng `Percentage`).
  * **Slicers (Bộ lọc tương tác):** `[Dim_Time].[founding_year]`.
  * **Trực quan hóa (Pivot Chart):** Biểu đồ cột chồng phân tích tỷ lệ (**Stacked Column Pivot Chart**).
* **Ý nghĩa phân tích:** Cho phép nhà đầu tư so sánh trực quan xem hình thức gọi vốn nào (như VC Seed hay Bootstrapped) mang lại khả năng sống sót cao nhất cho từng nhóm ngành công nghệ cụ thể (SaaS, FinTech, HealthTech).

---

#### 3.8.2. Câu 2: Chẩn đoán dòng tiền đốt hàng tháng và số tháng duy trì theo các nguyên nhân thất bại
* **Mục tiêu nghiệp vụ:** Mổ xẻ hai chỉ số an toàn tài chính cốt lõi gồm Mức đốt tiền dòng ròng bình quân mỗi tháng (`monthly_burn_rate`) và Số tháng duy trì dự phòng (`runway_months`) phân bổ theo từng nhóm nguyên nhân thất bại chính (`failure_reason`).
* **Cấu trúc thiết lập Pivot Table trong Excel:**
  * **Rows (Trục hàng):** `[Dim_Outcome].[failure_reason]` (`ran_out_of_cash`, `no_market_need`, `team_conflict`, `outcompeted`,...).
  * **Values (Giá trị):** `AVG([Measures].[monthly_burn_rate])` (định dạng `Currency USD`), `AVG([Measures].[runway_months])` (định dạng `Number`).
  * **Slicers (Bộ lọc tương tác):** `[Dim_Funding].[funding_path]`.
  * **Trực quan hóa (Pivot Chart):** Biểu đồ kết hợp hai trục tung (**Dual-axis Combo Chart** – Trục cột biểu diễn `Burn Rate`, trục đường biểu diễn `Runway Months`).
* **Ý nghĩa phân tích:** Giúp chẩn đoán ngưỡng rủi ro cạn kiệt tài chính; chỉ ra rằng các startup đóng cửa do "Ran out of cash" có mức đốt tiền cao vượt trội hay do số tháng Runway dự phòng quá ngắn từ thời điểm ban đầu.

---

#### 3.8.3. Câu 3: Khảo sát tác động của kinh nghiệm thoái vốn Founder và Co-founder Kỹ thuật tới quy mô vốn gọi và điểm PMF
* **Mục tiêu nghiệp vụ:** Phân tích ảnh hưởng tương quan giữa năng lực thực chiến của nhà sáng lập chính (`founder_prior_exits`) kết hợp với sự xuất hiện của Co-founder công nghệ (`technical_cofounder`) tới tổng số vốn huy động lũy kế (`total_raised_usd`) và điểm số phù hợp sản phẩm - thị trường (`product_market_fit_score`).
* **Cấu trúc thiết lập Pivot Table trong Excel:**
  * **Rows (Trục hàng):** `[Dim_Founder].[founder_prior_exits]` (`0`: Lần đầu, `1`: 1 lần, `2`: 2+ lần).
  * **Columns (Trục cột):** `[Dim_Founder].[technical_cofounder]` (`1`: Có Co-founder kỹ thuật, `0`: Không có).
  * **Values (Giá trị):** `SUM([Measures].[total_raised_usd])` (định dạng `Currency USD`), `AVG([Measures].[product_market_fit_score])` (định dạng `Decimal 0.0`).
  * **Slicers (Bộ lọc tương tác):** `[Dim_Industry].[industry]`.
  * **Trực quan hóa (Pivot Chart):** Biểu đồ cột nhóm (**Clustered Bar Pivot Chart**).
* **Ý nghĩa phân tích:** Kiểm chứng giả thuyết nghiệp vụ: *"Liệu các Founder đã có lịch sử Exit thành công khi kết hợp với Co-founder Kỹ thuật có gọi được lượng vốn tài trợ lớn hơn và đạt điểm PMF cao hơn hẳn hay không?"*

---

#### 3.8.4. Câu 4: Đánh giá ma trận rủi ro vận hành giữa hoạt động khảo sát khách hàng và mở rộng quy mô quá sớm
* **Mục tiêu nghiệp vụ:** Thiết lập ma trận rủi ro vận hành kết hợp hai hành vi thực thi: Khảo sát/kiểm chứng nhu cầu khách hàng (`did_customer_validation`) x Mở rộng quy mô khi chưa đạt chuẩn PMF (`premature_scaling`) để theo dõi các chỉ số chất lượng sản phẩm và mô hình kinh tế đơn vị.
* **Cấu trúc thiết lập Pivot Table trong Excel:**
  * **Rows (Trục hàng):** `[Dim_Execution].[did_customer_validation]` (`1`: Đã khảo sát, `0`: Chưa).
  * **Columns (Trục cột):** `[Dim_Execution].[premature_scaling]` (`1`: Mở rộng quá sớm, `0`: Không).
  * **Values (Giá trị):** `AVG([Measures].[product_market_fit_score])`, `AVG([Measures].[unit_economics_score])`, `COUNT([Measures].[Fact Startup Count])`.
  * **Trực quan hóa (Kỹ thuật Excel):** Bảng ma trận màu sắc (**Conditional Formatting Color Scales / Heatmap** – Tô màu đỏ cho ô rủi ro cao nhất và màu xanh cho ô an toàn).
* **Ý nghĩa phân tích:** Cảnh báo trực quan cho ban quản trị: Nhóm startup bỏ qua bước kiểm chứng nhu cầu khách hàng (`Validation = 0`) nhưng lại vội vã mở rộng quy mô (`Premature Scaling = 1`) sẽ hứng chịu điểm số PMF và Unit Economics thấp nhất.

---

#### 3.8.5. Câu 5: Phân tích xu hướng biến động kết quả hoạt động của Startup theo chu kỳ thành lập (2008–2021)
* **Mục tiêu nghiệp vụ:** Theo dõi diễn biến chuyển dịch tỷ lệ phân bổ các trạng thái kết quả chung cuộc (`outcome`: `failed`, `still_operating`, `acquired`, `ipo`) của toàn bộ các startup theo từng năm thành lập trong suốt giai đoạn 2008–2021.
* **Cấu trúc thiết lập Pivot Table trong Excel:**
  * **Rows (Trục hàng):** `[Dim_Time].[founding_year]` (2008 đến 2021).
  * **Columns (Trục cột):** `[Dim_Outcome].[outcome]`.
  * **Values (Giá trị):** `COUNT([Measures].[Fact Startup Count])` (Thiết lập hiển thị giá trị dạng `% of Row Total`).
  * **Slicers (Bộ lọc tương tác):** `[Dim_Funding].[funding_path]`, `[Dim_Industry].[industry]`.
  * **Trực quan hóa (Pivot Chart):** Biểu đồ vùng chồng 100% (**100% Stacked Area Pivot Chart**).
* **Ý nghĩa phân tích:** Thể hiện rõ mạch kể chuyện dữ liệu (Data Storytelling) về xu hướng thị trường: Các thế hệ startup thành lập ở giai đoạn khủng hoảng vĩ mô có tỷ lệ đào thải (`failed`) gia tăng ra sao so với các thế hệ gần đây.

---

### BẢNG TỔNG HỢP ÁNH XẠ KỸ THUẬT 5 CÂU TRUY VẤN EXCEL PIVOT TABLE

| STT | Tên kịch bản Pivot Table | Trục Rows / Columns | Độ đo / Measure sử dụng | Dạng biểu đồ Pivot Chart / Trực quan |
| :---: | :--- | :--- | :--- | :--- |
| **Pivot 1** | Ma trận Tỷ lệ sống sót 5y theo Ngành x Nguồn vốn | `Dim_Industry.industry` (Rows) x `Dim_Funding.funding_path` (Cols) | Calculated `[Survival Rate 5Y %]` | **Stacked Column Pivot Chart** |
| **Pivot 2** | Chẩn đoán Burn Rate & Runway theo Lý do thất bại | `Dim_Outcome.failure_reason` (Rows) | `AVG(monthly_burn_rate)`, `AVG(runway_months)` | **Dual-axis Combo Chart** (Bar + Line) |
| **Pivot 3** | Tác động của Founder Exit & Technical Cofounder | `founder_prior_exits` (Rows) x `technical_cofounder` (Cols) | `SUM(total_raised_usd)`, `AVG(product_market_fit_score)` | **Clustered Bar Pivot Chart** |
| **Pivot 4** | Ma trận rủi ro Customer Validation x Premature Scaling | `did_customer_validation` (Rows) x `premature_scaling` (Cols) | `AVG(product_market_fit_score)`, `AVG(unit_economics_score)` | **Conditional Formatting Heatmap** |
| **Pivot 5** | Xu hướng kết quả Startup theo Năm thành lập (2008–2021) | `Dim_Time.founding_year` (Rows) x `outcome` (Cols) | `COUNT(Fact Startup Count)` (`% of Row Total`) | **100% Stacked Area Pivot Chart** |
