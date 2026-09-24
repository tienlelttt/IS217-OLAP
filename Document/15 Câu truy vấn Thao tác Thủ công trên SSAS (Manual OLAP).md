Dưới đây là **Mục 3.6 - Phân tích bằng Analysis Services (Manual OLAP)** được chuẩn hóa toàn bộ 15 câu truy vấn nghiệp vụ sang **văn phong báo cáo đồ án chính quy (academic/technical report style)**, bám sát các thuộc tính dữ liệu và thiết kế Lược đồ Hình sao `Fact_Startup`.

---

### 3.6. PHÂN TÍCH BẰNG ANALYSIS SERVICES (MANUAL OLAP) – 15 CÂU TRUY VẤN DỰ KIẾN

Các câu truy vấn dưới đây được thực hiện trực tiếp trên giao diện **Cube Browser** của công cụ **Microsoft SQL Server Analysis Services (SSAS)**. Quá trình phân tích dựa trên việc kéo thả các thuộc tính Chiều (`Dimensions`) và các Độ đo (`Measures`) vào các vùng chức năng: **Filters (Slice/Dice)**, **Rows/Columns (Pivot/Hierarchy)** và **Detail Fields (Values)**.

---

#### 3.6.1. Câu 1: Phân tích quy mô gọi vốn và chi tiêu dòng tiền trung bình theo lĩnh vực hoạt động
* **Mục tiêu nghiệp vụ:** Đánh giá tổng số vốn tài trợ tích lũy (`TotalRaisedUSD`) và mức độ đốt tiền dòng ròng bình quân mỗi tháng (`MonthlyBurnRate`) của các doanh nghiệp khởi nghiệp phân bổ theo từng ngành nghề kinh doanh.
* **Thao tác OLAP áp dụng:** `Slice` (Cắt lát) & `Roll-up` (Gom nhóm cuộn lên cấp Ngành).
* **Thành phần dữ liệu chuẩn hóa:**
  * *Độ đo (Measures):* `SUM([Measures].[TotalRaisedUSD])`, `AVG([Measures].[MonthlyBurnRate])`.
  * *Trục chiều (Dimensions):* `[Dim_Industry].[IndustryName]`.
* **Thao tác thực hiện trên SSAS Cube Browser:**
  1. Kéo thuộc tính `[Dim_Industry].[IndustryName]` thả vào vùng **Rows**.
  2. Kéo độ đo `[TotalRaisedUSD]` (thiết lập hàm tổng `SUM`) và `[MonthlyBurnRate]` (thiết lập hàm trung bình `AVG`) thả vào vùng **Values**.

---

#### 3.6.2. Câu 2: Thống kê tỷ lệ sống sót sau 5 năm đối với nhóm Startup công nghệ SaaS huy động vốn từ vòng VC Seed
* **Mục tiêu nghiệp vụ:** Đo lường khả năng duy trì hoạt động vượt mốc 5 năm (`Survived5yCount`) của các doanh nghiệp thuộc ngành Software-as-a-Service (`tech_saas`) có kênh tài trợ chính là quỹ đầu tư mạo hiểm giai đoạn đầu (`vc_seed`).
* **Thao tác OLAP áp dụng:** `Dice` (Cắt khối đa chiều) & `Slice` (Lọc điều kiện).
* **Thành phần dữ liệu chuẩn hóa:**
  * *Độ đo (Measures):* `SUM([Measures].[Survived5yCount])`, `COUNT([Measures].[Fact Startup Count])`.
  * *Điều kiện lọc (Filters):* `[Dim_Industry].[IndustryName] = 'tech_saas'` AND `[Dim_Funding].[FundingPath] = 'vc_seed'`.
* **Thao tác thực hiện trên SSAS Cube Browser:**
  1. Kéo `[Dim_Industry].[IndustryName]` vào vùng **Filters**, chọn giá trị `'tech_saas'`.
  2. Kéo `[Dim_Funding].[FundingPath]` vào vùng **Filters**, chọn giá trị `'vc_seed'`.
  3. Đưa độ đo `[Survived5yCount]` và `[Fact Startup Count]` vào vùng **Values** để tính chỉ số tỷ lệ sống sót (%).

---

