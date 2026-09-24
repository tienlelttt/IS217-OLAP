# BÁO CÁO THIẾT KẾ CHI TIẾT LƯỢC ĐỒ HÌNH SAO (STAR SCHEMA)

**Đề tài:** *"Xây dựng kho dữ liệu và hệ thống OLAP phân tích khả năng sống sót của Startup"*  
**Môn học:** Kho dữ liệu và OLAP (IS217)

---

## I. SƠ ĐỒ TRỰC QUAN HÓA LƯỢC ĐỒ (SCHEMA DIAGRAM & COLUMN VISUALIZATION)

### 1. Mô hình Lược đồ Hình sao 1-Hop Join

Lược đồ được thiết kế dạng **Star Schema thuần túy** với trung tâm là bảng **Fact_Startup** kết nối trực tiếp đến **6 Bảng Chiều (Dimension Tables)** qua mối quan hệ 1 - N (One-to-Many) [cite: 13].

```
                        ┌────────────────────────┐
                        │        Dim_Time        │
                        ├────────────────────────┤
                        │ PK  time_key           │
                        │     founding_year      │
                        │     outcome_year       │
                        └───────────┬────────────┘
                                    │ 1
                                    │
                                    │ N
  ┌────────────────────────┐        │        ┌────────────────────────┐
  │      Dim_Industry      │        │        │      Dim_Funding       │
  ├────────────────────────┤        │        ├────────────────────────┤
  │ PK  industry_key       ├──────┐ │ ┌──────┤ PK  funding_key        │
  │     industry           │ 1    │ │ │    1 │     funding_path       │
  └────────────────────────┘      │ │ │      └────────────────────────┘
                                N │ │ │ N
                        ┌─────────┴─┴─┴──────────┐
                        │      Fact_Startup      │
                        ├────────────────────────┤
                        │ FK  startup_id (Deg.)  │
                        │ FK  time_key           │
                        │ FK  industry_key       │
                        │ FK  funding_key        │
                        │ FK  founder_key        │
                        │ FK  execution_key      │
                        │ FK  outcome_key        │
                        │ ────────────────────── │
                        │ M   total_raised_usd   │
                        │ M   monthly_burn_rate  │
                        │ M   runway_months      │
                        │ M   n_cofounders       │
                        │ M   pivots             │
                        │ M   years_to_outcome   │
                        │ M   product_market_fit │
                        │ M   unit_economics     │
                        │ M   marketing_effect   │
                        │ M   cofounder_conflict │
                        │ M   team_completeness  │
                        │ C   failed             │
                        │ C   survived_5y        │
                        └─────────┬─┬─┬──────────┘
                                N │ │ │ N
  ┌────────────────────────┐      │ │ │      ┌────────────────────────┐
  │      Dim_Founder       │ 1    │ │ │    1 │     Dim_Execution      │
  ├────────────────────────┤──────┘ │ └──────├────────────────────────┤
  │ PK  founder_key        │        │        │ PK  execution_key      │
  │     founder_prior_exits│        │        │     did_customer_valid.│
  │     prior_failures     │        │        │     premature_scaling  │
  │     domain_exp_years   │        │        └────────────────────────┘
  │     technical_cofounder│        │
  │     age_of_founder     │        │ 1
  └────────────────────────┘ ┌──────┴──────────────────┐
                             │       Dim_Outcome       │
                             ├─────────────────────────┤
                             │ PK  outcome_key         │
                             │     outcome             │
                             │     failure_reason      │
                             └─────────────────────────┘
```

---

### 2. Trực quan hóa cấu trúc cột của từng bảng trong mô hình

