Dưới đây là **Mục 4.3 – Lập báo biểu bằng Looker Studio (hoặc SSRS) – 3 Báo cáo Định mức & Rủi ro Trọng tâm** được chuyển đổi toàn bộ sang **văn phong báo cáo đồ án chính quy (academic/technical report style)**, tích hợp phương pháp luận **Data Storytelling** (*Plot – Tension – Action*) và bám sát thiết kế Lược đồ Hình sao `Fact_Startup`.

---

### 4.3. LẬP BÁO BIỂU BẰNG LOOKER STUDIO / SSRS (3 BÁO CÁO ĐỊNH MỨC & RỦI RO TRỌNG TÂM)

Hệ thống báo cáo trên **Looker Studio (hoặc SQL Server Reporting Services - SSRS)** được thiết kế hướng tới khả năng tra cứu định mức (Benchmarking) và quản trị rủi ro danh mục dành cho các chuyên viên thẩm định đầu tư và nhà quản trị hệ thống. Báo cáo tập trung hiển thị dưới dạng bảng biểu phân cấp (Tabular Scorecards), ma trận dải màu rủi ro (Risk Color Bands) và thẻ điểm chẩn đoán, đảm bảo tính trực quan và khả năng trích xuất dữ liệu chi tiết.

---

#### 4.3.1. Báo biểu 1: Industry Benchmark & Operating Efficiency Report (Báo cáo Định mức Ngành & Hiệu quả Vận hành)

* **Mục tiêu nghiệp vụ:** Xây dựng bộ chỉ số định mức trung bình (Benchmark) về hiệu quả vận hành và sức khỏe tài chính giữa các lĩnh vực kinh doanh, giúp so sánh vị thế của từng startup so với trung vị của toàn ngành.
* **Mạch kể chuyện dữ liệu (Data Storytelling Framework):**
  * *Bối cảnh (Plot):* Mỗi ngành nghề kinh doanh (SaaS, FinTech, HealthTech, Agriculture...) có mô hình chi phí, tốc độ thâm nhập thị trường và mức độ tiêu tốn dòng tiền hoàn toàn khác nhau.
  * *Xung đột / Thách thức (Tension):* Áp dụng cùng một tiêu chí đánh giá chung cho tất cả các ngành sẽ dẫn đến nhận định sai lệch; những ngành đòi hỏi R&D cao như HealthTech thường có điểm Unit Economics ban đầu thấp và Burn Rate cao nhưng không đồng nghĩa với hiệu quả kém.
  * *Hành động / Định hướng (Action):* So sánh chỉ số của doanh nghiệp với **Định mức Ngành (Industry Benchmark)** để xác định doanh nghiệp đang vận hành vượt trội hay dưới mức trung bình của thị trường.
* **Thành phần dữ liệu & Thẻ chỉ số KPI (KPI Cards):**
  * **KPI 1 - Điểm PMF định mức ngành:** `AVG([Measures].[ProductMarketFitScore])` (Thang điểm 0–10).
  * **KPI 2 - Điểm Unit Economics định mức:** `AVG([Measures].[UnitEconomicsScore])` (Thang điểm 0–10).
  * **KPI 3 - Mức đốt tiền định mức ngành:** `AVG([Measures].[MonthlyBurnRate])` (USD/tháng).
  * **KPI 4 - Hiệu quả tiếp thị định mức:** `AVG([Measures].[MarketingEffectivenessScore])` (Thang điểm 0–10).
* **Cấu trúc Trực quan hóa (Visual Components):**
  1. *Bảng định mức phân cấp ngành (Tabular Benchmark Scorecard):* Cột `[Dim_Industry].[IndustryName]`, đi kèm các cột chỉ số trung bình `AVG(ProductMarketFitScore)`, `AVG(UnitEconomicsScore)`, `AVG(MonthlyBurnRate)` và `AVG(MarketingEffectivenessScore)`.
  2. *Thanh định dạng màu sắc điều kiện (Heatmap Color Scales):* Tự động tô dải màu từ Xanh (Vượt định mức) sang Đỏ (Dưới định mức) cho từng chỉ số của từng ngành.
  3. *Biểu đồ cột so sánh đối ứng (Clustered Bar Chart):* So sánh mức `MonthlyBurnRate` trung bình của từng ngành với mức trung bình toàn thị trường (`[All]`).
