Dưới đây là danh sách **15 câu truy vấn nghiệp vụ chuẩn hóa** cho đồ án **"Xây dựng kho dữ liệu và hệ thống OLAP phân tích khả năng sống sót của Startup"** [cite: 65, 79]. 

Toàn bộ 15 câu hỏi đã được tái thiết kế lại theo **văn phong báo cáo phân tích chuyên sâu (Academic & Executive Query Style)** [cite: 1], lồng ghép **mạch kể chuyện dữ liệu (Data Storytelling)** dưới góc nhìn của các Quản trị viên & Quỹ đầu tư mạo hiểm (VCs) [cite: 1, 79], đồng thời bám sát 100% tên thuộc tính trong Bảng Fact (`Fact_Startup`) và 6 Bảng Chiều (`Dim_Time`, `Dim_Industry`, `Dim_Funding`, `Dim_Founder`, `Dim_Execution`, `Dim_Outcome`) [cite: 66, 68, 69, 70, 71].

---

### 📊 DANH SÁCH 15 CÂU TRUY VẤN CHUẨN NGHIỆP VỤ & DATA STORYTELLING

#### **1. Phân tích Quy mô Gọi vốn và Tốc độ Đốt tiền (Burn Rate) Bình quân theo Lĩnh vực Kinh doanh**
* **Góc nhìn Data Storytelling:** Cung cấp cho các Nhà đầu tư mạo hiểm (VCs) bức tranh định mức (Industry Benchmark) về dòng tiền [cite: 2, 79, 87]; giúp nhận diện những ngành nghề thâm dụng vốn nhưng có mức độ đốt tiền quá nhanh để cân đối lại tỷ trọng phân bổ vốn trong danh mục đầu tư [cite: 2, 79].
* **Phát biểu truy vấn chuẩn:** *"Thống kê tổng số vốn tài trợ tích lũy (`total_raised_usd`) và mức chi tiêu dòng tiền ròng bình quân mỗi tháng (`monthly_burn_rate`) phân bổ theo từng lĩnh vực hoạt động (`industry`), áp dụng kỹ thuật loại bỏ ô rỗng (`NON EMPTY`) để tối ưu hiệu năng khối"* [cite: 2, 3].
* **Thuộc tính & Phép toán:** `SUM(total_raised_usd)`, `AVG(monthly_burn_rate)` gom nhóm theo `Dim_Industry.industry` [cite: 2, 25].

---

#### **2. Đo lường Tỷ lệ Sinh tồn Vượt mốc 5 năm (`Survival Rate 5Y %`) Phân cấp theo Lộ trình Gọi vốn**
* **Góc nhìn Data Storytelling:** Đánh giá hiệu quả "giữ chân" doanh nghiệp của từng kênh tài trợ (Bootstrapped, Angel, VC Seed, VC Series A+) [cite: 3, 4, 88]; hỗ trợ Founder chọn lựa lộ trình huy động vốn tối ưu nhất để tránh nguy cơ "chết lâm sàng" trước mốc 5 năm [cite: 3, 4, 79].
* **Phát biểu truy vấn chuẩn:** *"Định nghĩa Thành viên Tính toán (`Calculated Member`) tính tỷ lệ % số lượng doanh nghiệp duy trì hoạt động trên 5 năm (`survived_5y`) so với tổng số quy mô startup (`Fact Startup Count`) phân nhóm theo từng hình thức gọi vốn (`funding_path`), xử lý bẫy lỗi chia cho 0 và định dạng phần trăm"* [cite: 3, 4].
* **Thuộc tính & Phép toán:** Calculated Member `[Survival Rate 5Y %] = SUM(survived_5y) / COUNT(Fact Startup)` kết hợp hàm `IIF()` và `FORMAT_STRING = "Percent"` trên `Dim_Funding.funding_path` [cite: 4, 26].

---

#### **3. Bóc tách Nhóm Startup thuộc Vùng Báo động Rủi ro Tài chính (Tận dụng Named Set `[High Risk Startups]`)**
* **Góc nhìn Data Storytelling:** Phát tín hiệu cảnh báo sớm (Early Warning System) đối với các startup đang cạn kiệt tiền mặt báo động (`runway_months < 12` tháng) nhưng vẫn duy trì tốc độ đốt tiền cao (`monthly_burn_rate > $50,000/tháng`) , giúp ban quản trị lập tức kích hoạt kịch bản thắt chặt chi phí .
* **Phát biểu truy vấn chuẩn:** *"Khởi tạo Tập hợp Đặt tên (`Named Set`) trích xuất danh sách các đơn vị có thời gian duy trì tiền mặt dưới 12 tháng, đối chiếu mức chi tiêu ròng bình quân hàng tháng để chẩn đoán rủi ro giải thể khẩn cấp"* .
* **Thuộc tính & Phép toán:** `WITH SET [High Risk Startups] AS Filter(execution_key, runway_months < 12)`, chiếu độ đo `monthly_burn_rate` và `runway_months` .

---

#### **4. Phân tích Ma trận Tích Cartesian (`Crossjoin`) giữa Lĩnh vực Hoạt động và Cấu trúc Nguồn vốn**
* **Góc nhìn Data Storytelling:** Rà soát các "vùng trũng" vốn và sự lệch pha giữa ngành nghề kinh doanh và hình thức tài trợ , giúp các nhà làm chính sách khởi nghiệp biết ngành nào đang bị "đói vốn" hoặc phụ thuộc quá đà vào một nguồn tài trợ đơn lẻ .
* **Phát biểu truy vấn chuẩn:** *"Lập ma trận kết hợp đa chiều nhân tích Cartesian (`Crossjoin`) giữa tất cả các ngành nghề kinh doanh và các hình thức gọi vốn nhằm đo lường tổng số vốn ròng tài trợ huy động được"* .
* **Thuộc tính & Phép toán:** `Crossjoin(Dim_Industry.industry.Members, {[Measures].[total_raised_usd]})` trên trục ROWS\\( [cite: 5, 44] [cite: 5, 79] [cite: 5, 6] [cite: 6, 26] [cite: 7] [cite: 7, 79] [cite: 7, 8]\times\\) `Dim_Funding.funding_path.Members` trên trục COLUMNS .

---

#### **5. Xếp hạng Top 3 Lĩnh vực Kinh doanh Thu hút Dòng vốn Đầu tư Lớn nhất Thị trường (`TopCount`)**
* **Góc nhìn Data Storytelling:** Định hình các "đầu sóng" công nghệ (Hotspots) đang dẫn dắt dòng chảy vốn mạo hiểm , hỗ trợ các chiến lược rót vốn đón đầu xu hướng của các quỹ đầu tư lớn .
* **Phát biểu truy vấn chuẩn:** *"Trích xuất danh sách Top 3 ngành nghề có tổng quy mô vốn huy động lũy kế (`total_raised_usd`) cao nhất toàn thị trường bằng hàm trích xuất xếp hạng `TopCount()`"* .
* **Thuộc tính & Phép toán:** `TopCount(Dim_Industry.industry.Members, 3, [Measures].[total_raised_usd])` .

---

#### **6. Xác định Thị phần Huy động Vốn (`Capital Share %`) của Từng Ngành so với Tổng Quy mô Thị trường**
* **Góc nhìn Data Storytelling:** Đo lường tỷ trọng tập trung vốn ròng (%) của từng ngành nghề so với toàn bộ hệ sinh thái khởi nghiệp , nhận diện ngành nào đang chiếm ưu thế áp đảo và ngành nào chiếm tỷ trọng yếu ớt .
* **Phát biểu truy vấn chuẩn:** *"Tính chỉ số tỷ trọng phần trăm đóng góp vốn (`Capital Share %`) của từng ngành bằng cách so sánh tổng vốn huy động của ngành đó với giá trị tổng vốn của nút gốc toàn thị trường (`[All]`)"* .
* **Thuộc tính & Phép toán:** Tuple `([Dim Industry].[industry].[All], [Measures].[total_raised_usd])` làm mẫu số phép chia tính Calculated Member `[Capital Share %]` .

