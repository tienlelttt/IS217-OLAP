## TRUY VẤN MDX – 15 CÂU THEO BỘ CHUẨN SSAS

Các truy vấn MDX dưới đây giữ nguyên số thứ tự và mục tiêu nghiệp vụ của Q1–Q15 trong Mục 3.10.

#### 3.10.1.3. Sử dụng ngôn ngữ MDX
```mdx
SELECT
  NON EMPTY { 
    [Measures].[Total Raised Usd], 
    [Measures].[Avg Monthly Burn Rate] 
  } ON COLUMNS,
  NON EMPTY [Dim_Industry].[Industry].Members ON ROWS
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
  NON EMPTY [Dim_Funding].[Funding Path].Members ON ROWS
FROM [Startup Cube]
```

---

#### 3.10.3.3. Sử dụng ngôn ngữ MDX
```mdx
WITH 
SET [HighRiskFundingPaths] AS
  Filter(
    [Dim_Funding].[Funding Path].[Funding Path].Members,
    [Measures].[Fact Startup Count] > 0
  )
SELECT
  { 
    [Measures].[Fact Startup Count],
    [Measures].[Avg Monthly Burn Rate],
    [Measures].[Avg Runway Months] 
  } ON COLUMNS,
  NON EMPTY [HighRiskFundingPaths] ON ROWS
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

---

#### 3.10.6.3\. Sử dụng ngôn ngữ MDX
```mdx
WITH 
  MEMBER [Measures].[Total Market Capital] AS
    ( [Dim_Industry].[Industry].[All], [Measures].[Total Raised Usd] )
  MEMBER [Measures].[Capital Share %] AS
    IIF([Measures].[Total Market Capital] = 0, NULL,
        [Measures].[Total Raised Usd] / [Measures].[Total Market Capital]),
    FORMAT_STRING = "0.00%"
SELECT
  NON EMPTY { 
    [Measures].[Total Raised Usd], 
    [Measures].[Capital Share %] 
  } ON COLUMNS,
  NON EMPTY Order(
    [Dim_Industry].[Industry].[Industry].Members,
    [Measures].[Total Raised Usd],
    BDESC
  ) ON ROWS
FROM [Startup Cube]
```

---

#### 3.10.7.3\. Sử dụng ngôn ngữ MDX
```mdx
SELECT
  NON EMPTY { 
    [Measures].[Cofounder Conflict], 
    [Measures].[Team Completeness] 
  } ON COLUMNS,
  NON EMPTY Head(
    Filter(
      [Dim_Founder].[Founder Key].[Founder Key].Members, 
      [Measures].[Cofounder Conflict] > 5
    ), 
    100
  ) ON ROWS
FROM [Startup Cube]
```

---

#### 3.10.8.3. Sử dụng ngôn ngữ MDX
```mdx
SELECT
  { 
    [Measures].[Fact Startup Count], 
    [Measures].[Total Raised Usd] 
  } ON COLUMNS,
  NON EMPTY 
    GENERATE(
      [Dim_Outcome].[Outcome Group].[Outcome Group].Members,
      TOPCOUNT(
        [Dim_Outcome].[Outcome Group].CurrentMember * [Dim_Industry].[Industry].[Industry].Members,
        3,
        [Measures].[Total Raised Usd]
      )
    ) ON ROWS
FROM [Startup Cube]
```

---

#### 3.10.9.3. Sử dụng ngôn ngữ MDX
```mdx
WITH 
  MEMBER [Measures].[Total Failed Startups] AS
    ( [Dim_Outcome].[Failure Reason].[All], [Measures].[Failed] )
  MEMBER [Measures].[Failure Share %] AS
    IIF([Measures].[Total Failed Startups] = 0, NULL,
        [Measures].[Failed] / [Measures].[Total Failed Startups]),
    FORMAT_STRING = "0.00%"
SELECT
  NON EMPTY { 
    [Measures].[Failed], 
    [Measures].[Failure Share %] 
  } ON COLUMNS,
  NON EMPTY Order(
    Except(
      [Dim_Outcome].[Failure Reason].[Failure Reason].Members,
      { [Dim_Outcome].[Failure Reason].[survived] }
    ),
    [Measures].[Failed],
    BASC
  ) ON ROWS
FROM [Startup Cube]
```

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

#### 3.10.11.3. Sử dụng ngôn ngữ MDX
```mdx
SELECT
  { 
    [Measures].[Fact Startup Count],
    [Measures].[Avg PMF Score], 
    [Measures].[Avg Unit Economics Score] 
  } ON COLUMNS,
  NON EMPTY 
    Union(
      [Dim_Execution].[Premature Scaling].[Premature Scaling].Members,
      { [Dim_Execution].[Premature Scaling].[All] }
    ) ON ROWS
FROM [Startup Cube]
```

---

#### 3.10.12.3. Sử dụng ngôn ngữ MDX
```mdx
SELECT
  { 
    [Measures].[Total Raised Usd], 
    [Measures].[YTD Total Raised] 
  } ON COLUMNS,
  NON EMPTY 
    [Dim_Time].[Founding Year].[Founding Year].Members ON ROWS
FROM [Startup Cube]

SELECT
  { 
    [Measures].[Total Raised Usd], 
    [Measures].[YTD Total Raised] 
  } ON COLUMNS,
  NON EMPTY 
    LastPeriods(10, [Dim_Time].[Founding Year].[Founding Year].[2021]) ON ROWS
FROM [Startup Cube]
```

---

#### 3.10.13.3. Sử dụng ngôn ngữ MDX
```mdx
SELECT
  { 
    [Measures].[Fact Startup Count], 
    [Measures].[Prev Year Startups],
    [Measures].[YoY Growth %] 
  } ON COLUMNS,
  NON EMPTY 
    Union(
      TopCount([Dim_Time].[Founding Year].[Founding Year].Members, 3, [Measures].[YoY Growth %]),
      BottomCount([Dim_Time].[Founding Year].[Founding Year].Members, 3, [Measures].[YoY Growth %])
    ) ON ROWS
FROM [Startup Cube]
```

---

#### 3.10.14.3. Sử dụng ngôn ngữ MDX
```mdx
SELECT
  { 
    [Measures].[Fact Startup Count],
    [Measures].[Total Raised Usd],
    [Measures].[Avg Years To Outcome]
  } ON COLUMNS,
  NON EMPTY 
    DrilldownLevel(
      [Dim_Time].[Time Hierarchy].[Founding Year].Members
    ) ON ROWS
FROM [Startup Cube]
```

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
