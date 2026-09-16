# BÁO CÁO ĐỒ ÁN MÔN HỌC: KHO DỮ LIỆU & OLAP

**ĐỀ TÀI:** XÂY DỰNG KHO DỮ LIỆU VÀ HỆ THỐNG OLAP PHÂN TÍCH KHẢ NĂNG SỐNG SÓT CỦA DOANH NGHIỆP KHỞI NGHIỆP (STARTUP & FOUNDER SURVIVAL ANALYSIS)  
**HỌC PHẦN:** KHO DỮ LIỆU & HỆ THỐNG TRỢ GIÚP QUYẾT ĐỊNH / OLAP  
**ĐỐI TƯỢNG THỰC HIỆN:** NHÓM 3 SINH VIÊN  
**BỘ DỮ LIỆU SỬ DỤNG:** [Startup & Founder Survival — Who Makes It, Folds (Kaggle)](https://www.kaggle.com/datasets/sergionefedov/startup-and-founder-survival-who-makes-it-folds/data)

---

## MỤC LỤC
- [1. LÝ DO CHỌN ĐỀ TÀI](#1-lý-do-chọn-đề-tài)
- [2. PHÁT BIỂU VỀ DỮ LIỆU](#2-phát-biểu-về-dữ-liệu)
  - [2.1 Mô tả về dữ liệu](#21-mô-tả-về-dữ-liệu)
  - [2.2 Thuộc tính của kho dữ liệu & Quy trình làm sạch](#22-thuộc-tính-của-kho-dữ-liệu--quy-trình-làm-sạch)
  - [2.3 Hướng chủ đề](#23-hướng-chủ-đề)
- [3. XÂY DỰNG KHO DỮ LIỆU](#3-xây-dựng-kho-dữ-liệu)
  - [3.1 Thiết kế lược đồ (Schema Design)](#31-thiết-kế-lược-đồ-schema-design)
  - [3.2 Các bảng chiều (Dimension Tables)](#32-các-bảng-chiều-dimension-tables)
  - [3.3 Nội dung 15 câu hỏi truy vấn phân tích (Manual Analysis Queries)](#33-nội-dung-15-câu-hỏi-truy-vấn-phân-tích-manual-analysis-queries)
- [4. KẾ HOẠCH BÀN GIAO VÀ PHÂN CÔNG CÔNG VIỆC](#4-kế-hoạch-bàn-giao-và-phân-công-công-việc)

---

### 1. LÝ DO CHỌN ĐỀ TÀI

Trong bối cảnh nền kinh tế toàn cầu bước vào kỷ nguyên đổi mới sáng tạo và chuyển đổi số mạnh mẽ, làn sóng khởi nghiệp (startup) phát triển bùng nổ, trở thành động lực then chốt thúc đẩy tăng trưởng kinh tế, tạo công ăn việc làm và kiến tạo các giá trị đột phá cho xã hội. Tuy nhiên, bức tranh khởi nghiệp luôn đi kèm với quy luật đào thải vô cùng khắc nghiệt: theo các báo cáo thống kê uy tín từ Startup Genome và CB Insights, có tới **80% đến 90% doanh nghiệp khởi nghiệp thất bại và buộc phải giải thể chỉ sau 3 đến 5 năm đầu hoạt động**. 

Căn nguyên của tỷ lệ sụp đổ báo động này thường bắt nguồn từ sự kết hợp của nhiều nút thắt mang tính chí mạng trong vận hành: sự kiệt quệ dòng tiền do quản trị tốc độ đốt tiền (burn rate) kém hiệu quả, rơi vào bẫy "mở rộng quy mô quá sớm" (premature scaling) khi chưa đạt được sự phù hợp thực sự giữa sản phẩm và thị trường (Product-Market Fit), sự bất cân xứng trong cấu trúc kỹ năng của đội ngũ sáng lập (thiếu hụt co-founder công nghệ cốt lõi), hoặc những xung đột nội bộ không thể hàn gắn giữa các nhà đồng sáng lập. 

Đồng thời, đối với các quỹ đầu tư mạo hiểm (Venture Capital - VC) và nhà đầu tư thiên thần (Angel Investors), việc rót vốn vào các giai đoạn hạt giống (Seed) hay vòng gọi vốn sớm (Early Stage) luôn đối mặt với rủi ro bất đối xứng thông tin cực lớn. Trong nhiều thập kỷ qua, quyết định đầu tư phần lớn vẫn phụ thuộc vào cảm tính, trực giác cá nhân hoặc kinh nghiệm định tính chủ quan của ban điều hành quỹ, dẫn đến tỷ lệ danh mục đầu tư "chết yểu" chiếm tỷ trọng áp đảo.

Nhằm giải quyết triệt để bài toán này, bộ dữ liệu **"Startup & Founder Survival — Who Makes It, Folds"** được nhóm lựa chọn nghiên cứu. Bộ dữ liệu cung cấp một góc nhìn định lượng đa chiều, phản ánh tBạn là giảng viên hướng dẫn kiêm chuyên gia kiến trúc Kho dữ liệu & OLAP (Data Warehouse, SSIS, SSAS, MDX, Power BI, Looker Studio, Data Mining).

Tôi đang hoàn thiện tài liệu Báo cáo đồ án môn học Kho dữ liệu & OLAP (file Word: Final_Project_Report.docx) cho đề tài:
"XÂY DỰNG KHO DỮ LIỆU VÀ HỆ THỐNG OLAP PHÂN TÍCH KHẢ NĂNG SỐNG SÓT CỦA DOANH NGHIỆP KHỞI NGHIỆP (STARTUP & FOUNDER SURVIVAL ANALYSIS)".
Dataset sử dụng: "Startup & Founder Survival — Who Makes It, Folds" từ Kaggle (gồm 48.000 dòng, 30 cột ban đầu, hạt dữ liệu là từng startup đơn lẻ).

Hãy viết lại toàn bộ nội dung báo cáo thật đầy đủ, súc tích, học thuật và tuân thủ NGHIÊM NGẶT các quy định về cấu trúc bảng biểu như sau:
1. Đối với BẢNG THUỘC TÍNH NGUỒN (chưa xử lý và đã xử lý): Trình bày bảng 4 cột: STT | Tên thuộc tính | Kiểu | Ý nghĩa của thuộc tính.
2. Đối với BẢNG ĐẶC TẢ CHI TIẾT TỪNG BẢNG CHIỀU VÀ BẢNG FACT: Trình bày từng bảng riêng biệt với cấu trúc 5 cột: STT | Loại (Khóa chính / Khóa ngoại / Thuộc tính / Measure) | Tên thuộc tính | Kiểu dữ liệu | Mô tả.
3. Phần LÀM SẠCH DỮ LIỆU: Phải có phương pháp lý giải, đoạn mã Python thực hiện làm sạch dữ liệu, và đánh dấu vị trí chụp ảnh minh chứng code/output trực quan.
4. Phần CÂU HỎI TRUY VẤN: Trực quan, rõ ràng, không mang các thuộc tính kỹ thuật rườm rà, chia đúng 3 mục: 15 câu Manual, 15 câu MDX, 5 câu Excel PivotTable.

Dưới đây là chi tiết từng phần cần triển khai:

================================================================================
1. LÝ DO CHỌN ĐỀ TÀI
================================================================================
- Trình bày thành 3 đoạn văn học thuật, lập luận chặt chẽ:
  + Đoạn 1: Bối cảnh thực tế của thị trường khởi nghiệp (động lực đổi mới sáng tạo, tỷ lệ đào thải khốc liệt 80% - 90% sau 3-5 năm, nguyên nhân từ kiệt quệ dòng tiền, bẫy mở rộng quy mô quá sớm, bất đồng sáng lập).
  + Đoạn 2: Thách thức của các Quỹ đầu tư mạo hiểm (Venture Capital) và Nhà đầu tư thiên thần (bất đối xứng thông tin, phụ thuộc trực giác cảm tính) và sự cấp thiết của việc xây dựng nền tảng dữ liệu tập trung chuyển dịch sang mô hình ra quyết định dựa trên dữ liệu (Data-Driven Decision Making).
  + Đoạn 3: Khả năng đáp ứng trọn vẹn mục tiêu học thuật môn học (Quy trình ETL SSIS, thiết kế Star Schema chuẩn Ralph Kimball, SSAS Cube phân tích đa chiều, 15 manual queries, 15 MDX queries, 5 Excel Pivot, 6 Dashboard Power BI/Looker Studio và Data Mining phân lớp nhị phân dự báo nguy cơ đóng cửa).

================================================================================
2. PHÁT BIỂU VỀ DỮ LIỆU
================================================================================
2.1 Mô tả về dữ liệu
- Nguồn gốc: Kaggle (tác giả Sergio Nefedov).
- Bản chất dữ liệu: Cắt ngang tổng hợp (Cross-sectional/Snapshot), mỗi dòng là 1 startup đơn lẻ (startup_id từ STP000001 đến STP048000), năm thành lập 2008-2021.
- Quy mô: File startup_survival_master.csv gồm 48.000 dòng, 30 cột gốc thuộc 6 nhóm (Định danh, Bối cảnh thị trường, Đội ngũ sáng lập, Tài chính & Dòng tiền, Năng lực thực thi, Kết quả vòng đời).

2.2 Thuộc tính của kho dữ liệu (Chưa xử lý)
- Trình bày BẢNG 1.1: Bảng thuộc tính dữ liệu gốc (đủ 30 thuộc tính chuẩn):
  Cột: STT | Tên thuộc tính | Kiểu | Ý nghĩa của thuộc tính.
  (Liệt kê đầy đủ 30 trường: startup_id, industry, founding_year, macro_climate, market_size_score, competition_intensity, founder_prior_exits, prior_failures, domain_experience_years, technical_cofounder, n_cofounders, cofounder_conflict, team_completeness, age_of_founder, funding_path, total_raised_usd, monthly_burn_rate, runway_months, product_market_fit_score, did_customer_validation, premature_scaling, pivots, unit_economics_score, marketing_effectiveness, weekly_hours, years_to_outcome, failure_reason, outcome, survived_5y, failed).

2.3 Quy trình làm sạch dữ liệu (Data Cleansing)
- Trình bày phương pháp làm sạch:
  + Lựa chọn đặc trưng (Feature Selection): Giữ lại 16 thuộc tính cốt lõi cho phân tích OLAP, loại bỏ các biến đo lường chủ quan hoặc đa cộng tuyến.
  + Chuẩn hóa giá trị thiếu/bất đối xứng: Cột failure_reason ở các startup thành công (mang giá trị 'survived' hoặc rỗng) được chuyển đổi về nhãn 'Not Applicable / Survived'.
  + Xử lý kiểu dữ liệu và giá trị ngoại lệ: Kiểm tra các dòng có burn rate âm, ép kiểu số thực cố định tránh sai số dấu phẩy động.
  + Phân tầng dữ liệu kinh doanh (Binning): Phân nhóm quy mô vốn (Funding_Tier), nhóm an toàn dòng tiền (Runway_Risk_Tier), nhóm tuổi Founder (Founder_Age_Group).
- Cung cấp đoạn mã Python xử lý dữ liệu chuẩn hóa từ file thô sang cleaned data:
  (Ghi rõ chú thích từng bước trong code và đánh dấu [HÌNH 1.X: ẢNH CHỤP MÀN HÌNH CODE VÀ KẾT QUẢ RUN PIPELINE LÀM SẠCH BẰNG PYTHON/JUPYTER NOTEBOOK]).
- Trình bày BẢNG 1.2: Bảng thuộc tính của kho dữ liệu sau khi làm sạch & xử lý (16 thuộc tính rút gọn):
  Cột: STT | Tên thuộc tính | Kiểu | Ý nghĩa của thuộc tính.

2.4 Hướng chủ đề
- Nêu rõ tên đề tài chính thức: "Xây dựng kho dữ liệu và hệ thống OLAP phân tích khả năng sống sót của doanh nghiệp khởi nghiệp (Startup & Founder Survival Analysis)".
- Tóm tắt mục tiêu khai thác: Phân tích tương quan giữa quản trị tài chính dòng tiền, năng lực đội ngũ sáng lập, hình thức huy động vốn và chiến lược vận hành tới sự sống còn của doanh nghiệp.

================================================================================
3. XÂY DỰNG KHO DỮ LIỆU
================================================================================
3.1 Thiết kế lược đồ (Schema Design) & Quy trình xây dựng SSAS Cube
- a. Mô tả lược đồ:
  + Lựa chọn mô hình Lược đồ hình sao (Star Schema) gồm 1 bảng Fact trung tâm liên kết trực tiếp với 5 bảng Dimension vệ tinh.
  + Vẽ sơ đồ ASCII trực quan mô tả liên kết Fact - Dim.
  + Nêu ngắn gọn lý do chọn Star Schema thay vì Snowflake (tối ưu hiệu năng truy vấn, cấu trúc đơn giản, thuận tiện xây dựng Cube trên SSDT).
- b. Quy trình xây dựng SSAS Cube:
  + Trình bày 5 bước chuẩn mực: (1) Tạo Data Source & Data Source View (DSV); (2) Thiết kế các Dimensions và thuộc tính; (3) Cấu hình Attribute Relationships; (4) Xây dựng Cube & Khai báo Measures / Calculated Measures; (5) Deploy & Process Cube.

3.2 Đặc tả chi tiết các bảng trong Kho dữ liệu
Trình bày chính xác theo định dạng bảng mẫu 5 cột:
STT | Loại | Tên thuộc tính | Kiểu dữ liệu | Mô tả

Bao gồm 6 bảng riêng biệt:
- Bảng 1.3: Bảng DIM_DATE (Khóa chính DateKey, Year, Decade, Economic_Era)
- Bảng 1.4: Bảng DIM_INDUSTRY (Khóa chính IndustryKey, Industry_Name, Sector_Group)
- Bảng 1.5: Bảng DIM_FUNDING (Khóa chính FundingKey, Funding_Path, Funding_Tier)
- Bảng 1.6: Bảng DIM_FOUNDER_TEAM (Khóa chính FounderTeamKey, Team_Size_Category, Has_Tech_Cofounder, Prior_Exits_Tier, Founder_Age_Group)
- Bảng 1.7: Bảng DIM_OUTCOME (Khóa chính OutcomeKey, Outcome_Type, Failure_Reason)
- Bảng 1.8: Bảng FACT_STARTUP_SURVIVAL (Khóa chính/ngoại: DateKey, IndustryKey, FundingKey, FounderTeamKey, OutcomeKey; Chiều suy biến Startup_ID; Các Measures: Total_Raised_USD, Monthly_Burn_Rate, Runway_Months, Years_To_Outcome, Pivots_Count, Premature_Scaling_Count, Failed_Count, Startup_Count).

3.3 Nội dung các câu hỏi truy vấn phân tích
(Yêu cầu: Câu hỏi rõ ràng, trực quan theo góc nhìn nghiệp vụ, không nhắc lại các tên trường kỹ thuật rườm rà)
- a. 15 câu hỏi truy vấn Analysis Service (Manual)
- b. 15 câu hỏi truy vấn Analysis Service (MDX)
- c. 5 câu hỏi phân tích bằng PivotTable trong Exceloàn diện chân dung của 48.000 doanh nghiệp khởi nghiệp thông qua các lát cắt: hồ sơ năng lực của nhà sáng lập, cơ cấu đội ngũ, hình thức gọi vốn, chỉ số sức khỏe tài chính và năng lực thực thi trên thị trường. Việc chuyển hóa nguồn dữ liệu thô này thành một hệ thống thông tin quản lý tập trung sẽ giúp chuyển dịch toàn bộ quy trình thẩm định đầu tư và tư vấn chiến lược từ mô hình cảm tính truyền thống sang **mô hình ra quyết định dựa trên dữ liệu (Data-Driven Decision Making)**. Thông qua đó, các quỹ đầu tư có thể tối ưu hóa danh mục giải ngân rủi ro, còn các nhà sáng lập có thể chủ động nhận diện các "điểm mù" nguy hại trong vận hành để kịp thời xoay chuyển tình thế.

Xét trên khía cạnh học thuật và mục tiêu đào tạo của học phần **Kho dữ liệu & OLAP**, đề tài này là một trường hợp nghiên cứu điển hình, đáp ứng toàn diện và sâu sắc các chuẩn đầu ra kỹ thuật:
1. **Quy trình ETL chuyên sâu với Microsoft SSIS:** Thiết kế kiến trúc trích xuất, làm sạch, chuyển đổi kiểu dữ liệu, chuẩn hóa các trường danh mục và ánh xạ khóa tự tăng (Surrogate Keys).
2. **Thiết kế Kho dữ liệu chuẩn Enterprise:** Áp dụng mô hình lược đồ hình sao (Star Schema - Cohort Snapshot Architecture) theo chuẩn kiến trúc Ralph Kimball, tối ưu hóa cho truy vấn phân tích.
3. **Mô hình hóa đa chiều với Microsoft SSAS Multidimensional Cube:** Xây dựng khối phân tích OLAP, thiết lập các cây phân cấp tự nhiên (Hierarchies), định nghĩa các độ đo (Measures) và chỉ số hiệu năng (KPIs).
4. **Khai thác dữ liệu phân tích chuyên nghiệp:** Triển khai **15 câu truy vấn SQL Manual**, **15 câu truy vấn ngôn ngữ MDX (Multi-Dimensional eXpressions)**, và **5 báo cáo PivotTable đa chiều trên Microsoft Excel**.
5. **Trực quan hóa và Business Intelligence:** Phát triển hệ thống Dashboard trực quan phân tích chuyên sâu gồm **3 báo cáo trên Microsoft Power BI** và **3 báo cáo trên Google Looker Studio**.
6. **Khai phá dữ liệu (Data Mining):** Ứng dụng thuật toán phân lớp nhị phân (Binary Classification) như Logistic Regression, Decision Tree/Random Forest nhằm dự báo xác suất thất bại (`failed = 1/0`) của startup dựa trên các đặc trưng tiền khai cuộc.

---

### 2. PHÁT BIỂU VỀ DỮ LIỆU

#### 2.1 Mô tả về dữ liệu
* **Nguồn gốc:** Tập dữ liệu được công bố bởi tác giả Sergio Nefedov trên nền tảng khoa học dữ liệu **Kaggle** (*Startup and Founder Survival — Who Makes It, Folds*).
* **Bản chất dữ liệu:** Dữ liệu thuộc dạng **dữ liệu cắt ngang (Cross-sectional / Snapshot Data)**. Hạt dữ liệu (Granularity) ở mức mịn nhất: **mỗi dòng biểu diễn thông tin tổng hợp xuyên suốt vòng đời của đúng một thực thể doanh nghiệp khởi nghiệp duy nhất**, được định danh bởi khóa tự nhiên `startup_id` (từ `STP000001` đến `STP048000`). Giai đoạn thành lập của các doanh nghiệp trải dài từ năm **2008 đến 2021**.
* **Quy mô:** File dữ liệu phẳng `startup_survival_master.csv` gồm **48.000 bản ghi** và **30 thuộc tính gốc**. Các thuộc tính được tổ chức thành 6 nhóm đặc trưng:
  1. *Định danh:* `startup_id`.
  2. *Bối cảnh thị trường vĩ mô:* `industry`, `founding_year`, `macro_climate`, `market_size_score`, `competition_intensity`.
  3. *Hồ sơ sáng lập & Đội ngũ:* `founder_prior_exits`, `prior_failures`, `domain_experience_years`, `technical_cofounder`, `n_cofounders`, `cofounder_conflict`, `team_completeness`, `age_of_founder`.
  4. *Tài chính & Dòng tiền:* `funding_path`, `total_raised_usd`, `monthly_burn_rate`, `runway_months`.
  5. *Năng lực thực thi & Chiến lược:* `product_market_fit_score`, `did_customer_validation`, `premature_scaling`, `pivots`, `unit_economics_score`, `marketing_effectiveness`, `weekly_hours`.
  6. *Kết quả vòng đời (Outcomes):* `years_to_outcome`, `failure_reason`, `outcome`, `survived_5y`, `failed`.

#### 2.2 Thuộc tính của kho dữ liệu & Quy trình làm sạch

##### Cơ chế tinh lọc dữ liệu (Feature Selection for Data Warehouse)
Trong 30 thuộc tính gốc ban đầu, nhiều trường là các chỉ số khảo sát thang điểm mang tính chủ quan cao hoặc có tính tương quan nội tại (multicollinearity) lớn. Dưới góc độ kiến trúc kho dữ liệu, việc đưa toàn bộ các biến này vào Fact table sẽ làm phình to kích thước bảng, giảm hiệu năng I/O và gây nhiễu cho người dùng phân tích nghiệp vụ. 

Qua giai đoạn tiền xử lý và trích chọn đặc trưng phục vụ OLAP, nhóm đã tinh lọc và chuẩn hóa lại thành **16 thuộc tính cốt lõi** đại diện đầy đủ cho 4 trụ cột phân tích: Bối cảnh, Con người, Tài chính và Kết quả.

##### Bảng mô tả 16 thuộc tính nạp vào Data Warehouse

| STT | Tên thuộc tính | Kiểu | Ý nghĩa của thuộc tính |
| :---: | :--- | :---: | :--- |
| **1** | `startup_id` | `VARCHAR(10)` | Mã định danh duy nhất của từng doanh nghiệp khởi nghiệp (Degenerate Dimension). |
| **2** | `founding_year` | `INT` | Năm thành lập doanh nghiệp (chu kỳ quan sát từ năm 2008 đến 2021). |
| **3** | `industry` | `NVARCHAR(25)` | Lĩnh vực hoạt động kinh doanh (Tech SaaS, Fintech, Healthtech, Ecommerce, Biotech,...). |
| **4** | `funding_path` | `NVARCHAR(25)` | Kênh huy động vốn chính (Bootstrapped, Angel, VC Seed, VC Series A+). |
| **5** | `n_cofounders` | `INT` | Số lượng thành viên trong đội ngũ sáng lập (Dao động từ 1 đến 4 người). |
| **6** | `technical_cofounder` | `BIT / TINYINT` | Cờ nhị phân: 1 nếu đội ngũ có co-founder chuyên môn công nghệ, 0 nếu không có. |
| **7** | `founder_prior_exits` | `INT` | Số lần thoái vốn thành công trong quá khứ của founder (0: Lần đầu, 1: Đã từng, 2: Nhiều lần). |
| **8** | `age_of_founder` | `INT` | Độ tuổi của nhà sáng lập chính tại thời điểm thành lập doanh nghiệp (19 - 65 tuổi). |
| **9** | `total_raised_usd` | `DECIMAL(18,2)` | Tổng số vốn đầu tư đã huy động được trong suốt vòng đời (USD). |
| **10** | `monthly_burn_rate` | `DECIMAL(18,2)` | Tốc độ tiêu hao dòng tiền mặt trung bình mỗi tháng (Monthly Burn Rate - USD). |
| **11** | `runway_months` | `DECIMAL(5,2)` | Thời gian an toàn dòng tiền (Runway) tính bằng số tháng hoạt động còn lại. |
| **12** | `premature_scaling` | `BIT / TINYINT` | Cờ cảnh báo: 1 nếu mở rộng quy mô trước khi đạt chuẩn Product-Market Fit, 0 nếu không. |
| **13** | `pivots` | `INT` | Số lần chuyển hướng mô hình kinh doanh chiến lược (Pivots: 0 - 3 lần). |
| **14** | `years_to_outcome` | `DECIMAL(4,2)` | Số năm tính từ lúc thành lập đến khi đạt kết quả chung cuộc (Đóng cửa/Exit). |
| **15** | `failure_reason` | `NVARCHAR(30)` | Nguyên nhân chính dẫn đến thất bại (hoặc giá trị đã chuẩn hóa nếu thành công). |
| **16** | `outcome` | `NVARCHAR(25)` | Kết quả kinh doanh chung cuộc (failed, still_operating, acquired, ipo). |

##### Kỹ thuật làm sạch & Chuyển đổi (ETL) trên Microsoft SSIS
Quá trình xử lý luồng dữ liệu (Data Flow Pipeline) trong SSIS Package được thực thi qua các tầng kiểm soát chất lượng nghiêm ngặt:
1. **Data Conversion Component:**
   * File nguồn CSV mặc định định dạng kiểu `DT_STR(50)`. SSIS thực hiện chuyển đổi kiểu dữ liệu sang chuẩn SQL Server:
     * Chuỗi ký tự định danh: `startup_id` $\rightarrow$ `DT_WSTR(10)`.
     * Chuỗi phân loại danh mục: `industry`, `funding_path`, `outcome`, `failure_reason` $\rightarrow$ `DT_WSTR(30)`.
     * Số nguyên và cờ nhị phân: `founding_year`, `n_cofounders`, `age_of_founder`, `pivots` $\rightarrow$ `DT_I4`; các cờ `technical_cofounder`, `premature_scaling`, `failed` $\rightarrow$ `DT_I1`.
     * Thuộc tính tiền tệ & số thực: `total_raised_usd`, `monthly_burn_rate` $\rightarrow$ `DT_NUMERIC(18,2)`; `runway_months`, `years_to_outcome` $\rightarrow$ `DT_NUMERIC(5,2)` nhằm triệt tiêu hoàn toàn sai số làm tròn dấu phẩy động (Floating point error) khi tính hàm `SUM()` trên SSAS Cube.
2. **Derived Column Transformation:**
   * **Chuẩn hóa nguyên nhân thất bại:** Trong dữ liệu thô, 16.413 startup thành công mang giá trị `failure_reason = 'survived'`. Trong SSIS, sử dụng biểu thức biểu diễn logic chuẩn hóa nghiệp vụ:
     ```csharp
     TRIM(failure_reason) == "survived" ? "Not Applicable / Survived" : TRIM(failure_reason)
     ```
   * **Xử lý liên kết chiều thời gian (Dummy Date Key):** Do dataset chỉ có `founding_year` (không có ngày cụ thể), SSIS sinh ra trường khóa ngày đại diện `FoundingDateKey` kiểu số nguyên theo định dạng chuẩn `YYYYMMDD`:
     ```csharp
     (DT_I4)((founding_year * 10000) + 101)
     ```
     Trường này liên kết trực tiếp vào `Dim_Date` tại ngày đầu tiên của năm (`01/01/YYYY`).
   * **Phân tầng kinh doanh (Business Binning):**
     * Tạo cột `Funding_Tier`: Phân nhóm quy mô vốn huy động thành 4 phân khúc: `< 100K` (Micro/Bootstrapped), `100K - 1M` (Seed), `1M - 5M` (Series A), `> 5M` (Growth/Late Stage).
     * Tạo cột `Runway_Risk_Tier`: Phân nhóm mức độ an toàn dòng tiền: `< 6 months` (Critical/Báo động đỏ), `6 - 12 months` (High Risk), `12 - 24 months` (Healthy), `> 24 months` (Safe Runway).
     * Tạo cột `Founder_Age_Group`: Phân nhóm tuổi founder: `< 25` (Young), `25 - 35` (Prime Age), `36 - 50` (Experienced), `> 50` (Senior).
3. **Lookup Transformation & Conditional Split:**
   * Sử dụng **Conditional Split** để kiểm tra tính toàn vẹn (Integrity Rules): lọc bỏ các bản ghi vi phạm miền giá trị logic (ví dụ `monthly_burn_rate <= 0` hoặc các ký tự lỗi) đưa vào luồng `Error_Output`.
   * Sử dụng **Lookup Component** để tra cứu khóa chính thay thế (Surrogate Key) từ các bảng Dimension đã được nạp trước (`Dim_Industry`, `Dim_Funding`, `Dim_Founder_Team`, `Dim_Outcome`, `Dim_Date`) trước khi ghi dòng dữ liệu vào bảng `Fact_Startup_Survival`.

#### 2.3 Hướng chủ đề
* **Tên đề tài chính thức:** **"Xây dựng kho dữ liệu và hệ thống OLAP phân tích khả năng sống sót của doanh nghiệp khởi nghiệp (Startup & Founder Survival Analysis)"**.
* **4 Trụ cột phân tích nghiệp vụ trọng tâm:**
  1. **Trụ cột 1: Quản trị Tài chính & Dòng tiền:** Đánh giá mối tương quan giữa tổng lượng vốn huy động, tốc độ đốt tiền hàng tháng và vùng an toàn của thời gian duy trì dòng tiền (Runway buffer) đối với khả năng sống sót.
  2. **Trụ cột 2: Cấu trúc Đội ngũ & Năng lực Sáng lập:** Phân tích ảnh hưởng của quy mô nhóm founder, sự góp mặt của thành viên công nghệ cốt lõi (Technical Co-founder), độ tuổi và kinh nghiệm thoái vốn thành công trước đó lên tỷ lệ thành công/thất bại.
  3. **Trụ cột 3: Năng lực Thực thi & Bối cảnh Thị trường:** Khảo sát tác động tiêu cực của cạm bẫy mở rộng quy mô quá sớm (Premature Scaling), hiệu quả chiến lược chuyển hướng (Pivots) và đặc thù rủi ro theo từng phân ngành kinh doanh.
  4. **Trụ cột 4: Khai phá dữ liệu & Dự báo nguy cơ:** Xây dựng mô hình phân lớp Data Mining dự đoán khả năng thất bại (`failed = 1/0`) nhằm cung cấp công cụ cảnh báo sớm (Early Warning System) cho các quỹ đầu tư mạo hiểm.

---

### 3. XÂY DỰNG KHO DỮ LIỆU

#### 3.1 Thiết kế lược đồ (Schema Design)

##### Lựa chọn mô hình: Lược đồ hình sao (Star Schema - Cohort Snapshot Architecture)
Nhóm lựa chọn **Lược đồ hình sao (Star Schema)** làm kiến trúc nền tảng cho Kho dữ liệu thay vì Lược đồ bông tuyết (Snowflake Schema).

```
                             +------------------------+
                             |        Dim_Date        |
                             +------------------------+
                             | PK  DateKey            |
                             |     Year               |
                             |     Decade             |
                             |     Economic_Era       |
                             +-----------+------------+
                                         |
                                         | 1
                                         |
                                         | *
+-------------------------+  *       +---+--------------------+       *  +-------------------------+
|      Dim_Industry       +----------+  Fact_Startup_Survival +----------+       Dim_Funding       |
+-------------------------+ 1        +------------------------+        1 +-------------------------+
| PK  IndustryKey         |          | PK,FK1 DateKey         |          | PK  FundingKey          |
|     Industry_Name       |          | PK,FK2 IndustryKey     |          |     Funding_Path        |
|     Sector_Group        |          | PK,FK3 FundingKey      |          |     Funding_Tier        |
+-------------------------+          | PK,FK4 FounderTeamKey  |          +-------------------------+
                                     | PK,FK5 OutcomeKey      |
                                     |     Startup_ID (DD)    |
+-------------------------+ 1        |     Total_Raised_USD   |        1 +-------------------------+
|    Dim_Founder_Team     +----------+     Monthly_Burn_Rate  +----------+       Dim_Outcome       |
+-------------------------+ *        |     Runway_Months      |        * +-------------------------+
| PK  FounderTeamKey      |          |     Years_To_Outcome   |          | PK  OutcomeKey          |
|     Team_Size_Category  |          |     Pivots_Count       |          |     Outcome_Type        |
|     Has_Tech_Cofounder  |          |     Premature_Scaling  |          |     Failure_Reason      |
|     Prior_Exits_Tier    |          |     Failed_Flag        |          |     Success_Flag        |
|     Founder_Age_Group   |          +------------------------+          +-------------------------+
+-------------------------+
```

##### Lý do lựa chọn Star Schema:
* **Tối ưu hóa hiệu năng truy vấn (Query Performance):** Bằng cách phi chuẩn hóa (denormalization) các bảng chiều có kiểm soát, Star Schema giảm thiểu tối đa số lượng phép `JOIN` phức tạp giữa các bảng trung gian khi xử lý các câu truy vấn tổng hợp trên tập dữ liệu 48.000 dòng.
* **Cấu trúc trực quan, dễ xây dựng SSAS Multidimensional Cube:** Kiến trúc Star Schema là chuẩn tương thích tự nhiên nhất đối với công cụ Microsoft Analysis Services (SSAS). Các thuộc tính chiều phẳng giúp việc kéo thả phân cấp (Hierarchies) và định nghĩa mối quan hệ thuộc tính (Attribute Relationships) trong Cube Designer diễn ra thuận lợi, không bị lỗi đệ quy.
* **Thân thiện với người dùng cuối & BI Tools:** Người dùng nghiệp vụ khi kết nối từ Microsoft Excel PivotTable, Power BI hay Looker Studio có thể dễ dàng nhận diện mô hình dữ liệu (gồm 1 bảng Fact trung tâm kết nối trực tiếp với 5 bảng Dim vệ tinh), loại bỏ nguy cơ nhầm lẫn về quan hệ đa tầng như trong Snowflake Schema.

##### Đặc tả Bảng Fact: `Fact_Startup_Survival`
Bảng Fact lưu trữ các sự kiện đo lường vòng đời doanh nghiệp theo mô hình tích lũy trạng thái (Accumulating Snapshot Fact Table).
* **Foreign Keys (Liên kết các chiều Dimension):**
  * `DateKey` (`INT`): Khóa ngoại liên kết tới `Dim_Date` (ngày đại diện thành lập).
  * `IndustryKey` (`INT`): Khóa ngoại liên kết tới `Dim_Industry`.
  * `FundingKey` (`INT`): Khóa ngoại liên kết tới `Dim_Funding`.
  * `FounderTeamKey` (`INT`): Khóa ngoại liên kết tới `Dim_Founder_Team`.
  * `OutcomeKey` (`INT`): Khóa ngoại liên kết tới `Dim_Outcome`.
* **Degenerate Dimension (Chiều suy biến):**
  * `Startup_ID` (`VARCHAR(10)`): Lưu trực tiếp mã định danh startup từ nguồn để phục vụ việc đếm chính xác số lượng thực thể, tìm kiếm chi tiết và kiểm toán dữ liệu mà không cần tạo bảng Dim riêng.
* **Các Measures định lượng (Additive & Semi-Additive Facts):**
  * `Total_Raised_USD` (`DECIMAL(18,2)`): Tổng lượng vốn đã huy động (Additive Fact).
  * `Monthly_Burn_Rate` (`DECIMAL(18,2)`): Mức chi tiêu dòng tiền mặt hàng tháng (Additive Fact).
  * `Runway_Months` (`DECIMAL(5,2)`): Thời gian dự trữ dòng tiền (Non-additive / Average Fact).
  * `Years_To_Outcome` (`DECIMAL(4,2)`): Số năm tồn tại đến khi kết thúc (Average Fact).
  * `Pivots_Count` (`INT`): Số lần xoay trục mô hình kinh doanh (Additive Fact).
  * `Premature_Scaling_Count` (`INT`): Tổng số trường hợp mở rộng quy mô sớm.
  * `Failed_Count` (`INT`): Tổng số startup thất bại (`failed = 1`).
  * `Startup_Count` (`INT`): Tổng số startup (`= 1` cho mỗi dòng Fact, phục vụ tính tỷ lệ `Failed_Count / Startup_Count`).

---

#### 3.2 Các bảng chiều (Dimension Tables)

Hệ thống được thiết kế gồm **5 bảng Dimension** độc lập, được gán các khóa chính thay thế tự tăng (Surrogate Keys) nhằm bảo vệ kho dữ liệu khỏi sự thay đổi của hệ thống nguồn:

##### 1. `Dim_Date` (Chiều Thời gian Thành lập)
* **Khóa chính (PK):** `DateKey` (`INT`, ví dụ: `20140101`).
* **Các thuộc tính:** `FullDate` (`DATE`), `Year` (`INT`), `Decade` (`VARCHAR(10)`, ví dụ: `"2000s"`, `"2010s"`, `"2020s"`), `Economic_Era` (`NVARCHAR(50)`, ví dụ: `"Khủng hoảng 2008-2011"`, `"Bùng nổ Công nghệ 2012-2019"`, `"Giai đoạn Covid 2020-2021"`).
* **Phân cấp tự nhiên (Hierarchy):**
  $$\text{Economic\_Era} \longrightarrow \text{Decade} \longrightarrow \text{Year}$$

##### 2. `Dim_Industry` (Chiều Lĩnh vực Hoạt động)
* **Khóa chính (PK):** `IndustryKey` (`INT`, Surrogate Key tự tăng).
* **Các thuộc tính:** `Industry_Name` (`NVARCHAR(25)`: tech_saas, fintech, healthtech, ecommerce, biotech, consumer_app,...), `Sector_Group` (`NVARCHAR(30)`: Enterprise Tech, Consumer & Retail, Bio & Healthcare, Industrial/Agritech).
* **Phân cấp tự nhiên (Hierarchy):**
  $$\text{Sector\_Group} \longrightarrow \text{Industry\_Name}$$

##### 3. `Dim_Funding` (Chiều Kênh & Phân khúc Huy động Vốn)
* **Khóa chính (PK):** `FundingKey` (`INT`, Surrogate Key tự tăng).
* **Các thuộc tính:** 
  * `Funding_Path` (`NVARCHAR(25)`: bootstrapped, angel, vc_seed, vc_series_a_plus).
  * `Funding_Tier` (`NVARCHAR(30)`: `< 100K`, `100K - 1M`, `1M - 5M`, `> 5M`).
  * `Capital_Backing_Type` (`NVARCHAR(20)`: "Tự chủ tài chính" vs "Có quỹ đầu tư").
* **Phân cấp tự nhiên (Hierarchy):**
  $$\text{Capital\_Backing\_Type} \longrightarrow \text{Funding\_Path} \longrightarrow \text{Funding\_Tier}$$

##### 4. `Dim_Founder_Team` (Chiều Năng lực & Cấu trúc Đội ngũ Sáng lập)
* **Khóa chính (PK):** `FounderTeamKey` (`INT`, Surrogate Key tự tăng).
* **Các thuộc tính:**
  * `Team_Size_Category` (`NVARCHAR(20)`: "Solo Founder" (1 người), "Small Team" (2 người), "Medium/Large Team" (3-4 người)).
  * `Has_Tech_Cofounder` (`NVARCHAR(20)`: "Có Co-founder Kỹ thuật", "Không có Co-founder Kỹ thuật").
  * `Prior_Exits_Tier` (`NVARCHAR(25)`: "Chưa từng thoái vốn", "1 lần thoái vốn", "Nhiều lần thoái vốn").
  * `Founder_Age_Group` (`NVARCHAR(20)`: "< 25 tuổi", "25 - 35 tuổi", "36 - 50 tuổi", "> 50 tuổi").
* **Phân cấp tự nhiên (Hierarchy):**
  $$\text{Has\_Tech\_Cofounder} \longrightarrow \text{Team\_Size\_Category} \longrightarrow \text{Founder\_Age\_Group}$$

##### 5. `Dim_Outcome` (Chiều Kết quả Vòng đời & Lý do Thất bại)
* **Khóa chính (PK):** `OutcomeKey` (`INT`, Surrogate Key tự tăng).
* **Các thuộc tính:**
  * `Outcome_Type` (`NVARCHAR(25)`: failed, still_operating, acquired, ipo).
  * `Success_Category` (`NVARCHAR(20)`: "Thành công / Tồn tại" vs "Thất bại").
  * `Failure_Reason` (`NVARCHAR(35)`: no_market_need, ran_out_of_cash, team_conflict, outcompeted, poor_marketing, Not Applicable / Survived,...).
* **Phân cấp tự nhiên (Hierarchy):**
  $$\text{Success\_Category} \longrightarrow \text{Outcome\_Type} \longrightarrow \text{Failure\_Reason}$$

---

#### 3.3 Nội dung 15 câu hỏi truy vấn phân tích (Manual Analysis Queries)

Dưới đây là **15 bài toán phân tích nghiệp vụ chuyên sâu**, được thiết kế bao quát toàn diện 4 trụ cột nghiệp vụ dựa trên 16 biến cốt lõi của kho dữ liệu:

##### Nhóm 1: Trụ cột Quản trị Tài chính & Dòng tiền (Financials & Cash Flow)
1. **[Tỷ lệ sống sót theo Phân khúc vốn & Hình thức huy động vốn]**
   * *Câu hỏi chi tiết:* Doanh nghiệp khởi nghiệp tiếp cận nguồn vốn theo từng hình thức (`funding_path`) và phân khúc vốn (`Funding_Tier`) có tỷ lệ thất bại (`Failure Rate %`) và tỷ lệ thoái vốn thành công (`Acquired/IPO %`) chênh lệch như thế nào? Liệu việc gọi được vòng vốn lớn (`VC Series A+`) có đảm bảo tỷ lệ sống sót cao hơn nhóm tự lực cánh sinh (`Bootstrapped`) hay không?
2. **[Tương quan giữa Tốc độ đốt tiền (Burn Rate) và Nguy cơ cạn kiệt vốn]**
   * *Câu hỏi chi tiết:* Mức đốt tiền trung bình hàng tháng (`monthly_burn_rate`) của các startup bị giải thể do lý do "hết tiền mặt" (`ran_out_of_cash`) cao hơn bao nhiêu phần trăm so với các startup vẫn đang duy trì hoạt động (`still_operating`), xét riêng theo từng phân khúc vốn huy động?
3. **[Vùng an toàn của thời gian duy trì dòng tiền (Runway Safety Buffer)]**
   * *Câu hỏi chi tiết:* Mức dự phòng thời gian duy trì dòng tiền tại thời điểm ban đầu (`runway_months`) phân bổ theo các ngưỡng rủi ro (`< 6 tháng`, `6 - 12 tháng`, `12 - 24 tháng`, `> 24 tháng`) tác động như thế nào đến tuổi thọ trung bình (`years_to_outcome`) của startup trước khi đóng cửa?
4. **[Hiệu suất sử dụng vốn (Capital Efficiency Ratio)]**
   * *Câu hỏi chi tiết:* Tỷ số giữa tổng vốn huy động trên mỗi năm tồn tại (`total_raised_usd / years_to_outcome`) của các startup thành công (IPO/Acquired) so với các startup thất bại khác biệt như thế nào giữa các ngành đòi hỏi vốn lớn (Biotech, Hardware) và các ngành phần mềm tinh gọn (Tech SaaS)?

##### Nhóm 2: Trụ cột Đội ngũ Sáng lập & Năng lực Nhân sự (Founders & Team Profile)
5. **[Vai trò cốt lõi của Co-founder Kỹ thuật (Technical Co-founder Advantage)]**
   * *Câu hỏi chi tiết:* Sự hiện diện của co-founder có chuyên môn kỹ thuật (`technical_cofounder = 1`) giúp làm giảm tỷ lệ thất bại bao nhiêu phần trăm trong các lĩnh vực công nghệ cao (Tech SaaS, Fintech, Biotech) so với nhóm không có co-founder kỹ thuật?
6. **[Quy mô nhóm sáng lập tối ưu (Solo Founder vs Co-founding Teams)]**
   * *Câu hỏi chi tiết:* Tỷ lệ thất bại của các startup được vận hành bởi một sáng lập viên duy nhất (Solo Founder - `n_cofounders = 1`) có cao hơn đáng kể so với các nhóm đồng sáng lập (2, 3 hoặc 4 người) không, và số lượng thành viên đồng sáng lập nào mang lại tỷ lệ đạt trạng thái IPO cao nhất?
7. **[Ảnh hưởng của Kinh nghiệm thoái vốn quá khứ (Serial Entrepreneur Effect)]**
   * *Câu hỏi chi tiết:* Các nhà sáng lập đã từng có lịch sử thoái vốn thành công trước đó (`founder_prior_exits >= 1`) có thời gian sống sót trung bình và tỷ lệ gọi vốn thành công ở các vòng lớn (`> 5M USD`) vượt trội hơn bao nhiêu lần so với các nhà sáng lập khởi nghiệp lần đầu (`founder_prior_exits = 0`)?
8. **[Mối liên hệ giữa Độ tuổi nhà sáng lập và Kết quả vòng đời]**
   * *Câu hỏi chi tiết:* Nhóm độ tuổi nào của nhà sáng lập (`< 25`, `25 - 35`, `36 - 50`, `> 50`) chiếm tỷ trọng thành công (Exit qua Acquired/IPO) lớn nhất, và tỷ lệ mở rộng quy mô sai lầm (`premature_scaling`) có xu hướng tập trung nhiều hơn ở nhóm sáng lập viên trẻ tuổi hay không?

##### Nhóm 3: Trụ cột Năng lực Thực thi & Bối cảnh Thị trường (Execution & Market Dynamics)
9. **[Cạm bẫy mở rộng quy mô quá sớm (The Premature Scaling Trap)]**
   * *Câu hỏi chi tiết:* Những startup mắc phải sai lầm mở rộng quy mô trước hạn (`premature_scaling = 1`) có tỷ lệ thất bại chênh lệch như thế nào so với nhóm mở rộng đúng thời điểm, và lý do giải thể chính của nhóm này có phải là cạn kiệt dòng tiền (`ran_out_of_cash`) hay không?
10. **[Hiệu quả của chiến lược Chuyển hướng mô hình kinh doanh (Pivoting Strategy)]**
    * *Câu hỏi chi tiết:* Số lần chuyển hướng mô hình (`pivots` từ 0 đến 3 lần) tác động như thế nào đến xác suất sống sót của startup? Có tồn tại một "ngưỡng chuyển hướng vàng" (ví dụ 1–2 lần) giúp tối ưu hóa khả năng tồn tại so với việc kiên định không đổi hướng (0 lần) hoặc chuyển hướng quá nhiều (3 lần)?
11. **[Bản đồ rủi ro theo Lĩnh vực kinh doanh (Industry Risk Profiling)]**
    * *Câu hỏi chi tiết:* Trong số 11 ngành nghề kinh doanh, 3 ngành nghề nào có tỷ lệ thất bại cao nhất và 3 ngành nghề nào có tỷ lệ sống sót cao nhất? Lý do thất bại phổ biến nhất (Top Failure Reason) của từng ngành nghề cụ thể là gì?
12. **[Tác động của Chu kỳ Kinh tế vĩ mô theo Năm thành lập (Cohort Analysis)]**
    * *Câu hỏi chi tiết:* Các thế hệ startup (Cohorts) thành lập trong giai đoạn khủng hoảng tài chính (2008 - 2011) và giai đoạn đại dịch Covid-19 (2020 - 2021) có thời gian cầm cự (`years_to_outcome`) và lượng vốn huy động trung bình khác biệt như thế nào so với thế hệ thành lập trong kỷ nguyên bùng nổ vốn rẻ (Tech Bull Run 2012 - 2019)?

##### Nhóm 4: Trụ cột Khai phá Dữ liệu, Phân loại & Chỉ số Đột phá (Data Mining & Advanced Analytics)
13. **[Phân tích cấu trúc nguyên nhân sụp đổ theo Thời gian hoạt động]**
    * *Câu hỏi chi tiết:* Trong các giai đoạn tuổi thọ khác nhau (`Năm 1 - 2`, `Năm 3 - 5`, `Trên 5 năm`), cơ cấu nguyên nhân thất bại (`failure_reason`) biến động ra sao? Nguyên nhân do "Xung đột nội bộ" (`team_conflict`) hay "Không có nhu cầu thị trường" (`no_market_need`) diễn ra sớm hơn so với việc "Bị đối thủ đè bẹp" (`outcompeted`)?
14. **[Đặc trưng của Top 1% Siêu Startup đạt trạng thái Niêm yết (IPO Profile)]**
    * *Câu hỏi chi tiết:* Nhóm các startup đặc biệt thành công đạt tới ngưỡng IPO (chiếm tỷ lệ thiểu số trong tập dữ liệu) sở hữu những đặc trưng chung nào nổi bật nhất về: cơ cấu đội ngũ sáng lập, hình thức huy động vốn, số lần chuyển hướng mô hình và lượng vốn huy động trung bình so với toàn bộ phần còn lại?
15. **[Đánh giá bộ chỉ số cảnh báo sớm nguy cơ phá sản phục vụ Data Mining]**
    * *Câu hỏi chi tiết:* Khi kết hợp đồng thời 3 yếu tố rủi ro cao: *Không có co-founder kỹ thuật*, *Mắc bẫy Premature Scaling* và *Runway dưới 6 tháng*, xác suất doanh nghiệp bị giải thể (`failed = 1`) đạt mức bao nhiêu phần trăm? Đây có phải là tổ hợp thuộc tính có lực phân tách (Information Gain / Feature Importance) mạnh nhất trong mô hình khai phá dữ liệu phân lớp nhị phân hay không?

---

### 4. KẾ HOẠCH BÀN GIAO VÀ PHÂN CÔNG CÔNG VIỆC

#### 4.1 Cấu trúc thư mục bàn giao (Final Project Deliverables)
```text
FINAL_PROJECT_DWH_OLAP/
│
├── Data/
│   ├── startup_survival_master.csv        # File dữ liệu gốc 48.000 dòng, 30 cột
│   └── data_dictionary_startup.csv        # Từ điển dữ liệu mô tả thuộc tính
│
├── Database/
│   ├── StartupSurvival_DW.mdf             # Data file của Kho dữ liệu SQL Server
│   ├── StartupSurvival_DW.ldf             # Log file của Kho dữ liệu SQL Server
│   └── DDL_Create_Tables.sql              # Script tạo bảng Star Schema và khóa chính/khóa ngoại
│
├── Source/
│   ├── SSIS_Startup_ETL/                  # Solution ETL Microsoft SSIS (.sln & .dtsx)
│   ├── SSAS_Startup_Cube/                 # Solution Cube Microsoft SSAS Multidimensional (.sln)
│   └── Excel_Pivot_Analysis.xlsx          # File 5 PivotTable & PivotChart kết nối SSAS
│
├── Reports/
│   ├── PowerBI_Reports.pbix               # 3 Dashboard phân tích chuyên sâu trên Power BI
│   └── LookerStudio_Links.txt             # Link truy cập 3 Dashboard trên Google Looker Studio
│
├── Video/
│   └── Demo_System_Walkthrough.mp4        # Video quay luồng SSIS, SSAS Cube, Power BI và Data Mining
│
├── Document/
│   └── Project_Final_Report.docx          # Báo cáo đồ án hoàn chỉnh theo mẫu chuẩn
│
└── group_members.txt                      # Thông tin sinh viên, MSSV và phân công công việc
```

#### 4.2 Phân công nhiệm vụ nhóm 3 sinh viên

| STT | Họ và tên sinh viên | Vai trò chính | Nhiệm vụ kỹ thuật cụ thể | Tỷ lệ đóng góp |
| :---: | :--- | :--- | :--- | :---: |
| **1** | **Sinh viên 1** (Trưởng nhóm) | Data Engineer & SSIS Lead | - Khảo sát và tiền xử lý dữ liệu thô.<br>- Thiết kế DDL Star Schema trên SQL Server.<br>- Xây dựng Package SSIS ETL hoàn chỉnh.<br>- Soạn 15 câu truy vấn SQL Manual. | 34% |
| **2** | **Sinh viên 2** | SSAS Architect & MDX Specialist | - Xây dựng SSAS Multidimensional Project.<br>- Thiết kế Hierarchies, Measures, KPIs.<br>- Soạn 15 câu truy vấn MDX nâng cao.<br>- Xây dựng 5 PivotTable trên Excel. | 33% |
| **3** | **Sinh viên 3** | BI Analyst & Data Mining Lead | - Thiết kế 3 Dashboard trên Power BI Desktop.<br>- Thiết kế 3 Dashboard trên Looker Studio.<br>- Xây dựng mô hình Data Mining (Classification).<br>- Tổng hợp báo cáo Word (.docx) và quay Video demo. | 33% |