* **Bộ lọc tương tác (Slicers & Controls):**
  * Filter chọn Nhóm ngành nghề (`IndustryName`).
  * Filter chọn Trạng thái kết quả (`OutcomeStatus`).

---

#### 4.3.2. Báo biểu 2: Investor Portfolio Risk Matrix Report (Báo cáo Ma trận Rủi ro Danh mục Đầu tư)

* **Mục tiêu nghiệp vụ:** Phân loại và giám sát cấp độ rủi ro vỡ nợ/cạn kiệt tài chính của toàn bộ danh mục startup dựa trên chỉ số thời gian duy trì còn lại (`runway_months`) phân tách theo từng kênh huy động vốn (`funding_path`).
* **Mạch kể chuyện dữ liệu (Data Storytelling Framework):**
  * *Bối cảnh (Plot):* Quỹ đầu tư quản lý danh mục hàng trăm startup và cần theo dõi sát sao mức độ dự trữ tiền mặt khả dụng để đảm bảo thanh khoản.
  * *Xung đột / Thách thức (Tension):* Sự suy giảm dòng tiền khiến các startup thuộc danh mục rơi vào dải nguy cấp (< 6 tháng Runway) có nguy cơ giải thể đột ngột nếu không kịp nhận vốn tài trợ nối ứng (Bridge Round).
  * *Hành động / Định hướng (Action):* Phân loại danh mục thành 3 dải màu rủi ro (**Red - Yellow - Green**) để kích hoạt ngay lập tức phương án can thiệp tài chính hoặc tái cơ cấu.
* **Thành phần dữ liệu & Phân dải Rủi ro (Risk Color Bands):**
  * 🔴 **Red Band (Cảnh báo Nguy cấp):** `[RunwayMonths] < 6` tháng (Rủi ro vỡ nợ cao, cần can thiệp khẩn cấp).
  * 🟡 **Yellow Band (Cảnh báo Vàng):** `6 <= [RunwayMonths] <= 12` tháng (Cần lên kế hoạch gọi vốn vòng tiếp theo).
  * 🟢 **Green Band (Vùng An toàn):** `[RunwayMonths] > 12` tháng (Đảm bảo an toàn tài chính).
* **Cấu trúc Trực quan hóa (Visual Components):**
  1. *Bảng ma trận rủi ro phân dải màu (Risk Matrix Band Table):* Dòng `[Dim_Funding].[FundingPath]`, Cột `Risk Level` (Red/Yellow/Green), Giá trị hiển thị `COUNT([Fact Startup Count])` và `SUM([TotalRaisedUSD])`.
  2. *Thẻ đếm tổng quan rủi ro (Risk Summary Scorecards):* 3 Thẻ điểm đếm số lượng startup và tổng số vốn nằm trong dải Red, Yellow và Green.
  3. *Biểu đồ thanh dải ngang (100% Stacked Bar Chart):* Thể hiện cơ cấu % tỷ lệ startup thuộc dải Red/Yellow/Green trong từng kênh gọi vốn (`bootstrapped`, `angel`, `vc_seed`, `vc_series_a_plus`).
* **Bộ lọc tương tác (Slicers & Controls):**
  * Filter chọn Dải rủi ro (`Red`, `Yellow`, `Green`).
  * Filter chọn Lộ trình gọi vốn (`FundingPath`).

---

#### 4.3.3. Báo biểu 3: Founder Profile & Team Dynamics Scorecard (Báo cáo Hồ sơ Năng lực Founder & Động lực Đội ngũ)

* **Mục tiêu nghiệp vụ:** Đánh giá toàn diện hồ sơ năng lực của nhà sáng lập chính và cấu trúc ban đồng sáng lập; phân tích tác động của các yếu tố con người tới tỷ lệ sống sót vượt mốc 5 năm.
* **Mạch kể chuyện dữ liệu (Data Storytelling Framework):**
  * *Bối cảnh (Plot):* Đội ngũ sáng lập được coi là tài sản quan trọng nhất của startup; năng lực và sự ăn ý của bộ máy quyết định khả năng vượt qua khủng hoảng.
  * *Xung đột / Thách thức (Tension):* Founder thiếu kinh nghiệm thực chiến (`domain_experience_years`) hoặc đội ngũ xảy ra mâu thuẫn gay gắt (`cofounder_conflict > 5.0`) sẽ làm suy giảm nghiêm trọng khả năng sống sót, ngay cả khi startup huy động được lượng vốn lớn.
  * *Hành động / Định hướng (Action):* Thẩm định kỹ hồ sơ năng lực Founder trước khi ra quyết định đầu tư, đồng thời đưa ra các chương trình cố vấn (Mentorship) bổ sung nhân sự kỹ thuật còn thiếu (`technical_cofounder`).