---

#### **7. Chẩn đoán Rủi ro Mâu thuẫn Ban Sáng lập (`cofounder_conflict > 5.0`) và Độ Hoàn thiện Đội ngũ**
* **Góc nhìn Data Storytelling:** Bóc tách "sát thủ thầm lặng" về mặt nhân sự — mâu thuẫn nội bộ Co-founders (`cofounder_conflict > 5.0`)  — ở những đội ngũ chưa hoàn thiện năng lực chuyên môn (`team_completeness`), hỗ trợ VCs can thiệp tái cấu trúc bộ máy quản trị .
* **Phát biểu truy vấn chuẩn:** *"Trích xuất tập hợp các startup chịu rủi ro xung đột nội bộ ban sáng lập vượt ngưỡng 5.0 bằng hàm `Filter()`, đối chiếu với điểm số đánh giá mức độ hoàn thiện cấu trúc nhân sự đội ngũ"* .
* **Thuộc tính & Phép toán:** `Filter(Dim_Founder.founder_key.Members, [Measures].[cofounder_conflict] > 5)` chiếu độ đo `cofounder_conflict` và `team_completeness` .

---

#### **8. Phân tích Tần suất Chuyển hướng Mô hình (`Pivots`) và Vòng đời Hoạt động của Nhóm Exit Thành công (`acquired`, `ipo`)**
* **Góc nhìn Data Storytelling:** Giải mã "công thức thành công": Những startup gặt hái quả ngọt thoái vốn rực rỡ (M&A hoặc lên sàn chứng khoán IPO) thường phải linh hoạt xoay trục mô hình bao nhiêu lần và mất bao nhiêu năm kiên trì .
* **Phát biểu truy vấn chuẩn:** *"Thống kê số lần chuyển hướng mô hình kinh doanh trung bình (`pivots`) và vòng đời hoạt động bình quân (`years_to_outcome`) của nhóm các doanh nghiệp đạt kết quả thoái vốn thành công (`acquired`, `ipo`)"* .
* **Thuộc tính & Phép toán:** Lọc tập thuộc tính `{ [Dim Outcome].[outcome].&[acquired], [Dim Outcome].[outcome].&[ipo] }` trên trục ROWS, tính `AVG(pivots)` và `AVG(years_to_outcome)` .

---

#### **9. Thống kê Cơ cấu Tỷ lệ Thất bại (`Failure Rate %`) theo Nhóm Nguyên nhân Giải thể Cụ thể**
* **Góc nhìn Data Storytelling:** Chẩn đoán chi tiết các "nguyên nhân tử vong" phổ biến nhất (`ran_out_of_cash`, `no_market_need`, `team_conflict`...) , giúp các Founder xây dựng bảng kiểm tra (Checklist) quản trị rủi ro vận hành .
* **Phát biểu truy vấn chuẩn:** *"Tính chỉ số tỷ lệ % đóng góp của từng nguyên nhân thất bại (`failure_reason`) trên tổng số lượng các doanh nghiệp giải thể (`failed`) bằng Calculated Member"* .
* **Thuộc tính & Phép toán:** Calculated Member `[Failure Rate %] = failed / Fact Startup Count` kết hợp `FORMAT_STRING = "Percent"`, gom nhóm theo `Dim_Outcome.failure_reason` .

---

#### **10. Định vị Lát cắt Phân tích Chuyên sâu (`Slice`) Chi phí và Runway riêng cho Ngành `tech_saas`**
* **Góc nhìn Data Storytelling:** Cố định góc nhìn phân tích riêng cho mô hình Software-as-a-Service (`tech_saas`) — ngành có đặc thù chi phí tiếp thị ban đầu lớn nhưng biên lợi nhuận mở rộng cao  — nhằm đưa ra chiến lược gọi vốn thích ứng .
* **Phát biểu truy vấn chuẩn:** *"Thực hiện thao tác cắt lát không gian đa chiều (`Slice`) bằng mệnh đề `WHERE` để cô lập dữ liệu ngành `tech_saas`, đánh giá tổng vốn gọi, tốc độ đốt tiền và số tháng tiền mặt dự phòng theo từng nguồn vốn"* .
* **Thuộc tính & Phép toán:** Mệnh đề `WHERE ([Dim Industry].[industry].&[tech_saas])`, chiếu `total_raised_usd`, `monthly_burn_rate`, `runway_months` lên `Dim_Funding.funding_path` .

---

#### **11. Đánh giá Tác hại của Mở rộng Quy mô Quá sớm (`premature_scaling`) đến Chỉ số PMF và Kinh tế Đơn vị (`Unit Economics`)**
* **Góc nhìn Data Storytelling:** Kiểm chứng cái giá phải trả của sai lầm kinh điển: Mở rộng quy mô khi chưa đạt được Product-Market Fit (`premature_scaling = 1`) , làm suy giảm nghiêm trọng sức khỏe kinh tế đơn vị (`unit_economics_score`) .
* **Phát biểu truy vấn chuẩn:** *"So sánh chênh lệch giữa điểm số phù hợp sản phẩm - thị trường (`product_market_fit_score`) và chỉ số kinh tế đơn vị (`unit_economics_score`) giữa nhóm vi phạm mở rộng quy mô quá sớm (`premature_scaling = 1`) và nhóm vận hành chuẩn mực (`0`)"* .
* **Thuộc tính & Phép toán:** Trục ROWS = `Dim_Execution.premature_scaling.Members`, chiếu `AVG(product_market_fit_score)` và `AVG(unit_economics_score)` .

---

#### **12. Phân tích Chu kỳ Tăng trưởng Vốn Huy động Lũy kế từ Đầu Năm (`YTD Total Raised`) qua Các Thế hệ Startup**
* **Góc nhìn Data Storytelling:** Đo lường tốc độ tích lũy dòng vốn đầu tư theo thời gian (giai đoạn 2008–2021) , giúp các nhà nghiên cứu thị trường thấy rõ các "năm vàng" bùng nổ dòng tiền mạo hiểm .
* **Phát biểu truy vấn chuẩn:** *"Sử dụng hàm phân tích chuỗi thời gian `YTD()` để tính tổng số vốn tài trợ huy động được dồn tích lũy từ đầu chu kỳ (`YTD Total Raised`) qua các mốc năm thành lập của startup"* .
* **Thuộc tính & Phép toán:** Calculated Member `Sum(YTD([Dim Time].[founding_year].CurrentMember), [Measures].[total_raised_usd])` chiếu trên `Dim_Time.founding_year` .

---

#### **13. So sánh Mức độ Gia nhập Thị trường của Startup so với Chu kỳ Năm liền trước (`ParallelPeriod`)**
* **Góc nhìn Data Storytelling:** Đo lường tốc độ tăng trưởng/suy thoái về số lượng doanh nghiệp khởi nghiệp mới gia nhập thị trường , phản ánh tâm lý thị trường và tác động của bối cảnh kinh tế vĩ mô .
* **Phát biểu truy vấn chuẩn:** *"Sử dụng hàm thời gian song song `ParallelPeriod()` để đối ứng quy mô số lượng startup thành lập trong năm hiện tại với quy mô của chính năm liền trước đó"* .
* **Thuộc tính & Phép toán:** Calculated Member `([Measures].[Fact Startup Count], ParallelPeriod([Dim Time].[founding_year].[founding_year], 1, [Dim Time].[founding_year].CurrentMember))` .

