# PBI01 — Startup capital and outcomes

Cập nhật **19/11/2026**: nhãn tiếng Anh cho ngành, dải KEY TAKEAWAY / NEXT CHECK ở đáy trang chính, card vốn 0.00 (mục cuối). [PBIX](../../Reports/PowerBI/PBI01.pbix) · [Phạm vi sáu báo cáo](../BAO_BIEU.md) · Biên bản nghiệm thu cục bộ, không có trong Git: `.local/Reporting/Update_20261116/BAO_CAO_NGHIEM_THU.md`.

## 1. Nội dung và giao diện

| Object | Gán trường |
|---|---|
| Industry / Founding year | Dim_Industry[Industry label] / Dim_Time[founding_year] |
| 5 cards | N; Total capital billion USD; Median capital thousand USD; Failed count; Failure rate |
| FailureByFunding | Y Dim_Funding[Funding label]; X Failure rate; tooltip N/Failed count/vốn |
| CapitalVsStartups | Y Dim_Funding[Funding label]; X Startup share, Capital share |
| IndustryFundingHeatmap | Rows Dim_Industry[H_Industry], lưu ở cấp industry (level này lấy cột Industry label); Columns Dim_Funding[Funding label]; Values Heat cell; không totals |
| GroupingTotals | Rows H_Industry rồi Dim_Funding[Funding label]; Values N, Failed count, Total capital billion USD, Failure rate; subtotal Sector/Industry và Grand total |

Chỉ tạo **H_Industry: sector_name → industry** trên Dim_Industry, sector_name sắp theo sector_code. Grouping and totals nằm ngay **trang chính**, bên trái; ghi chú ở bên phải. Mặc định ba sector thu gọn và Grand total đều thấy; mở rộng để xem industry/funding trong khung bảng. Heatmap hiện đủ 11 × 4 ô không cuộn, row padding 3. GroupingTotals row padding 5. Không có drill-through ở PBI01; drill-down trên hierarchy là thao tác khác.

Hai measure tỷ trọng chỉ bỏ lọc `Dim_Funding` ở mẫu số, giữ ngành/năm; mỗi series cộng riêng 100%. Vốn tổng chia 10^9, median chia 10^3. Hai measure cũ Filter context/Data state được giữ trong model, không dùng trên trang.

Giao diện báo cáo dùng **tiếng Anh**, phông **Segoe UI**, chữ đen #000000, nền trắng, không shadow, lưới Matrix đen 1 px. Giữ bảng màu riêng: PBI01 xanh dương, PBI02 xanh lá, PBI03 tím. Mỗi trang chính có một khung **READING NOTES**, chữ 12 pt, gồm cách tính, biên nhóm/cơ cấu, năm khoảng màu [0–20%) · [20–40%) · [40–60%) · [60–80%) · [80–100%] và giới hạn dữ liệu mô phỏng. Đậm hơn nghĩa là tỷ lệ cao hơn, chỉ là dải mô tả.

Slicer lọc toàn trang; click chart/heatmap giữ KPI và các nhóm so sánh. Trục tỷ lệ cố định 0–100%. Mẫu số là N của đúng nhóm sau lọc; tổng rate = tổng failed / tổng N. Median/mean tính lại trên startup, không lấy trung bình các median/mean con. N/F trả 0 và tỷ lệ trả BLANK khi không có dữ liệu. Không lưu filter kiểm thử năm 1900 trong bản bàn giao.

## 2. Nguồn và model hiện hành

SQL Server `localhost`, database `StartupSurvival_DW`, **Import**, Windows Authentication. Grain: một dòng/startup_id; 48.000 startup duy nhất. Mỗi PBIX nhập riêng **7 bảng**: `Fact_Startup`, `Dim_Time`, `Dim_Industry`, `Dim_Funding`, `Dim_Founder`, `Dim_Execution`, `Dim_Outcome`.

Sáu quan hệ active **1:* Single** truyền lọc Dim → Fact qua `time_key`, `industry_key`, `funding_key`, `founder_key`, `execution_key`, `outcome_key`; không dùng năm thành lập làm khóa quan hệ. Không còn bảng `Startup`/`Funding` cũ. Home table của mọi measure là `Fact_Startup`. Mỗi slicer, chart và Matrix dùng field Dim có visual filter `[N] > 0`, loại member −1 không có Fact.