#### 3.6.3. Câu 3: Khảo sát mức độ phù hợp sản phẩm - thị trường (PMF) theo chu kỳ thành lập và kết cục doanh nghiệp
* **Mục tiêu nghiệp vụ:** Phân tích sự chênh lệch về điểm số Product-Market Fit (`ProductMarketFitScore`) từ tổng quan các năm thành lập và khoan sâu xuống từng trạng thái kết quả hoạt động chung cuộc (`OutcomeStatus`).
* **Thao tác OLAP áp dụng:** `Drill-down` (Truy xuống chi tiết) & `Pivot` (Xoay ma trận).
* **Thành phần dữ liệu chuẩn hóa:**
  * *Độ đo (Measures):* `AVG([Measures].[ProductMarketFitScore])`.
  * *Trục chiều (Dimensions):* Phân cấp `[Dim_Time].[FoundingYear]` → `[Dim_Outcome].[OutcomeStatus]`.
* **Thao tác thực hiện trên SSAS Cube Browser:**
  1. Kéo `[Dim_Time].[FoundingYear]` đặt vào trục **Rows**.
  2. Kéo thuộc tính `[Dim_Outcome].[OutcomeStatus]` (`failed`, `still_operating`, `acquired`, `ipo`) đặt vào trục **Columns**.
  3. Đưa độ đo `[ProductMarketFitScore]` vào vùng **Values** ở chế độ tính giá trị trung bình (`AVG`).

---

#### 3.6.4. Câu 4: Chẩn đoán mức độ xung đột ban sáng lập ở các ngành nghề có tỷ lệ giải thể cao
* **Mục tiêu nghiệp vụ:** Mổ xẻ chỉ số mâu thuẫn nội bộ Co-founders (`CofounderConflictScore`) ở nhóm các doanh nghiệp đã đóng cửa (`FailedCount = 1`) để tìm ra nhóm ngành chịu rủi ro quản trị nghiêm trọng nhất.
* **Thao tác OLAP áp dụng:** `Slice` (Lọc cờ giải thể) & `Dice` (Lọc đa chiều theo ngành).
* **Thành phần dữ liệu chuẩn hóa:**
  * *Độ đo (Measures):* `AVG([Measures].[CofounderConflictScore])`, `SUM([Measures].[FailedCount])`.
  * *Điều kiện lọc (Filters):* `[Dim_Outcome].[OutcomeStatus] = 'failed'` (hoặc `[Measures].[FailedCount] = 1`).
  * *Trục chiều (Dimensions):* `[Dim_Industry].[IndustryName]`.
* **Thao tác thực hiện trên SSAS Cube Browser:**
  1. Thêm `[Dim_Outcome].[OutcomeStatus]` vào vùng **Filters** và chọn lọc giá trị `'failed'`.
  2. Kéo `[Dim_Industry].[IndustryName]` thả vào vùng **Rows**.
  3. Đưa độ đo `[CofounderConflictScore]` vào vùng **Values** ở chế độ `AVG`.

---

#### 3.6.5. Câu 5: Phân tích ma trận chuyển dịch trạng thái kết quả của Startup theo từng mốc thời gian thành lập
* **Mục tiêu nghiệp vụ:** Thống kê quy mô phân bổ các doanh nghiệp khởi nghiệp theo từng năm thành lập (giai đoạn 2008–2021) tương ứng với các diễn biến kết quả chung cuộc.
* **Thao tác OLAP áp dụng:** `Roll-up` (Gom nhóm theo năm) & `Pivot` (Xoay hai chiều).
* **Thành phần dữ liệu chuẩn hóa:**
  * *Độ đo (Measures):* `COUNT([Measures].[Fact Startup Count])`.
  * *Trục chiều (Dimensions):* `[Dim_Time].[FoundingYear]` (Rows) × `[Dim_Outcome].[OutcomeStatus]` (Columns).
* **Thao tác thực hiện trên SSAS Cube Browser:**
  1. Đặt `[Dim_Time].[FoundingYear]` vào vùng **Rows**.
  2. Đặt `[Dim_Outcome].[OutcomeStatus]` vào vùng **Columns**.
  3. Kéo độ đo đếm `[Fact Startup Count]` vào vùng **Values**.

---

#### 3.6.6. Câu 6: Đánh giá mối liên hệ giữa lịch sử thoái vốn thành công của Founder và năng lực thu hút vốn đầu tư
* **Mục tiêu nghiệp vụ:** Đo lường tổng số vốn gọi được lũy kế trung bình theo các cấp độ kinh nghiệm thoái vốn thành công trước đây của nhà sáng lập chính (`FounderPriorExits`), chi tiết hóa theo từng lĩnh vực.
* **Thao tác OLAP áp dụng:** `Slice` (Lọc theo cấp thoái vốn) & `Drill-down` (Khoan sâu theo ngành).
* **Thành phần dữ liệu chuẩn hóa:**
  * *Độ đo (Measures):* `AVG([Measures].[TotalRaisedUSD])`.
  * *Trục chiều (Dimensions):* `[Dim_Founder].[FounderPriorExits]` → `[Dim_Industry].[IndustryName]`.