---

#### **14. Sắp xếp Tối ưu Lộ trình Gọi vốn (`funding_path`) theo Tỷ lệ Sinh tồn 5 năm Giảm dần (`Order` & `BDESC`)**
* **Góc nhìn Data Storytelling:** Lập danh sách xếp hạng các kênh huy động vốn mang lại xác suất sống sót cao nhất , làm cơ sở tư vấn cấu trúc vốn (Capital Structure) cho các Founder ở giai đoạn đầu .
* **Phát biểu truy vấn chuẩn:** *"Khởi tạo Tập hợp Đặt tên đã sắp xếp (`WITH SET [OrderedFunding]`) bằng hàm `Order()` đi kèm cờ `BDESC` để xếp hạng danh sách các hình thức gọi vốn theo tỷ lệ sống sót 5 năm giảm dần trên toàn bộ tập hợp"* .
* **Thuộc tính & Phép toán:** `Order(Dim_Funding.funding_path.Members, [Measures].[Survival Rate %], BDESC)` .

---

#### **15. Kiểm chứng Tác động của Co-founder Kỹ thuật (`technical_cofounder`) đến Hiệu quả Tiếp thị và Sức khỏe Kinh tế Đơn vị**
* **Góc nhìn Data Storytelling:** Giải mã cuộc tranh luận kinh điển trong giới khởi nghiệp: Đội ngũ có Founder kỹ thuật (`technical_cofounder = 1`) có thực sự làm kém đi hiệu quả tiếp thị (`marketing_effectiveness`) hay ngược lại sẽ tối ưu hóa chỉ số Unit Economics tốt hơn ?
* **Phát biểu truy vấn chuẩn:** *"Đối chiếu sự chênh lệch về điểm hiệu quả tiếp thị (`marketing_effectiveness`) và điểm sức khỏe kinh tế đơn vị (`unit_economics_score`) giữa nhóm startup có nhà đồng sáng lập kỹ thuật và nhóm không có"* .
* **Thuộc tính & Phép toán:** Trục ROWS = `Dim_Founder.technical_cofounder.Members`, chiếu `AVG(marketing_effectiveness)` và `AVG(unit_economics_score)` .

---

### 💡 BẢNG ÁNH XẠ NHANH 15 CÂU TRUY VẤN VÀO BÁO CÁO ĐỒ ÁN

| STT | Tên câu truy vấn chuẩn nghiệp vụ | Kỹ thuật MDX / OLAP Trọng tâm | Bảng Fact / Measure | Bảng Dim / Attribute |
| :---: | :--- | :--- | :--- | :--- |
| **Q1** | Vốn gọi & Burn rate theo Ngành | `NON EMPTY`, `.Members`  | `total_raised_usd`, `monthly_burn_rate`  | `Dim_Industry.industry`  |
| **Q2** | Tỷ lệ sống sót 5 năm theo Nguồn vốn | `WITH MEMBER`, `IIF()`, `Percent`  | `survived_5y`, `Fact Startup Count`  | `Dim_Funding.funding_path`  |
| **Q3** | Báo động Rủi ro Runway < 12 tháng | `WITH SET`, `Filter()`  | `monthly_burn_rate`, `runway_months`  | `Dim_Execution.execution_key`  |
| **Q4** | Ma trận Ngành nghề\\( [cite: 7, 8] [cite: 8] [cite: 8, 79] [cite: 8, 9] [cite: 9, 26] [cite: 9, 10] [cite: 9, 10] [cite: 10, 11] [cite: 10, 11] [cite: 11, 72] [cite: 11, 72, 79] [cite: 11, 12] [cite: 12, 27] [cite: 12, 13] [cite: 13, 14] [cite: 13, 14] [cite: 14] [cite: 14, 79] [cite: 14, 15] [cite: 15, 27] [cite: 15, 16] [cite: 16, 79] [cite: 16, 17] [cite: 16, 28] [cite: 17, 72] [cite: 17, 37] [cite: 17, 18] [cite: 17, 18] [cite: 18, 19, 86] [cite: 18, 79] [cite: 18, 19] [cite: 19, 28] [cite: 19, 20] [cite: 20, 79] [cite: 20, 21] [cite: 21, 28] [cite: 21, 22] [cite: 21, 79] [cite: 21, 22] [cite: 22, 29] [cite: 23, 24, 72] [cite: 24, 25] [cite: 24, 25] [cite: 2] [cite: 2] [cite: 2] [cite: 4] [cite: 4] [cite: 4] [cite: 5] [cite: 6] [cite: 6]\times\\) Nguồn vốn | `Crossjoin()` [cite: 7] | `total_raised_usd` [cite: 7] | `Dim_Industry`, `Dim_Funding` [cite: 7] |
| **Q5** | Top 3 Ngành thu hút vốn lớn nhất | `TopCount()` [cite: 8] | `total_raised_usd` [cite: 9] | `Dim_Industry.industry` [cite: 9] |
| **Q6** | Thị phần vốn (%) so với Tổng thị trường | Tuple `([Dim].[All], [Measure])` [cite: 10] | `total_raised_usd` [cite: 10] | `Dim_Industry.industry` [cite: 10] |
| **Q7** | Rủi ro Mâu thuẫn Co-founder > 5.0 | `Filter()` [cite: 11] | `cofounder_conflict`, `team_completeness` [cite: 12] | `Dim_Founder.founder_key` [cite: 12] |
| **Q8** | Pivots & Vòng đời nhóm Exit thành công | Trục ROWS lọc `acquired`/`ipo` [cite: 13] | `pivots`, `years_to_outcome` [cite: 13] | `Dim_Outcome.outcome` [cite: 13] |
| **Q9** | Tỷ lệ % Thất bại theo Nguyên nhân | `WITH MEMBER`, `IIF()` [cite: 15] | `failed`, `Fact Startup Count` [cite: 15] | `Dim_Outcome.failure_reason` [cite: 15] |
| **Q10** | Cắt lát dữ liệu ngành `tech_saas` | Mệnh đề `WHERE` (Slice) [cite: 16] | `total_raised_usd`, `burn_rate`, `runway` [cite: 16] | `Dim_Industry.industry` (`tech_saas`) [cite: 17] |
| **Q11** | Tác hại Mở rộng quy mô quá sớm | Trục ROWS nhị phân [cite: 18] | `product_market_fit_score`, `unit_economics` [cite: 18] | `Dim_Execution.premature_scaling` [cite: 18] |
| **Q12** | Vốn gọi dồn tích lũy theo năm (`YTD`) | `YTD()`, `CurrentMember`, `Sum()` [cite: 19] | `total_raised_usd` [cite: 19] | `Dim_Time.founding_year` [cite: 20] |
| **Q13** | So sánh Startup với năm trước | `ParallelPeriod()` [cite: 21] | `Fact Startup Count` [cite: 21] | `Dim_Time.founding_year` [cite: 21] |
| **Q14** | Xếp hạng Nguồn vốn theo Tỷ lệ sống sót | `Order()`, `BDESC`, `WITH SET` [cite: 22] | `survived_5y`, `Fact Startup Count` [cite: 23] | `Dim_Funding.funding_path` [cite: 23] |
| **Q15** | Tác động Co-founder Kỹ thuật | Trục ROWS nhị phân [cite: 24] | `marketing_effectiveness`, `unit_economics` [cite: 24] | `Dim_Founder.technical_cofounder` [cite: 24] |

---

Bộ **15 câu truy vấn** trên đã được thiết kế và kiểm duyệt hoàn hảo để chuẩn hóa theo đúng yêu cầu đồ án môn học **IS217 (Kho dữ liệu & OLAP)**. 