`Dim_Funding[Funding label]` sắp theo `Funding order`: Bootstrapped → Angel → VC Seed → VC Series A+. Thuộc tính ngành/năm/funding lấy từ Dim tương ứng. Không cộng cờ ở Dim để tính tỷ lệ startup; phải lọc Dim rồi đếm Fact.

## 3. Công thức đang dùng

Mỗi định nghĩa dưới đây là một object riêng trong Power BI; các dòng Sort by mô tả thuộc tính model.

```dax
// Measure; Home table: Fact_Startup
N = COALESCE(DISTINCTCOUNT(Fact_Startup[startup_id]), 0)

// Measure; Home table: Fact_Startup
Failed count = COALESCE(SUM(Fact_Startup[failed]), 0)

// Measure; Home table: Fact_Startup
Failure rate = DIVIDE([Failed count], [N])

// Measure; Home table: Fact_Startup
Total capital USD = SUM(Fact_Startup[total_raised_usd])

// Measure; Home table: Fact_Startup
Median capital USD = MEDIAN(Fact_Startup[total_raised_usd])

// Measure; Home table: Fact_Startup
Total capital billion USD = DIVIDE([Total capital USD], 1000000000)

// Measure; Home table: Fact_Startup
Median capital thousand USD = DIVIDE([Median capital USD], 1000)

// Measure; Home table: Fact_Startup
Startup share = DIVIDE([N], CALCULATE([N], REMOVEFILTERS(Dim_Funding)))

// Measure; Home table: Fact_Startup
Capital share = DIVIDE([Total capital USD], CALCULATE([Total capital USD], REMOVEFILTERS(Dim_Funding)))

// Measure; Home table: Fact_Startup
Heat cell = IF([N] = 0, BLANK(), FORMAT([Failure rate], "0.0%") & " | " & FORMAT([Failed count], "0") & "/" & FORMAT([N], "0"))

// Measure; Home table: Fact_Startup
Heat color = VAR r = [Failure rate] RETURN IF(ISBLANK(r), "#FFFFFF", SWITCH(TRUE(), r < 0.2, "#F1F6FA", r < 0.4, "#E2EDF5", r < 0.6, "#D0E1EE", r < 0.8, "#B7D0E3", "#8FB4CF"))

// Measure; Home table: Fact_Startup
Heat font = "#000000"

// Calculated column: Dim_Industry
sector_code = VAR x = Dim_Industry[industry] RETURN SWITCH(TRUE(), Dim_Industry[industry_key] = -1 || ISBLANK(x) || x IN {"Unknown", "Unknown Industry"}, 0, x IN {"tech_saas", "fintech", "healthtech", "biotech", "consumer_app"}, 10, x IN {"ecommerce", "marketplace"}, 20, x IN {"hardware", "food_bev", "agriculture", "services"}, 30, 99)

// Calculated column: Dim_Industry | Sort by: sector_code
sector_name = SWITCH(Dim_Industry[sector_code], 0, "Unknown", 10, "Technology & Life Sciences", 20, "Commerce & Platforms", 30, "Physical Industries & Services", "Unmapped")

// Calculated column: Dim_Funding
Funding order = SWITCH(Dim_Funding[funding_path], "bootstrapped", 1, "angel", 2, "vc_seed", 3, "vc_series_a_plus", 4, 5)

// Calculated column: Dim_Funding | Sort by: Funding order
Funding label = SWITCH(Dim_Funding[funding_path], "bootstrapped", "Bootstrapped", "angel", "Angel", "vc_seed", "VC Seed", "vc_series_a_plus", "VC Series A+", "Unknown")
```

## 4. Số đối chứng

### 4.1. KPI theo trạng thái lọc

| Bộ lọc | N | Failed | Failure rate | Tổng vốn USD | Median USD |
| --- | ---: | ---: | ---: | ---: | ---: |
| Tất cả | 48.000 | 31.587 | 65,80625% | 77.163.873.000 | 111.000 |
| tech_saas | 7.709 | 5.139 | 66,66234% | 12.501.780.000 | 110.000 |
| tech_saas + 2017 | 538 | 368 | 68,40149% | 957.310.000 | 128.000 |
| Năm 1900, chỉ dùng kiểm thử | 0 | 0 | BLANK | BLANK | BLANK |