* **Thao tác thực hiện trên SSAS Cube Browser:**
  1. Kéo thuộc tính `[Dim_Founder].[FounderPriorExits]` (`0`: Lần đầu, `1`: 1 lần, `2`: 2+ lần) vào vùng **Rows**.
  2. Tiếp tục kéo `[Dim_Industry].[IndustryName]` đặt bên dưới `[FounderPriorExits]` để thiết lập phân cấp drill-down.
  3. Đặt `[TotalRaisedUSD]` vào vùng **Values** ở chế độ giá trị trung bình (`AVG`).

---

#### 3.6.7. Câu 7: Cảnh báo rủi ro mở rộng quy mô quá sớm ở nhóm Startup có độ phù hợp thị trường kém
* **Mục tiêu nghiệp vụ:** Xác định tỷ lệ vi phạm sai lầm Premature Scaling (`PrematureScaling = 1`) phân bổ theo từng phương thức tài trợ vốn ở nhóm các doanh nghiệp có điểm PMF chưa đạt chuẩn (< 5.0).
* **Thao tác OLAP áp dụng:** `Dice` (Cắt lọc điều kiện kép) & `Slice` (Lọc ngưỡng PMF).
* **Thành phần dữ liệu chuẩn hóa:**
  * *Độ đo (Measures):* `AVG([Measures].[UnitEconomicsScore])`, `COUNT([Measures].[Fact Startup Count])`.
  * *Điều kiện lọc (Filters):* `[Measures].[ProductMarketFitScore] < 5.0`.
  * *Trục chiều (Dimensions):* `[Dim_Execution].[PrematureScaling]` × `[Dim_Funding].[FundingPath]`.
* **Thao tác thực hiện trên SSAS Cube Browser:**
  1. Thêm độ đo `[ProductMarketFitScore]` vào vùng **Filters** và đặt tiêu chí lọc < 5.0.
  2. Kéo `[Dim_Funding].[FundingPath]` vào vùng **Rows** và `[Dim_Execution].[PrematureScaling]` vào **Columns**.
  3. Đưa độ đo `[Fact Startup Count]` vào vùng **Values**.

---

#### 3.6.8. Câu 8: Đo lường tần suất chuyển hướng mô hình kinh doanh (Pivots) ở các doanh nghiệp thoái vốn thành công
* **Mục tiêu nghiệp vụ:** Thống kê số lần thay đổi toàn diện định vị sản phẩm/mô hình kinh doanh trung bình (`Pivots`) của các doanh nghiệp đạt kết quả kỳ vọng cao (bị thâu tóm `acquired` hoặc lên sàn `ipo`).
* **Thao tác OLAP áp dụng:** `Slice` (Lọc trạng thái thành công) & `Roll-up` (Gom nhóm tính chỉ số).
* **Thành phần dữ liệu chuẩn hóa:**
  * *Độ đo (Measures):* `AVG([Measures].[Pivots])`.
  * *Điều kiện lọc (Filters):* `[Dim_Outcome].[OutcomeStatus] IN ('acquired', 'ipo')`.
  * *Trục chiều (Dimensions):* `[Dim_Outcome].[OutcomeStatus]`.
* **Thao tác thực hiện trên SSAS Cube Browser:**
  1. Đưa thuộc tính `[Dim_Outcome].[OutcomeStatus]` vào vùng **Filters**, chọn hai giá trị `'acquired'` và `'ipo'`.
  2. Kéo `[Dim_Outcome].[OutcomeStatus]` thả vào vùng **Rows**.
  3. Kéo `[Pivots]` vào vùng **Values** và thiết lập hàm tổng hợp `AVG`.

---

