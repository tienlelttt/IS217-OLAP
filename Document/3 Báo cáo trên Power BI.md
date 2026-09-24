Dưới đây là **Mục 4.2 – Lập báo biểu bằng Power BI (3 Báo cáo Dashboard trọng tâm)** được chuẩn hóa toàn bộ sang **văn phong báo cáo đồ án chính quy (academic/technical report style)**, ứng dụng nguyên lý **Data Storytelling** (Mạch kể chuyện dữ liệu: *Plot – Tension – Action*) và bám sát thiết kế Lược đồ Hình sao `Fact_Startup`.

---

### 4.2. LẬP BÁO BIỂU BẰNG POWER BI (3 BÁO CÁO DASHBOARD TRỌNG TÂM)

Việc thiết kế hệ thống báo cáo trực quan trên **Power BI Desktop** kết nối trực tiếp (`Live Connection / Import`) với kho dữ liệu SSAS được xây dựng theo phương pháp luận **Data Storytelling**. Mỗi trang báo cáo (Dashboard) đóng vai trò là một mạch kể chuyện hoàn chỉnh, giúp các nhà quản trị, nhà đầu tư mạo hiểm (Venture Capital) và ban điều hành nhanh chóng nhận diện **Bối cảnh (Plot)**, phát hiện **Rủi ro/Thách thức (Tension)**, và đưa ra **Hành động chiến lược (Action)**.

---

#### 4.2.1. Báo biểu 1: Executive Survival & Market Landscape Dashboard (Tổng quan Thị trường & Khả năng Sống sót của Startup)

* **Mục tiêu nghiệp vụ:** Cung cấp bức tranh toàn cảnh cấp điều hành (Executive Level) về quy mô thị trường khởi nghiệp, tốc độ tăng trưởng qua các chu kỳ năm thành lập (2008–2021), và đo lường tỷ lệ sống sót cốt lõi vượt mốc 5 năm (`survived_5y`).
* **Mạch kể chuyện dữ liệu (Data Storytelling Framework):**
  * *Bối cảnh (Plot):* Thị trường khởi nghiệp toàn cầu phát triển mạnh mẽ với hàng chục nghìn doanh nghiệp gia nhập mỗi năm, thu hút nguồn vốn tài trợ khổng lồ phân bổ ở nhiều lĩnh vực.
  * *Xung đột / Thách thức (Tension):* Tỷ lệ tử vong của startup ở mốc 5 năm là rất cao (dao động 50% – 65%), tạo ra sự phân hóa lớn về khả năng duy trì hoạt động giữa các nhóm ngành nghề và giai đoạn kinh tế.
  * *Hành động / Định hướng (Action):* Định vị nhóm ngành nghề có tỷ lệ sống sót cao nhất để phân bổ danh mục đầu tư an toàn và điều chỉnh kỳ vọng thoái vốn.
* **Thành phần dữ liệu & Thẻ chỉ số KPI (KPI Cards):**
  * **KPI 1 - Quy mô thị trường:** `COUNT([Measures].[Fact Startup Count])` (Tổng số Startup theo dõi).
  * **KPI 2 - Chỉ số sống sót cốt lõi:** Calculated DAX `[Survival Rate 5Y %] = DIVIDE(SUM([survived_5y]), [Fact Startup Count], 0)` (Tỷ lệ sống sót mốc 5 năm).
  * **KPI 3 - Tổng vốn thị trường:** `SUM([Measures].[total_raised_usd])` (Tổng vốn đầu tư tài trợ ròng - USD).
  * **KPI 4 - Vòng đời trung bình:** `AVG([Measures].[years_to_outcome])` (Số năm hoạt động trung bình đến khi đạt kết quả).
* **Cấu trúc Trực quan hóa (Visual Components):**
  1. *Biểu đồ cột chồng phân tích chu kỳ (Clustered Column Chart):* Trục hoành `[Dim_Time].[founding_year]`, Trục tung `[Fact Startup Count]`, phân màu Legend theo `[Dim_Outcome].[outcome]` (`failed`, `still_operating`, `acquired`, `ipo`).
  2. *Biểu đồ bánh quy tỷ trọng ngành (Donut Chart):* Phân bổ tỷ lệ % số lượng Startup và tổng vốn đầu tư theo `[Dim_Industry].[industry]`.
  3. *Biểu đồ bản đồ nhiệt quy mô vốn (Treemap Visual):* Thể hiện quy mô vốn tài trợ tích lũy theo từng hình thức gọi vốn `[Dim_Funding].[funding_path]`.
