# PBI02 — Product–market fit and execution

Cập nhật **19/11/2026**: nhãn tiếng Anh cho ngành, lý do thất bại và outcome, dải KEY TAKEAWAY / NEXT CHECK ở đáy trang chính (mục cuối). [PBIX](../../Reports/PowerBI/PBI02.pbix) · [Phạm vi sáu báo cáo](../BAO_BIEU.md) · Biên bản nghiệm thu cục bộ, không có trong Git: `.local/Reporting/Update_20261116/BAO_CAO_NGHIEM_THU.md`.

## 1. Nội dung và giao diện

| Object | Gán trường |
|---|---|
| 3 slicers | Dim_Industry[Industry label]; Dim_Funding[Funding label]; Dim_Time[founding_year] |
| 4 cards | N; Failure rate; Validation rate; Scaling rate |
| PMFScaling | X Fact_Startup[PMF band]; Y Failure rate; Legend Dim_Execution[Scaling label] |
| FailureByPMF | X Fact_Startup[PMF band]; Y Failure rate |
| ValidationScaling | Rows Dim_Execution[Validation label]; Columns Scaling label; Values Heat cell; không totals |

`PMF band/order` trên Fact_Startup; `Validation label/order`, `Scaling label/order` trên Dim_Execution. Nhãn cờ là **No validation / Validation**, **No scaling / Scaling**. Dải PMF [0,2), [2,4), [4,6), [6,8), [8,10]; nhãn sắp theo order. NULL/ngoài miền giữ Unknown. Không tạo hierarchy PMF/founder.

Hai biểu đồ cột được kéo cao; vùng vẽ có đường 0%, 50%, 100% căn cùng hàng. Khung trái cao hơn 32 px để dành riêng chỗ cho legend, nên chiều cao vùng vẽ thực tế bằng nhau. Heatmap bên trái và Reading notes bên phải ở hàng dưới.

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
Heat cell = IF([N] = 0, BLANK(), FORMAT([Failure rate], "0.0%") & " | " & FORMAT([Failed count], "0") & "/" & FORMAT([N], "0"))

// Measure; Home table: Fact_Startup
Heat color = VAR r = [Failure rate] RETURN IF(ISBLANK(r), "#FFFFFF", SWITCH(TRUE(), r < 0.2, "#F1F8F4", r < 0.4, "#E0F0E7", r < 0.6, "#CBE5D6", r < 0.8, "#AAD3BC", "#85B79B"))

// Measure; Home table: Fact_Startup
Heat font = "#000000"

// Measure; Home table: Fact_Startup
Validation rate = DIVIDE(CALCULATE([N], KEEPFILTERS(Dim_Execution[did_customer_validation] = 1)), [N])

// Measure; Home table: Fact_Startup
Scaling rate = DIVIDE(CALCULATE([N], KEEPFILTERS(Dim_Execution[premature_scaling] = 1)), [N])

// Measure; Home table: Fact_Startup
Failure reason share = DIVIDE([N], CALCULATE([N], REMOVEFILTERS(Dim_Outcome[failure_reason], Dim_Outcome[Failure reason label])))

// Calculated column: Fact_Startup | Sort by: PMF order
PMF band = VAR x = Fact_Startup[product_market_fit_score] RETURN SWITCH(TRUE(), ISBLANK(x) || x < 0 || x > 10, "Unknown", x < 2, "0–<2", x < 4, "2–<4", x < 6, "4–<6", x < 8, "6–<8", "8–10")

// Calculated column: Fact_Startup
PMF order = VAR x = Fact_Startup[product_market_fit_score] RETURN SWITCH(TRUE(), ISBLANK(x) || x < 0 || x > 10, 6, x < 2, 1, x < 4, 2, x < 6, 3, x < 8, 4, 5)

// Calculated column: Dim_Funding
Funding order = SWITCH(Dim_Funding[funding_path], "bootstrapped", 1, "angel", 2, "vc_seed", 3, "vc_series_a_plus", 4, 5)

// Calculated column: Dim_Funding | Sort by: Funding order
Funding label = SWITCH(Dim_Funding[funding_path], "bootstrapped", "Bootstrapped", "angel", "Angel", "vc_seed", "VC Seed", "vc_series_a_plus", "VC Series A+", "Unknown")

// Calculated column: Dim_Execution | Sort by: Scaling order
Scaling label = IF(ISBLANK(Dim_Execution[premature_scaling]), "Unknown", SWITCH(Dim_Execution[premature_scaling], 0, "No scaling", 1, "Scaling", "Unknown"))

