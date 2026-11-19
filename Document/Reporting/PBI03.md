# PBI03 — Initial runway and unit economics

Cập nhật **19/11/2026**: nhãn tiếng Anh cho ngành, lý do thất bại và outcome, dải KEY TAKEAWAY / NEXT CHECK ở đáy trang chính (mục cuối). [PBIX](../../Reports/PowerBI/PBI03.pbix) · [Phạm vi sáu báo cáo](../BAO_BIEU.md) · Biên bản nghiệm thu cục bộ, không có trong Git: `.local/Reporting/Update_20261116/BAO_CAO_NGHIEM_THU.md`.

## 1. Nội dung và giao diện

| Object | Gán trường |
|---|---|
| 3 slicers | Dim_Industry[Industry label]; Dim_Funding[Funding label]; Dim_Time[founding_year] |
| 4 cards | N; Failure rate; Median runway months; Mean economics score |
| FailureByRunway | X Fact_Startup[Runway band]; Y Failure rate |
| FailureByEconomics | X Fact_Startup[Economics band]; Y Failure rate |
| RunwayEconomics | Rows Fact_Startup[Runway band]; Columns Economics band; Values Heat cell; không totals |

`Runway band/order`, `Economics band/order` trên Fact_Startup; sắp nhãn theo order. Runway **<6 months / 6–12 months / >12 months**, đúng 12 thuộc nhóm giữa. Economics [0,2), [2,4), [4,6), [6,8), [8,10]. NULL/ngoài miền giữ Unknown. Giữ runway gốc, không tính lại bằng vốn/burn.

Hai biểu đồ cùng hàng bằng kích thước. Heatmap rộng **852 px**, nằm bên trái; ghi chú rộng **340 px** nằm bên phải, cách 24 px. Bảng hiện đủ 15 ô; không kéo toàn chiều ngang trang.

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
Heat color = VAR r = [Failure rate] RETURN IF(ISBLANK(r), "#FFFFFF", SWITCH(TRUE(), r < 0.2, "#F6F2FA", r < 0.4, "#EADFF4", r < 0.6, "#D9C5EB", r < 0.8, "#C2A3DD", "#A880CC"))

// Measure; Home table: Fact_Startup
Heat font = "#000000"

// Measure; Home table: Fact_Startup
Median runway months = MEDIAN(Fact_Startup[runway_months])

// Measure; Home table: Fact_Startup
Mean economics score = AVERAGE(Fact_Startup[unit_economics_score])

// Measure; Home table: Fact_Startup
Failure reason share = DIVIDE([N], CALCULATE([N], REMOVEFILTERS(Dim_Outcome[failure_reason], Dim_Outcome[Failure reason label])))

// Calculated column: Fact_Startup | Sort by: Runway order
Runway band = VAR x = Fact_Startup[runway_months] RETURN SWITCH(TRUE(), ISBLANK(x) || x < 0, "Unknown", x < 6, "<6 months", x <= 12, "6–12 months", ">12 months")

// Calculated column: Fact_Startup
Runway order = VAR x = Fact_Startup[runway_months] RETURN SWITCH(TRUE(), ISBLANK(x) || x < 0, 4, x < 6, 1, x <= 12, 2, 3)

// Calculated column: Fact_Startup | Sort by: Economics order
Economics band = VAR x = Fact_Startup[unit_economics_score] RETURN SWITCH(TRUE(), ISBLANK(x) || x < 0 || x > 10, "Unknown", x < 2, "0–<2", x < 4, "2–<4", x < 6, "4–<6", x < 8, "6–<8", "8–10")

// Calculated column: Fact_Startup
Economics order = VAR x = Fact_Startup[unit_economics_score] RETURN SWITCH(TRUE(), ISBLANK(x) || x < 0 || x > 10, 6, x < 2, 1, x < 4, 2, x < 6, 3, x < 8, 4, 5)

// Calculated column: Dim_Funding
Funding order = SWITCH(Dim_Funding[funding_path], "bootstrapped", 1, "angel", 2, "vc_seed", 3, "vc_series_a_plus", 4, 5)