* **Bộ lọc tương tác (Slicers & Controls):**
  * Slicer lọc khoảng Năm thành lập (`founding_year` Range Slider).
  * Dropdown Slicer chọn Trạng thái kết quả (`outcome`).

---

#### 4.2.2. Báo biểu 2: Financial Health & Burn Rate Diagnostics Dashboard (Chẩn đoán Sức khỏe Tài chính & Dòng tiền Đốt)

* **Mục tiêu nghiệp vụ:** Mổ xẻ chi tiết sức khỏe tài chính của doanh nghiệp; phân tích mối quan hệ giữa lượng vốn huy động ròng (`total_raised_usd`), tốc độ đốt tiền dòng hàng tháng (`monthly_burn_rate`), và khả năng duy trì số tháng hoạt động còn lại (`runway_months`).
* **Mạch kể chuyện dữ liệu (Data Storytelling Framework):**
  * *Bối cảnh (Plot):* Gọi vốn thành công giúp startup có nguồn lực mở rộng, nhưng việc quản trị dòng tiền sau khi nhận vốn mới là yếu tố quyết định sự tồn vong.
  * *Xung đột / Thách thức (Tension):* Nhiều startup huy động được số vốn rất lớn nhưng lại rơi vào vùng rủi ro phá sản báo động đỏ do mức `monthly_burn_rate` quá cao trong khi số tháng `runway_months` còn lại quá ngắn (< 12 tháng).
  * *Hành động / Định hướng (Action):* Thiết lập cảnh báo sớm ngưỡng chi tiêu, cắt giảm Burn Rate kịp thời và tái cấu trúc kế hoạch gọi vốn theo định mức kinh tế đơn vị (`unit_economics_score`).
* **Thành phần dữ liệu & Thẻ chỉ số KPI (KPI Cards):**
  * **KPI 1 - Mức đốt tiền trung bình:** `AVG([Measures].[monthly_burn_rate])` (USD/tháng).
  * **KPI 2 - Runway trung bình:** `AVG([Measures].[runway_months])` (Tháng hoạt động còn lại).
  * **KPI 3 - Mức vốn gọi trung bình:** `AVG([Measures].[total_raised_usd])` (USD/startup).
  * **KPI 4 - Sức khỏe kinh tế đơn vị:** `AVG([Measures].[unit_economics_score])` (Thang điểm 0–10).
* **Cấu trúc Trực quan hóa (Visual Components):**
  1. *Biểu đồ phân tán chẩn đoán rủi ro (Scatter Plot / Bubble Chart):* Trục X `[AVG monthly_burn_rate]`, Trục Y `[AVG runway_months]`, Kích thước bóng `[total_raised_usd]`, Phân màu Legend theo `[outcome]`.
  2. *Biểu đồ thanh ngang so sánh vốn (Clustered Bar Chart):* So sánh tổng vốn và burn rate trung bình giữa các kênh huy động `[Dim_Funding].[funding_path]`.
  3. *Biểu đồ ma trận phân tích rủi ro tài chính (Matrix Visual):* Hiển thị bảng chi tiết `monthly_burn_rate` vs `runway_months` theo ngành nghề, áp dụng tô màu điều kiện (**Conditional Formatting Heatmap** đỏ/vàng/xanh).
* **Bộ lọc tương tác (Slicers & Controls):**
  * Slicer phân đoạn mức Runway (< 6 tháng, 6–12 tháng, > 12 tháng).
  * Slicer chọn Hình thức gọi vốn (`funding_path`).

---

#### 4.2.3. Báo biểu 3: Execution Risk & Founder Profile Diagnostics Dashboard (Chẩn đoán Rủi ro Vận hành & Năng lực Đội ngũ Sáng lập)

* **Mục tiêu nghiệp vụ:** Tìm ra các nguyên nhân cốt lõi dẫn đến thất bại từ góc độ thực thi chiến lược (Product-Market Fit, Premature Scaling) và năng lực/mâu thuẫn trong nội bộ ban đồng sáng lập (`cofounder_conflict`).
* **Mạch kể chuyện dữ liệu (Data Storytelling Framework):**
  * *Bối cảnh (Plot):* Đội ngũ sáng lập là nhân tố trung tâm điều hành mọi hoạt động; chất lượng thực thi chiến lược phản ánh trực tiếp qua chỉ số PMF và Unit Economics.
  * *Xung đột / Thách thức (Tension):* Sai lầm "mở rộng quy mô quá sớm" (`premature_scaling = 1`) khi chưa đạt PMF và mâu thuẫn gia tăng giữa các Co-founders (`cofounder_conflict > 5.0`) là hai "sát thủ âm thầm" đẩy startup tới cạn kiệt tài chính.
  * *Hành động / Định hướng (Action):* Ép buộc thực hiện khảo sát nhu cầu khách hàng (`did_customer_validation = 1`) trước khi tăng vốn, đồng thời hoàn thiện cơ cấu nhân sự (`team_completeness`) để giải quyết xung đột nội bộ.
