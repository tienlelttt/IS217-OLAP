# 📑 BẢN TỔNG HỢP GIẢI TRÌNH KIẾN TRÚC KHO DỮ LIỆU & LƯỢC ĐỒ HÌNH SAO (STAR SCHEMA)

**Đề tài:** *"Xây dựng kho dữ liệu và hệ thống OLAP phân tích khả năng sống sót của Startup"* [cite: 27, 41]  
**Môn học:** Kho dữ liệu và OLAP (IS217) [cite: 27, 41]

---

## PHẦN 1: RÀ SOÁT, KIỂM TRA CHI TIẾT BẢNG FACT, CÁC BẢNG DIM VÀ MỔ XẺ LÝ DO KIẾN TRÚC LƯỢC ĐỒ HÌNH SAO

### 1.1. Rà soát & Kiểm tra Chi tiết Bảng Sự kiện Trung tâm (`Fact_Startup`)

#### A. Mức độ Hạt Dữ liệu (Data Granularity / Grain)
* **Phát biểu Grain chuẩn mực:** *"Mỗi dòng (row) duy nhất trong bảng `Fact_Startup` lưu trữ toàn bộ các chỉ số đo lường định lượng tài chính, quy mô vận hành, các điểm số chẩn đoán sức khỏe và cờ trạng thái kết quả của chính xác **1 Startup trong toàn bộ vòng đời hoạt động** (từ khi thành lập cho đến khi thoái vốn hoặc giải thể)"* [cite: 30].
* **Ràng buộc grain:** DDL dùng khóa chính ghép để nhận diện dòng và thêm `UNIQUE(startup_id)` để thực thi một dòng trên mỗi startup. Trước khi áp dụng ràng buộc vào DW đã có dữ liệu, phải kiểm tra duplicate; ràng buộc không tự giải quyết hay hợp nhất các dòng trùng.
  ```sql
  SELECT startup_id, COUNT(*) AS row_count
  FROM dbo.Fact_Startup
  GROUP BY startup_id
  HAVING COUNT(*) > 1;
  ```
* **Đánh giá tổng hợp:** Grain này giữ độ chi tiết của dữ liệu nguồn, nhưng không làm mọi measure trở thành cộng dồn được về mặt nghiệp vụ. SUM là tử số phù hợp cho average/rate khi mẫu số được xác định đúng; rate và average phải tính lại ở từng parent, không cộng/trung bình các tỷ lệ ở child. Nếu metric có NULL, mẫu số cần đếm giá trị non-null hoặc áp dụng chính sách thiếu dữ liệu đã công bố.

#### B. Phân loại Cấu trúc Cột trong Bảng `Fact_Startup` (20 Thuộc tính)
Bảng Fact bao gồm 20 thuộc tính được thiết kế chuẩn mực theo lý thuyết Kimball [cite: 31, 32]:

1. **07 Khóa ngoại Thay thế (Surrogate Foreign Keys - FKs):**
   * `startup_id` (Degenerate Key - Khóa thoái hóa), `time_key`, `industry_key`, `funding_key`, `founder_key`, `execution_key`, `outcome_key` [cite: 31, 32].
   * *Đánh giá:* **Đúng và Đủ.** Đảm bảo liên kết trực tiếp (1-Hop Join) đến 6 bảng chiều bao quanh [cite: 27, 31].
2. **11 Độ đo Định lượng (Numeric Measures):**
   * *Độ đo Tài chính & Quy mô:* `total_raised_usd` (Tổng vốn gọi - Additive), `monthly_burn_rate` (Mức đốt tiền/tháng - Semi-Additive), `runway_months` (Số tháng dự phòng - Non-Additive), `n_cofounders` (Số Co-founders), `pivots` (Số lần chuyển hướng mô hình), `years_to_outcome` (Số năm hoạt động) [cite: 31, 32, 52].
   * *Độ đo Thang điểm Chẩn đoán (0.0 – 10.0):* `product_market_fit_score`, `unit_economics_score`, `marketing_effectiveness`, `cofounder_conflict`, `team_completeness` [cite: 31, 32].
