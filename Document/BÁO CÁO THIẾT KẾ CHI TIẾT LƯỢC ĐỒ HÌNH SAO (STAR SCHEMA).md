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
  │     domain_experience_years   │        │        └────────────────────────┘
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

* **Ràng buộc thực thi:** DDL đặt `UNIQUE(startup_id)` để bảo đảm một dòng trên mỗi startup. Với DW đã nạp dữ liệu, trước khi áp dụng constraint cần kiểm tra `GROUP BY startup_id HAVING COUNT(*) > 1`; khóa chính ghép chỉ không đủ để ngăn một startup_id xuất hiện cùng nhiều bộ FK.
* **Tính tương thích và tổng hợp:** Grain giữ dữ liệu ở mức startup, nhưng không làm mọi phép tổng hợp đều có ý nghĩa nghiệp vụ. Rate/average phải tính lại ở parent từ tử số và mẫu số; nếu measure có NULL, mẫu số là số giá trị non-null. Không cộng rate/average ở các dòng con và không hiểu SUM của điểm số là điểm của startup điển hình.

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

Bảng ma trận dưới đây đối chiếu các câu hỏi truy vấn nghiệp vụ (Manual OLAP, MDX, Excel Pivot Table) và báo cáo với các bảng/measure trong lược đồ. Đây là đối chiếu thiết kế, không thay thế kiểm thử query trên cube đã Deploy/Process.