* **Thành phần dữ liệu & Thẻ chỉ số KPI (KPI Cards):**
  * **KPI 1 - Điểm PMF trung bình:** `AVG([Measures].[product_market_fit_score])` (Thang điểm 0–10).
  * **KPI 2 - Tỷ lệ vi phạm Premature Scaling:** Calculated DAX `[Premature Scaling Rate %]` (% startup vội vã mở rộng).
  * **KPI 3 - Điểm mâu thuẫn Co-founder:** `AVG([Measures].[cofounder_conflict])` (Thang điểm 0–10).
  * **KPI 4 - Tỷ lệ có Technical Cofounder:** Calculated DAX `[Technical Cofounder Rate %]` (% có nhân sự kỹ thuật).
* **Cấu trúc Trực quan hóa (Visual Components):**
  1. *Biểu đồ ma trận nhiệt rủi ro thực thi (Matrix Heatmap):* Đánh giá `product_market_fit_score` trung bình trên ma trận hai chiều: `[did_customer_validation]` (Đã khảo sát nhu cầu) \(\times\) `[premature_scaling]` (Mở rộng quá sớm).
  2. *Biểu đồ phân tích nguyên nhân giải thể (Pareto Bar Chart):* Xếp hạng danh sách các nguyên nhân thất bại hàng đầu `[Dim_Outcome].[failure_reason]` (`no_market_need`, `ran_out_of_cash`, `team_conflict`, `outcompeted`,...).
  3. *Biểu đồ cột nhóm so sánh năng lực Founder (Grouped Column Chart):* So sánh tỷ lệ sống sót và vốn huy động theo số lần thoái vốn thành công trước đó `[Dim_Founder].[founder_prior_exits]` và cờ Co-founder kỹ thuật `[technical_cofounder]`.
* **Bộ lọc tương tác (Slicers & Controls):**
  * Slicer lọc cờ `technical_cofounder` (0 / 1).
  * Slicer lọc cờ `failed` (1: Đã thất bại, 0: Sống sót).

---

### BẢNG TỔNG HỢP ÁNH XẠ MẠCH KỂ CHUYỆN DỮ LIỆU (DATA STORYTELLING MAPPING)

| Tên Báo cáo Dashboard | Góc nhìn Bối cảnh (Plot) | Xung đột / Thách thức (Tension) | Hành động Ra quyết định (Action) | Trực quan hóa Trọng tâm |
| :---: | :--- | :--- | :--- | :--- |
| **Power BI Dash 1:**<br>*Executive Survival & Market Landscape* | Tổng quan quy mô thị trường & phân bổ vốn gọi qua các mốc năm thành lập (2008–2021). | Tỷ lệ tử vong 5 năm lớn (50%–65%), có sự chênh lệch lớn giữa các ngành nghề. | Phân bổ lại danh mục đầu tư mạo hiểm vào các ngành có tỷ lệ sống sót cao. | **Clustered Column Chart**, Donut Chart, Treemap Visual. |
| **Power BI Dash 2:**<br>*Financial Health & Burn Rate Diagnostics* | Doanh nghiệp huy động được nguồn vốn ròng lớn để duy trì hoạt động. | Mức `monthly_burn_rate` quá cao trong khi số tháng `runway_months` quá ngắn (< 12 tháng). | Cắt giảm Burn Rate khẩn cấp, tái cấu trúc kế hoạch gọi vốn theo Unit Economics. | **Scatter Plot (Burn vs Runway)**, Dual-axis Matrix Heatmap. |
| **Power BI Dash 3:**<br>*Execution Risk & Founder Diagnostics* | Năng lực Founder và chất lượng thực thi chiến lược quyết định khả năng đạt PMF. | Phổ biến sai lầm `premature_scaling` khi chưa đạt PMF và mâu thuẫn nội bộ Co-founders. | Ép buộc thực hiện khảo sát khách hàng trước khi tăng quy mô; hoàn thiện cơ cấu bộ máy. | **Matrix Heatmap (Validation x Scaling)**, Pareto Chart (`failure_reason`). |

---