3. **02 Cờ đếm Cộng dồn (Additive Count Flags):**
   * `failed` (`failed = 1`) và `survived_5y` (`survived_5y = 1`) [cite: 31, 32].
   * *Đánh giá:* Hai cờ dùng cho hai tỷ lệ riêng: `survived_5y` cho tỷ lệ đạt mốc 5 năm; `failed` cho tỷ lệ thất bại. Không lấy `1 − Survival Rate 5Y %` làm `Failure Rate %`, vì hai cờ không mặc nhiên loại trừ nhau.

#### C. Chiến lược Tối ưu Kỹ thuật trong Bảng Fact
* **Loại bỏ thuộc tính dư thừa:** Cột `weekly_hours` (số giờ làm việc/tuần của founder) từ dữ liệu gốc đã được **loại bỏ hoàn toàn** khỏi Bảng Fact [cite: 31, 43]. Cột này không đóng góp vào các truy vấn OLAP hay báo cáo nghiệp vụ, việc loại bỏ giúp tiết kiệm dung lượng lưu trữ khối và tăng tốc độ Indexing [cite: 31, 43, 52].
* **Bảo toàn trạng thái NULL cho Measures:** Giá trị `NULL` ở các độ đo được giữ nguyên, không tự thay bằng 0. Khi tính average bằng `SUM/Fact Startup Count`, mẫu số đúng khi trường metric đầy đủ; nếu có NULL thật, phải dùng số lượng non-null. Không khẳng định riêng việc giữ NULL đã bảo đảm tính chính xác của mọi average.

---

### 1.2. Rà soát & Kiểm tra Chi tiết 6 Bảng Chiều (`Dimension Tables`)

Toàn bộ 6 Bảng Chiều đều sử dụng **Khóa thay thế kiểu số nguyên tự tăng (`INT Identity` Primary Key)** và tích hợp sẵn bản ghi mặc định **`SK = -1` (`Unknown / Not Applicable`)** để đảm bảo tính toàn vẹn tham chiếu, tránh đứt luồng ETL khi dữ liệu nguồn bị khuyết [cite: 33, 41].

```text
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                                     FACT_STARTUP                                       │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ [FK] startup_id (Degenerate)  │ [M]  total_raised_usd         │ [M] marketing_effectiveness│
│ [FK] time_key                 │ [M]  monthly_burn_rate        │ [M] cofounder_conflict     │
│ [FK] industry_key             │ [M]  runway_months            │ [M] team_completeness      │
│ [FK] funding_key              │ [M]  n_cofounders             │ [C] failed                 │
│ [FK] founder_key              │ [M]  pivots                   │ [C] survived_5y            │
│ [FK] execution_key            │ [M]  years_to_outcome         │                            │
│ [FK] outcome_key              │ [M]  product_market_fit_score │                            │
│                               │ [M]  unit_economics_score     │                            │
└────────────────────────────────────────────────────────────────────────────────────────┘
         │               │               │               │               │               │
         ▼               ▼               ▼               ▼               ▼               ▼
┌────────────────┐┌──────────────┐┌──────────────┐┌──────────────┐┌──────────────┐┌──────────────┐
│    DIM_TIME    ││ DIM_INDUSTRY ││ DIM_FUNDING  ││ DIM_FOUNDER  ││DIM_EXECUTION ││ DIM_OUTCOME  │
├────────────────┤├──────────────┤├──────────────┤├──────────────┤├──────────────┤├──────────────┤
│[PK] time_key   ││[PK] industry ││[PK] funding  ││[PK] founder  ││[PK] execution││[PK] outcome  │
│ founding_year  ││     _key     ││     _key     ││     _key     ││     _key     ││     _key     │
│ outcome_year   ││ industry     ││ funding_path ││ founder_prior││ did_customer ││ outcome      │
└────────────────┘└──────────────┘└──────────────┘│   _exits     ││   _validation││failure_reason│
                                                  │prior_failures││ premature    │└──────────────┘
                                                  │domain_experi ││   _scaling   │
                                                  │  ence_years  │└──────────────┘
                                                  │technical_co  │
                                                  │  founder     │
                                                  │age_of_founder│
                                                  └──────────────┘
```