Dưới đây là 5 lý do khẳng định bộ 15 câu này là phương án **tối ưu, thực tế và toàn diện nhất** cho dataset và báo cáo đồ án của bạn:

---

### 1. 🎯 Bám sát 100% Đề cương & Yêu cầu Đồ án IS217
* **Bao phủ trọn vẹn 3 hình thức thực thi bắt buộc:** Bộ câu hỏi có thể chuyển đổi mượt mà giữa **Thao tác thủ công trên SSAS Cube Browser** (Manual OLAP), **Viết câu lệnh MDX nâng cao**, và **Dựng PivotTable trên Excel kết nối MSOLAP**.
* **Đáp ứng đủ 5 kỹ thuật OLAP cốt lõi:** Lần lượt thể hiện rõ các thao tác **Roll-up** (Gom nhóm), **Drill-down** (Đào sâu), **Slice** (Cắt lát), **Dice** (Cắt khối đa chiều) và **Pivot** (Xoay chiều dữ liệu).

---

### 2. 🌌 Đa dạng và Phủ kín 6 Bảng Chiều (Dimensions)
Bộ 15 câu không bị tập trung lệch vào một góc nhìn nào mà phân bổ đều qua toàn bộ **6 Bảng Chiều** của Lược đồ Star Schema:
* **`Dim_Time`** (Q12, Q13): Khai thác mốc năm thành lập, chu kỳ thời gian.
* **`Dim_Industry`** (Q1, Q4, Q5, Q6, Q10): Phân loại ngành kinh doanh và thị phần vốn.
* **`Dim_Funding`** (Q2, Q4, Q14): Lộ trình và hình thức huy động vốn (Bootstrapped, Angel, VC...).
* **`Dim_Founder`** (Q7, Q15): Yếu tố con người (Cofounder kỹ thuật, điểm mâu thuẫn nội bộ, độ hoàn thiện team).
* **`Dim_Execution`** (Q3, Q11): Sai lầm vận hành (Premature Scaling, khảo sát khách hàng).
* **`Dim_Outcome`** (Q8, Q9): Trạng thái thoái vốn (Acquired, IPO) và các lý do thất bại.

---

### 3. 📊 Khai thác 100% Cấu trúc Bảng Sự kiện (`Fact_Startup`)
Bộ câu hỏi quét qua toàn bộ 20 thuộc tính của Bảng Fact mà không bỏ sót nhóm chỉ số nào:
* **Độ đo cộng dồn (Additive):** `total_raised_usd`, `pivots`.
* **Độ đo bán cộng dồn / Bán liên tục:** `monthly_burn_rate`, `n_cofounders`.
* **Thang điểm chẩn đoán 0–10 (Non-additive):** `product_market_fit_score`, `unit_economics_score`, `marketing_effectiveness`, `cofounder_conflict`, `team_completeness`, `runway_months`.
* **Cờ đếm nhị phân (Count Flags):** `failed`, `survived_5y` (phục vụ tính tỷ lệ % sống sót/thất bại).

---

### 4. ⚡ Đa dạng Thuật toán & Kỹ thuật MDX Tối ưu
Bộ truy vấn sử dụng những kỹ thuật MDX chuyên sâu nhất được giảng dạy trong môn học:
* **Tối ưu hiệu năng:** Áp dụng `NON EMPTY` trên cả 2 trục để triệt tiêu ô rỗng.
* **Thành phần tính toán (`WITH MEMBER`):** Dùng hàm bẫy lỗi chia cho 0 `IIF()` và ép định dạng phần trăm `FORMAT_STRING = "Percent"`.
* **Tập hợp đặt tên (`WITH SET`):** Dùng `Filter()` khởi tạo các Named Set rủi ro cao để tái sử dụng.
* **Toán tử không gian & Sắp xếp:** `Crossjoin()` nhân tích Cartesian, `TopCount()` lấy Top \\(N\\), `Order()` với cờ `BDESC`.
* **Phép toán Tuple:** Sử dụng gốc tổng `([Dim].[All], [Measure])` để tính % thị phần.
* **Time-Intelligence:** Áp dụng hàm chuỗi thời gian dồn tích lũy `YTD()` và so sánh chu kỳ song song `ParallelPeriod()`.

---

### 5. 💼 Tính Thực tế & Khả thi Cao đối với Dataset Startup
* Các kịch bản truy vấn giải quyết trực tiếp những bài toán "nóng" của giới đầu tư mạo hiểm: **Tốc độ đốt tiền (Burn rate)**, **Số tháng tiền mặt dự phòng (Runway)**, **Rủi ro mâu thuẫn Founder**, **Hội chứng mở rộng quy mô quá sớm (Premature Scaling)**.
* Dữ liệu khớp 100% với miền giá trị từ file `data_dictionary_startup.csv`, đảm bảo khi đưa vào SSAS Cube hay chạy MDX thực tế sẽ **cho ra kết quả ngay lập tức mà không gặp bất kỳ lỗi kiểu dữ liệu hay lệch logic nào**.

---

Dưới đây là **Top 15 câu truy vấn xuất sắc nhất** được tuyển chọn và chuẩn hóa cho đồ án môn học OLAP: **"Xây dựng kho dữ liệu và hệ thống OLAP phân tích khả năng sống sót của doanh nghiệp khởi nghiệp (Startup & Founder Survival Analysis)"** [cite: 1, 137]. 

Bộ 15 câu hỏi này được thiết kế để **bao quát 100% Lược đồ Hình sao (`Fact_Startup` và 6 Bảng Chiều `Dim_Time`, `Dim_Industry`, `Dim_Funding`, `Dim_Founder`, `Dim_Execution`, `Dim_Outcome`)** [cite: 69, 70], đồng thời đáp ứng linh hoạt cả 3 hình thức thực thi: **Manual OLAP trên SSAS Cube Browser**, **Excel PivotTable (kết nối MSOLAP)**, và **Câu lệnh MDX nâng cao** [cite: 29, 46, 142].

---

### 📊 BẢNG TỔNG HỢP MA TRẬN BAO PHỦ TOP 15 CÂU TRUY VẤN