// Calculated column: Dim_Funding | Sort by: Funding order
Funding label = SWITCH(Dim_Funding[funding_path], "bootstrapped", "Bootstrapped", "angel", "Angel", "vc_seed", "VC Seed", "vc_series_a_plus", "VC Series A+", "Unknown")
```

## 4. Số đối chứng

Mặc định: **48.000 startup, 31.587 failed, tỷ lệ 65,80625%, runway trung vị 18,8 tháng, economics trung bình 5,16446/10**.

| Runway | N | Failed | Tỷ lệ thất bại |
| --- | ---: | ---: | ---: |
| <6 months | 2.770 | 2.151 | 77,65% |
| 6–12 months | 7.781 | 5.684 | 73,05% |
| >12 months | 37.449 | 23.752 | 63,42% |

| Economics | N | Failed | Tỷ lệ thất bại |
| --- | ---: | ---: | ---: |
| 0–<2 | 3.752 | 2.846 | 75,85% |
| 2–<4 | 10.486 | 7.458 | 71,12% |
| 4–<6 | 16.242 | 10.877 | 66,97% |
| 6–<8 | 12.154 | 7.384 | 60,75% |
| 8–10 | 5.366 | 3.022 | 56,32% |

## 5. Nhận xét và giới hạn

Ba nhận xét để dùng trong báo cáo/demo:

1. Không lọc ngành/funding/năm, nhóm runway <6 months có 2.151/2.770 failed (77,65%); >12 months có 23.752/37.449 (63,42%), chênh **14,23 điểm phần trăm** tính từ số chưa làm tròn. Cơ cấu startup giữa các nhóm có thể khác nhau; không kết luận kéo dài runway sẽ làm giảm thất bại.
2. Ngay trong nhóm runway >12 months, economics 0–<2 có 2.246/3.039 failed (73,91%), economics 8–10 có 2.145/4.046 (53,02%), chênh **20,89 điểm phần trăm**. Khác biệt theo economics vẫn hiện diện khi giữ cùng nhóm runway; runway dài không đồng nghĩa với an toàn.
3. 15 ô mặc định đều có dữ liệu, N nhỏ nhất 169. Khi lọc Tech / SaaS + Bootstrapped + 2017, còn **211 startup, 136 failed (64,45%)**; ô runway <6/economics <2 rỗng, một số ô chỉ có N=2. Cần đọc kèm N và tránh diễn giải mạnh từ nhóm nhỏ.

Dữ liệu mô phỏng; đây là liên hệ mô tả trong mẫu, không phải quan hệ nhân quả, hiệu quả can thiệp hoặc khuyến nghị đầu tư. Chia dải làm mất chi tiết điểm liên tục. Không sử dụng `survived_5y` để khẳng định đã theo dõi đủ năm năm.



## 6. Điều hướng và demo

Trang **Segment details** được ẩn trong chế độ đọc, bật **Keep all filters**. Nhấp phải một điểm nguồn → Drill through → Segment details. Card **Runway band** cho biết dải đang xem, tiếp theo ba card Startups / Failed startups / Failure rate mô tả toàn phân đoạn; bar **Recorded reasons for failure** dùng `Dim_Outcome[Failure reason label]`, sắp giảm dần, trục 0–100%, visual filter `outcome = "failed"` (giữ trên cột mã) và `[N] > 0`.

```dax
Failure reason share = DIVIDE([N], CALCULATE([N], REMOVEFILTERS(Dim_Outcome[failure_reason], Dim_Outcome[Failure reason label])))
```

Mẫu số vẫn giữ outcome=failed và mọi điều kiện của phân đoạn. Table **Startups in the selected segment** giữ cả failed và outcome khác; gồm startup ID, industry, funding, founding year, outcome, failure reason cùng các trường đặc thù của báo cáo. Nút **Back** trở về trang nguồn (Ctrl+click khi đang chỉnh sửa trong Desktop). Nhấp từ một ô Matrix RunwayEconomics nhận thêm điều kiện economics nên không đối chiếu nhầm với N của cả band. Trang ẩn phục vụ điều hướng, không phải cơ chế bảo mật.

Drill field **Fact_Startup[Runway band]**; nguồn FailureByRunway hoặc RunwayEconomics. Runway <6 months: N=2.770, F=2.151, cash=51,88%. >12 months: N=37.449, F=23.752; market=41,64%, cash=21,33%. Table thêm runway_months, unit_economics_score. Pivot Rows ↔ Columns trong Desktop để demo, rồi Undo: ô >12 months / 8–10 vẫn 2.145/4.046.

Ba slicer Tech / SaaS + Bootstrapped + 2017: N=211, F=136, rate=64,45498%; reset về All trước bàn giao.

## 7. Bố cục chính thức

Canvas **1280 × 972**; một trang chính **Runway and economics**.

| Object | X | Y | Width | Height |
|---|---:|---:|---:|---:|
| Title | 32 | 8 | 1216 | 60 |
| IndustrySlicer | 32 | 76 | 400 | 80 |
| FundingSlicer | 440 | 76 | 400 | 80 |
| YearSlicer | 848 | 76 | 400 | 80 |
| KPI 0 | 32 | 168 | 286 | 72 |
| KPI 1 | 342 | 168 | 286 | 72 |
| KPI 2 | 652 | 168 | 286 | 72 |
| KPI 3 | 962 | 168 | 286 | 72 |
| FailureByRunway | 32 | 264 | 596 | 340 |
| FailureByEconomics | 652 | 264 | 596 | 340 |
| RunwayEconomics | 32 | 632 | 852 | 252 |
| ReadingNote | 908 | 632 | 340 | 252 |
| Takeaway | 32 | 896 | 1216 | 64 |

## 8. Nghiệm thu và tái lập

Chạy lại từ **PBIX chính thức đã mở lại**: 30 truy vấn hồi quy, 166 dòng, **1056 giá trị không sai khác** so với các bảng đối chứng trước đổi model. Toàn bộ ba report: 72 truy vấn hồi quy + 33 truy vấn nghiệm thu; 3.292 giá trị hồi quy và 528 kiểm tra cấu hình/SQL–DAX đạt. Live metadata sau mở lại khớp 81 thuộc tính DAX/sort/format/hierarchy trên cả ba. Đây là kết quả đợt 16–17/11, tách khỏi nghiệm thu lịch sử 05/11.

Bằng chứng và mã giữ tại `.local/Reporting/Update_20261116/`: `PBI0x_regression.json`, `PBI0x_acceptance.json`, `PBI0x_reopened_all.json`, `PBI0x_reopened_model.json`, `regression_comparison.json`, `final_audit.json`, `reopened_model_validation.json`, `pbix_manifest.json`, `UI/PBI0x_Reopened_Final.png` và log AX tương ứng. Chạy `runtime.ps1` với QueryBatch `_queries_en.json` / `_acceptance_queries_en.json` khi mỗi report chỉ mở một bản. `compare_regression.py` và `audit_final.py` kiểm kết quả đã xuất, không tự thao tác UI. Snapshot/CSV đối chứng lịch sử vẫn giữ ở `.local/Reporting/Workspace` và các thư mục Validation cũ.

Source chỉnh sửa hiện hành: `.local/Reporting/Fix_20261119/PBI03/PBI03.pbip` (từ 19/11; `apply_pbip_fixes.py` cùng thư mục tái lập các sửa); chỉ sửa file dự án khi project đã đóng. PBIX được lưu bằng Save As native của Desktop, có dữ liệu Import. Refresh cần SQL Server; không chạy ETL/deploy Cube để mở file.

SHA-256 tại mốc nghiệm thu 17/11: `691810bcf9629155c19d3a6eb1766bb9649837a95d7bac5f9162a4af98f8f0f8`; bản 18/11: `fbe82d1ea8f7b0d9533165d01be37b1b92d5abaf19d66f92b72cacbe821918e9`; bản hiện hành 19/11: `7380e0fed5ebe697f8c345511e3f62b75444955cb7ea825351d04f10cf10dd9b` (mục cuối). Bản gốc: `.local/Reporting/Backup_20261116/PBI03.pbix`, hash `746d35fcef3676499307521679d1e61c577aeeea25e832d08a24f1a54658d384`.

Giới hạn: schema visualContainer 2.14 công khai từng trả HTTP 404 ở đợt cũ; đợt này **chưa xác thực toàn bộ bằng schema công khai**. Mở/render Desktop, model, DAX và dữ liệu đã kiểm riêng. Dữ liệu mô phỏng; liên hệ không chứng minh nhân quả, runway là ban đầu, vốn không phải khoản lỗ/ROI; không dùng survived_5 y để khẳng định đã quan sát đủ năm năm.


## Sửa trình bày và kiểm lại model — 18/11/2026

Bản 18/11 SHA-256 `fbe82d1ea8f7b0d9533165d01be37b1b92d5abaf19d66f92b72cacbe821918e9`. So với bản lưu 17/11 (`938ff58e…3f02c`) chỉ thêm card `DetailBand` (MIN của Fact_Startup[Runway band], tiêu đề "Runway band") ở góc trái trang Segment details và co ba card còn lại thành 265 px (x 397/682/967), để người xem thấy dải đang drill mà không cần mở Filter pane. Gỡ tab DAX query view "Query 1" còn lại từ kiểm thử. Model không đổi. Trang ẩn vẫn lưu filter `>12 months` từ lần drill trước; khi drill từ dải khác Power BI thay đúng giá trị (đã thử từ `<6 months`).

Đã mở bản lưu mới và requery chỉ đọc: 7 bảng Import, 6 quan hệ một chiều; All 48.000/31.587/65,80625%; năm 1900 N/F 0, rate BLANK; median runway 18,8, mean economics 5,16446; ô >12 months/8–10 2.145/4.046 ở cả hai chiều Pivot; drill <6 months 2.770/2.151, cash 51,88%. Card band chỉ có nghĩa khi vào trang qua drill-through (trang ẩn trong chế độ đọc). Bản trước sửa giữ cục bộ tại `.local/Reporting/Fix_P2_20261118/Backup`.

## Sửa theo rà soát — 19/11/2026

Bản hiện hành SHA-256 `7380e0fed5ebe697f8c345511e3f62b75444955cb7ea825351d04f10cf10dd9b`. Bản 18/11 giữ cục bộ tại `.local/Reporting/Fix_20261119/Backup/PBI03.pbix`.

1. **Nhãn tiếng Anh.** Thêm cột tính `Dim_Industry[Industry label]` (SWITCH từ mã: tech_saas → Tech / SaaS, consumer_app → Consumer app, ecommerce → E-commerce, food_bev → Food & beverage…, mã lạ → Unknown), `Dim_Outcome[Failure reason label]` (no_market_need → No market need, ran_out_of_cash → Ran out of cash, survived → Not failed…) và `Dim_Outcome[Outcome label]` (Failed / Still operating / Acquired / IPO). Cột mã gốc giữ nguyên để lọc và đối chiếu SQL/CSV. `Failure reason share` bỏ lọc cả `failure_reason` và `Failure reason label` ở mẫu số; nếu chỉ bỏ một cột, mỗi lý do sẽ hiện 100%.
2. **Visual dùng nhãn.** Slicer ngành; trang Segment details: bar lý do thất bại và bảng chi tiết (Industry, Outcome, Failure reason).
3. **KEY TAKEAWAY / NEXT CHECK.** Text box x 32, y 896, 1216 × 64, Segoe UI 12 pt, nhãn in đậm; trang chính cao 972.
   - KEY TAKEAWAY: Runway under 6 months fails 77.65% vs 63.42% for over 12 months; even with over 12 months, unit economics 0–<2 still fails 73.91%.
   - NEXT CHECK: Flag startups that combine a short runway with weak unit economics for follow-up.
4. **Kiểm tra.** Mở lại trong Desktop và drill through <6 months: card Runway band <6 months, 2.770/2.151/77,65%; bar lý do đứng đầu **Ran out of cash 51,88%**; bảng chi tiết hiện nhãn tiếng Anh. Không refresh: Desktop đòi cho phép kết nối SQL không mã hóa nên đã từ chối; dữ liệu Import giữ nguyên bản 18/11.

Dấu thập phân hiển thị theo ngôn ngữ của Desktop (máy tiếng Việt: 65,81%; máy tiếng Anh: 65.81%). Khi quay video, dùng một ngôn ngữ cho Desktop suốt buổi quay (xem `../BAO_BIEU.md`, mục 7).