| Tên Bảng Chiều | Khóa chính (PK) | Thuộc tính Ngữ cảnh (Attributes) | Vai trò & Đánh giá Tối ưu |
| :--- | :---: | :--- | :--- |
| **`Dim_Time`** | `time_key` | `founding_year` (2008–2021), `outcome_year` (`founding_year + years_to_outcome`) [cite: 34]. | **Tối ưu cho cohort năm.** Hỗ trợ phân tích Founding Year, prefix sum theo cohort và so sánh với member Founding Year liền trước bằng `PrevMember` theo thứ tự Key; chưa có grain ngày/tháng cho YTD giao dịch. |
| **`Dim_Industry`** | `industry_key` | `industry` (`tech_saas`, `fintech`, `healthtech`, `ecommerce`,...) [cite: 35]. | **Tối ưu.** Chuẩn hóa 11 nhóm ngành nghề kinh doanh, phục vụ cắt lát (Slice) và so sánh định mức ngành (Benchmark) [cite: 35, 48]. |
| **`Dim_Funding`** | `funding_key` | `funding_path` (`bootstrapped`, `angel`, `vc_seed`, `vc_series_a_plus`) [cite: 44]. | **Tối ưu.** Phân loại 4 lộ trình vốn cốt lõi, phục vụ phân tích ma trận rủi ro danh mục đầu tư [cite: 44, 48]. |
| **`Dim_Founder`** | `founder_key` | `founder_prior_exits`, `prior_failures`, `domain_experience_years`, `technical_cofounder`, `age_of_founder` [cite: 36]. | **Tối ưu.** Quản lý toàn bộ hồ sơ năng lực, độ tuổi và kinh nghiệm thực chiến của Lead Founder [cite: 36, 48]. |
| **`Dim_Execution`** | `execution_key` | `did_customer_validation` (1/0), `premature_scaling` (1/0) [cite: 44]. | **Tối ưu.** Đưa 2 cờ chỉ báo rủi ro sai lầm vận hành quan trọng nhất ra bảng chiều để cắt lát ma trận rủi ro [cite: 38, 44]. |
| **`Dim_Outcome`** | `outcome_key` | `outcome` (`failed`, `still_operating`, `acquired`, `ipo`), `failure_reason` [cite: 37]. | **Tối ưu.** Quản lý trạng thái diễn biến kết quả chung cuộc và 9 nguyên nhân giải thể chi tiết [cite: 37, 48]. |

---

### 1.3. Mổ xẻ Lý do Kiến trúc Lược đồ Hình sao (Star Schema 1-Hop Join)

Việc lựa chọn Lược đồ Hình sao thuần túy thay vì Lược đồ Bông tuyết (Snowflake Schema) dựa trên hai nhóm lý do chính [cite: 27, 42]:

#### A. Lý do Nghiệp vụ: Bao phủ 4 Trụ cột Sống còn của Startup
Lược đồ được chia thành 6 chiều bao quanh `Fact_Startup` nhằm giải quyết trọn vẹn **4 trụ cột ảnh hưởng đến sự sống còn của doanh nghiệp khởi nghiệp** [cite: 38, 41]:
1. **Bối cảnh Thị trường & Thời gian (`Dim_Time`, `Dim_Industry`):** Đặt Startup vào dòng chảy thời gian (2008–2021) và đặc thù rủi ro của từng ngành nghề công nghệ [cite: 38, 41].
2. **Đòn bẩy Nguồn vốn (`Dim_Funding`):** Đo lường ảnh hưởng của cấu trúc tài trợ vốn ban đầu tới tốc độ duy trì Runway và mức Burn Rate [cite: 38, 41].
3. **Con người & Đội ngũ Sáng lập (`Dim_Founder`):** Đánh giá vai trò của kinh nghiệm thoái vốn (`founder_prior_exits`) và Co-founder kỹ thuật đối với việc giảm mâu thuẫn nội bộ [cite: 38, 48].
4. **Chất lượng Thực thi & Rủi ro Chiến lược (`Dim_Execution`, `Dim_Outcome`):** Bóc tách hai sai lầm lớn nhất làm chết startup: *Bỏ qua kiểm chứng nhu cầu khách hàng* và *Mở rộng quy mô quá sớm (`premature_scaling`)* [cite: 38, 48].