#### 3.6.9. Câu 9: Phân tích cơ cấu các nguyên nhân dẫn đến giải thể doanh nghiệp theo ngành nghề
* **Mục tiêu nghiệp vụ:** Thống kê phân bổ tỷ lệ các lý do thất bại cốt lõi (`FailureReason` như cạn tiền `ran_out_of_cash`, không có nhu cầu thị trường `no_market_need`) xoay theo từng lĩnh vực kinh doanh.
* **Thao tác OLAP áp dụng:** `Slice` (Lọc tập thất bại) & `Pivot` (Xoay ma trận nguyên nhân).
* **Thành phần dữ liệu chuẩn hóa:**
  * *Độ đo (Measures):* `SUM([Measures].[FailedCount])`.
  * *Trục chiều (Dimensions):* `[Dim_Industry].[IndustryName]` (Rows) × `[Dim_Outcome].[FailureReason]` (Columns).
* **Thao tác thực hiện trên SSAS Cube Browser:**
  1. Kéo `[Dim_Industry].[IndustryName]` đặt vào vùng **Rows**.
  2. Kéo `[Dim_Outcome].[FailureReason]` đặt vào vùng **Columns**.
  3. Đưa độ đo `[FailedCount]` vào vùng **Values**.

---

#### 3.6.10. Câu 10: Khảo sát tương quan giữa quy mô ban đồng sáng lập và điểm hoàn thiện bộ máy nhân sự
* **Mục tiêu nghiệp vụ:** Phân tích điểm số hoàn thiện cơ cấu chức năng đội ngũ (`TeamCompletenessScore`) theo số lượng Co-founders (`NCofounders`) ở nhóm các công ty có Co-founder phụ trách công nghệ (`TechnicalCofounder = 1`).
* **Thao tác OLAP áp dụng:** `Dice` (Lọc cờ Co-founder kỹ thuật).
* **Thành phần dữ liệu chuẩn hóa:**
  * *Độ đo (Measures):* `AVG([Measures].[TeamCompletenessScore])`, `AVG([Measures].[NCofounders])`.
  * *Điều kiện lọc (Filters):* `[Dim_Founder].[TechnicalCofounder] = 1`.
  * *Trục chiều (Dimensions):* `[Fact_Startup].[NCofounders]` (phân nhóm từ 1 đến 5+ người).
* **Thao tác thực hiện trên SSAS Cube Browser:**
  1. Đưa `[Dim_Founder].[TechnicalCofounder]` vào vùng **Filters** và chọn giá trị `1`.
  2. Kéo độ đo phân loại `[NCofounders]` thả vào vùng **Rows**.
  3. Kéo `[TeamCompletenessScore]` vào vùng **Values** và chọn hàm `AVG`.

---

#### 3.6.11. Câu 11: Đánh giá khả năng gọi vốn và tỷ lệ duy trì hoạt động theo nhóm độ tuổi của Founder
* **Mục tiêu nghiệp vụ:** So sánh hiệu quả huy động vốn tài trợ ròng (`TotalRaisedUSD`) và tỷ lệ sống sót sau 5 năm (`Survived5yCount`) dựa trên độ tuổi của nhà sáng lập chính (`AgeOfFounder`) tại thời điểm khởi nghiệp.
* **Thao tác OLAP áp dụng:** `Slice` (Phân khoảng độ tuổi) & `Drill-down` (Khoan sâu chi tiết).
* **Thành phần dữ liệu chuẩn hóa:**
  * *Độ đo (Measures):* `SUM([Measures].[TotalRaisedUSD])`, `SUM([Measures].[Survived5yCount])`.
  * *Trục chiều (Dimensions):* `[Dim_Founder].[AgeOfFounder]`.
* **Thao tác thực hiện trên SSAS Cube Browser:**
  1. Kéo thuộc tính `[Dim_Founder].[AgeOfFounder]` thả vào vùng **Rows**.
  2. Đưa đồng thời hai độ đo `[TotalRaisedUSD]` và `[Survived5yCount]` vào vùng **Values**.

---

#### 3.6.12. Câu 12: Đánh giá hiệu quả của hoạt động khảo sát nhu cầu khách hàng tới chỉ số an toàn tài chính
* **Mục tiêu nghiệp vụ:** Phân tích so sánh chỉ số dòng tiền đốt hàng tháng (`MonthlyBurnRate`) và số tháng duy trì dự phòng (`RunwayMonths`) giữa nhóm doanh nghiệp có thực hiện phỏng vấn/kiểm chứng khách hàng (`DidCustomerValidation = 1`) và nhóm bỏ qua bước này (`DidCustomerValidation = 0`).
* **Thao tác OLAP áp dụng:** `Dice` (So sánh đối ứng hai nhánh cờ thực thi).
* **Thành phần dữ liệu chuẩn hóa:**
  * *Độ đo (Measures):* `AVG([Measures].[MonthlyBurnRate])`, `AVG([Measures].[RunwayMonths])`.
  * *Trục chiều (Dimensions):* `[Dim_Execution].[DidCustomerValidation]`.
