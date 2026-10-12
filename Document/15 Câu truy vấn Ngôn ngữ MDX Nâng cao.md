Dưới đây là **Mục 3.7 – Truy vấn dữ liệu bằng ngôn ngữ MDX (15 câu truy vấn nâng cao)** được chuyển đổi toàn bộ sang **văn phong báo cáo đồ án chính quy (academic/technical report style)**. Nội dung bám sát các thuộc tính dữ liệu gốc từ `data_dictionary_startup.csv` và thiết kế Lược đồ Hình sao `Fact_Startup`.

---

### 3.7. TRUY VẤN DỮ LIỆU BẰNG NGÔN NGỮ MDX (15 CÂU TRUY VẤN NÂNG CAO)

Ngôn ngữ **Multi-Dimensional Expressions (MDX)** được tích hợp trong **Microsoft SQL Server Analysis Services (SSAS)** cho phép thực hiện các truy vấn dữ liệu đa chiều phức tạp vượt xa khả năng của SQL truyền thống. Dưới đây là 15 câu truy vấn MDX nâng cao được xây dựng nhằm giải quyết các bài toán phân tích chẩn đoán khả năng sống sót của Startup.

---

#### 3.7.1. Câu 1: Thống kê tổng vốn huy động và mức chi tiêu hàng tháng theo ngành nghề (Tối ưu với `NON EMPTY`)
* **Mục tiêu nghiệp vụ:** Thống kê tổng số vốn đầu tư tích lũy (`total_raised_usd`) và mức đốt tiền ròng bình quân mỗi tháng (`monthly_burn_rate`) phân bổ theo từng ngành nghề kinh doanh, đồng thời loại bỏ các dòng/cột chứa giá trị rỗng (`NULL`).
* **Kỹ thuật MDX áp dụng:** Từ khóa `NON EMPTY` trên trục `COLUMNS` (Trục 0) và `ROWS` (Trục 1), tập hợp thuộc tính `.Members`.
* **Đoạn mã truy vấn MDX:**

```mdx
-- Sử dụng Calculated Member [Avg Monthly Burn Rate] đã định nghĩa trong Cube:
SELECT 
  NON EMPTY {[Measures].[total_raised_usd], [Measures].[Avg Monthly Burn Rate]} ON COLUMNS,
  NON EMPTY [Dim Industry].[industry].[industry].Members ON ROWS
FROM [Startup Cube]

-- (Hoặc truy vấn cùng Measure vật lý [monthly_burn_rate] khi cần đối chiếu tổng quy mô chi tiêu):
-- SELECT NON EMPTY {[Measures].[total_raised_usd], [Measures].[monthly_burn_rate]} ON COLUMNS,
--        NON EMPTY [Dim Industry].[industry].[industry].Members ON ROWS FROM [Startup Cube]
```

* **Diễn giải cú pháp:** Mệnh đề `NON EMPTY` loại bỏ các ô dữ liệu không có giao dịch, giúp ma trận trả về sạch sẽ và tối ưu tốc độ xử lý của SSAS Engine. Độ đo `[Avg Monthly Burn Rate]` là Calculated Member được tính toán tự động qua công thức `[monthly_burn_rate] / [Fact Startup Count]` đảm bảo số liệu bình quân chính xác khi tổng hợp.

---

#### 3.7.2. Câu 2: Định nghĩa Thành viên Tính toán (Calculated Member) xác định Tỷ lệ sống sót 5 năm (%) theo Nguồn vốn
* **Mục tiêu nghiệp vụ:** Tạo một độ đo động tính toán tỷ lệ % doanh nghiệp duy trì hoạt động vượt mốc 5 năm dựa trên tổng số lượng startup (`Fact Startup Count`) phân bổ theo từng hình thức huy động vốn (`funding_path`).
* **Kỹ thuật MDX áp dụng:** `WITH MEMBER`, hàm điều kiện `IIF()` xử lý lỗi chia cho 0, định dạng phần trăm `FORMAT_STRING = "Percent"`.
* **Đoạn mã truy vấn MDX:**