// Calculated column: Dim_Execution
Scaling order = IF(ISBLANK(Dim_Execution[premature_scaling]), 3, SWITCH(Dim_Execution[premature_scaling], 0, 1, 1, 2, 3))

// Calculated column: Dim_Execution | Sort by: Validation order
Validation label = IF(ISBLANK(Dim_Execution[did_customer_validation]), "Unknown", SWITCH(Dim_Execution[did_customer_validation], 0, "No validation", 1, "Validation", "Unknown"))

// Calculated column: Dim_Execution
Validation order = IF(ISBLANK(Dim_Execution[did_customer_validation]), 3, SWITCH(Dim_Execution[did_customer_validation], 0, 1, 1, 2, 3))
```

## 4. Số đối chứng

### KPI theo trạng thái lọc

| Bộ lọc | N | Failed | Failure rate | Validation rate | Scaling rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| Tất cả | 48.000 | 31.587 | 65,80625% | 42,83125% | 49,81250% |
| tech_saas | 7.709 | 5.139 | 66,66234% | 42,70333% | 49,95460% |
| tech_saas + Bootstrapped + 2017 | 211 | 136 | 64,45498% | 36,49289% | 47,86730% |
| Năm 1900, chỉ dùng kiểm thử | 0 | 0 | BLANK | BLANK | BLANK |

### PMF — tất cả ngành/funding/năm

| PMF | N | Failed | Failure rate |
| --- | ---: | ---: | ---: |
| 0–<2 | 6.025 | 4.858 | 80,63% |
| 2–<4 | 12.701 | 9.217 | 72,57% |
| 4–<6 | 15.795 | 10.320 | 65,34% |
| 6–<8 | 10.039 | 5.587 | 55,65% |
| 8–10 | 3.440 | 1.605 | 46,66% |

### Validation × scaling — tất cả ngành/funding/năm

| Validation | Scaling | N | Failed | Failure rate |
| --- | --- | ---: | ---: | ---: |
| No validation | No scaling | 13.788 | 9.256 | 67,13% |
| No validation | Scaling | 13.653 | 9.665 | 70,79% |
| Validation | No scaling | 10.302 | 6.157 | 59,77% |
| Validation | Scaling | 10.257 | 6.509 | 63,46% |

Bảng đối chứng cục bộ giữ thêm toàn bộ 10 nhóm PMF × scaling cho từng trạng thái, gồm N, failed và ba tỷ lệ; không chỉ giữ các nhóm cực trị.

## 5. Nhận xét có số liệu

1. **PMF đi kèm khác biệt trong tỷ lệ failed tổng gộp.** Không lọc ngành/funding/năm, PMF 0–<2 có 4.858/6.025 failed (80,63%); PMF 8–10 có 1.605/3.440 (46,66%), chênh 33,97 điểm phần trăm. Các nhóm khác nhau cả về cơ cấu; chưa suy ra tác động nhân quả của PMF.
2. **Khác biệt scaling không đồng nhất ở mọi dải PMF.** Cùng trạng thái không lọc, PMF 0–<2 có 80,89% ở nhóm không scaling (2.417/2.988) và 80,38% ở nhóm scaling (2.441/3.037). Ở PMF 8–10, các tỷ lệ là 44,04% (739/1.678) và 49,15% (866/1.762), chênh 5,11 điểm phần trăm. Không kết luận scaling luôn có cùng liên hệ ở mọi mức PMF.
3. **Validation còn đi kèm chênh lệch khi giữ cùng scaling.** Không lọc ngành/funding/năm, trong nhóm không scaling: không validation có 9.256/13.788 failed (67,13%), có validation là 6.157/10.302 (59,77%), chênh 7,37 điểm phần trăm tính từ số chưa làm tròn. Đây là liên hệ mô tả trong mẫu, không phải hiệu quả can thiệp.

Dữ liệu mô phỏng, nhãn cờ theo dictionary nguồn. Chia dải làm mất chi tiết điểm liên tục; nhóm nhỏ sau lọc cần đọc kèm N. Không dùng `survived_5y` để khẳng định startup đã được quan sát đủ năm năm. Năm trên slicer là năm thành lập.

## 6. Điều hướng và demo

Trang **Segment details** được ẩn trong chế độ đọc, bật **Keep all filters**. Nhấp phải một điểm nguồn → Drill through → Segment details. Card **PMF band** cho biết dải đang xem, tiếp theo ba card Startups / Failed startups / Failure rate mô tả toàn phân đoạn; bar **Recorded reasons for failure** dùng `Dim_Outcome[Failure reason label]`, sắp giảm dần, trục 0–100%, visual filter `outcome = "failed"` (giữ trên cột mã) và `[N] > 0`.

```dax
Failure reason share = DIVIDE([N], CALCULATE([N], REMOVEFILTERS(Dim_Outcome[failure_reason], Dim_Outcome[Failure reason label])))
```

Mẫu số vẫn giữ outcome=failed và mọi điều kiện của phân đoạn. Table **Startups in the selected segment** giữ cả failed và outcome khác; gồm startup ID, industry, funding, founding year, outcome, failure reason cùng các trường đặc thù của báo cáo. Nút **Back** trở về trang nguồn (Ctrl+click khi đang chỉnh sửa trong Desktop). Nhấp từ một series của PMFScaling nhận thêm điều kiện scaling nên không đối chiếu nhầm với N của cả band. Trang ẩn phục vụ điều hướng, không phải cơ chế bảo mật.

Drill field **Fact_Startup[PMF band]**; nguồn FailureByPMF hoặc PMFScaling. PMF 0–<2: N=6.025, F=4.858, No market need=3.013/4.858=62,02%, Ran out of cash=17,60%. PMF 8–10: N=3.440, F=1.605; cash=37,38%, market=21,18%, team=20,31%. Table thêm product_market_fit_score, Validation label, Scaling label.

Ba slicer Tech / SaaS + Bootstrapped + 2017: N=211, F=136, rate=64,45498%; reset về All trước bàn giao.

## 7. Bố cục chính thức

Canvas **1280 × 872**; một trang chính **PMF and execution**.

| Object | X | Y | Width | Height |
|---|---:|---:|---:|---:|
| Title | 32 | 8 | 1216 | 60 |
| IndustrySlicer | 32 | 76 | 400 | 88 |
| FundingSlicer | 440 | 76 | 400 | 88 |
| YearSlicer | 848 | 76 | 400 | 88 |
| KPI 0 | 32 | 176 | 286 | 72 |
| KPI 1 | 342 | 176 | 286 | 72 |
| KPI 2 | 652 | 176 | 286 | 72 |
| KPI 3 | 962 | 176 | 286 | 72 |
| FailureByPMF | 772 | 264 | 476 | 296 |
| PMFScaling | 32 | 264 | 716 | 328 |
| ValidationScaling | 32 | 608 | 716 | 176 |
| ReadingNote | 772 | 608 | 476 | 176 |
| Takeaway | 32 | 796 | 1216 | 64 |

## 8. Nghiệm thu và tái lập

Chạy lại từ **PBIX chính thức đã mở lại**: 18 truy vấn hồi quy, 79 dòng, **494 giá trị không sai khác** so với các bảng đối chứng trước đổi model. Toàn bộ ba report: 72 truy vấn hồi quy + 33 truy vấn nghiệm thu; 3.292 giá trị hồi quy và 528 kiểm tra cấu hình/SQL–DAX đạt. Live metadata sau mở lại khớp 81 thuộc tính DAX/sort/format/hierarchy trên cả ba. Đây là kết quả đợt 16–17/11, tách khỏi nghiệm thu lịch sử 05/11.

Bằng chứng và mã giữ tại `.local/Reporting/Update_20261116/`: `PBI0x_regression.json`, `PBI0x_acceptance.json`, `PBI0x_reopened_all.json`, `PBI0x_reopened_model.json`, `regression_comparison.json`, `final_audit.json`, `reopened_model_validation.json`, `pbix_manifest.json`, `UI/PBI0x_Reopened_Final.png` và log AX tương ứng. Chạy `runtime.ps1` với QueryBatch `_queries_en.json` / `_acceptance_queries_en.json` khi mỗi report chỉ mở một bản. `compare_regression.py` và `audit_final.py` kiểm kết quả đã xuất, không tự thao tác UI. Snapshot/CSV đối chứng lịch sử vẫn giữ ở `.local/Reporting/Workspace` và các thư mục Validation cũ.

Source chỉnh sửa hiện hành: `.local/Reporting/Fix_20261119/PBI02/PBI02.pbip` (từ 19/11; `apply_pbip_fixes.py` cùng thư mục tái lập các sửa); chỉ sửa file dự án khi project đã đóng. PBIX được lưu bằng Save As native của Desktop, có dữ liệu Import. Refresh cần SQL Server; không chạy ETL/deploy Cube để mở file.

SHA-256 tại mốc nghiệm thu 17/11: `20f22f06df9b0572f376cdb33ed1088226f25b6ee96aa5a9eba740a5c5765ac7`; bản 18/11: `844b90a400998c3d5ecc1a1ec2114ab5e033b9870e2199c84a76370c051a9f69`; bản hiện hành 19/11: `840e4e69e049a188e7f9c9f4330ad34a2392c9a2726027d15aebc4e3f613255d` (mục cuối). Bản gốc: `.local/Reporting/Backup_20261116/PBI02.pbix`, hash `a547d451a5c8149bc945155c149e433bcc3e2334c5d43c350bb1cc6d5bc47638`.

Giới hạn: schema visualContainer 2.14 công khai từng trả HTTP 404 ở đợt cũ; đợt này **chưa xác thực toàn bộ bằng schema công khai**. Mở/render Desktop, model, DAX và dữ liệu đã kiểm riêng. Dữ liệu mô phỏng; liên hệ không chứng minh nhân quả, runway là ban đầu, vốn không phải khoản lỗ/ROI; không dùng survived_5 y để khẳng định đã quan sát đủ năm năm.


## Sửa trình bày và kiểm lại model — 18/11/2026

Bản 18/11 SHA-256 `844b90a400998c3d5ecc1a1ec2114ab5e033b9870e2199c84a76370c051a9f69`. So với bản lưu 17/11 (`2ffaab67…0d37d25`) chỉ thêm card `DetailBand` (MIN của Fact_Startup[PMF band], tiêu đề "PMF band") ở góc trái trang Segment details và co ba card còn lại thành 265 px (x 397/682/967), để người xem thấy dải đang drill mà không cần mở Filter pane. Gỡ tab DAX query view "Query 1" còn lại từ kiểm thử. Model không đổi.

Đã mở bản lưu mới và requery chỉ đọc: 7 bảng Import, 6 quan hệ một chiều; All 48.000/31.587/65,80625%; năm 1900 N/F 0, rate BLANK; Validation/Scaling 42,83125%/49,8125%; tổ hợp 3 slicer 211/136; drill PMF 0–<2 6.025/4.858, market 62,02%, cash 17,60%. Card band chỉ có nghĩa khi vào trang qua drill-through (trang ẩn trong chế độ đọc). Bản trước sửa giữ cục bộ tại `.local/Reporting/Fix_P2_20261118/Backup`.

## Sửa theo rà soát — 19/11/2026

Bản hiện hành SHA-256 `840e4e69e049a188e7f9c9f4330ad34a2392c9a2726027d15aebc4e3f613255d`. Bản 18/11 giữ cục bộ tại `.local/Reporting/Fix_20261119/Backup/PBI02.pbix`.

1. **Nhãn tiếng Anh.** Thêm cột tính `Dim_Industry[Industry label]` (SWITCH từ mã: tech_saas → Tech / SaaS, consumer_app → Consumer app, ecommerce → E-commerce, food_bev → Food & beverage…, mã lạ → Unknown), `Dim_Outcome[Failure reason label]` (no_market_need → No market need, ran_out_of_cash → Ran out of cash, survived → Not failed…) và `Dim_Outcome[Outcome label]` (Failed / Still operating / Acquired / IPO). Cột mã gốc giữ nguyên để lọc và đối chiếu SQL/CSV. `Failure reason share` bỏ lọc cả `failure_reason` và `Failure reason label` ở mẫu số; nếu chỉ bỏ một cột, mỗi lý do sẽ hiện 100%.
2. **Visual dùng nhãn.** Slicer ngành; trang Segment details: bar lý do thất bại và bảng chi tiết (Industry, Outcome, Failure reason).
3. **KEY TAKEAWAY / NEXT CHECK.** Text box x 32, y 796, 1216 × 64, Segoe UI 12 pt, nhãn in đậm; trang chính cao 872.
   - KEY TAKEAWAY: Failure rate falls from 80.63% (PMF 0–<2) to 46.66% (PMF 8–10); without premature scaling, validated startups fail 59.77% vs 67.13%.
   - NEXT CHECK: Screen product–market fit and customer validation before scaling.
4. **Kiểm tra.** Mở lại trong Desktop và drill through PMF 0–<2: card PMF band 0–<2, 6.025/4.858/80,63%; bar lý do đứng đầu **No market need 62,02%**; bảng chi tiết hiện Industry/Outcome/Failure reason bằng nhãn. Không refresh: Desktop đòi cho phép kết nối SQL không mã hóa nên đã từ chối; dữ liệu Import giữ nguyên bản 18/11.

Dấu thập phân hiển thị theo ngôn ngữ của Desktop (máy tiếng Việt: 65,81%; máy tiếng Anh: 65.81%). Khi quay video, dùng một ngôn ngữ cho Desktop suốt buổi quay (xem `../BAO_BIEU.md`, mục 7).