### 4.2. Bốn nguồn tài trợ — không lọc ngành/năm

| Funding | N | Failed | Failure rate | Tổng vốn USD |
| --- | ---: | ---: | ---: | ---: |
| Bootstrapped | 20.318 | 11.887 | 58,50% | 530.359.000 |
| Angel | 10.556 | 7.024 | 66,54% | 2.068.890.000 |
| VC Seed | 11.473 | 7.993 | 69,67% | 18.496.529.000 |
| VC Series A+ | 5.653 | 4.683 | 82,84% | 56.068.095.000 |

| Funding | Median USD | Tỷ trọng startup | Tỷ trọng vốn |
| --- | ---: | ---: | ---: |
| Bootstrapped | 20.000 | 42,33% | 0,69% |
| Angel | 158.000 | 21,99% | 2,68% |
| VC Seed | 1.315.000 | 23,90% | 23,97% |
| VC Series A+ | 8.409.000 | 11,78% | 72,66% |

Các tỷ lệ đã làm tròn có thể không cộng đúng 100,00%. Bảng đối chứng đầy đủ lưu cả 44 ô ngành × funding và các trạng thái lọc; vị trí cục bộ ở mục 8.

## 5. Nhận xét và giới hạn

1. **Vốn tập trung khác quy mô startup.** Không lọc ngành/năm: VC Series A+ có N=5.653, nắm 56.068.095.000 USD, chiếm 11,78% startup và 72,66% vốn. Bootstrapped có N=20.318, nắm 530.359.000 USD, chiếm 42,33% startup và 0,69% vốn. Đây là phân bổ vốn trong mẫu, chưa đo hiệu quả sử dụng vốn.
2. **Failure rate khác nhau giữa các nguồn.** Cùng trạng thái không lọc: VC Series A+ failed 4.683/5.653 = 82,84%, Bootstrapped 11.887/20.318 = 58,50%; chênh lệch **24,34 điểm phần trăm**.
3. **Chênh lệch còn xuất hiện trong cùng ngành.** Lọc tech_saas, không lọc năm: VC Series A+ failed 785/929 = 84,50%, Bootstrapped 1.961/3.268 = 60,01%; chênh lệch **24,49 điểm phần trăm**. Ở trạng thái mặc định, VC Series A+ cao hơn Bootstrapped trong cả 11 ngành; N nhỏ nhất của 44 ô là 270.

Dữ liệu **mô phỏng**, chỉ cho phép mô tả liên hệ; không chứng minh nhân quả, nhu cầu xã hội hay hiệu quả đầu tư ngoài thực tế. Funding_path là nhãn nhóm, không phải lịch sử vòng vốn. Tổng vốn không phải ROI, định giá, vốn mất hoặc dòng tiền phát sinh theo năm thành lập. Lọc năm không có nghĩa các startup đã được theo dõi đủ năm năm; không dùng survived_5 y để khẳng định điều đó.

## 6. Điều hướng và demo

All → N 48.000, F 31.587, 65,81%, vốn 77,16 tỷ USD, median 111,0 nghìn USD. Slice Tech / SaaS (tech_saas) → 7.709/5.139; thêm 2017 → 538/368. Reset, dùng ↑/Drill mode/Expand trên Grouping and totals. Commerce = 6.981/10.148; tech_saas có bốn funding cộng 7.709/5.139. Không có trang drill-through.

## 7. Bố cục chính thức

Canvas **1280 × 972**; một trang chính **Capital and outcomes**.

| Object | X | Y | Width | Height |
|---|---:|---:|---:|---:|
| Title | 32 | 8 | 1216 | 48 |
| IndustrySlicer | 32 | 64 | 596 | 64 |
| YearSlicer | 652 | 64 | 596 | 64 |
| KPI 0 | 32 | 144 | 232 | 60 |
| KPI 1 | 278 | 144 | 232 | 60 |
| KPI 2 | 524 | 144 | 232 | 60 |
| KPI 3 | 770 | 144 | 232 | 60 |
| KPI 4 | 1016 | 144 | 232 | 60 |
| FailureByFunding | 32 | 220 | 476 | 188 |
| CapitalVsStartups | 32 | 424 | 476 | 228 |
| IndustryFundingHeatmap | 532 | 220 | 716 | 432 |
| GroupingTotals | 32 | 668 | 780 | 216 |
| TotalNote | 832 | 668 | 416 | 216 |
| Takeaway | 32 | 896 | 1216 | 64 |