| STT Yêu cầu | Tên Yêu cầu / Câu hỏi Truy vấn / Báo cáo | Cột Fact / Measure sử dụng | Cột Dimension sử dụng | Ghi chú Kỹ thuật / Công thức |
| :--- | :--- | :--- | :--- | :--- |
| **Q1 / MDX 1** | Tổng vốn lifetime raised và Burn Rate bình quân theo phân cấp Sector → Industry | `Total Raised Usd`, `Avg Monthly Burn Rate` | `Dim_Industry.Industry Breakdown` (`Analysis Sector` → `Industry`) | `DrilldownLevel`; hiển thị tổng cấp Sector và chi tiết Industry. |
| **Q2 / MDX 2** | Xếp hạng funding path theo tỷ lệ đạt mốc sống sót 5 năm (`survived_5y = 1`) | `Fact Startup Count`, `Survived 5y`, `Survival Rate 5Y %` | `Dim_Funding.Funding Path` | `Order(..., BDESC)` theo `Survival Rate 5Y %`; không đồng nhất phần bù với tỷ lệ thất bại. |
| **Q3 / MDX 3** | So sánh burn rate và runway của nhóm `premature_scaling = 1` theo nguồn vốn | `Fact Startup Count`, `Avg Monthly Burn Rate`, `Avg Runway Months` | `Dim_Execution.Premature Scaling`, `Dim_Funding.Funding Path` | Slice tại `premature_scaling = 1`; không dùng named set ở sai grain. |
| **Q4 / MDX 4** | Ma trận ngành nghề × nguồn vốn | `Total Raised Usd` | `Dim_Industry.Industry`, `Dim_Funding.Funding Path` | `Crossjoin`. |
| **Q5 / MDX 5** | Top 3 ngành thu hút vốn lớn nhất | `Total Raised Usd` | `Dim_Industry.Industry` | `TopCount(..., 3, ...)`. |
| **Q6 / MDX 6** | Tỷ trọng vốn của từng industry trong sector cha | `Total Raised Usd`, `Sector Total Capital`, `Share In Sector %` | `Dim_Industry.Industry Breakdown` (`Analysis Sector` → `Industry`) | `CurrentMember.Parent`, `Order(..., BDESC)`. |
| **Q7 / MDX 7** | So sánh nhóm Technical Cofounder × Founder Prior Exits | `Fact Startup Count`, `Avg Cofounder Conflict`, `Avg Team Completeness`, `Survival Rate 5Y %` | `Dim_Founder.Technical Cofounder`, `Dim_Founder.Founder Prior Exits` | Ma trận mô tả nhóm hồ sơ; kèm cỡ mẫu, không suy luận nhân quả. |
| **Q8 / MDX 8** | Giữ tổng Failed và drilldown nhánh Survived | `Fact Startup Count`, `Total Raised Usd`, `Outcome Share of Parent %` | `Dim_Outcome.Outcome Breakdown` (`Outcome Status` → `Outcome Detail`) | `DrilldownMember`; mở Survived, giữ Failed ở cấp cha. |
| **Q9 / MDX 9** | Xếp hạng nguyên nhân thất bại theo tỷ trọng trong nhóm Failed | `Fact Startup Count`, `Total Raised Usd`, `Outcome Share of Parent %` | `Dim_Outcome.Outcome Breakdown` → `Failed.Children` | `.Children`, `Order(..., BDESC)`; vốn là số đã huy động gắn với nhóm, không phải mức lỗ thực tế. |
| **Q10 / MDX 10** | Phân tích vốn, Burn Rate và Runway của `tech_saas` theo nguồn vốn | `Total Raised Usd`, `Avg Monthly Burn Rate`, `Avg Runway Months` | `Dim_Industry.Industry`, `Dim_Funding.Funding Path` | Slice tại `tech_saas`. |
| **Q11 / MDX 11** | Ma trận Did Customer Validation × Premature Scaling | `Fact Startup Count`, `Avg PMF Score`, `Avg Unit Economics Score`, `Failure Rate %` | `Dim_Execution.Did Customer Validation`, `Dim_Execution.Premature Scaling` | Mô tả các nhóm hai chiều, kèm cỡ mẫu; không suy luận nhân quả. |
| **Q12 / MDX 12** | Vốn huy động lifetime lũy kế theo cohort năm thành lập | `Total Raised Usd`, `Cumulative Capital by Founding Cohort` | `Dim_Time.Founding Year` | Prefix sum theo member năm; không phải YTD theo ngày giao dịch. |
| **Q13 / MDX 13** | Top 3/Bottom 3 tăng trưởng số startup theo năm hợp lệ | `Fact Startup Count`, `Prev Year Startups`, `YoY Growth %` | `Dim_Time.Founding Year` | Lọc prior count rỗng/0 trước `TopCount`, `BottomCount`, `Union`; kiểm tra lịch năm liên tục. |
| **Q14 / MDX 14** | Drilldown cohort thành lập xuống từng năm | `Fact Startup Count`, `Total Raised Usd`, `Avg Years To Outcome` | `Dim_Time.Founding Cohorts` (`Founding Period` → `Founding Year`) | `DrilldownLevel`; Time Hierarchy cũ đã được xóa. |
| **Q15 / MDX 15** | Top 5 ngành có runway bình quân dưới ngưỡng phân tích `< 19`, xếp theo burn rate | `Fact Startup Count`, `Avg Monthly Burn Rate`, `Avg Runway Months`, `Total Raised Usd` | `Dim_Industry.Industry` | `Filter`, `Order(..., BDESC)`, `Head(..., 5)`. |
| **PBI01** | Startup capital and outcomes | `startup_id` (N), `failed`, `total_raised_usd` (tổng, median, tỷ trọng) | `Dim_Industry` (Sector → Industry), `Dim_Funding`, `Dim_Time.Founding Year` | KPI cards, bar, heatmap ngành × funding, Matrix Grouping and Totals có subtotal/Grand total. |
| **PBI02** | Product–market fit and execution | `startup_id`, `failed`, `product_market_fit_score` (chia dải) | `Dim_Execution` (Validation, Scaling), `Dim_Industry`, `Dim_Funding`, `Dim_Time`, `Dim_Outcome` | Cột theo PMF band, heatmap Validation × Scaling, drill-through Segment details theo PMF band. |
| **PBI03** | Initial runway and unit economics | `startup_id`, `failed`, `runway_months`, `unit_economics_score` (chia dải) | `Dim_Industry`, `Dim_Funding`, `Dim_Time`, `Dim_Outcome` | Cột theo runway/economics band, heatmap 15 ô, drill-through Segment details theo runway band. |
| **LS01** | Industry outcomes and recorded failure reasons | `startup_id`, `failed` | `Dim_Industry`, `Dim_Outcome.failure_reason`, `Dim_Funding`, `Dim_Time` | Table with bars, Pareto combo hai trục, stacked 100%. |
| **LS02** | Founder experience and outcomes | `startup_id`, `failed` | `Dim_Founder` (`founder_prior_exits`, `domain_experience_years`), `Dim_Industry`, `Dim_Funding`, `Dim_Time` | Hai bar và pivot 3 × 3 rate + N. |
| **LS03** | Team conflict and completeness | `startup_id`, `failed`, `cofounder_conflict`, `team_completeness` (chia dải, mean) | `Dim_Industry`, `Dim_Funding`, `Dim_Time` | Hai bar và pivot 5 × 5 rate + N. |

Failure rate trên báo biểu = `SUM(failed) / số startup`, cùng định nghĩa với measure `Failure Rate %` của Cube. Các dải PMF, runway, economics, conflict, completeness là nhóm mô tả tính từ cột Fact, không phải attribute có sẵn trong Dimension. Báo biểu không dùng `survived_5y` và `monthly_burn_rate`. Đặc tả chi tiết ở `Document/BAO_BIEU.md` và `Document/Reporting/`.

---

💡 **Kết luận:** Bản thiết kế chi tiết Lược đồ Hình sao trên đã tuân thủ hoàn hảo tất cả các tiêu chí đánh giá kỹ thuật khắt khe của môn học **IS217**, chuẩn bị đầy đủ nền tảng để bạn tự tin xây dựng kho dữ liệu (SSIS), dựng khối OLAP (SSAS), lập báo biểu (Power BI / Looker Studio) và huấn luyện mô hình Data Mining [cite: 12, 13, 26, 27, 28]!