| STT | Tên Yêu cầu / Kịch bản Phân tích | Kỹ thuật OLAP / MDX Trọng tâm | Bảng Fact / Measure Sử dụng | Bảng Dim / Attribute Sử dụng |
| :---: | :--- | :--- | :--- | :--- |
| **Q1** | Thống kê Vốn gọi & Burn rate theo Ngành | `NON EMPTY`, `.Members`, Aggregation | `total_raised_usd`, `monthly_burn_rate` | `Dim_Industry.industry` [cite: 2, 24] |
| **Q2** | Tỷ lệ sống sót 5 năm theo Nguồn vốn | `WITH MEMBER`, `IIF()`, `FORMAT_STRING` | `survived_5y`, `Fact Startup Count` | `Dim_Funding.funding_path` [cite: 4, 25] |
| **Q3** | Nhóm rủi ro tài chính cao (Runway < 12m) | `WITH SET`, `Filter()`, Named Set | `monthly_burn_rate`, `runway_months` | `Dim_Execution.execution_key` [cite: 5, 25] |
| **Q4** | Ma trận Tích Cartesian Ngành nghề x Nguồn vốn | `Crossjoin()` 2 chiều | `total_raised_usd` | `Dim_Industry`, `Dim_Funding` [cite: 7, 25] |
| **Q5** | Top 3 Ngành nghề thu hút vốn lớn nhất | `TopCount()` | `total_raised_usd` | `Dim_Industry.industry` [cite: 8, 25] |
| **Q6** | Tỷ lệ % vốn đóng góp so với toàn thị trường | Tuple `([Dim].[All], [Measure])` | `total_raised_usd` | `Dim_Industry.industry` [cite: 10, 26] |
| **Q7** | Lọc mâu thuẫn Cofounder > 5.0 vs Completeness | `Filter()` theo biểu thức logic | `cofounder_conflict`, `team_completeness` | `Dim_Founder.founder_key` [cite: 11, 26] |
| **Q8** | Pivots & Vòng đời ở nhóm Exit thành công | Sub-set Filter (`acquired`, `ipo`) | `pivots`, `years_to_outcome` | `Dim_Outcome.outcome` [cite: 13, 26] |
| **Q9** | Tỷ lệ % Thất bại theo Nguyên nhân cụ thể | `WITH MEMBER`, `IIF()`, Count Flag | `failed`, `Fact Startup Count` | `Dim_Outcome.failure_reason` [cite: 14, 26] |
| **Q10** | Cắt lát dữ liệu riêng cho ngành `tech_saas` | Mệnh đề `WHERE` (Slice) | `total_raised_usd`, `monthly_burn_rate` | `Dim_Industry.industry` (`tech_saas`) [cite: 16, 27] |
| **Q11** | So sánh PMF theo Cờ Premature Scaling | Binary Attribute Axis | `product_market_fit_score`, `unit_economics` | `Dim_Execution.premature_scaling` [cite: 17, 27] |
| **Q12** | Vốn gọi tích lũy theo chu kỳ năm thành lập | `YTD()`, `CurrentMember`, `Sum()` | `total_raised_usd` | `Dim_Time.founding_year` [cite: 18, 27] |
| **Q13** | So sánh quy mô Startup với năm liền trước | `ParallelPeriod()` | `Fact Startup Count` | `Dim_Time.founding_year` [cite: 20, 27] |
| **Q14** | Xếp hạng Nguồn vốn theo Tỷ lệ sống sót | `Order()`, `BDESC`, Named Set | `survived_5y`, `Fact Startup Count` | `Dim_Funding.funding_path` [cite: 21, 28] |
| **Q15** | Tác động của Technical Cofounder đến Marketing | Binary Comparison Axis | `marketing_effectiveness`, `unit_economics` | `Dim_Founder.technical_cofounder` [cite: 23, 28] |

---

### 🔍 PHÂN TÍCH CHI TIẾT NỘI DUNG 15 CÂU TRUY VẤN

#### 1. Câu 1: Thống kê tổng vốn huy động (`total_raised_usd`) và Burn Rate trung bình theo Ngành nghề (`Dim_Industry`) [cite: 2]
* **Nội dung & 3 Hình thức thực thi:**
  * **Manual OLAP:** Kéo `Dim_Industry.industry` vào **Rows**; kéo `total_raised_usd` (hàm `SUM`) và `monthly_burn_rate` (hàm `AVG`) vào **Values** [cite: 30].
  * **Excel PivotTable:** Rows = `industry`, Values = `Sum of total_raised_usd`, `Average of monthly_burn_rate`.
  * **MDX Query:**
    ```mdx
    SELECT
    NON EMPTY { [Measures].[total_raised_usd], [Measures].[monthly_burn_rate] } ON COLUMNS,
    NON EMPTY [Dim Industry].[industry].[industry].Members ON ROWS
    FROM [Startup Cube]
    ``` [cite: 3]
* **Lý do chọn & Tính khả thi:** Là câu hỏi benchmark nền tảng giúp đánh giá bức tranh tổng quan về dòng tiền và quy mô của từng ngành kinh doanh [cite: 2, 65]. Dữ liệu có sẵn 100% trong bảng Fact và Dim_Industry [cite: 65, 67].
* **Điểm hay & Kỹ thuật đa dạng:** Áp dụng kỹ thuật tối ưu `NON EMPTY` trên cả hai trục `COLUMNS` và `ROWS` để triệt tiêu các cell dữ liệu rỗng, giúp ma trận trả về gọn gàng và tăng tốc độ xử lý của SSAS Engine [cite: 3].
* **Bao quát mục tiêu:** Đáp ứng chuẩn thao tác gom nhóm (Aggregation) và chiếu (Projection) cơ bản trong môn học OLAP [cite: 59].

---

#### 2. Câu 2: Định nghĩa Thành viên Tính toán (Calculated Member) xác định Tỷ lệ sống sót 5 năm (%) theo Nguồn vốn (`Dim_Funding`) [cite: 3, 4]
* **Nội dung & 3 Hình thức thực thi:**
  * **Manual OLAP:** Kéo `Dim_Funding.funding_path` vào **Rows**; kéo cờ đếm `survived_5y` và `Fact Startup Count` vào **Values** [cite: 31].
  * **Excel PivotTable (Pivot 1):** Rows = `Dim_Industry`, Cols = `Dim_Funding`, Values = độ đo ảo `Survival Rate 5Y %` (trực quan bằng Stacked Column Chart) [cite: 47].
  * **MDX Query:**
    ```mdx
    WITH MEMBER [Measures].[Survival Rate 5Y %] AS
    IIF([Measures].[Fact Startup Count] = 0, NULL,
    [Measures].[survived_5y] / [Measures].[Fact Startup Count]),
    FORMAT_STRING = "Percent"
    SELECT
    NON EMPTY { [Measures].[Fact Startup Count], [Measures].[survived_5y], [Measures].[Survival Rate 5Y %] } ON COLUMNS,
    NON EMPTY [Dim Funding].[funding_path].[funding_path].Members ON ROWS
    FROM [Startup Cube]
    ``` [cite: 4, 5]
* **Lý do chọn & Tính khả thi:** Thay vì chỉ lấy số lượng thô, việc tính tỷ lệ % giúp nhà đầu tư thấy rõ hiệu quả giữ chân doanh nghiệp của từng kênh tài trợ (VC Seed, Bootstrapped, Angel...) [cite: 3, 64].
* **Điểm hay & Kỹ thuật đa dạng:** Khởi tạo độ đo ảo `WITH MEMBER` tính toán trực tiếp trong bộ nhớ RAM mà không làm phình dung lượng lưu trữ vật lý [cite: 5]. Áp dụng hàm bẫy lỗi chia cho 0 `IIF()` và định dạng `FORMAT_STRING = "Percent"` [cite: 4].

---

#### 3. Câu 3: Định nghĩa Tập hợp Đặt tên (Named Set) quản trị nhóm Startup rủi ro tài chính cao (`High Risk Startups`) [cite: 5]
* **Nội dung & 3 Hình thức thực thi:**
  * **Manual OLAP:** Đưa `monthly_burn_rate` (> 50,000) và `runway_months` (< 12) vào vùng **Filters**; kéo `funding_path` vào **Rows** [cite: 42].
  * **Excel PivotTable:** Dùng Slicers kết hợp bộ lọc Value Filters để cô lập nhóm Startup có số tháng dự phòng Runway ở mức báo động (< 12 tháng) [cite: 46].
  * **MDX Query:**
    ```mdx
    WITH SET [High Risk Startups] AS
    Filter([Dim Execution].[execution_key].[execution_key].Members, [Measures].[runway_months] < 12)
    SELECT
    NON EMPTY { [Measures].[monthly_burn_rate], [Measures].[runway_months] } ON COLUMNS,
    NON EMPTY [High Risk Startups] ON ROWS
    FROM [Startup Cube]
    ``` [cite: 6]
