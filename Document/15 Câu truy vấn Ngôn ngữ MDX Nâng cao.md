## TRUY VẤN MDX – 15 CÂU THEO BỘ CHUẨN SSAS

Các truy vấn và mục tiêu Q1–Q15 được đồng bộ với Mục 3.10.

### Phạm vi kỹ thuật OLAP trong Q1–Q15

| Kỹ thuật | Ví dụ | Ý nghĩa trong bộ query |
|---|---|---|
| Slice | Q3, Q10 | Cố định một member trên trục `WHERE`. |
| Dice / kết hợp chiều | Q3, Q4, Q8, Q9 | Lọc hoặc kết hợp các chiều theo member/hierarchy. |
| Pivot hai trục | Q4 | Đặt Industry và Funding Path trên hai trục khác nhau. |
| Drill-down | Q1, Q8, Q14 | Mở member cha xuống các member con. |
| Roll-up | Q1, ví dụ bổ trợ bên dưới | Q1 giữ member Sector cha cùng Industry con; bộ query chưa có thao tác Drillup riêng. |
| Xếp hạng/lọc/tính toán | Q2, Q5–Q7, Q9, Q13, Q15 | `TopCount`, `TopPercent` (biến thể), `Filter`, `Order`, `Head`, `PrevMember`, `Rank`, `Sum` và các hàm điều kiện. |

Các ví dụ `Descendants`, `Generate`, `TopPercent` là biến thể bổ trợ, không thêm mã câu nghiệp vụ. Các thao tác Cube Browser/Excel còn phụ thuộc phiên bản client và cube đã Process; bảng này mô tả cấu trúc query, không khẳng định đã kiểm thử UI trên máy đích.

#### 3.10.1.3. Sử dụng ngôn ngữ MDX
```mdx
SELECT
  NON EMPTY { 
    [Measures].[Total Raised Usd], 
    [Measures].[Avg Monthly Burn Rate] 
  } ON COLUMNS,
  NON EMPTY DrilldownLevel(
    [Dim_Industry].[Industry Breakdown].[Analysis Sector].Members
  ) ON ROWS
FROM [Startup Cube]
```

`DrilldownLevel` trả member Sector cùng các Industry con để nhìn tổng và chi tiết trong một trục. Nếu chỉ cần lọc riêng Technology & Life Sciences, key của `Analysis Sector` là mã số `10` (caption là tên nhóm), không phải caption trong unique member name:

```mdx
SELECT
  { [Measures].[Total Raised Usd], [Measures].[Avg Monthly Burn Rate] } ON COLUMNS,
  NON EMPTY Descendants(
    [Dim_Industry].[Industry Breakdown].[Analysis Sector].&[10],
    [Dim_Industry].[Industry Breakdown].[Industry],
    SELF
  ) ON ROWS
FROM [Startup Cube]
```

Biến thể `Generate` dưới đây lấy tối đa hai ngành có tổng vốn cao nhất **trong từng Sector**. Đây là truy vấn bổ trợ, không thay Q1:

```mdx
SELECT
  [Measures].[Total Raised Usd] ON COLUMNS,
  NON EMPTY Generate(
    [Dim_Industry].[Industry Breakdown].[Analysis Sector].Members,
    TopCount(
      Descendants(
        [Dim_Industry].[Industry Breakdown].CurrentMember,
        [Dim_Industry].[Industry Breakdown].[Industry],
        SELF
      ),
      2,
      [Measures].[Total Raised Usd]
    )
  ) ON ROWS
FROM [Startup Cube]
```

---

#### 3.10.2.3. Sử dụng ngôn ngữ MDX
```mdx
SELECT
  NON EMPTY { 
    [Measures].[Fact Startup Count], 
    [Measures].[Survived 5y], 
    [Measures].[Survival Rate 5Y %] 
  } ON COLUMNS,
  NON EMPTY Order(
    [Dim_Funding].[Funding Path].[Funding Path].Members,
    [Measures].[Survival Rate 5Y %],
    BDESC
  ) ON ROWS
FROM [Startup Cube]
```



---

#### 3.10.3.3. Sử dụng ngôn ngữ MDX
```mdx
SELECT
  { 
    [Measures].[Fact Startup Count],
    [Measures].[Avg Monthly Burn Rate],
    [Measures].[Avg Runway Months] 
  } ON COLUMNS,
  NON EMPTY [Dim_Funding].[Funding Path].[Funding Path].Members ON ROWS
FROM [Startup Cube]
WHERE ([Dim_Execution].[Premature Scaling].&[1])
```