```mdx
WITH MEMBER [Measures].[Survival Rate 5Y %] AS
  IIF([Measures].[Fact Startup Count] = 0, NULL,
      [Measures].[survived_5y] / [Measures].[Fact Startup Count]), 
  FORMAT_STRING = "Percent"
SELECT 
  NON EMPTY {[Measures].[Fact Startup Count], [Measures].[survived_5y], [Measures].[Survival Rate 5Y %]} ON COLUMNS,
  NON EMPTY [Dim Funding].[funding_path].[funding_path].Members ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp:** Khai báo `WITH MEMBER` khởi tạo thuộc tính ảo `[Survival Rate 5Y %]` phục vụ tính toán trực tiếp trên khối mà không cần lưu trữ vật lý trong cơ sở dữ liệu.

---

#### 3.7.3. Câu 3: Định nghĩa Tập hợp Đặt tên (Named Set) quản trị nhóm Startup rủi ro tài chính cao
* **Mục tiêu nghiệp vụ:** Trích xuất danh sách các doanh nghiệp nằm trong vùng rủi ro tài chính báo động (thời gian duy trì còn lại `runway_months < 12` tháng) để theo dõi chỉ số đốt tiền bình quân.
* **Kỹ thuật MDX áp dụng:** `WITH SET` khởi tạo Named Set, hàm lọc tập hợp `Filter()`.
* **Đoạn mã truy vấn MDX:**

```mdx
WITH SET [High Risk Startups] AS
  Filter([Dim Execution].[execution_key].[execution_key].Members, [Measures].[runway_months] < 12)
SELECT
  NON EMPTY {[Measures].[monthly_burn_rate], [Measures].[runway_months]} ON COLUMNS,
  NON EMPTY [High Risk Startups] ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp:** Named Set `[High Risk Startups]` đóng vai trò là một bí danh (alias) đại diện cho tập các thành viên thỏa mãn điều kiện lọc, có thể tái sử dụng linh hoạt trong các câu lệnh MDX khác hoặc kết nối trên Excel/Power BI.

---

#### 3.7.4. Câu 4: Phân tích tích Cartesian (Crossjoin) ma trận hai chiều Ngành nghề và Nguồn vốn
* **Mục tiêu nghiệp vụ:** Tạo ma trận kết hợp đa chiều giữa tất cả các ngành nghề kinh doanh và các hình thức gọi vốn để theo dõi tổng số vốn tài trợ ròng huy động được.
* **Kỹ thuật MDX áp dụng:** Hàm tích tập hợp `Crossjoin()`.
* **Đoạn mã truy vấn MDX:**

```mdx
SELECT
  NON EMPTY [Dim Funding].[funding_path].[funding_path].Members ON COLUMNS,
  NON EMPTY Crossjoin([Dim Industry].[industry].[industry].Members, 
                      {[Measures].[total_raised_usd]}) ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp:** `Crossjoin()` nhân tổ hợp tập hợp thành viên của chiều `Dim_Industry` với chỉ số `total_raised_usd` trên trục dòng, kết hợp với các cột chiều `Dim_Funding`.

---

#### 3.7.5. Câu 5: Lọc danh sách Top 3 ngành nghề thu hút vốn đầu tư lớn nhất bằng `TopCount()`
* **Mục tiêu nghiệp vụ:** Xác định 3 ngành nghề dẫn đầu thị trường về tổng số vốn gọi được từ các nhà đầu tư.
* **Kỹ thuật MDX áp dụng:** Hàm xếp hạng trích xuất `TopCount()`.
* **Đoạn mã truy vấn MDX:**

```mdx
SELECT
  NON EMPTY {[Measures].[total_raised_usd]} ON COLUMNS,
  NON EMPTY TopCount([Dim Industry].[industry].[industry].Members, 3, [Measures].[total_raised_usd]) ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp:** Hàm `TopCount()` tự động sắp xếp danh sách các ngành nghề theo thứ tự giảm dần của độ đo `total_raised_usd` và trích xuất đúng 3 phần tử đầu tiên.

---