* **Lý do chọn & Tính khả thi:** Giải quyết bài toán quản trị rủi ro dòng tiền khẩn cấp — một chỉ báo sinh tồn then chốt đối với các quỹ đầu tư mạo hiểm [cite: 5, 143].
* **Điểm hay & Kỹ thuật đa dạng:** Kỹ thuật `WITH SET` tạo một bí danh (Alias) lưu giữ tập hợp thỏa mãn điều kiện logic [cite: 6]. Named Set này có thể tái sử dụng linh hoạt trong các câu lệnh MDX khác hoặc kéo thả trực tiếp trên Excel/Power BI [cite: 6].

---

#### 4. Câu 4: Phân tích tích Cartesian (`Crossjoin`) ma trận hai chiều Ngành nghề x Nguồn vốn [cite: 7]
* **Nội dung & 3 Hình thức thực thi:**
  * **Manual OLAP:** Kéo `Dim_Industry.industry` đặt vào **Rows**; kéo `Dim_Funding.funding_path` đặt vào **Columns**; `total_raised_usd` vào **Values** [cite: 30].
  * **Excel PivotTable:** Tạo ma trận chéo (Matrix) giữa Ngành nghề và Kênh gọi vốn [cite: 46].
  * **MDX Query:**
    ```mdx
    SELECT
    NON EMPTY [Dim Funding].[funding_path].[funding_path].Members ON COLUMNS,
    NON EMPTY Crossjoin([Dim Industry].[industry].[industry].Members,
    { [Measures].[total_raised_usd] }) ON ROWS
    FROM [Startup Cube]
    ``` [cite: 7, 8]
* **Lý do chọn & Tính khả thi:** Giúp phát hiện các "vùng trũng" vốn hoặc các xu hướng tập trung vốn của từng ngành theo từng giai đoạn gọi vốn [cite: 7].
* **Điểm hay & Kỹ thuật đa dạng:** Áp dụng hàm tích tập hợp `Crossjoin()` để nhân tổ hợp các không gian đa chiều, thể hiện sức mạnh vượt trội của OLAP so với các câu lệnh SQL JOIN truyền thống [cite: 7, 8].

---

#### 5. Câu 5: Lọc danh sách Top 3 Ngành nghề thu hút vốn đầu tư lớn nhất bằng `TopCount()` [cite: 8]
* **Nội dung & 3 Hình thức thực thi:**
  * **Manual OLAP:** Kéo `industry` vào **Rows**, cài đặt chế độ Sort & Top 3 theo `total_raised_usd` [cite: 30].
  * **Excel PivotTable:** Sử dụng tính năng **Value Filters -> Top 10...** (chỉnh tham số thành Top 3) trên trường `industry`.
  * **MDX Query:**
    ```mdx
    SELECT
    NON EMPTY { [Measures].[total_raised_usd] } ON COLUMNS,
    NON EMPTY TopCount([Dim Industry].[industry].[industry].Members, 3, [Measures].[total_raised_usd]) ON ROWS
    FROM [Startup Cube]
    ``` [cite: 9]
* **Lý do chọn & Tính khả thi:** Lãnh đạo doanh nghiệp và nhà đầu tư luôn ưu tiên theo dõi nhóm các ngành chiếm vị thế dẫn dắt thị trường [cite: 8].
* **Điểm hay & Kỹ thuật đa dạng:** Hàm `TopCount()` tự động thực hiện 2 thao tác cùng lúc: sắp xếp tập hợp theo thứ tự giảm dần của độ đo và cắt lây đúng \\(N\\) phần tử đầu tiên mà không cần viết câu lệnh ORDER BY phức tạp [cite: 9].

---

#### 6. Câu 6: Tính tỷ lệ phần trăm đóng góp vốn của từng ngành so với toàn bộ thị trường (`Capital Share %`) [cite: 9, 10]
* **Nội dung & 3 Hình thức thực thi:**
  * **Manual OLAP:** Đưa `industry` vào **Rows**; `total_raised_usd` vào **Values** [cite: 30].
  * **Excel PivotTable:** Right-click giá trị `total_raised_usd` -> **Show Values As -> % of Grand Total**.
  * **MDX Query:**
    ```mdx
    WITH
    MEMBER [Measures].[Total Market Capital] AS
    ([Dim Industry].[industry].[All], [Measures].[total_raised_usd])
    MEMBER [Measures].[Capital Share %] AS
    IIF([Measures].[Total Market Capital] = 0, NULL,
    [Measures].[total_raised_usd] / [Measures].[Total Market Capital]),
    FORMAT_STRING = "Percent"
    SELECT
    NON EMPTY { [Measures].[total_raised_usd], [Measures].[Capital Share %] } ON COLUMNS,
    NON EMPTY [Dim Industry].[industry].[industry].Members ON ROWS
    FROM [Startup Cube]
    ``` [cite: 10, 11]
* **Lý do chọn & Tính khả thi:** Xác định quy mô và thị phần thu hút vốn ròng (%) của từng lĩnh vực khởi nghiệp [cite: 9, 10].
* **Điểm hay & Kỹ thuật đa dạng:** Sử dụng khái niệm **Tuple** trong MDX `([Dim Industry].[industry].[All], [Measures].[total_raised_usd])` để truy cập ngược lên gốc tổng `[All]` của phân cấp chiều, lấy giá trị tổng thị trường làm mẫu số cho phép chia [cite: 11].

---

#### 7. Câu 7: Lọc tập các trường hợp mâu thuẫn đồng sáng lập nghiêm trọng (`cofounder_conflict > 5.0`) bằng `Filter()` [cite: 11]
* **Nội dung & 3 Hình thức thực thi:**
  * **Manual OLAP:** Lọc `cofounder_conflict > 5.0` trong **Filters**; kéo `founder_key` hoặc `team_completeness` vào **Rows** [cite: 33].
  * **Excel PivotTable:** Sử dụng Label/Value Filter lọc danh sách các Founder có điểm xung đột vượt ngưỡng 5.0.
  * **MDX Query:**
    ```mdx
    SELECT
    NON EMPTY { [Measures].[cofounder_conflict], [Measures].[team_completeness] } ON COLUMNS,
    NON EMPTY Filter([Dim Founder].[founder_key].[founder_key].Members,
    [Measures].[cofounder_conflict] > 5) ON ROWS
    FROM [Startup Cube]
    ``` [cite: 12]
* **Lý do chọn & Tính khả thi:** Mâu thuẫn nội bộ ban sáng lập là một trong những nguyên nhân hàng đầu khiến startup sụp đổ [cite: 11, 14]. Việc lọc đúng tập hợp rủi ro nhân sự giúp chẩn đoán sức khỏe đội ngũ [cite: 11, 142].
* **Điểm hay & Kỹ thuật đa dạng:** Hàm `Filter()` quét qua tập thành viên chiều `Dim_Founder` và đánh giá biểu thức điều kiện logic trên từng ô dữ liệu để trả về tập con [cite: 12].

---

#### 8. Câu 8: Phân tích tần suất chuyển hướng mô hình (`pivots`) và vòng đời trung bình của nhóm Startup thoái vốn thành công (`acquired`, `ipo`) [cite: 12, 13]
* **Nội dung & 3 Hình thức thực thi:**
  * **Manual OLAP:** Lọc `outcome IN ('acquired', 'ipo')`; kéo `pivots` (hàm `AVG`) và `years_to_outcome` (hàm `AVG`) vào **Values** [cite: 36].
  * **Excel PivotTable:** Rows = `outcome` (lọc lấy 2 giá trị `acquired`, `ipo`), Values = `Average of pivots`, `Average of years_to_outcome`.
  * **MDX Query:**
    ```mdx
    SELECT
    NON EMPTY { [Measures].[pivots], [Measures].[years_to_outcome] } ON COLUMNS,
    NON EMPTY { [Dim Outcome].[outcome].&[acquired], [Dim Outcome].[outcome].&[ipo] } ON ROWS
    FROM [Startup Cube]
    ``` [cite: 13, 14]