---

#### 3.10.4.3\. Sử dụng ngôn ngữ MDX
```mdx
SELECT
  NON EMPTY [Dim_Funding].[Funding Path].[Funding Path].Members ON COLUMNS,
  NON EMPTY Crossjoin(
    [Dim_Industry].[Industry].[Industry].Members, 
    { [Measures].[Total Raised Usd] }
  ) ON ROWS
FROM [Startup Cube]
```

---

#### 3.10.5.3\. Sử dụng ngôn ngữ MDX
```mdx
SELECT
  NON EMPTY { [Measures].[Total Raised Usd] } ON COLUMNS,
  NON EMPTY TopCount(
    [Dim_Industry].[Industry].[Industry].Members, 
    3, 
    [Measures].[Total Raised Usd]
  ) ON ROWS
FROM [Startup Cube]
```

Q5 chính vẫn giữ đúng câu hỏi **Top 3 ngành**. Khi cần trả lời câu hỏi khác — cần tối thiểu bao nhiêu ngành để đạt ít nhất một nửa tổng vốn — có thể dùng `TopPercent`:

```mdx
SELECT
  [Measures].[Total Raised Usd] ON COLUMNS,
  NON EMPTY TopPercent(
    [Dim_Industry].[Industry].[Industry].Members,
    50,
    [Measures].[Total Raised Usd]
  ) ON ROWS
FROM [Startup Cube]
```

`TopPercent` sắp giảm dần và trả tập nhỏ nhất có tổng lũy kế đạt ít nhất 50% tổng measure trong tập/ngữ cảnh hiện tại. Dữ liệu CSV hiện tại có 48.000 dòng, không có `total_raised_usd` âm; nếu thay nguồn, cần kiểm tra lại vì giá trị âm làm kết quả TopPercent không còn phù hợp.

---

#### 3.10.6.3. Sử dụng ngôn ngữ MDX

```mdx
WITH
  MEMBER [Measures].[Sector Total Capital] AS
    ([Dim_Industry].[Industry Breakdown].CurrentMember.Parent,
     [Measures].[Total Raised Usd])
  MEMBER [Measures].[Share In Sector %] AS
    IIF([Measures].[Sector Total Capital] = 0, NULL,
        [Measures].[Total Raised Usd] / [Measures].[Sector Total Capital]),
    FORMAT_STRING = "0.00%"
SELECT
  NON EMPTY {
    [Measures].[Total Raised Usd],
    [Measures].[Sector Total Capital],
    [Measures].[Share In Sector %]
  } ON COLUMNS,
  NON EMPTY Order(
    [Dim_Industry].[Industry Breakdown].[Industry].Members,
    [Measures].[Share In Sector %],
    BDESC
  ) ON ROWS
FROM [Startup Cube]
```

* **Diễn giải:** `CurrentMember.Parent` lấy sector cha của từng industry; `Order(..., BDESC)` xếp các ngành theo tỷ trọng trong sector của chính ngành đó. Danh sách được sắp chung theo tỷ lệ, không chia thành nhiều vùng kết quả theo sector.

---

#### 3.10.7.2\. Sử dụng ngôn ngữ MDX
```mdx
WITH
  SET [HighConflictProfiles] AS
    Filter(
      [Dim_Founder].[Founder Key].[Founder Key].Members,
      [Measures].[Fact Startup Count] > 0
      AND [Measures].[Avg Cofounder Conflict] > 5.0
    )
SELECT
  {
    [Measures].[Fact Startup Count],
    [Measures].[Avg Cofounder Conflict],
    [Measures].[Avg Team Completeness]
  } ON COLUMNS,
  NON EMPTY TopCount(
    [HighConflictProfiles], 100,
    [Measures].[Avg Cofounder Conflict]
  ) ON ROWS
FROM [Startup Cube]
```

`Founder Key` biểu diễn hồ sơ theo tổ hợp thuộc tính, không phải mã startup. Q7 này phân tích mức bình quân của hồ sơ và giới hạn đúng Top 100 sau khi lọc, không thay thế truy vấn liệt kê từng startup.

---

#### 3.10.8.3. Sử dụng ngôn ngữ MDX

```mdx
SELECT
  {
    [Measures].[Fact Startup Count],
    [Measures].[Total Raised Usd],
    [Measures].[Outcome Share of Parent %]
  } ON COLUMNS,
  NON EMPTY DrilldownMember(
    {
      [Dim_Outcome].[Outcome Breakdown].[Outcome Status].&[Failed],
      [Dim_Outcome].[Outcome Breakdown].[Outcome Status].&[Survived]
    },
    { [Dim_Outcome].[Outcome Breakdown].[Outcome Status].&[Survived] }
  ) ON ROWS
FROM [Startup Cube]
```