#### 3.7.6. Câu 6: Tính tỷ lệ phần trăm đóng góp vốn của từng ngành so với toàn bộ thị trường
* **Mục tiêu nghiệp vụ:** Xác định thị phần huy động vốn (%) của từng ngành nghề bằng cách so sánh số vốn của ngành đó với tổng quy mô vốn của toàn bộ thị trường (`[All]`).
* **Kỹ thuật MDX áp dụng:** Tuple tham chiếu cấp tổng `([Dim Industry].[industry].[All], [Measures].[total_raised_usd])`.
* **Đoạn mã truy vấn MDX:**

```mdx
WITH 
MEMBER [Measures].[Total Market Capital] AS
  ([Dim Industry].[industry].[All], [Measures].[total_raised_usd])
MEMBER [Measures].[Capital Share %] AS
  IIF([Measures].[Total Market Capital] = 0, NULL,
      [Measures].[total_raised_usd] / [Measures].[Total Market Capital]), 
  FORMAT_STRING = "Percent"
SELECT
  NON EMPTY {[Measures].[total_raised_usd], [Measures].[Capital Share %]} ON COLUMNS,
  NON EMPTY [Dim Industry].[industry].[industry].Members ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp:** Sử dụng khái niệm Tuple trong MDX để truy xuất trực tiếp giá trị vốn tổng ở nút `[All]` của chiều `Dim_Industry`, phục vụ phép chia tính tỷ lệ phần trăm.

---

#### 3.7.7. Câu 7: Lọc tập các trường hợp mâu thuẫn đồng sáng lập nghiêm trọng bằng `Filter()`
* **Mục tiêu nghiệp vụ:** Trích xuất các startup chịu rủi ro quản trị nội bộ cao (chỉ số xung đột Co-founders `cofounder_conflict > 5.0`) và đối chiếu với điểm số hoàn thiện bộ máy nhân sự (`team_completeness`).
* **Kỹ thuật MDX áp dụng:** Hàm lọc tập hợp theo biểu thức logic `Filter()`.
* **Đoạn mã truy vấn MDX:**

```mdx
SELECT
  NON EMPTY {[Measures].[cofounder_conflict], [Measures].[team_completeness]} ON COLUMNS,
  NON EMPTY Filter([Dim Founder].[founder_key].[founder_key].Members, 
                    [Measures].[cofounder_conflict] > 5) ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp:** `Filter()` quét qua tập thành viên của `Dim_Founder` và trả về danh sách các bản ghi thỏa mãn điều kiện điểm mâu thuẫn vượt ngưỡng 5.0.

---

#### 3.7.8. Câu 8: Phân tích tần suất chuyển hướng mô hình (Pivots) và vòng đời trung bình của nhóm Startup thoái vốn thành công
* **Mục tiêu nghiệp vụ:** Tính số lần chuyển hướng mô hình kinh doanh (`pivots`) và số năm hoạt động trung bình (`years_to_outcome`) của các startup đạt kết quả `acquired` hoặc `ipo`.
* **Kỹ thuật MDX áp dụng:** Lọc tập thuộc tính thành viên `{[Dim Outcome].[outcome].&[acquired], [Dim Outcome].[outcome].&[ipo]}` trên trục dòng và đưa hai độ đo lên trục cột.
* **Đoạn mã truy vấn MDX:**

```mdx
SELECT
  NON EMPTY {[Measures].[pivots], [Measures].[years_to_outcome]} ON COLUMNS,
  NON EMPTY {[Dim Outcome].[outcome].&[acquired], [Dim Outcome].[outcome].&[ipo]} ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp:** Truy vấn tập trung bóc tách hai thước đo thành công cốt lõi cho nhóm các doanh nghiệp thoái vốn thành công.

---

#### 3.7.9. Câu 9: Tính Tỷ lệ thất bại (%) phân bổ theo từng Nguyên nhân thất bại cụ thể
* **Mục tiêu nghiệp vụ:** Thống kê số lượng startup giải thể và tính chỉ số tỷ lệ % đóng góp của từng nguyên nhân thất bại (`failure_reason` như `ran_out_of_cash`, `no_market_need`, `team_conflict`).
* **Kỹ thuật MDX áp dụng:** `WITH MEMBER`, tính công thức Tỷ lệ thất bại (%) kết hợp định dạng phần trăm.
* **Đoạn mã truy vấn MDX:**

```mdx
WITH MEMBER [Measures].[Failure Rate %] AS
  IIF([Measures].[Fact Startup Count] = 0, NULL,
      [Measures].[failed] / [Measures].[Fact Startup Count]), 
  FORMAT_STRING = "Percent"