#### B. Lý do Kỹ thuật Kho dữ liệu
* **Tối ưu hiệu năng truy vấn (1-Hop Join):** Mọi truy vấn từ các công cụ người dùng cuối (SSAS Cube Browser, Power BI, Excel Pivot Table) chỉ cần thực hiện tối đa 1 bước Nối (1-Hop Join) giữa bảng Fact và bảng Dim [cite: 27, 42]. Điều này loại bỏ hoàn toàn chi phí Join phức tạp của mô hình Snowflake [cite: 25, 71].
* **Trực quan và dễ sử dụng:** Mô hình Star Schema thể hiện khung nhìn đa chiều trực quan, dễ hiểu đối với các nhà phân tích nghiệp vụ [cite: 24, 68].

---

## PHẦN 2: GIẢI THÍCH CHI TIẾT LÝ DO PHÂN BỔ 30 THUỘC TÍNH GỐC THEO NGUYÊN TẮC RALPH KIMBALL

### 2.1. Nguyên tắc Phân định Kimball
* **Bảng Fact:** Lưu trữ các sự kiện kinh doanh ở cấp độ hạt mịn nhất (`Granularity`), bao gồm các **Khóa ngoại thay thế (`INT` Foreign Keys)** để liên kết tới bảng Dim, các **Độ đo định lượng (`Numeric Measures`)** có thể gom nhóm (`SUM`, `AVG`), và các **Cờ đếm cộng dồn (`Count Flags`)** [cite: 31, 65, 66].
* **Bảng Dim:** Lưu trữ các **Thuộc tính ngữ cảnh mô tả (`Descriptive Attributes`)** chứa thông tin văn bản hoặc cờ phân loại dùng để cắt lát (`Slice`), chọn khối (`Dice`), phân cấp (`Hierarchy`) và xoay ma trận (`Pivot`) [cite: 67, 68].

---

### 2.2. Bảng Bốc tách Chi tiết Lý do Phân bổ 30 Thuộc tính Gốc