* **Thành phần dữ liệu & Thẻ chỉ số KPI (KPI Cards):**
  * **KPI 1 - Kinh nghiệm Founder trung bình:** `AVG([Measures].[DomainExperienceYears])` (Số năm kinh nghiệm ngành).
  * **KPI 2 - Tỷ lệ Founder đã Exit thành công:** Calculated DAX `[Prior Exit Rate %]` (% Founder từng thoái vốn thành công).
  * **KPI 3 - Điểm mâu thuẫn đội ngũ:** `AVG([Measures].[CofounderConflictScore])` (Thang điểm 0–10).
  * **KPI 4 - Điểm hoàn thiện bộ máy:** `AVG([Measures].[TeamCompletenessScore])` (Thang điểm 0–10).
* **Cấu trúc Trực quan hóa (Visual Components):**
  1. *Bảng chi tiết hồ sơ Founder (Tabular Founder Profile Scorecard):* Liệt kê nhóm Founder theo `[FounderPriorExits]` (0, 1, 2+), `[PriorFailures]`, `[TechnicalCofounder]` tương ứng với chỉ số `AVG(ProductMarketFitScore)` và `[Survival Rate 5Y %]`.
  2. *Biểu đồ bóng bong bóng tương quan (Bubble Chart):* Trục X `[DomainExperienceYears]`, Trục Y `[CofounderConflictScore]`, Kích thước bóng `[TotalRaisedUSD]`, Phân màu theo `[TechnicalCofounder]`.
  3. *Bảng ma trận chẩn đoán mâu thuẫn nội bộ (Conflict Impact Matrix):* Đánh giá mối quan hệ giữa `CofounderConflictScore` và `TeamCompletenessScore` tới tỷ lệ giải thể của doanh nghiệp.
* **Bộ lọc tương tác (Slicers & Controls):**
  * Filter chọn Số lần Exit trước đây (`FounderPriorExits`).
  * Filter chọn Cờ Co-founder kỹ thuật (`TechnicalCofounder`).

---

### BẢNG TỔNG HỢP ÁNH XẠ MẠCH KỂ CHUYỆN DỮ LIỆU (LOOKER STUDIO / SSRS)

| Tên Báo cáo Dashboard | Góc nhìn Bối cảnh (Plot) | Xung đột / Thách thức (Tension) | Hành động Ra quyết định (Action) | Trực quan hóa Trọng tâm |
| :---: | :--- | :--- | :--- | :--- |
| **Looker Report 1:**<br>*Industry Benchmark & Operating Efficiency* | Mỗi ngành nghề có mô hình vận hành và chi phí dòng tiền hoàn toàn khác biệt. | Đánh giá cào bằng giữa các ngành dẫn đến nhận định sai lệch về hiệu quả kinh doanh. | So sánh chỉ số doanh nghiệp với **Định mức Ngành (Benchmark)** để xác định vị thế. | **Tabular Benchmark Scorecard**, Heatmap Color Scales, Bar Chart. |
| **Looker Report 2:**<br>*Investor Portfolio Risk Matrix* | Quỹ đầu tư quản lý danh mục hàng chục startup với lượng vốn phân bổ lớn. | Rủi ro cạn tiền ở nhóm Runway < 6 tháng có thể gây vỡ nợ hàng loạt trong danh mục. | Phân loại 3 dải rủi ro (**Red - Yellow - Green**) để kích hoạt phương án bơm vốn nối ứng khẩn cấp. | **Risk Matrix Color Band Table**, 100% Stacked Bar Chart, Summary Cards. |
| **Looker Report 3:**<br>*Founder Profile & Team Dynamics Scorecard* | Yếu tố con người và sự tương thích của ban sáng lập là cốt lõi của startup. | Mâu thuẫn Co-founder và thiếu kinh nghiệm ngành đẩy tỷ lệ thất bại vọt tăng. | Thẩm định kỹ hồ sơ Founder trước khi rót vốn; bổ sung cố vấn và hoàn thiện cơ cấu bộ máy. | **Tabular Founder Profile Scorecard**, Bubble Chart (Conflict vs Experience). |

---