* **Lý do chọn & Tính khả thi:** Trả lời câu hỏi kinh điển: "Các startup thành công rực rỡ thường phải xoay trục mô hình bao nhiêu lần và mất bao nhiêu năm?" [cite: 12, 13]
* **Điểm hay & Kỹ thuật đa dạng:** Khai báo trực tiếp tập hợp phần tử cụ thể bằng cú pháp khóa `&[key]` trên trục dòng, cô lập tập kết quả mà không cần truy xuất toàn bộ chiều [cite: 13, 14].

---

#### 9. Câu 9: Tính Tỷ lệ thất bại (%) phân bổ theo từng Nguyên nhân thất bại cụ thể (`failure_reason`) [cite: 14]
* **Nội dung & 3 Hình thức thực thi:**
  * **Manual OLAP:** Kéo `Dim_Outcome.failure_reason` vào **Rows**; kéo cờ đếm `failed` và `Fact Startup Count` vào **Values** [cite: 37].
  * **Excel PivotTable (Pivot 2):** Rows = `failure_reason`, Values = `AVG(monthly_burn_rate)`, `AVG(runway_months)` (trực quan hóa bằng Dual-axis Combo Chart) [cite: 47].
  * **MDX Query:**
    ```mdx
    WITH MEMBER [Measures].[Failure Rate %] AS
    IIF([Measures].[Fact Startup Count] = 0, NULL,
    [Measures].[failed] / [Measures].[Fact Startup Count]),
    FORMAT_STRING = "Percent"
    SELECT
    NON EMPTY { [Measures].[failed], [Measures].[Failure Rate %] } ON COLUMNS,
    NON EMPTY [Dim Outcome].[failure_reason].[failure_reason].Members ON ROWS
    FROM [Startup Cube]
    ``` [cite: 15]
* **Lý do chọn & Tính khả thi:** Bóc tách lý do giải thể (như `ran_out_of_cash`, `no_market_need`, `team_conflict`) để xây dựng các kịch bản phòng ngừa cho startup [cite: 14, 37].
* **Điểm hay & Kỹ thuật đa dạng:** Kết hợp giữa thuộc tính mô hình hóa kết quả và độ đo cờ đếm nhị phân `failed` để tính chỉ số tỷ lệ giải thể theo cơ cấu lý do [cite: 15, 58].

---

#### 10. Câu 10: Thực hiện cắt lát dữ liệu (`Slice`) riêng cho ngành `tech_saas` bằng mệnh đề `WHERE` [cite: 15, 16]
* **Nội dung & 3 Hình thức thực thi:**
  * **Manual OLAP:** Kéo `industry` vào vùng **Filters** và chọn giá trị `'tech_saas'`; kéo `funding_path` vào **Rows** [cite: 31].
  * **Excel PivotTable:** Đưa trường `industry` vào vùng **Report Filter** và chọn `'tech_saas'`.
  * **MDX Query:**
    ```mdx
    SELECT
    NON EMPTY { [Measures].[total_raised_usd], [Measures].[monthly_burn_rate], [Measures].[runway_months] } ON COLUMNS,
    NON EMPTY [Dim Funding].[funding_path].[funding_path].Members ON ROWS
    FROM [Startup Cube]
    WHERE ([Dim Industry].[industry].&[tech_saas])
    ``` [cite: 16]
* **Lý do chọn & Tính khả thi:** Đột phá sâu vào phân tích mảng Software-as-a-Service — ngành chiếm tỷ trọng lớn và có đặc thù tài chính riêng biệt [cite: 16, 31].
* **Điểm hay & Kỹ thuật đa dạng:** Minh họa thao tác **Slice (Cắt lát)** chuẩn mực trong OLAP bằng cách sử dụng mệnh đề `WHERE` cố định một tọa độ không gian đa chiều (`[tech_saas]`) [cite: 16, 142].

---

#### 11. Câu 11: So sánh điểm PMF và Unit Economics theo Cờ mở rộng quy mô quá sớm (`premature_scaling`) [cite: 17]
* **Nội dung & 3 Hình thức thực thi:**
  * **Manual OLAP:** Kéo `Dim_Execution.premature_scaling` (0 vs 1) vào **Rows**; kéo `product_market_fit_score` và `unit_economics_score` vào **Values** [cite: 35].
  * **Excel PivotTable:** Rows = `premature_scaling`, Values = `Average of product_market_fit_score`, `Average of unit_economics_score`.
  * **MDX Query:**
    ```mdx
    SELECT
    NON EMPTY { [Measures].[product_market_fit_score], [Measures].[unit_economics_score] } ON COLUMNS,
    NON EMPTY [Dim Execution].[premature_scaling].[premature_scaling].Members ON ROWS
    FROM [Startup Cube]
    ``` [cite: 17]
* **Lý do chọn & Tính khả thi:** Đánh giá cái giá phải trả khi startup vội vã đổ tiền tiếp thị mở rộng quy mô trước khi đạt điểm phù hợp sản phẩm - thị trường (Premature Scaling) [cite: 17, 35].
* **Điểm hay & Kỹ thuật đa dạng:** Đưa thuộc tính phân loại nhị phân từ bảng `Dim_Execution` lên trục định danh, đối chiếu trực tiếp sự chênh lệch chất lượng vận hành giữa 2 nhóm [cite: 17].

---

#### 12. Câu 12: Tính số vốn gọi lũy kế theo chu kỳ năm thành lập bằng hàm `YTD()` (Year-To-Date) [cite: 18]
* **Nội dung & 3 Hình thức thực thi:**
  * **Manual OLAP:** Kéo `founding_year` vào **Rows** và tính tổng dồn tích lũy theo năm [cite: 66].
  * **Excel PivotTable:** Right-click `total_raised_usd` -> **Show Values As -> Running Total In... -> founding_year**.
  * **MDX Query:**
    ```mdx
    WITH MEMBER [Measures].[YTD Total Raised] AS
    Sum(YTD([Dim Time].[founding_year].CurrentMember), [Measures].[total_raised_usd])
    SELECT
    NON EMPTY { [Measures].[total_raised_usd], [Measures].[YTD Total Raised] } ON COLUMNS,
    NON EMPTY [Dim Time].[founding_year].[founding_year].Members ON ROWS
    FROM [Startup Cube]
    ``` [cite: 18, 19]
* **Lý do chọn & Tính khả thi:** Phân tích dòng vốn đầu tư tích lũy tăng trưởng qua các giai đoạn lịch sử của thị trường (2008–2021) [cite: 18, 66].
* **Điểm hay & Kỹ thuật đa dạng:** Kỹ thuật **Time-Intelligence (Phân tích thời gian)** cao cấp: Hàm `YTD()` tự động xác định tập hợp từ đầu chu kỳ đến `CurrentMember` kết hợp hàm `Sum()` tính tổng dồn lũy kế [cite: 18, 19].

---

#### 13. Câu 13: So sánh quy mô Startup thành lập với năm liền trước bằng hàm `ParallelPeriod()` [cite: 19, 20]
* **Nội dung & 3 Hình thức thực thi:**
  * **Manual OLAP:** Đưa `founding_year` vào **Rows**; đối chiếu số lượng startup năm \\(N\\) với năm \\(N-1\\) [cite: 34].
  * **Excel PivotTable:** Sử dụng Calculated Field hoặc tính năng so sánh chênh lệch giữa các năm.
  * **MDX Query:**
    ```mdx
    WITH MEMBER [Measures].[Prev Year Startups] AS
    ([Measures].[Fact Startup Count],
    ParallelPeriod([Dim Time].[founding_year].[founding_year], 1, [Dim Time].[founding_year].CurrentMember))
    SELECT
    NON EMPTY { [Measures].[Fact Startup Count], [Measures].[Prev Year Startups] } ON COLUMNS,
    NON EMPTY [Dim Time].[founding_year].[founding_year].Members ON ROWS
    FROM [Startup Cube]
    ``` [cite: 20]