* **Diễn giải:** `DrilldownMember` thay dòng `Survived` bằng các member con của nó; dòng `Failed` vẫn ở cấp cha. Vì vậy kết quả có dòng Failed và ba chi tiết của Survived, không hiển thị đồng thời dòng tổng Survived. Tập đầu vào ghi rõ hai status để bỏ qua member Unknown nếu có.

---

#### 3.10.9.3. Sử dụng ngôn ngữ MDX

```mdx
SELECT
  {
    [Measures].[Fact Startup Count],
    [Measures].[Total Raised Usd],
    [Measures].[Outcome Share of Parent %]
  } ON COLUMNS,
  NON EMPTY Order(
    [Dim_Outcome].[Outcome Breakdown].[Outcome Status].&[Failed].Children,
    [Measures].[Fact Startup Count],
    BDESC
  ) ON ROWS
FROM [Startup Cube]
```

* **Diễn giải:** `.Children` lấy các nguyên nhân thuộc đúng member cha `Failed`; measure `[Outcome Share of Parent %]` dùng tổng count của Failed làm mẫu số. Truy vấn không cần `Except()` để loại nhãn `survived`.

---

#### 3.10.10.3. Sử dụng ngôn ngữ MDX
```mdx
SELECT
    { 
        [Measures].[Total Raised Usd], 
        [Measures].[Avg Monthly Burn Rate], 
        [Measures].[Avg Runway Months] 
    } ON COLUMNS,
    NON EMPTY 
    [Dim_Funding].[Funding Path].[Funding Path].ALLMEMBERS ON ROWS
FROM [Startup Cube]
WHERE ([Dim_Industry].[Industry].[tech_saas])
```

---

#### 3.10.11.2. Sử dụng ngôn ngữ MDX
```mdx
SELECT
  { 
    [Measures].[Fact Startup Count],
    [Measures].[Avg PMF Score], 
    [Measures].[Avg Unit Economics Score] 
  } ON COLUMNS,
  NON EMPTY 
    { [Dim_Execution].[Premature Scaling].[Premature Scaling].&[0], [Dim_Execution].[Premature Scaling].[Premature Scaling].&[1], [Dim_Execution].[Premature Scaling].[All] } ON ROWS
FROM [Startup Cube]
```

---

#### 3.10.12.2. Sử dụng ngôn ngữ MDX
```mdx
SELECT
  { 
    [Measures].[Total Raised Usd], 
    [Measures].[Cumulative Capital by Founding Cohort]
  } ON COLUMNS,
  NON EMPTY 
    [Dim_Time].[Founding Year].[Founding Year].Members ON ROWS
FROM [Startup Cube]

```

Chạy riêng truy vấn dưới đây nếu chỉ cần 5 cohort gần nhất trong phạm vi dữ liệu:

```mdx
SELECT
  { 
    [Measures].[Total Raised Usd], 
    [Measures].[Cumulative Capital by Founding Cohort]
  } ON COLUMNS,
  NON EMPTY 
    LastPeriods(5, [Dim_Time].[Founding Year].[Founding Year].[2021]) ON ROWS
FROM [Startup Cube]
```

Measure lũy kế là lifetime capital theo các cohort năm thành lập đã đi qua; không phải YTD theo ngày giao dịch. Mô hình hiện chưa có ngày/sự kiện gọi vốn; tại All, measure trả tổng vốn trong phạm vi lọc hiện tại.

---

#### 3.10.13.2. Sử dụng ngôn ngữ MDX
```mdx
WITH
  SET [ValidYears] AS
    Filter(
      [Dim_Time].[Founding Year].[Founding Year].Members,
      NOT ISEMPTY([Measures].[Prev Year Startups])
      AND [Measures].[Prev Year Startups] > 0
    )
SELECT
  {
    [Measures].[Fact Startup Count],
    [Measures].[Prev Year Startups],
    [Measures].[YoY Growth %]
  } ON COLUMNS,
  NON EMPTY Union(
    TopCount([ValidYears], 3, [Measures].[YoY Growth %]),
    BottomCount([ValidYears], 3, [Measures].[YoY Growth %])
  ) ON ROWS
FROM [Startup Cube]
```