## 8. Nghiệm thu và tái lập

Chạy lại từ **PBIX chính thức đã mở lại**: 24 truy vấn hồi quy, 201 dòng, **1742 giá trị không sai khác** so với các bảng đối chứng trước đổi model. Toàn bộ ba report: 72 truy vấn hồi quy + 33 truy vấn nghiệm thu; 3.292 giá trị hồi quy và 528 kiểm tra cấu hình/SQL–DAX đạt. Live metadata sau mở lại khớp 81 thuộc tính DAX/sort/format/hierarchy trên cả ba. Đây là kết quả đợt 16–17/11, tách khỏi nghiệm thu lịch sử 05/11.

Bằng chứng và mã giữ tại `.local/Reporting/Update_20261116/`: `PBI0x_regression.json`, `PBI0x_acceptance.json`, `PBI0x_reopened_all.json`, `PBI0x_reopened_model.json`, `regression_comparison.json`, `final_audit.json`, `reopened_model_validation.json`, `pbix_manifest.json`, `UI/PBI0x_Reopened_Final.png` và log AX tương ứng. Chạy `runtime.ps1` với QueryBatch `_queries_en.json` / `_acceptance_queries_en.json` khi mỗi report chỉ mở một bản. `compare_regression.py` và `audit_final.py` kiểm kết quả đã xuất, không tự thao tác UI. Snapshot/CSV đối chứng lịch sử vẫn giữ ở `.local/Reporting/Workspace` và các thư mục Validation cũ.

Source chỉnh sửa hiện hành: `.local/Reporting/Fix_20261119/PBI01/PBI01.pbip` (từ 19/11; `apply_pbip_fixes.py` cùng thư mục tái lập các sửa); chỉ sửa file dự án khi project đã đóng. PBIX được lưu bằng Save As native của Desktop, có dữ liệu Import. Refresh cần SQL Server; không chạy ETL/deploy Cube để mở file.

SHA-256 tại mốc nghiệm thu 17/11: `1e292f5e7d09d8935273903e39a76eb4e5f9556972282287a2d794f0cf60453c`; bản 18/11: `f6ce78bb5b75e5ce9c9dadbad1eab724eaa1f11b87c0aeb19f055559c9873c61`; bản hiện hành 19/11: `e45fce5f42c13a7e16e543f841b74b0c982873ae6c23f14f857bcc44f2df991d` (mục cuối). Bản gốc: `.local/Reporting/Backup_20261116/PBI01.pbix`, hash `8774a949295bfb9dfb3f7548042eafb72a49cac7edaebb8095e3b20afd6b33f6`.

Giới hạn: schema visualContainer 2.14 công khai từng trả HTTP 404 ở đợt cũ; đợt này **chưa xác thực toàn bộ bằng schema công khai**. Mở/render Desktop, model, DAX và dữ liệu đã kiểm riêng. Dữ liệu mô phỏng; liên hệ không chứng minh nhân quả, runway là ban đầu, vốn không phải khoản lỗ/ROI; không dùng survived_5 y để khẳng định đã quan sát đủ năm năm.

## 9. SQL JOIN tham chiếu cho snapshot/Looker

Giữ truy vấn này để tái lập CSV và các báo cáo Looker đang tham chiếu PBI01. **PBIX hiện tại nhập riêng bảy bảng**, không dùng query JOIN này làm bảng Startup trong model.