SELECT
  NON EMPTY {[Measures].[failed], [Measures].[Failure Rate %]} ON COLUMNS,
  NON EMPTY [Dim Outcome].[failure_reason].[failure_reason].Members ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp:** Truy vấn gom nhóm số lượng bản ghi giải thể theo từng nguyên nhân và tính tỷ lệ % trên tổng số quy mô startup.

---

#### 3.7.10. Câu 10: Thực hiện cắt lát dữ liệu (`Slice`) cho ngành `tech_saas` bằng mệnh đề `WHERE`
* **Mục tiêu nghiệp vụ:** Định vị lát cắt phân tích riêng cho ngành Software-as-a-Service (`tech_saas`) để kiểm tra các chỉ số tài chính (Tổng vốn, Burn rate, Runway) theo các hình thức gọi vốn.
* **Kỹ thuật MDX áp dụng:** Mệnh đề cắt lát không gian đa chiều `WHERE` sử dụng thành viên cụ thể `[Dim Industry].[industry].&[tech_saas]`.
* **Đoạn mã truy vấn MDX:**

```mdx
SELECT
  NON EMPTY {[Measures].[total_raised_usd], [Measures].[monthly_burn_rate], [Measures].[runway_months]} ON COLUMNS,
  NON EMPTY [Dim Funding].[funding_path].[funding_path].Members ON ROWS
FROM [Startup Cube]
WHERE ([Dim Industry].[industry].&[tech_saas])
```

* **Diễn giải cú pháp:** Mệnh đề `WHERE` đóng vai trò cố định chiều `Dim_Industry` tại giá trị `tech_saas`, toàn bộ số liệu trên hai trục `COLUMNS` và `ROWS` sẽ tự động lọc theo lát cắt này.

---

#### 3.7.11. Câu 11: So sánh điểm PMF và Unit Economics giữa các nhóm vi phạm mở rộng quá sớm
* **Mục tiêu nghiệp vụ:** Khảo sát sự tương quan giữa sai lầm mở rộng quy mô khi chưa sẵn sàng (`premature_scaling`) tới điểm chất lượng sản phẩm (`product_market_fit_score`) và chỉ số kinh tế đơn vị (`unit_economics_score`).
* **Kỹ thuật MDX áp dụng:** Đưa thuộc tính phân loại nhị phân `[premature_scaling]` từ `Dim_Execution` làm trục dòng.
* **Đoạn mã truy vấn MDX:**

```mdx
SELECT
  NON EMPTY {[Measures].[product_market_fit_score], [Measures].[unit_economics_score]} ON COLUMNS,
  NON EMPTY [Dim Execution].[premature_scaling].[premature_scaling].Members ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp:** Truy vấn đối chiếu trực tiếp hai nhánh `premature_scaling = 1` và `0` trên hai thước đo chất lượng vận hành cốt lõi.

---

#### 3.7.12. Câu 12: Tính số vốn gọi lũy kế theo chu kỳ năm thành lập bằng hàm `YTD()`
* **Mục tiêu nghiệp vụ:** Tính chỉ số lũy kế từ đầu chu kỳ (Year-To-Date) đối với tổng số vốn tài trợ huy động được (`total_raised_usd`) qua các năm thành lập từ 2008 đến 2021.
* **Kỹ thuật MDX áp dụng:** Hàm thời gian chuỗi `YTD()`, `CurrentMember`, hàm tính tổng `Sum()`.
* **Đoạn mã truy vấn MDX:**

```mdx
WITH MEMBER [Measures].[YTD Total Raised] AS
  Sum(YTD([Dim Time].[founding_year].CurrentMember), [Measures].[total_raised_usd])