`ValidYears` loại năm không có prior count hoặc prior count bằng 0. Kết quả chỉ mang nghĩa year-over-year theo lịch nếu các year key liên tục; nếu có khoảng trống, `PrevMember` lấy member Founding Year đứng ngay trước theo thứ tự Key.

---

#### 3.10.14.3. Sử dụng ngôn ngữ MDX

```mdx
SELECT
  {
    [Measures].[Fact Startup Count],
    [Measures].[Total Raised Usd],
    [Measures].[Avg Years To Outcome]
  } ON COLUMNS,
  NON EMPTY DrilldownLevel(
    [Dim_Time].[Founding Cohorts].[Founding Period].Members
  ) ON ROWS
FROM [Startup Cube]
```

* **Diễn giải:** `DrilldownLevel` mở các member `Founding Period` xuống `Founding Year`. Truy vấn giữ nguyên measure trung bình đã định nghĩa trong Cube và hiển thị cấp cohort cùng năm.

---

#### 3.10.15.3. Sử dụng ngôn ngữ MDX
```mdx
WITH 
SET [HighBurnIndustries] AS
  HEAD(
    ORDER(
      FILTER(
        [Dim_Industry].[Industry].[Industry].Members,
        [Measures].[Avg Runway Months] < 19
      ),
      [Measures].[Avg Monthly Burn Rate],
      BDESC
    ),
    5
  )
SELECT
  { 
    [Measures].[Fact Startup Count],
    [Measures].[Avg Monthly Burn Rate],
    [Measures].[Avg Runway Months],
    [Measures].[Total Raised Usd]
  } ON COLUMNS,
  NON EMPTY [HighBurnIndustries] ON ROWS
FROM [Startup Cube]
```

Ngưỡng `< 19` là tham số phân tích do người làm chọn, không phải chuẩn rủi ro. Query xếp theo trung bình ngành và không đặt điều kiện cỡ mẫu tối thiểu; cần đọc cùng `Fact Startup Count`.

### Minh họa Roll-up ở cấp Outcome Status (bổ trợ, không phải Q16)

Truy vấn này trả tổng theo hai member cha `Failed` và `Survived`. So sánh với Q9 để xem các member chi tiết bên dưới `Failed`; đây là góc nhìn tổng hợp cấp cha, không tạo ra một thước đo mới.

```mdx
SELECT
  {
    [Measures].[Fact Startup Count],
    [Measures].[Total Raised Usd]
  } ON COLUMNS,
  NON EMPTY [Dim_Outcome].[Outcome Breakdown].[Outcome Status].Members ON ROWS
FROM [Startup Cube]
```


### Đánh giá các đề xuất chưa áp dụng nguyên trạng

| Đề xuất | Quyết định và lý do |
|---|---|
| Dùng `DrilldownLevel` ở Q1 và `Order` ở Q2 | Đã áp dụng: hierarchy Sector → Industry tồn tại trong cube; Q2 đã có measure Survival Rate 5Y %. |
| Dùng `TopPercent` thay Q5 | Không thay Top 3 hiện hữu vì câu hỏi nghiệp vụ khác. Đã thêm biến thể 50% để đo số ngành tối thiểu đạt ngưỡng tập trung vốn. |
| `Descendants` với key `[Technology & Life Sciences]` | Không dùng unique name theo caption. `Analysis Sector` lấy key `sector_code`; ví dụ đã sửa sang key `10`. |
| `Filter` funding path trong Q3 | Không thêm điều kiện trùng lặp: `WHERE` đã cắt lát `premature_scaling = 1`, còn `NON EMPTY` loại dòng rỗng. |
| Dùng mọi `.Members` trong Q8 hoặc Q11 | Giữ tập status tường minh ở Q8 và hai giá trị 0/1 cùng All ở Q11 để tránh kéo member không thuộc câu hỏi vào kết quả. |
| Bỏ `WITH MEMBER` khỏi Q6 | Không áp dụng: cube chưa có measure tính tỷ trọng vốn trong Sector. `Sector Total Capital` và `Share In Sector %` là phép tính cần thiết cho insight Q6; bỏ chúng sẽ làm mất tử số/mẫu số theo cha. |
| `Crossjoin` tất cả chiều vào cùng một trục ở Q4 | Không thay layout ma trận hiện có: Funding Path ở cột và Industry ở hàng giúp đọc so sánh dễ hơn; hai trục tạo cùng tập giao điểm. |
| Nói bộ 15 câu đã dùng “100%” hàm MDX | Không đưa vào tài liệu. Bộ query dùng một tập hàm phù hợp mục tiêu; không cần dùng mọi hàm để chứng minh độ đa dạng. |