| STT | Thuộc tính gốc (`data_dictionary_startup.csv`) | Vị trí phân bổ trong DW | Loại thuộc tính / Kiểu DL | Lý do phân bổ theo Nguyên tắc Kimball |
| :---: | :--- | :--- | :---: | :--- |
| **1** | `startup_id` [cite: 48] | `Fact_Startup.startup_id` [cite: 32] | Degenerate Key (`VARCHAR(50)`) [cite: 32] | Khóa định danh gốc dạng chuỗi (STP000000,...), giữ dưới dạng Khóa thoái hóa ngay tại Fact để xác định mức hạt dữ liệu (`Grain = 1 dòng/1 Startup`) mà không cần bảng Dim phụ [cite: 30, 32]. |
| **2** | `industry` [cite: 48] | `Dim_Industry.industry` [cite: 35] | Attribute (`NVARCHAR`) [cite: 35] | Thuộc tính văn bản mô tả 11 ngành nghề [cite: 48], dùng để cắt lát (`Slice`) và so sánh Định mức Ngành (Industry Benchmark) [cite: 35, 38]. |
| **3** | `founding_year` [cite: 48] | `Dim_Time.founding_year` [cite: 34] | Attribute (`INT`) [cite: 34] | Năm thành lập (2008–2021) [cite: 48], dùng dựng cohort và so sánh năm; không đại diện ngày phát sinh giao dịch vốn. |
| **4** | `macro_climate` [cite: 48] | *Pipeline Data Mining* | Feature (`Float`) | Điểm bối cảnh vĩ mô tĩnh lúc khởi nghiệp [cite: 48]. Giữ lại ở Staging để huấn luyện Machine Learning, không đưa vào DW để tránh làm phình bảng Fact. |
| **5** | `market_size_score` [cite: 48] | `Fact_Startup.market_size_score` [cite: 32] | Measure (`Float`) [cite: 32] | Thang điểm dung lượng thị trường (0–10) [cite: 48, 49], giữ lại dạng Measure ở Fact để tính giá trị trung bình `AVG` xoay theo các chiều [cite: 32, 39]. |
| **6** | `competition_intensity` [cite: 48]| *Pipeline Data Mining* | Feature (`Float`) | Mức độ cạnh tranh thị trường [cite: 48]. Dùng cho phân tích dự báo Machine Learning. |
| **7** | `founder_prior_exits` [cite: 48] | `Dim_Founder.founder_prior_exits` [cite: 36]| Attribute (`INT`) [cite: 36] | Chỉ số phân loại kinh nghiệm thoái vốn (0, 1, 2+) [cite: 36, 48], dùng để gom nhóm và cắt lát phân tích tố chất Founder [cite: 36, 38]. |
| **8** | `prior_failures` [cite: 48] | `Dim_Founder.prior_failures` [cite: 36] | Attribute (`INT`) [cite: 36] | Số dự án thất bại trong quá khứ [cite: 36, 48], là thuộc tính mô tả hồ sơ nhà sáng lập nằm trong `Dim_Founder` [cite: 36]. |
| **9** | `domain_experience_years` [cite: 48]| `Dim_Founder.domain_experience_years` [cite: 36]| Attribute (`Float`) [cite: 36] | Số năm kinh nghiệm làm việc trong ngành [cite: 36, 48], đóng vai trò thuộc tính ngữ cảnh trong `Dim_Founder` [cite: 36]. |
| **10**| `technical_cofounder` [cite: 48] | `Dim_Founder.technical_cofounder` [cite: 36]| Attribute (`INT`) [cite: 36] | Cờ nhị phân (1: Có, 0: Không) [cite: 36, 49], dùng để cắt lát so sánh hiệu quả tiếp thị giữa các nhóm [cite: 36, 39]. |
| **11**| `n_cofounders` [cite: 48] | `Fact_Startup.n_cofounders` [cite: 32] | Measure (`INT`) [cite: 32] | Số lượng thành viên Co-founders [cite: 32, 48], là độ đo số học liên tục dùng tính `AVG` quy mô bộ máy [cite: 32, 39]. |
| **12**| `cofounder_conflict` [cite: 48] | `Fact_Startup.cofounder_conflict` [cite: 32]| Measure (`Float`) [cite: 32] | Thang điểm mâu thuẫn nội bộ (0–10) [cite: 32, 49], lưu giữ tại Fact để tính `AVG` chẩn đoán rủi ro quản trị [cite: 32, 38]. |
| **13**| `team_completeness` [cite: 48] | `Fact_Startup.team_completeness` [cite: 32]| Measure (`Float`) [cite: 32] | Thang điểm hoàn thiện bộ máy nhân sự (0–10) [cite: 32, 49], dùng tính `AVG` đánh giá chất lượng đội ngũ [cite: 32, 39]. |
| **14**| `age_of_founder` [cite: 48] | `Dim_Founder.age_of_founder` [cite: 36] | Attribute (`INT`) [cite: 36] | Độ tuổi Founder khi khởi nghiệp [cite: 36, 48], thuộc tính phân khoảng ngữ cảnh nằm trong `Dim_Founder` [cite: 36, 39]. |
| **15**| `funding_path` [cite: 48] | `Dim_Funding.funding_path` [cite: 44] | Attribute (`NVARCHAR`) [cite: 44]| Lộ trình gọi vốn (4 giá trị) [cite: 44, 48], dùng cắt lát phân tích ma trận rủi ro danh mục đầu tư [cite: 38, 44]. |
| **16**| `total_raised_usd` [cite: 48] | `Fact_Startup.total_raised_usd` [cite: 32] | Measure (`Float`) [cite: 32] | Tổng số vốn gọi được (USD) [cite: 32, 48], là Độ đo cộng dồn (`Additive Measure`) dùng cho các phép tính `SUM` và `AVG` [cite: 32, 52]. |
| **17**| `monthly_burn_rate` [cite: 48] | `Fact_Startup.monthly_burn_rate` [cite: 32] | Measure (`Float`) [cite: 32] | Mức chi tiêu dòng tiền/tháng (USD) [cite: 32, 48], là Độ đo bán cộng dồn (`Semi-Additive Measure`) dùng tính `AVG` burn rate [cite: 32, 52]. |
| **18**| `runway_months` [cite: 48] | `Fact_Startup.runway_months` [cite: 32] | Measure (`Float`) [cite: 32] | Số tháng duy trì an toàn [cite: 32, 48], là Độ đo không cộng dồn (`Non-Additive Measure`) dùng tính `AVG` runway [cite: 32, 52]. |
| **19**| `product_market_fit_score` [cite: 48]| `Fact_Startup.product_market_fit_score` [cite: 32]| Measure (`Float`) [cite: 32] | Điểm phù hợp sản phẩm - thị trường (0–10) [cite: 32, 49], độ đo cốt lõi dùng tính `AVG` đánh giá hiệu quả vận hành [cite: 32, 38]. |
| **20**| `did_customer_validation` [cite: 48]| `Dim_Execution.did_customer_validation` [cite: 44]| Attribute (`INT`) [cite: 44] | Cờ nhị phân (1: Đã khảo sát, 0: Chưa) [cite: 44, 49], dùng cắt lát ma trận rủi ro vận hành [cite: 38, 44]. |
| **21**| `premature_scaling` [cite: 48] | `Dim_Execution.premature_scaling` [cite: 44]| Attribute (`INT`) [cite: 44] | Cờ nhị phân vi phạm mở rộng quy mô vội vã (1/0) [cite: 44, 49], dùng làm trục phân loại rủi ro [cite: 38, 44]. |
| **22**| `pivots` [cite: 48] | `Fact_Startup.pivots` [cite: 32] | Measure (`INT`) [cite: 32] | Số lần chuyển hướng mô hình [cite: 32, 48], độ đo đếm số học dùng tính `AVG` tần suất chuyển hướng [cite: 32, 39]. |
| **23**| `unit_economics_score` [cite: 48] | `Fact_Startup.unit_economics_score` [cite: 32]| Measure (`Float`) [cite: 32] | Điểm sức khỏe kinh tế đơn vị (0–10) [cite: 32, 49], độ đo tính `AVG` chẩn đoán mô hình chi phí [cite: 32, 38]. |
| **24**| `marketing_effectiveness` [cite: 48]| `Fact_Startup.marketing_effectiveness` [cite: 32]| Measure (`Float`) [cite: 32] | Điểm hiệu quả tiếp thị (0–10) [cite: 32, 49], độ đo tính `AVG` đo lường chuyển đổi [cite: 32, 39]. |
| **25**| `weekly_hours` [cite: 48] | *Loại bỏ khỏi DW* [cite: 31, 43] | - | **Đã loại bỏ** [cite: 31, 43]. Thuộc tính dư thừa không tham gia vào OLAP queries hay báo cáo, loại bỏ để tối ưu bộ nhớ [cite: 31, 43, 52]. |
| **26**| `years_to_outcome` [cite: 48] | `Fact_Startup.years_to_outcome` [cite: 32] | Measure (`Float`) [cite: 32] | Số năm tồn tại đến khi có kết quả [cite: 32, 48], độ đo số học dùng tính `AVG` vòng đời hoạt động [cite: 32, 39]. |
| **27**| `failure_reason` [cite: 48] | `Dim_Outcome.failure_reason` [cite: 37] | Attribute (`NVARCHAR`) [cite: 37]| Thuộc tính mô tả 9 nguyên nhân giải thể [cite: 37, 48], dùng phân tích biểu đồ Pareto nguyên nhân thất bại [cite: 37, 39]. |
| **28**| `outcome` [cite: 48] | `Dim_Outcome.outcome` [cite: 37] | Attribute (`NVARCHAR`) [cite: 37]| Thuộc tính mô tả 4 trạng thái diễn biến chung cuộc [cite: 37, 48], dùng làm trục phân loại kết quả [cite: 37, 39]. |
| **29**| `survived_5y` [cite: 48] | `Fact_Startup.survived_5y` [cite: 32] | Count Flag (`INT`) [cite: 32] | Cờ đếm nhị phân (1/0) [cite: 32, 49], dùng cho hàm `SUM()` tính tử số chỉ số % Tỷ lệ sống sót 5 năm [cite: 32, 39]. |
| **30**| `failed` [cite: 48] | `Fact_Startup.failed` [cite: 32] | Count Flag (`INT`) [cite: 32] | Cờ đếm nhị phân (1/0) [cite: 32, 49], dùng cho hàm `SUM()` tính tử số chỉ số % Tỷ lệ thất bại [cite: 32, 39]. |