SELECT
  NON EMPTY {[Measures].[total_raised_usd], [Measures].[YTD Total Raised]} ON COLUMNS,
  NON EMPTY [Dim Time].[founding_year].[founding_year].Members ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp:** Hàm `YTD()` tự động xác định tập hợp các năm từ năm đầu tiên trong phân cấp cho đến năm hiện tại (`CurrentMember`) để tính tổng cộng dồn lũy kế.

---

#### 3.7.13. Câu 13: So sánh quy mô Startup thành lập với năm liền trước bằng hàm `ParallelPeriod()`
* **Mục tiêu nghiệp vụ:** So sánh đối ứng số lượng startup thành lập trong năm hiện tại với quy mô của năm liền trước đó để đánh giá mức độ tăng trưởng của thị trường khởi nghiệp.
* **Kỹ thuật MDX áp dụng:** Hàm chuỗi thời gian song song `ParallelPeriod()`.
* **Đoạn mã truy vấn MDX:**

```mdx
WITH MEMBER [Measures].[Prev Year Startups] AS
  ([Measures].[Fact Startup Count], 
   ParallelPeriod([Dim Time].[founding_year].[founding_year], 1, [Dim Time].[founding_year].CurrentMember))
SELECT
  NON EMPTY {[Measures].[Fact Startup Count], [Measures].[Prev Year Startups]} ON COLUMNS,
  NON EMPTY [Dim Time].[founding_year].[founding_year].Members ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp:** `ParallelPeriod()` lùi lại 1 chu kỳ cấp `founding_year` so với `CurrentMember` để lấy số lượng bản ghi của năm trước đó.

---

#### 3.7.14. Câu 14: Sắp xếp danh sách Nguồn vốn theo Tỷ lệ sống sót 5 năm giảm dần bằng `Order()`
* **Mục tiêu nghiệp vụ:** Xếp hạng các hình thức huy động vốn (`funding_path`) theo thứ tự ưu thế tỷ lệ sống sót vượt mốc 5 năm từ cao xuống thấp.
* **Kỹ thuật MDX áp dụng:** Hàm sắp xếp `Order()`, tùy chọn phá vỡ phân cấp `BDESC`.
* **Đoạn mã truy vấn MDX:**

```mdx
WITH 
MEMBER [Measures].[Survival Rate %] AS
  IIF([Measures].[Fact Startup Count] = 0, NULL, 
      [Measures].[survived_5y] / [Measures].[Fact Startup Count]), 
  FORMAT_STRING = "Percent"
SET [OrderedFunding] AS
  Order([Dim Funding].[funding_path].[funding_path].Members, [Measures].[Survival Rate %], BDESC)
SELECT
  NON EMPTY {[Measures].[Fact Startup Count], [Measures].[Survival Rate %]} ON COLUMNS,
  NON EMPTY [OrderedFunding] ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp:** Hàm `Order()` sắp xếp tập thành viên theo giá trị của Calculated Member `[Survival Rate %]`, cờ `BDESC` đảm bảo sắp xếp giảm dần trên toàn bộ danh sách không phụ thuộc vào bậc phân cấp.

---

#### 3.7.15. Câu 15: Phân tích ảnh hưởng của Co-founder Kỹ thuật tới chỉ số hiệu quả tiếp thị và sức khỏe kinh tế đơn vị
* **Mục tiêu nghiệp vụ:** So sánh hiệu quả tiếp thị (`marketing_effectiveness`) và sức khỏe kinh tế đơn vị (`unit_economics_score`) giữa nhóm startup có nhà đồng sáng lập phụ trách kỹ thuật (`technical_cofounder = 1`) và nhóm không có (`technical_cofounder = 0`).
* **Kỹ thuật MDX áp dụng:** Đưa thuộc tính `technical_cofounder` từ `Dim_Founder` làm trục định danh.
* **Đoạn mã truy vấn MDX:**