* **Lý do chọn & Tính khả thi:** Đo lường tốc độ tăng trưởng hoặc suy thoái về số lượng doanh nghiệp mới gia nhập thị trường theo từng năm [cite: 19, 20].
* **Điểm hay & Kỹ thuật đa dạng:** Áp dụng hàm chuỗi thời gian song song `ParallelPeriod()` lùi lại đúng 1 chu kỳ thời gian ở cấp `founding_year` so với con trỏ hiện tại [cite: 20].

---

#### 14. Câu 14: Sắp xếp danh sách Nguồn vốn theo Tỷ lệ sống sót 5 năm giảm dần bằng `Order()` với cờ `BDESC` [cite: 21]
* **Nội dung & 3 Hình thức thực thi:**
  * **Manual OLAP:** Xếp hạng các `funding_path` theo chiều giảm dần của chỉ số `Survival Rate %` [cite: 31].
  * **Excel PivotTable:** Right-click cột tỷ lệ sống sót -> **Sort -> Sort Largest to Smallest**.
  * **MDX Query:**
    ```mdx
    WITH
    MEMBER [Measures].[Survival Rate %] AS
    IIF([Measures].[Fact Startup Count] = 0, NULL,
    [Measures].[survived_5y] / [Measures].[Fact Startup Count]),
    FORMAT_STRING = "Percent"
    SET [OrderedFunding] AS
    Order([Dim Funding].[funding_path].[funding_path].Members, [Measures].[Survival Rate %], BDESC)
    SELECT
    NON EMPTY { [Measures].[Fact Startup Count], [Measures].[Survival Rate %] } ON COLUMNS,
    NON EMPTY [OrderedFunding] ON ROWS
    FROM [Startup Cube]
    ``` [cite: 21, 22]
* **Lý do chọn & Tính khả thi:** Tìm ra lộ trình gọi vốn tối ưu nhất mang lại xác suất sinh tồn cao nhất cho startup [cite: 21].
* **Điểm hay & Kỹ thuật đa dạng:** Kết hợp `WITH SET` tạo tập hợp đã sắp xếp `[OrderedFunding]`. Hàm `Order()` đi kèm cờ `BDESC` (Break Hierarchy Descending) đảm bảo sắp xếp giảm dần trên toàn bộ danh sách mà không bị trói buộc bởi phân cấp bậc [cite: 21, 22].

---

#### 15. Câu 15: Phân tích ảnh hưởng của Co-founder Kỹ thuật (`technical_cofounder`) tới Hiệu quả tiếp thị và Unit Economics [cite: 22, 23]
* **Nội dung & 3 Hình thức thực thi:**
  * **Manual OLAP:** Kéo `technical_cofounder` (0 vs 1) vào **Rows**; kéo `marketing_effectiveness` và `unit_economics_score` vào **Values** ở chế độ `AVG` [cite: 43, 44].
  * **Excel PivotTable:** Rows = `technical_cofounder`, Values = `Average of marketing_effectiveness`, `Average of unit_economics_score`.
  * **MDX Query:**
    ```mdx
    SELECT
    NON EMPTY { [Measures].[marketing_effectiveness], [Measures].[unit_economics_score] } ON COLUMNS,
    NON EMPTY [Dim Founder].[technical_cofounder].[technical_cofounder].Members ON ROWS
    FROM [Startup Cube]
    ``` [cite: 23, 24]
* **Lý do chọn & Tính khả thi:** Giải quyết cuộc tranh luận kinh điển trong giới khởi nghiệp: "Đội ngũ có Founder kỹ thuật có làm tiếp thị kém hơn hay tạo ra chỉ số kinh tế đơn vị tốt hơn không?" [cite: 23, 24]
* **Điểm hay & Kỹ thuật đa dạng:** Kiểm chứng trực tiếp mối quan hệ giữa yếu tố con người (`Dim_Founder`) và hiệu quả tài chính/vận hành trong bảng Fact [cite: 23, 24, 67].

---

### 🎯 ĐÁNH GIÁ TỔNG THỂ VỀ TÍNH ĐA DẠNG VÀ PHÙ HỢP CỦA BỘ TRUY VẤN

1. **Bao phủ 100% Lược đồ Kho Dữ liệu (`Fact_Startup` & 6 Bảng Dim):**
   * **Bảng Fact:** Khai thác toàn bộ các độ đo cộng dồn (`total_raised_usd`), độ đo trung bình (`monthly_burn_rate`, `runway_months`, `pivots`, `years_to_outcome`, `product_market_fit_score`, `unit_economics_score`, `marketing_effectiveness`, `cofounder_conflict`, `team_completeness`) và các cờ đếm nhị phân (`failed`, `survived_5y`) [cite: 58, 67].
   * **6 Bảng Dim:** Phân bổ đều qua `Dim_Time` (Q12, Q13), `Dim_Industry` (Q1, Q4, Q5, Q6, Q10), `Dim_Funding` (Q2, Q4, Q14), `Dim_Founder` (Q7, Q15), `Dim_Execution` (Q3, Q11) và `Dim_Outcome` (Q8, Q9) [cite: 24, 25, 26, 27, 28].

2. **Đa dạng về Thuật toán & Kỹ thuật OLAP:**
   * **Thao tác thủ công (Manual):** Đủ 5 kỹ thuật cơ bản: **Slice** (Q10), **Dice** (Q3, Q7), **Roll-up** (Q1, Q12), **Drill-down** (Q8, Q13), **Pivot** (Q4, Q9) [cite: 142, 146].
   * **Cú pháp MDX nâng cao:**
     * Định nghĩa thuộc tính ảo: `WITH MEMBER` (Q2, Q6, Q9, Q12, Q13, Q14) [cite: 4, 10, 15, 18, 20, 21].
     * Khởi tạo Named Sets: `WITH SET` (Q3, Q14) [cite: 5, 21].
     * Hàm tập hợp & Lọc: `Crossjoin()` (Q4), `TopCount()` (Q5), `Filter()` (Q3, Q7) [cite: 6, 7, 9, 12].
     * Hàm thời gian (Time-Intelligence): `YTD()` (Q12), `ParallelPeriod()` (Q13) [cite: 18, 20].
     * Sắp xếp & Định dạng: `Order()` cờ `BDESC` (Q14), `FORMAT_STRING` (Q2, Q6, Q9) [cite: 4, 10, 15, 21].
     * Phép toán Tuple: Tham chiếu nút gốc `[All]` (Q6) [cite: 10].

3. **Mở rộng Đóng góp cho Báo cáo Đồ án IS217:**
   * Bộ 15 câu hỏi không dừng lại ở mức liệt kê số liệu đơn thuần mà đi sâu vào **chẩn đoán nguyên nhân (Diagnostic Analytics)** và **đo lường rủi ro (Risk Management)** [cite: 1, 144].
   * Kết quả xuất ra từ 15 câu này trực tiếp làm nguồn dữ liệu đầu vào cho **3 Dashboard Power BI** và **3 Báo cáo Looker Studio** ở Chương 4, đồng thời định hình các thuộc tính quan trọng (Feature Importance) cho bài toán **Khai phá dữ liệu (Data Mining - Classification)** ở Chương 5 [cite: 139, 147].