```
┌────────────────────────────────────────────────────────────────────────────────────────────┐
│                                     FACT_STARTUP                                           │
├────────────────────────────────────────────────────────────────────────────────────────────┤
│ [FK] startup_id (Degenerate)  │ [M]  total_raised_usd         │ [M] marketing_effectiveness│
│ [FK] time_key                 │ [M]  monthly_burn_rate        │ [M] cofounder_conflict     │
│ [FK] industry_key             │ [M]  runway_months            │ [M] team_completeness      │
│ [FK] funding_key              │ [M]  n_cofounders             │ [C] failed                 │
│ [FK] founder_key              │ [M]  pivots                   │ [C] survived_5y            │
│ [FK] execution_key            │ [M]  years_to_outcome         │                            │
│ [FK] outcome_key              │ [M]  product_market_fit_score │                            │
│                               │ [M]  unit_economics_score     │                            │
└────────────────────────────────────────────────────────────────────────────────────────────┘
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

---

## II. XÁC ĐỊNH MỨC ĐỘ CHI TIẾT DỮ LIỆU (DATA GRANULARITY / GRAIN)

**Phát biểu chính thức về Grain của Bảng Fact:**

> **"Mỗi dòng (row) duy nhất trong bảng Fact_Startup thể hiện toàn bộ các chỉ số đo lường tài chính, quy mô vận hành, các thang điểm chẩn đoán sức khỏe và cờ trạng thái kết quả của chính xác 1 Startup trong toàn bộ vòng đời hoạt động (từ khi thành lập cho đến khi đóng cửa hoặc thoái vốn)."**

* **Tính tương thích:** Mức Granularity này đảm bảo giữ trọn vẹn thông tin cấp hạt mịn nhất của dữ liệu gốc `data_dictionary_startup.csv` [cite: 54], hỗ trợ thực hiện đầy đủ các phép gom nhóm (`SUM`, `AVG`, `COUNT`), các câu truy vấn đa chiều (Manual OLAP, MDX, Excel Pivot Table) và làm đầu vào cho mô hình Data Mining [cite: 13, 16, 28].

---

## III. MÔ TẢ CHI TIẾT BẢNG SỰ KIỆN (`FACT_STARTUP`)

### 1. Phân loại thành phần trong Bảng Fact

* **Khóa liên kết & Khóa thoái hóa:** 1 Khóa thoái hóa `startup_id` (`VARCHAR(50)`, Degenerate Key) và 6 Khóa ngoại (`INT` FKs: `time_key`, `industry_key`, `funding_key`, `founder_key`, `execution_key`, `outcome_key`) [cite: 14].
* **11 Độ đo định lượng (Numeric Measures):**
  * *Tài chính & Quy mô:* `total_raised_usd`, `monthly_burn_rate`, `runway_months`, `n_cofounders`, `pivots`, `years_to_outcome` [cite: 14].
  * *Chẩn đoán & Thang điểm (0–10):* `product_market_fit_score`, `unit_economics_score`, `marketing_effectiveness`, `cofounder_conflict`, `team_completeness` [cite: 14].
* **2 Độ đo đếm cộng dồn (Additive Count Flags):** `failed` (`failed = 1`), `survived_5y` (`survived_5y = 1`) [cite: 14]. *(Cột weekly_hours dư thừa đã được loại bỏ hoàn toàn để tối ưu bộ nhớ kho dữ liệu) [cite: 14].*

---

### 2. Bảng cấu trúc chi tiết từng cột của `Fact_Startup`

| STT | Tên thuộc tính | Kiểu dữ liệu | Loại khóa | NULL / Default | Ý nghĩa nghiệp vụ & Quy tắc ETL |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **1** | `startup_id` | `VARCHAR(50)` | FK (Degenerate) | `NOT NULL` | Khóa định danh thoái hóa cho từng Startup cụ thể (STP000000,...) [cite: 14]. |
| **2** | `time_key` | `INT` | FK | `NOT NULL` | Liên kết đến `Dim_Time` chứa mốc Năm thành lập & Năm kết thúc [cite: 14]. |
| **3** | `industry_key` | `INT` | FK | `NOT NULL` | Liên kết đến `Dim_Industry` phân loại Ngành nghề [cite: 14]. |
| **4** | `funding_key` | `INT` | FK | `NOT NULL` | Liên kết đến `Dim_Funding` phân loại Hình thức nguồn vốn [cite: 14]. |
| **5** | `founder_key` | `INT` | FK | `NOT NULL` | Liên kết đến `Dim_Founder` chứa năng lực & đặc điểm Founder [cite: 14]. |
| **6** | `execution_key` | `INT` | FK | `NOT NULL` | Liên kết đến `Dim_Execution` chứa cờ thực thi & rủi ro [cite: 14]. |
| **7** | `outcome_key` | `INT` | FK | `NOT NULL` | Liên kết đến `Dim_Outcome` chứa kết quả & nguyên nhân thất bại [cite: 14]. |
| **8** | `total_raised_usd` | `FLOAT` | Measure | `NULL` | Tổng số vốn huy động được (USD) [cite: 14]. Giữ NULL nếu chưa gọi vốn [cite: 12]. |
| **9** | `monthly_burn_rate` | `FLOAT` | Measure | `NULL` | Mức chi tiêu/đốt tiền hàng tháng (USD) [cite: 14]. Giữ NULL nếu không có dữ liệu [cite: 12]. |
| **10** | `runway_months` | `FLOAT` | Measure | `NULL` | Số tháng duy trì hoạt động còn lại dựa trên lượng tiền mặt [cite: 14]. |
| **11** | `n_cofounders` | `INT` | Measure | `NULL` | Số lượng thành viên đồng sáng lập [cite: 14]. |
| **12** | `pivots` | `INT` | Measure | `NULL` | Số lần chuyển hướng mô hình kinh doanh ban đầu [cite: 14]. |
| **13** | `years_to_outcome` | `FLOAT` | Measure | `NULL` | Số năm hoạt động từ khi thành lập đến khi đạt kết quả [cite: 14]. |
| **14** | `product_market_fit_score` | `FLOAT` | Measure | `NULL` | Điểm đánh giá sự phù hợp Sản phẩm - Thị trường (0.0 – 10.0) [cite: 14]. |
| **15** | `unit_economics_score` | `FLOAT` | Measure | `NULL` | Điểm sức khỏe chỉ số kinh tế trên đơn vị sản phẩm (0.0 – 10.0) [cite: 14]. |
| **16** | `marketing_effectiveness` | `FLOAT` | Measure | `NULL` | Điểm hiệu quả tiếp thị & thu hút khách hàng (0.0 – 10.0) [cite: 14]. |
| **17** | `cofounder_conflict` | `FLOAT` | Measure | `NULL` | Điểm mức độ mâu thuẫn nội bộ đội ngũ Founder (0.0 – 10.0) [cite: 14]. |
| **18** | `team_completeness` | `FLOAT` | Measure | `NULL` | Điểm mức độ hoàn thiện kỹ năng của đội ngũ sáng lập (0.0 – 10.0) [cite: 14]. |
| **19** | `failed` | `INT` | Count Flag | `DEFAULT 0` | Cờ đếm = 1 nếu Startup thất bại, = 0 nếu sống sót [cite: 14]. |
| **20** | `survived_5y` | `INT` | Count Flag | `DEFAULT 0` | Cờ đếm = 1 nếu Startup sống sót sau 5 năm [cite: 14]. |

---

## IV. MÔ TẢ CHI TIẾT CÁC BẢNG CHIỀU (`DIMENSION TABLES`)

Toàn bộ các bảng chiều đều sử dụng **Khóa thay thế (Surrogate Key - PK)** dạng số nguyên `INT` tự tăng do hệ thống ETL sinh ra [cite: 12]. Đồng thời, tất cả các bảng Dim đều bổ sung bản ghi mặc định **SK = -1 (Unknown / Not Applicable)** để xử lý mượt mà dữ liệu khuyết/rỗng từ bảng Staging mà không làm đứt luồng nạp ETL [cite: 12].

---

### 1. Bảng chiều Thời gian: `Dim_Time`

* **Vai trò:** Cung cấp trục thời gian phân tích xu hướng lịch sử (`Time-Variant`) [cite: 12].
* **Phân cấp (Hierarchy):** `All -> founding_year`
* **Quy chuẩn bản ghi mặc định:** `time_key = -1` -> `founding_year = 0`, `outcome_year = 0` (*Unknown Time*).

| Tên thuộc tính | Kiểu dữ liệu | Loại khóa | NULL / Default | Ý nghĩa nghiệp vụ |
| :--- | :---: | :---: | :--- | :--- |
| `time_key` | `INT` | PK | `NOT NULL` (Identity) | Khóa chính thay thế cho thời gian [cite: 15]. |
| `founding_year` | `INT` | Attribute | `NOT NULL` | Năm thành lập Startup (2008 – 2021) [cite: 15, 54]. |
| `outcome_year` | `INT` | Attribute | `NOT NULL` | Năm kết thúc/khi đạt kết quả (`founding_year + years_to_outcome`) [cite: 12, 15]. |

---

### 2. Bảng chiều Ngành nghề: `Dim_Industry`

* **Vai trò:** Phân loại lĩnh vực hoạt động của Startup [cite: 15].
* **Quy chuẩn bản ghi mặc định:** `industry_key = -1` -> `industry = 'Unknown Industry'`.

| Tên thuộc tính | Kiểu dữ liệu | Loại khóa | NULL / Default | Ý nghĩa nghiệp vụ |
| :--- | :---: | :---: | :--- | :--- |
| `industry_key` | `INT` | PK | `NOT NULL` (Identity) | Khóa chính thay thế cho Ngành nghề [cite: 15]. |
| `industry` | `NVARCHAR(100)` | Attribute | `NOT NULL` | Tên ngành (`tech_saas`, `ecommerce`, `fintech`, `healthtech`,...) [cite: 12, 15, 54]. |

---

### 3. Bảng chiều Nguồn vốn: `Dim_Funding`

* **Vai trò:** Phân loại cấu trúc và kênh huy động vốn ban đầu [cite: 15].
* **Quy chuẩn bản ghi mặc định:** `funding_key = -1` -> `funding_path = 'Unknown Funding'`.

| Tên thuộc tính | Kiểu dữ liệu | Loại khóa | NULL / Default | Ý nghĩa nghiệp vụ |
| :--- | :---: | :---: | :--- | :--- |
| `funding_key` | `INT` | PK | `NOT NULL` (Identity) | Khóa chính thay thế cho Nguồn vốn [cite: 15]. |
| `funding_path` | `NVARCHAR(50)` | Attribute | `NOT NULL` | Hình thức vốn (`bootstrapped`, `angel`, `vc_seed`, `vc_series_a_plus`) [cite: 15, 54]. |

---

### 4. Bảng chiều Nhà sáng lập: `Dim_Founder`

* **Vai trò:** Lưu trữ thông tin hồ sơ, tố chất và kinh nghiệm của đội ngũ Founder [cite: 15].
* **Quy chuẩn bản ghi mặc định:** `founder_key = -1` -> Các chỉ số kinh nghiệm gán bằng `-1` (*Unknown Founder*).

| Tên thuộc tính | Kiểu dữ liệu | Loại khóa | NULL / Default | Ý nghĩa nghiệp vụ |
| :--- | :---: | :---: | :--- | :--- |
| `founder_key` | `INT` | PK | `NOT NULL` (Identity) | Khóa chính thay thế cho Đội ngũ Founder [cite: 15]. |
| `founder_prior_exits` | `INT` | Attribute | `NOT NULL` | Số lần thoái vốn thành công trước đó (0: Chưa, 1: 1 lần, 2+: Nhiều lần) [cite: 15, 54]. |
| `prior_failures` | `INT` | Attribute | `NOT NULL` | Số lượng thất bại ở các dự án khởi nghiệp trước [cite: 15, 54]. |
| `domain_experience_years` | `FLOAT` | Attribute | `NOT NULL` | Số năm kinh nghiệm làm việc trong ngành của Lead Founder [cite: 15, 54]. |
| `technical_cofounder` | `INT` | Attribute | `NOT NULL` | Cờ nhị phân: 1 nếu có Co-founder kỹ thuật, 0 nếu không [cite: 15, 54]. |
| `age_of_founder` | `INT` | Attribute | `NOT NULL` | Độ tuổi của Lead Founder tại thời điểm thành lập [cite: 15, 54]. |

---

### 5. Bảng chiều Thực thi & Rủi ro: `Dim_Execution`

* **Vai trò:** Lưu trữ các cờ hành vi và rủi ro vận hành quan trọng [cite: 15].
* **Quy chuẩn bản ghi mặc định:** `execution_key = -1` -> Các cờ gán bằng `-1` (*Unknown Execution*).

| Tên thuộc tính | Kiểu dữ liệu | Loại khóa | NULL / Default | Ý nghĩa nghiệp vụ |
| :--- | :---: | :---: | :--- | :--- |
| `execution_key` | `INT` | PK | `NOT NULL` (Identity) | Khóa chính thay thế cho Thực thi [cite: 15]. |
| `did_customer_validation` | `INT` | Attribute | `NOT NULL` | Cờ nhị phân: 1 nếu đã khảo sát/xác minh nhu cầu khách hàng trước khi làm sản phẩm [cite: 15, 54]. |
| `premature_scaling` | `INT` | Attribute | `NOT NULL` | Cờ nhị phân: 1 nếu mở rộng quy mô quá sớm khi chưa đạt PMF [cite: 15, 54]. |

---

### 6. Bảng chiều Kết quả & Nguyên nhân: `Dim_Outcome`

* **Vai trò:** Lưu trữ kết cục cuối cùng và lý do thất bại cụ thể của Startup [cite: 15].
* **Quy chuẩn bản ghi mặc định:** `outcome_key = -1` -> `outcome = 'Unknown'`, `failure_reason = 'Not Applicable'`.

| Tên thuộc tính | Kiểu dữ liệu | Loại khóa | NULL / Default | Ý nghĩa nghiệp vụ |
| :--- | :---: | :---: | :--- | :--- |
| `outcome_key` | `INT` | PK | `NOT NULL` (Identity) | Khóa chính thay thế cho Kết quả [cite: 15]. |
| `outcome` | `NVARCHAR(50)` | Attribute | `NOT NULL` | Trạng thái (`failed`, `still_operating`, `acquired`, `ipo`) [cite: 15, 54]. |
| `failure_reason` | `NVARCHAR(100)` | Attribute | `NOT NULL` | Nguyên nhân thất bại (`no_market_need`, `ran_out_of_cash`, `team_conflict`,...) [cite: 12, 15, 54]. |

---

## V. GIẢI THÍCH Ý NGHĨA NGHIỆP VỤ VÀ ÁNH XẠ TRUY VẤN (BUSINESS RATIONALE & QUERY MAPPING)

### 1. Lý do lựa chọn 6 Chiều dữ liệu

Việc phân chia 30 thuộc tính gốc thành 6 Bảng Chiều bao quanh `Fact_Startup` giải quyết trọn vẹn **4 trụ cột quyết định sự sống còn của Startup** [cite: 12]:

1. **Bối cảnh Kinh tế & Thị trường (Dim_Time, Dim_Industry):** Cho phép đặt Startup vào dòng chảy thời gian và đặc thù rủi ro của từng ngành nghề công nghệ [cite: 12].
2. **Đòn bẩy Tài chính (Dim_Funding):** Đo lường mức độ ảnh hưởng của cấu trúc gọi vốn ban đầu tới tốc độ duy trì Runway [cite: 12, 16].
3. **Con người & Năng lực Đội ngũ (Dim_Founder):** Đánh giá xem kinh nghiệm thoái vốn (`founder_prior_exits`) và sự xuất hiện của Co-founder kỹ thuật (`technical_cofounder`) có giúp giảm mâu thuẫn nội bộ (`cofounder_conflict`) hay không [cite: 12, 16].
4. **Thực thi & Sai lầm Chiến lược (Dim_Execution, Dim_Outcome):** Bóc tách trực diện hai "sát thủ" hàng đầu làm chết startup: *Không khảo sát nhu cầu khách hàng* (`did_customer_validation = 0`) và *Mở rộng quy mô quá sớm* (`premature_scaling = 1`) [cite: 12, 16, 54].

---

### 2. Bảng Ma trận Tương thích (Query & Report Mapping Matrix)

Bảng ma trận dưới đây chứng minh Lược đồ Hình sao đề xuất đáp ứng chính xác và 100% các câu hỏi truy vấn nghiệp vụ (Manual OLAP, MDX, Excel Pivot Table) và 6 Báo cáo Dashboard [cite: 16, 25, 26, 27, 29]:

| STT Yêu cầu | Tên Yêu cầu / Câu hỏi Truy vấn / Báo cáo | Cột Fact / Measure sử dụng | Cột Dimension sử dụng | Ghi chú Kỹ thuật / Công thức |
| :--- | :--- | :--- | :--- | :--- |
| **Manual Q1 / MDX 1** | Tổng vốn gọi & Burn rate trung bình theo Ngành | `total_raised_usd`, `monthly_burn_rate` | `Dim_Industry.industry` | Phép toán `SUM`, `AVG`, từ khóa `NON EMPTY` [cite: 16, 17]. |
| **Manual Q2 / MDX 2** | Tỷ lệ sống sót 5 năm theo Nguồn vốn | `survived_5y`, `Fact Startup Count` | `Dim_Funding.funding_path`, `Dim_Industry.industry` | Calculated Member: `Survival Rate 5Y %` [cite: 16, 17]. |
| **Manual Q3** | PMF trung bình theo Năm thành lập x Outcome | `product_market_fit_score` | `Dim_Time.founding_year`, `Dim_Outcome.outcome` | Thao tác Drill-down từ Năm xuống Outcome [cite: 16]. |
| **Manual Q4 / MDX 7** | Mâu thuẫn cofounder ở nhóm bị thất bại | `cofounder_conflict`, `team_completeness` | `Dim_Outcome.outcome`, `Dim_Founder.founder_key` | Mệnh đề `Filter(cofounder_conflict > 5)` [cite: 16, 20]. |
| **Manual Q5 / MDX 8** | Xu hướng số lượng Startup theo Năm | `failed`, `Fact Startup Count` | `Dim_Time.founding_year`, `Dim_Outcome.outcome` | Sử dụng hàm `DESCENDANTS()` qua cấp thời gian [cite: 16, 20]. |
| **Manual Q6 / MDX 15** | Tác động của Founder & Technical Cofounder | `total_raised_usd`, `product_market_fit_score`, `marketing_effectiveness` | `Dim_Founder.founder_prior_exits`, `Dim_Founder.technical_cofounder` | So sánh hiệu quả theo tố chất Founder [cite: 16, 25]. |
| **Manual Q7 / MDX 11** | Premature Scaling theo Nguồn vốn | `product_market_fit_score`, `unit_economics_score` | `Dim_Execution.premature_scaling`, `Dim_Funding.funding_path` | Cắt lát dữ liệu `product_market_fit_score < 5.0` [cite: 16, 22]. |
| **Manual Q8** | Số lần Pivots trung bình ở nhóm thành công | `pivots` | `Dim_Outcome.outcome` | Lọc nhóm `outcome IN ('acquired', 'ipo')` [cite: 16]. |
| **Manual Q9 / MDX 9** | Nguyên nhân thất bại hàng đầu theo Ngành | `failed`, `Fact Startup Count` | `Dim_Outcome.failure_reason`, `Dim_Industry.industry` | Calculated Member: `Failure Rate %` [cite: 16, 21]. |
| **Manual Q10** | Tương quan Co-founders & Team Completeness | `n_cofounders`, `team_completeness` | `Dim_Founder.technical_cofounder` | Lọc nhóm `technical_cofounder = 1` [cite: 16]. |
| **Manual Q14 / MDX 3** | Nhóm rủi ro tài chính cao (Named Set) | `monthly_burn_rate`, `runway_months` | `Dim_Execution.execution_key`, `Dim_Funding.funding_path` | Định nghĩa Named Set `[High Risk Startups]` (`runway_months < 12`) [cite: 16, 18]. |
| **MDX 4, 5, 6, 12, 13** | Các kỹ thuật MDX Nâng cao | `total_raised_usd`, `Fact Startup Count` | `Dim_Industry`, `Dim_Funding`, `Dim_Time` | Các hàm `Crossjoin`, `TopCount`, `YTD()`, `ParallelPeriod()` [cite: 18, 19, 23]. |
| **Excel Pivots 1-5** | Báo cáo Ma trận Excel Pivot Table | Tất cả các Measures | Tất cả 6 Bảng Chiều | Kết nối cổng MSOLAP, Slicers, Pivot Charts [cite: 25]. |
| **Power BI Dash 1** | Executive Overview & Survival Rate | `survived_5y`, `total_raised_usd`, `years_to_outcome` | `Dim_Time`, `Dim_Industry`, `Dim_Outcome` | Biểu đồ Column, Donut, Treemap [cite: 26]. |
| **Power BI Dash 2** | Financial Health & Burn Rate | `monthly_burn_rate`, `runway_months`, `total_raised_usd`, `unit_economics_score` | `Dim_Funding`, `Dim_Industry`, `Dim_Outcome` | Biểu đồ Scatter Plot, Matrix, Bar chart [cite: 26]. |
| **Power BI Dash 3** | Execution Risk Diagnostics | `product_market_fit_score`, `cofounder_conflict`, `failed` | `Dim_Execution`, `Dim_Outcome`, `Dim_Founder` | Biểu đồ Matrix Heatmap, Pareto Chart [cite: 26]. |
| **Looker Reports 1-3** | Industry, Investor, Founder Reports | Tất cả các Measures & Thang điểm | Tất cả 6 Bảng Chiều | Tabular Benchmark, Risk Matrix, Scorecards [cite: 27]. |

---

💡 **Kết luận:** Bản thiết kế chi tiết Lược đồ Hình sao trên đã tuân thủ hoàn hảo tất cả các tiêu chí đánh giá kỹ thuật khắt khe của môn học **IS217**, chuẩn bị đầy đủ nền tảng để bạn tự tin xây dựng kho dữ liệu (SSIS), dựng khối OLAP (SSAS), lập báo biểu (Power BI / Looker Studio) và huấn luyện mô hình Data Mining [cite: 12, 13, 26, 27, 28]!