* **Thao tác thực hiện trên SSAS Cube Browser:**
  1. Kéo thuộc tính `[Dim_Execution].[DidCustomerValidation]` vào vùng **Rows**.
  2. Đưa các độ đo `[MonthlyBurnRate]` và `[RunwayMonths]` vào vùng **Values** ở chế độ `AVG`.

---

#### 3.6.13. Câu 13: Phân tích ma trận kết quả kinh doanh theo thang điểm dung lượng thị trường
* **Mục tiêu nghiệp vụ:** Thống kê số lượng các doanh nghiệp khởi nghiệp theo từng mức điểm đánh giá quy mô thị trường tiềm năng (`MarketSizeScore`) xoay theo các trạng thái diễn biến hoạt động chung cuộc.
* **Thao tác OLAP áp dụng:** `Slice` (Phân nhóm điểm thị trường) & `Pivot` (Xoay hai chiều).
* **Thành phần dữ liệu chuẩn hóa:**
  * *Độ đo (Measures):* `COUNT([Measures].[Fact Startup Count])`.
  * *Trục chiều (Dimensions):* `[Fact_Startup].[MarketSizeScore]` (Rows) × `[Dim_Outcome].[OutcomeStatus]` (Columns).
* **Thao tác thực hiện trên SSAS Cube Browser:**
  1. Đặt `[MarketSizeScore]` vào vùng **Rows**.
  2. Đặt `[Dim_Outcome].[OutcomeStatus]` vào vùng **Columns**.
  3. Kéo `[Fact Startup Count]` vào vùng **Values**.

---

#### 3.6.14. Câu 14: Báo cáo chẩn đoán nhóm Startup chịu rủi ro cạn kiệt tài chính báo động
* **Mục tiêu nghiệp vụ:** Trích xuất danh sách và quy mô các doanh nghiệp rơi vào tình trạng báo động đỏ về tài chính: Mức đốt tiền hàng tháng vượt ngưỡng \$50,000/tháng (`MonthlyBurnRate > 50000`) nhưng thời gian duy trì còn lại dưới 12 tháng (`RunwayMonths < 12`), phân bổ theo từng hình thức gọi vốn.
* **Thao tác OLAP áp dụng:** `Dice` (Lọc điều kiện ngưỡng tài chính kép) & `Drill-down` (Khoan sâu theo nguồn vốn).
* **Thành phần dữ liệu chuẩn hóa:**
  * *Độ đo (Measures):* `AVG([Measures].[MonthlyBurnRate])`, `AVG([Measures].[RunwayMonths])`, `COUNT([Measures].[Fact Startup Count])`.
  * *Điều kiện lọc (Filters):* `[MonthlyBurnRate] > 50000` AND `[RunwayMonths] < 12`.
  * *Trục chiều (Dimensions):* `[Dim_Funding].[FundingPath]`.
* **Thao tác thực hiện trên SSAS Cube Browser:**
  1. Đưa `[MonthlyBurnRate]` vào vùng **Filters** và đặt tiêu chí > 50000.
  2. Đưa `[RunwayMonths]` vào vùng **Filters** và đặt tiêu chí < 12.
  3. Kéo `[Dim_Funding].[FundingPath]` thả vào vùng **Rows** và đưa `[Fact Startup Count]` vào **Values**.

---

#### 3.6.15. Câu 15: So sánh chỉ số hiệu quả tiếp thị và sức khỏe kinh tế đơn vị giữa các ngành công nghệ trọng điểm
* **Mục tiêu nghiệp vụ:** So sánh đối ứng hai chỉ số chất lượng vận hành bao gồm hiệu suất chuyển đổi tiếp thị (`MarketingEffectivenessScore`) và tính bền vững mô hình kinh tế trên từng đơn vị sản phẩm (`UnitEconomicsScore`) giữa 3 ngành công nghệ: `tech_saas`, `fintech` và `healthtech`.
* **Thao tác OLAP áp dụng:** `Roll-up` (Tính chỉ số trung bình khối) & `Slice` (Lọc tập 3 ngành công nghệ).
* **Thành phần dữ liệu chuẩn hóa:**
  * *Độ đo (Measures):* `AVG([Measures].[MarketingEffectivenessScore])`, `AVG([Measures].[UnitEconomicsScore])`.
  * *Điều kiện lọc (Filters):* `[Dim_Industry].[IndustryName] IN ('tech_saas', 'fintech', 'healthtech')`.
  * *Trục chiều (Dimensions):* `[Dim_Industry].[IndustryName]`.