---

## PHẦN 3: PHÂN TÍCH CHI TIẾT TỪNG NHÓM THUỘC TÍNH `INT` TRONG BẢNG FACT

Các thuộc tính khóa và độ đo rời rạc trong bảng **`Fact_Startup`** hiện tại **HOÀN TOÀN ĐÚNG VÀ CHUẨN MỰC** theo thiết kế Kho dữ liệu Kimball [cite: 31, 65, 66]. Chúng được chia làm 3 nhóm chức năng kỹ thuật rõ ràng [cite: 31, 32]:

```text
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        3 NHÓM THUỘC TÍNH KHÓA & ĐỘ ĐO RỜI RẠC                          │
├────────────────────────────────────────────────────────────────────────────────────────┤
│  1. SURROGATE FOREIGN KEYS (INT) & DEGENERATE KEY (VARCHAR)                            │
│     - startup_id (Degenerate Key kiểu VARCHAR(50) xác định Grain 1 dòng / 1 Startup)   │
│     - time_key, industry_key, funding_key, founder_key, execution_key, outcome_key (6 FKs INT)│
├────────────────────────────────────────────────────────────────────────────────────────┤
│  2. NUMERIC DISCRETE MEASURES (INT)                                                    │
│     - n_cofounders (Số lượng Co-founders - Độ đo đếm số học)                           │
│     - pivots (Số lần chuyển hướng mô hình - Độ đo tần suất)                            │
├────────────────────────────────────────────────────────────────────────────────────────┤
│  3. ADDITIVE COUNT FLAGS (INT)                                                         │
│     - failed (Cờ đếm nhị phân 1/0 đếm tổng số vụ thất bại)                             │
│     - survived_5y (Cờ đếm nhị phân 1/0 đếm tổng số vụ sống sót > 5 năm)                 │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

### 3.1. Nhóm 1: Khóa ngoại Thay thế & Khóa thoái hóa (`Surrogate Foreign Keys & Degenerate Key`)
* **Danh sách cột:** `startup_id` (VARCHAR(50)), `time_key`, `industry_key`, `funding_key`, `founder_key`, `execution_key`, `outcome_key` (6 FKs INT) [cite: 31, 32].
* **Lý do Kỹ thuật Chuẩn mực:**
  * Theo chuẩn Kimball, tất cả các **Khóa ngoại (Foreign Keys - FKs)** liên kết từ Bảng Fact sang các Bảng Chiều **bắt buộc phải là kiểu số nguyên `INT`** (Surrogate Keys) [cite: 66, 85]. Sử dụng `INT` giúp giảm kích thước Bảng Fact, tối ưu bộ nhớ RAM cho SSAS Cube Engine và đẩy tốc độ phép Nối (1-Hop Join) đạt mức tối đa [cite: 42, 66].
  * `startup_id` đóng vai trò là **Khóa thoái hóa (Degenerate Key)** kiểu `VARCHAR(50)` (chuỗi mã định danh từ dataset: `STP000000`, `STP000001`,...). Khóa này xác định hạt dữ liệu duy nhất (`Grain = 1 dòng / 1 Startup`) mà không cần tạo một bảng Dim_Startup thừa thãi, hoàn toàn tuân thủ lý thuyết Kho dữ liệu [cite: 30, 32, 73].

---

### 3.2. Nhóm 2: Độ đo Đếm Định lượng Rời rạc (`Numeric Discrete Measures`)
* **Danh sách cột:** `n_cofounders` (Số lượng Co-founders), `pivots` (Số lần chuyển hướng) [cite: 31, 32].
* **Lý do Kỹ thuật Chuẩn mực:**
  * Bản chất của hai thuộc tính này là các **chỉ số đếm số học định lượng liên tục/rời rạc** [cite: 31, 67].
  * Chúng tham gia trực tiếp vào các phép toán tổng hợp trên khối OLAP như `AVG()` hay `SUM()` (ví dụ: tính số lần Pivot trung bình của các startup thành công: `AVG(pivots)`) [cite: 32, 39]. Lưu trữ dạng `INT` ngay tại Bảng Fact là hoàn toàn chính xác [cite: 31, 32].

---

### 3.3. Nhóm 3: Cờ đếm Cộng dồn (`Additive Count Flags / Fact Flags`)
* **Danh sách cột:** `failed` (`failed = 1`), `survived_5y` (`survived_5y = 1`) [cite: 31, 32].
* **Lý do Kỹ thuật Chuẩn mực:**
  * Đây là một kỹ thuật thiết kế kinh điển trong Data Warehouse (thường gọi là *Count Flags* hoặc *Additive Flags*) [cite: 31, 32].
  * Việc đưa cờ `1` / `0` dạng `INT` vào bảng Fact cho phép công cụ SSAS Engine, MDX và DAX thực hiện phép tính tổng `SUM()` cực kỳ nhanh chóng để làm tử số cho các công thức tính tỷ lệ phần trăm (%) [cite: 32, 39]:
    $$\text{Survival Rate 5Y \%} = \frac{\text{SUM}(survived\_5y)}{\text{COUNT}(Fact\ Startup\ Count)}$$ [cite: 17, 39]
  * **Lưu ý quan trọng:** Nếu để dưới dạng chuỗi chữ (`'Yes'`/`'No'`) hay boolean thuần trong bảng Fact, công cụ OLAP sẽ **không thể dùng hàm `SUM()` trực tiếp** để tổng hợp tử số [cite: 32, 81].

---

### 3.4. Nhận diện Lỗi Anti-pattern (Khi nào thuộc tính `INT` trong Fact mới bị sai?)

Thuộc tính kiểu `INT` nằm trong bảng Fact chỉ bị coi là **lỗi thiết kế (Anti-pattern)** khi người làm kho dữ liệu đưa trực tiếp các **mã code phân loại danh mục** kiểu `INT` vào Fact (ví dụ: `IndustryCode = 1, 2, 3...` hay `StatusCode = 100, 200...`) mà **KHÔNG thông qua bảng Chiều** để giải nghĩa bằng chuỗi văn bản [cite: 81, 82].

* **Đối chiếu với Đồ án của chúng ta:** Toàn bộ ý nghĩa ngữ cảnh (tên ngành, hình thức vốn, nguyên nhân thất bại...) đều đã được phân tách sạch sẽ sang 6 bảng Chiều (`Dim_Industry`, `Dim_Funding`, `Dim_Outcome`...) [cite: 35, 37, 44]. Bảng Fact chỉ lưu giữ đúng **Khóa ngoại `INT`** trỏ tới các bảng Chiều đó, hoàn toàn đúng chuẩn mực 100% [cite: 31, 32, 42]!