```sql
-- Read-only source query for the historical reporting snapshot and Looker.
-- Connect to StartupSurvival_DW before executing; one row per startup_id.
-- Check row count and uniqueness after execution before authoring visuals.
SELECT
    f.startup_id,
    i.industry,
    t.founding_year,
    u.funding_path,
    r.founder_prior_exits,
    r.domain_experience_years,
    r.technical_cofounder,
    e.did_customer_validation,
    e.premature_scaling,
    o.outcome,
    o.failure_reason,
    f.total_raised_usd,
    f.monthly_burn_rate,
    f.runway_months,
    f.product_market_fit_score,
    f.unit_economics_score,
    f.cofounder_conflict,
    f.team_completeness,
    f.failed
FROM dbo.Fact_Startup AS f
INNER JOIN dbo.Dim_Industry AS i ON i.industry_key = f.industry_key
INNER JOIN dbo.Dim_Time AS t ON t.time_key = f.time_key
INNER JOIN dbo.Dim_Funding AS u ON u.funding_key = f.funding_key
INNER JOIN dbo.Dim_Founder AS r ON r.founder_key = f.founder_key
INNER JOIN dbo.Dim_Execution AS e ON e.execution_key = f.execution_key
INNER JOIN dbo.Dim_Outcome AS o ON o.outcome_key = f.outcome_key;
```


## Sửa trình bày và kiểm lại model — 18/11/2026

Bản 18/11 SHA-256 `f6ce78bb5b75e5ce9c9dadbad1eab724eaa1f11b87c0aeb19f055559c9873c61`. So với bản lưu 17/11 (`c97084af…bcb23d`) chỉ đổi ba visual: Reading notes về đúng khung 832/668/416/216, thẳng hàng với Grouping and totals; FailureByFunding cao 188, CapitalVsStartups y 424/cao 228, nhãn dữ liệu 10 pt và khoảng cách nhóm 10% để nhãn Startup share không đè thanh Capital share. Gỡ tab DAX query view "Query 1" còn lại từ kiểm thử. Model không đổi.

Đã mở bản lưu mới và requery chỉ đọc: 7 bảng Import, 6 quan hệ một chiều; All 48.000/31.587/65,80625%; tech_saas+2017 538/368; vốn 77.163.873.000 USD, median 111.000; heatmap 44 ô, N nhỏ nhất 270; Grand total 48.000/31.587. Bản trước sửa giữ cục bộ tại `.local/Reporting/Fix_P2_20261118/Backup`.

## Sửa theo rà soát — 19/11/2026

Bản hiện hành SHA-256 `e45fce5f42c13a7e16e543f841b74b0c982873ae6c23f14f857bcc44f2df991d`. Bản 18/11 giữ cục bộ tại `.local/Reporting/Fix_20261119/Backup/PBI01.pbix`.

1. **Nhãn tiếng Anh.** Thêm cột tính `Dim_Industry[Industry label]` (SWITCH từ mã: tech_saas → Tech / SaaS, consumer_app → Consumer app, ecommerce → E-commerce, food_bev → Food & beverage…, mã lạ → Unknown), `Dim_Outcome[Failure reason label]` (no_market_need → No market need, ran_out_of_cash → Ran out of cash, survived → Not failed…) và `Dim_Outcome[Outcome label]` (Failed / Still operating / Acquired / IPO). Level `industry` của H_Industry giữ tên, chỉ đổi cột nguồn sang Industry label. Cột mã gốc giữ nguyên để lọc và đối chiếu SQL/CSV.
2. **Visual dùng nhãn.** Slicer ngành, heatmap và Grouping and totals. `Total capital billion USD` đổi format 0.000 → 0.00 (card 77,16).
3. **KEY TAKEAWAY / NEXT CHECK.** Text box x 32, y 896, 1216 × 64, Segoe UI 12 pt, nhãn in đậm; trang chính cao 972.
   - KEY TAKEAWAY: VC Series A+ has the highest failure rate (82.84% vs 58.50% for Bootstrapped) and the gap holds in all 11 industries, while it holds 72.66% of capital.
   - NEXT CHECK: Review late-stage funded startups first, then check their product–market fit and runway.
4. **Kiểm tra.** Mở lại trong Desktop: slicer ngành hiện Tech / SaaS, E-commerce, Food & beverage…; heatmap 11 × 4 và Grouping and totals mở rộng hiện nhãn mới; card vốn 77,16; All vẫn 48.000/31.587/65,81%. Không refresh: Desktop đòi cho phép kết nối SQL không mã hóa nên đã từ chối; dữ liệu Import giữ nguyên bản 18/11.

Dấu thập phân hiển thị theo ngôn ngữ của Desktop (máy tiếng Việt: 65,81%; máy tiếng Anh: 65.81%). Khi quay video, dùng một ngôn ngữ cho Desktop suốt buổi quay (xem `../BAO_BIEU.md`, mục 7).