* **Thao tác thực hiện trên SSAS Cube Browser:**
  1. Đưa `[Dim_Industry].[IndustryName]` vào vùng **Filters** và tích chọn 3 ngành: `'tech_saas'`, `'fintech'`, `'healthtech'`.
  2. Kéo `[Dim_Industry].[IndustryName]` thả vào vùng **Rows**.
  3. Đưa hai độ đo `[MarketingEffectivenessScore]` và `[UnitEconomicsScore]` vào vùng **Values** ở chế độ `AVG`.

---

### BẢNG TỔNG HỢP ÁNH XẠ KỸ THUẬT 15 CÂU TRUY VẤN MANUAL OLAP

| STT | Yêu cầu Phân tích Nghiệp vụ | Thao tác OLAP | Bảng Fact / Độ đo sử dụng | Bảng Dim / Attribute sử dụng |
| :---: | :--- | :---: | :--- | :--- |
| **Q1** | Vốn gọi & Burn rate theo Ngành | Slice, Roll-up | `TotalRaisedUSD`, `MonthlyBurnRate` | `Dim_Industry.IndustryName` |
| **Q2** | Tỷ lệ sống sót 5y ngành VC Seed & SaaS | Dice, Slice | `Survived5yCount`, `Fact Startup Count` | `Dim_Funding.FundingPath`, `Dim_Industry.IndustryName` |
| **Q3** | Điểm PMF theo Năm thành lập → Outcome | Drill-down, Pivot | `ProductMarketFitScore` | `Dim_Time.FoundingYear`, `Dim_Outcome.OutcomeStatus` |
| **Q4** | Mâu thuẫn Cofounder ở nhóm Thất bại | Slice, Dice | `CofounderConflictScore` | `Dim_Outcome.OutcomeStatus`, `Dim_Industry.IndustryName` |
| **Q5** | Ma trận Startup theo Năm x Outcome | Roll-up, Pivot | `Fact Startup Count` | `Dim_Time.FoundingYear`, `Dim_Outcome.OutcomeStatus` |
| **Q6** | Vốn gọi theo Lịch sử Thoái vốn của Founder | Slice, Drill-down | `TotalRaisedUSD` | `Dim_Founder.FounderPriorExits`, `Dim_Industry.IndustryName` |
| **Q7** | Rủi ro Premature Scaling khi PMF thấp | Dice, Slice | `Fact Startup Count`, `UnitEconomicsScore` | `Dim_Execution.PrematureScaling`, `Dim_Funding.FundingPath` |
| **Q8** | Tần suất Pivots ở nhóm Thành công | Slice, Roll-up | `Pivots` | `Dim_Outcome.OutcomeStatus` (`acquired`, `ipo`) |
| **Q9** | Cơ cấu Nguyên nhân Thất bại theo Ngành | Slice, Pivot | `FailedCount` | `Dim_Industry.IndustryName`, `Dim_Outcome.FailureReason` |
| **Q10** | Tương quan Co-founders & Team Completeness | Dice | `TeamCompletenessScore`, `NCofounders` | `Dim_Founder.TechnicalCofounder` |
| **Q11** | Vốn gọi & Tỷ lệ sống sót theo Tuổi Founder | Slice, Drill-down | `TotalRaisedUSD`, `Survived5yCount` | `Dim_Founder.AgeOfFounder` |
| **Q12** | Tác động của Customer Validation tới Dòng tiền | Dice | `MonthlyBurnRate`, `RunwayMonths` | `Dim_Execution.DidCustomerValidation` |
| **Q13** | Điểm Quy mô Thị trường x Outcome Status | Slice, Pivot | `Fact Startup Count` | `Fact_Startup.MarketSizeScore`, `Dim_Outcome.OutcomeStatus` |
| **Q14** | Nhóm rủi ro tài chính báo động (Burn cao + Runway ngắn) | Dice, Drill-down | `MonthlyBurnRate`, `RunwayMonths`, `Fact Count` | `Dim_Funding.FundingPath` |
| **Q15** | So sánh Tiếp thị & Unit Economics 3 ngành Tech | Roll-up, Slice | `MarketingEffectivenessScore`, `UnitEconomicsScore` | `Dim_Industry.IndustryName` |