```mdx
SELECT
  NON EMPTY {[Measures].[marketing_effectiveness], [Measures].[unit_economics_score]} ON COLUMNS,
  NON EMPTY [Dim Founder].[technical_cofounder].[technical_cofounder].Members ON ROWS
FROM [Startup Cube]
```

* **Diễn giải cú pháp:** Truy vấn đối chiếu sự chênh lệch chất lượng vận hành theo sự hiện diện của nhân sự kỹ thuật trong ban sáng lập.

---

### BẢNG TỔNG HỢP ÁNH XẠ KỸ THUẬT 15 CÂU TRUY VẤN MDX NÂNG CAO

| STT | Tên câu truy vấn MDX | Kỹ thuật / Hàm MDX trọng tâm | Bảng Fact / Độ đo sử dụng | Bảng Dim / Attribute sử dụng |
| :---: | :--- | :--- | :--- | :--- |
| **MDX 1** | Thống kê Vốn gọi & Burn rate theo Ngành | `NON EMPTY`, `.Members` | `total_raised_usd`, `monthly_burn_rate` | `Dim_Industry.industry` |
| **MDX 2** | Tỷ lệ sống sót 5 năm theo Nguồn vốn | `WITH MEMBER`, `IIF()`, `FORMAT_STRING` | `Fact Startup Count`, `survived_5y` | `Dim_Funding.funding_path` |
| **MDX 3** | Nhóm rủi ro tài chính Runway < 12 tháng | `WITH SET`, `Filter()` | `monthly_burn_rate`, `runway_months` | `Dim_Execution.execution_key` |
| **MDX 4** | Ma trận Ngành nghề x Nguồn vốn | `Crossjoin()` | `total_raised_usd` | `Dim_Industry.industry`, `Dim_Funding.funding_path` |
| **MDX 5** | Top 3 ngành nghề thu hút vốn lớn nhất | `TopCount()` | `total_raised_usd` | `Dim_Industry.industry` |
| **MDX 6** | Tỷ lệ % vốn đóng góp so với toàn thị trường | Tuple `([All], [Measure])` | `total_raised_usd` | `Dim_Industry.industry` |
| **MDX 7** | Lọc mâu thuẫn cofounder > 5.0 | `Filter()` | `cofounder_conflict`, `team_completeness` | `Dim_Founder.founder_key` |
| **MDX 8** | Pivots & Vòng đời ở nhóm Thoái vốn thành công | Trục `ROWS` lọc `acquired`/`ipo` | `pivots`, `years_to_outcome` | `Dim_Outcome.outcome` |
| **MDX 9** | Tỷ lệ % Thất bại theo Nguyên nhân | `WITH MEMBER`, `IIF()` | `failed`, `Fact Startup Count` | `Dim_Outcome.failure_reason` |
| **MDX 10** | Cắt lát dữ liệu ngành `tech_saas` | Mệnh đề `WHERE` | `total_raised_usd`, `monthly_burn_rate`, `runway_months` | `Dim_Industry.industry` (`tech_saas`) |
| **MDX 11** | So sánh PMF theo Premature Scaling | Trục `ROWS` nhị phân | `product_market_fit_score`, `unit_economics_score` | `Dim_Execution.premature_scaling` |
| **MDX 12** | Vốn gọi lũy kế theo năm thành lập | `YTD()`, `Sum()`, `CurrentMember` | `total_raised_usd` | `Dim_Time.founding_year` |
| **MDX 13** | So sánh số Startup thành lập với năm trước | `ParallelPeriod()` | `Fact Startup Count` | `Dim_Time.founding_year` |
| **MDX 14** | Sắp xếp Nguồn vốn theo tỷ lệ sống sót | `Order()`, `BDESC`, `WITH SET` | `survived_5y`, `Fact Startup Count` | `Dim_Funding.funding_path` |
| **MDX 15** | Tác động của Technical Cofounder tới Tiếp thị & Unit Economics | Trục `ROWS` nhị phân | `marketing_effectiveness`, `unit_economics_score` | `Dim_Founder.technical_cofounder` |
