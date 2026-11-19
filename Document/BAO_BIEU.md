# Báo biểu và kế hoạch triển khai

Cập nhật 19/11/2026. Cả sáu báo cáo đã triển khai; ngày 19/11 thêm PBI00 (live connection tới Cube SSAS), nhãn tiếng Anh thay mã thô, ô KEY TAKEAWAY / NEXT CHECK trên cả bảy báo cáo và drill Sector → Industry ở LS01. Hash trong handoff. Power BI dùng Segoe UI; Looker dùng Arial và màu pastel. [Handoff](Reporting/HANDOFF_REPORTING.md) ghi tệp Git, commit và việc tiếp theo; [plan đã phản biện](Reporting/LOOKER_STUDIO_PLAN.md) ghi quyết định triển khai.

## 1. Yêu cầu và phạm vi

- Theo yêu cầu người dùng cung cấp: **3 reports Power BI và 3 reports Looker Studio**. Không thay Looker bằng SSRS. Thêm **PBI00** làm trang tổng quan đọc thẳng từ Cube (mục 6).
- Mỗi bài có ba visual phân tích chính bổ trợ cho cùng một câu hỏi; PBI01 thêm Matrix Grouping and Totals trên trang chính để đáp ứng yêu cầu đồ án. Triển khai Looker tuần tự và nghiệm thu từng bài trước khi chuyển tiếp.
- Phương án bàn giao: ba PBIX có mã PBI01-03 và ba link Looker có mã LS01-03; kèm nguồn dữ liệu, ảnh, nhận xét, nội dung chương 4 và demo tương ứng.
- Bài toán chung: đối chiếu tỷ lệ thất bại được ghi nhận giữa các nhóm startup, xác định nhóm và đặc điểm cần tìm hiểu sâu. Dữ liệu là mô phỏng; kết luận mô tả trong mẫu, không phải chứng minh nguyên nhân hoặc khuyến nghị đầu tư.

## 2. Sáu báo cáo và trang tổng quan Cube

### PBI00 — Executive overview (cube)

Một trang tiếng Anh, canvas 1280 × 924, **live connection** tới `Startup Cube` (SSAS Multidimensional): bốn card Fact Startup Count / Failed / Failure Rate % / Total Raised Usd, cột Failure Rate % theo Analysis Sector, cột số startup theo hierarchy Founding Cohorts có **drill down Founding Period → Founding Year**, donut Outcome Status. 48.000 startup, 31.587 failed (65,81%); Commerce & Platforms 68,79%, Physical Industries & Services 63,20%. [PBIX](../Reports/PowerBI/PBI00.pbix) · [Đặc tả](Reporting/PBI00.md).

### PBI01 — Startup capital and outcomes

Một trang chính tiếng Anh, canvas 1280 × 972: năm KPI (N, vốn, median vốn, F, rate), Industry/Founding year, hai funding bars, heatmap 11 × 4, Grouping and totals Sector→Industry→Funding có subtotal/grand total. GroupingTotals bên trái/Reading notes bên phải. H_Industry duy nhất; không drill-through. VC Series A+ chiếm 11,78% startup/72,66% vốn; failed 4.683/5.653=82,84%. [PBIX](../Reports/PowerBI/PBI01.pbix) · [Đặc tả](Reporting/PBI01.md).

### PBI02 — Product–market fit and execution

Một trang chính tiếng Anh, canvas 1280 × 872: bốn KPI N/rate/validation/scaling, ba slicer, hai chart PMF×scaling và PMF band được kéo cao/căn cùng vùng vẽ, heatmap Validation×Scaling trái/notes phải. Trang Segment details ẩn drill-through theo PMF band, reason bar và danh sách startup. PMF 0–<2 có market 62,02% trong 4.858 failed; PMF 8–10 cash 37,38% trong 1.605 failed. [PBIX](../Reports/PowerBI/PBI02.pbix) · [Đặc tả](Reporting/PBI02.md).

### PBI03 — Initial runway and unit economics

Một trang chính tiếng Anh, canvas 1280 × 972: bốn KPI N/rate/median runway/mean economics, ba slicer, hai chart, heatmap 15 ô bên trái và Reading notes bên phải. Trang Segment details ẩn drill-through theo Runway band. Ô>12 months/economics 8–10 giữ 2.145/4.046 khi Pivot; runway<6 months cash 51,88%, >12 months market 41,64% trong nhóm failed. [PBIX](../Reports/PowerBI/PBI03.pbix) · [Đặc tả](Reporting/PBI03.md).

Bản 19/11 thêm cột nhãn tiếng Anh (Industry label, Failure reason label, Outcome label) và dải KEY TAKEAWAY / NEXT CHECK ở đáy trang chính; số liệu không đổi.

**Nghiệm thu mốc 17/11/2026** (bản 18/11 chỉ sửa trình bày và đã requery, xem handoff): cả ba PBIX nhập riêng 7 bảng Fact/Dim, 6 quan hệ Single active, Segoe UI, giữ màu xanh dương/xanh lá/tím. Đã lưu/đóng/mở lại All 48.000/31.587/65,80625%; 72 truy vấn hồi quy/3.292 giá trị không lệch, 33 truy vấn nghiệm thu, 528 kiểm tra cấu hình/SQL–DAX đạt. Biên bản, ảnh, hash và backup nằm cục bộ tại `.local/Reporting/Update_20261116/BAO_CAO_NGHIEM_THU.md`, không theo clone Git. Chú giải màu dùng năm khoảng 0–20–40–60–80–100%; dữ liệu mô phỏng, không suy nhân quả.

### LS01 Industry outcomes and recorded failure reasons

Đã triển khai, lưu/mở lại 17–18/11. [Report](https://datastudio.google.com/u/0/reporting/ff165989-e056-4827-a109-8af00848ab37/page/wAADG?hl=en) · [Nguồn/cấu hình/số kiểm](Reporting/LS01.md).

Ngành nào có failed rate cao và nhãn lý do nào phổ biến trong nhóm failed?
Ngành dùng toàn startup; Pareto 8 nhãn/stacked 4 nhóm chỉ failed. Ba reason đầu 80.30%; E-commerce 69.94%, Agriculture 59.59%. Bảng ngành drill up được lên Sector (68.79/66.17/63.2%). Cam đào, notes phải.


### LS02 Founder experience and outcomes

Đã triển khai, lưu/mở lại 17–18/11. [Report](https://datastudio.google.com/u/0/reporting/5efcba40-d75f-46de-992a-376d45ef2e0c/page/wAADG?hl=en) · [Nguồn/cấu hình/số kiểm](Reporting/LS02.md).

Kết hợp kinh nghiệm ngành và hồ sơ khởi nghiệp, failed rate khác nhau thế nào?
Hai bar kinh nghiệm và pivot 9 ô rate/N. Profiles 0/1/2 rate 66.54/63.70/60.84%; cùng experience 10+, rate 60.33/52.11% và N 4,676/261. Vàng kem; đếm startup, không founder duy nhất.


### LS03 Team conflict and completeness

Đã triển khai, lưu/mở lại 17–18/11. [Report](https://datastudio.google.com/u/0/reporting/0014f984-a44d-473a-b6e4-8e8968f5bff1/page/wAADG?hl=en) · [Nguồn/cấu hình/số kiểm](Reporting/LS03.md).

Trong cùng mức hoàn thiện đội ngũ, failed rate khác nhau thế nào theo xung đột?
Hai bar conflict/completeness và pivot 25 ô rate/N. Cùng completeness 8–10, rate 52.48/70.19%, N 966/265; means 4.08/5.33. Hồng phấn; không suy nhân quả.

## 3. Dữ liệu và công thức dùng chung

- Grain: một dòng mỗi startup_id. N = số startup duy nhất; Looker dùng COUNT(startup_id) sau kiểm ID không thiếu/trùng để tránh cảnh báo CSV Upload; validator phải chặn nguồn đổi grain.
- Failed count = SUM(failed). Failed rate = SUM(failed)/N trong đúng nhóm và bộ lọc. Không lấy trung bình các phần trăm nhóm con; mẫu số 0 trả về trống/N/A.
- Score bands: [0,2), [2,4), [4,6), [6,8), [8,10]. Đây là chia khoảng mô tả, không phải ngưỡng tốt/xấu đã kiểm định.
- Runway bands: <6, 6<=x<=12, >12. Experience bands: <5, 5<=x<10, >=10 năm. Thêm nhóm Unknown nếu DW có dữ liệu thiếu.
- founder_prior_exits là mã nguồn: 0 first-time, 1 prior venture, 2 prior successful exit; không đổi thành 0/1/2+ lần exit.
- Cột/thanh tỷ lệ bắt đầu từ 0; heatmap thống nhất thang 0-100%. Hiện N, số failed và phạm vi lọc; chênh lệch tỷ lệ ghi bằng điểm phần trăm.
- Không dùng survived_5 y làm KPI sống đủ 5 năm đã được xác nhận: có 3.764 dòng mang cờ 1 nhưng years_to_outcome<5. Không tự sửa nhãn. founding_year là năm thành lập, runway là lúc thành lập.

Nguồn triển khai: Power BI Import riêng Fact_Startup và sáu Dim từ DW. Truy vấn JOIN chỉ đọc giữ trong [PBI01](Reporting/PBI01.md) phục vụ snapshot/Looker và đối chứng, không còn là bảng Startup trong PBIX. Snapshot, SQL, mã kiểm chứng và baseline được giữ cục bộ tại `.local/Reporting/Workspace`. Baseline CSV chưa chứng minh DW hiện đang chạy đúng phiên bản.

Kiểm tra chất lượng nhãn và nguồn, mã tính và kết quả đã chạy được giữ cục bộ để tiếp tục các bài sau. Minh họa sơ bộ cũ không dùng làm báo cáo thật. Thiết kế trong tài liệu này là chuẩn để triển khai report hiện tại.

Số chuẩn toàn mẫu: N=48.000; failed=31.587; failed rate=65,80625%; 48.000 startup_id duy nhất. Các nhóm tài trợ/ngành/điểm có thể ít dữ liệu sau lọc; hiển thị rõ nhóm rỗng hoặc N nhỏ, không mặc định nhóm rỗng có rate 0%.

## 4. Thứ tự triển khai và nghiệm thu

| Mốc | Việc làm | Đầu ra |
| --- | --- | --- |
| 1 | Xác nhận Power BI Desktop, SQL Server và tài khoản Looker | Môi trường mở được; chọn đúng nguồn DW |
| 2 | Chạy truy vấn chỉ đọc, xuất snapshot và kiểm chứng grain/tổng/nhóm | Dữ liệu dùng chung và số khớp baseline hoặc sai khác được giải thích |
| 3 | Dựng PBI01 đã chốt: hai biểu đồ, bảng, KPI và bộ lọc | PBIX mẫu, số đúng, thao tác rõ |
| 4 | Dựng PBI02-03 và LS01-03 theo phần 2 | Ba PBIX và ba link Looker |
| 5 | Kiểm tra số mặc định, ít nhất một bộ lọc/report, các biên phân nhóm và mẫu số khi click | Không còn sai khác chưa giải thích; nhóm rỗng xử lý đúng |
| 6 | Chụp ảnh, viết 2-3 nhận xét có số/report, soạn chương 4 và demo | Bộ bàn giao hoàn chỉnh |

Power BI đã hoàn tất đợt nâng cấp 16–17/11/2026, nghiệm thu cả ba trong một lượt; trạng thái hiện hành và công thức nằm ở PBI01–03.md. Bản gốc được sao lưu trước sửa trong `.local/Reporting/Backup_20261116`; source PBIP mới trong `.local/Reporting/Workspace/Source/PowerBI/PBI0x_v2`; bằng chứng/mã kiểm tại `.local/Reporting/Update_20261116`. Giữ những tệp này khi chuyển máy dù `.local` bị Git ignore. Người dùng đã yêu cầu commit/push các phần quan trọng theo nhóm trong handoff; Word/PDF và bằng chứng cục bộ không đưa vào Git.

Looker đã nghiệm thu riêng: 1.177 kiểm UI và 76 kiểm nguồn/7 phạm vi; ba PDF một trang. Chương 4/demo và DOCX tổng hợp **cục bộ** cập nhật đủ sáu report; thay đổi Word không đưa vào Git; xem handoff cho bằng chứng và giới hạn. Kết quả lịch sử 05/11 và giới hạn schema 2.14 được phân biệt với kết quả hiện hành.

Mỗi report được nghiệm thu khi có file/link mở được, số khớp nguồn, bộ lọc và mẫu số đúng, nhãn/đơn vị rõ, nhận xét truy được về dữ liệu, ảnh và phần Word/demo tương ứng. Dọn tệp tạm sau mỗi mốc; giữ nguồn, baseline và sản phẩm bàn giao.

## 5. Nguồn đối chiếu

- Yêu cầu đồ án người dùng dán trong chat: Power BI 3 reports + Looker Studio 3 reports.
- [Đồ án tham khảo Spotify](https://drive.google.com/file/d/1oR2xyypqWi95nZqROv1B9uP6Zr59RaCF/view), chương báo biểu chỉ dùng tham khảo cách trình bày.
- Data/Raw/data_dictionary_startup.csv và Data/Processed/startup_survival_cleaned.csv; DDL và dimension trong repo.
- [Power BI SSAS Multidimensional](https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-ssas-multidimensional): live connection chỉ dùng measure đã có trong Cube; chọn Import từ DW để tạo các nhóm của báo cáo.
- [Looker pivot/heatmap](https://docs.cloud.google.com/data-studio/pivot-table-reference), [combo chart](https://docs.cloud.google.com/data-studio/line-chart-and-combo-chart-reference), [running calculations](https://docs.cloud.google.com/data-studio/add-comparison-metrics-and-running-totals).

Chương 4 Word **cục bộ, không đưa vào Git** đã chèn đủ sáu báo cáo nhưng **chưa kiểm dàn trang**, theo lựa chọn bàn giao của người dùng. Ba PBIX hiện hành đã requery model ngày 18/11 sau đợt sửa trình bày; hash và kết quả trong HANDOFF_REPORTING.

Prompt kiểm tra độc lập: [Kiểm tra 6 báo biểu](Reporting/PROMPT_KIEM_TRA_6_BAO_BIEU.md).

## 6. Ánh xạ báo biểu ↔ Cube SSAS ↔ Data Warehouse

Tên measure, attribute và hierarchy lấy từ `Startup Cube.cube` và các file `.dim` trong `Source/SSAS_Startup_Cube`.

| Trên báo biểu | Measure / attribute trong Cube | Cột trong DW (Star Schema) |
|---|---|---|
| Startups (N) | `Fact Startup Count` | `COUNT(Fact_Startup.startup_id)` |
| Failed startups | `Failed` | `SUM(Fact_Startup.failed)` |
| Failure rate | `Failure Rate %` = `Failed / Fact Startup Count` | `SUM(failed) / COUNT(startup_id)` |
| Capital (USD bn), median capital | `Total Raised Usd` (median không có trong Cube) | `Fact_Startup.total_raised_usd` |
| Mean unit economics | `Avg Unit Economics Score` | `AVG(Fact_Startup.unit_economics_score)` |
| Mean conflict / Mean team completeness | `Avg Cofounder Conflict` / `Avg Team Completeness` | `AVG(cofounder_conflict)` / `AVG(team_completeness)` |
| Median runway | Không có trong Cube (`Avg Runway Months` là trung bình) | `Fact_Startup.runway_months` |
| Sector → Industry | Hierarchy `Dim_Industry.Industry Breakdown` (`Analysis Sector` → `Industry`) | `Dim_Industry.industry` + mapping sector giống DSV; nhãn hiển thị `Industry label` |
| Funding source | `Dim_Funding.Funding Path` | `Dim_Funding.funding_path` |
| Founding year | `Dim_Time.Founding Year` (hierarchy `Founding Cohorts`) | `Dim_Time.founding_year` |
| Customer validation / Premature scaling | `Dim_Execution.Did Customer Validation` / `Premature Scaling` | `Dim_Execution.did_customer_validation` / `premature_scaling` |
| Founder profile / Industry experience | `Dim_Founder.Founder Prior Exits` / `Domain Experience Years` | `Dim_Founder.founder_prior_exits` / `domain_experience_years` |
| Recorded failure reasons, outcome | Hierarchy `Dim_Outcome.Outcome Breakdown` (`Outcome Status` → `Outcome Detail`) | `Dim_Outcome.failure_reason`, `Dim_Outcome.outcome`; nhãn hiển thị `Failure reason label`, `Outcome label` |
| Founding period → year | Hierarchy `Dim_Time.Founding Cohorts` (`Founding Period` → `Founding Year`) | `Dim_Time.founding_year` |
| PMF / runway / economics / conflict / completeness band | Không có attribute; chia dải từ measure của Fact | Cột Fact tương ứng |

**PBI00** dùng live connection tới Cube và chỉ dùng measure/hierarchy ở bảng trên (Fact Startup Count, Failed, Failure Rate %, Total Raised Usd; Industry Breakdown, Founding Cohorts, Outcome Breakdown); drill Founding Period → Founding Year và số khớp MDX. PBI01–03 Import 7 bảng Fact/Dim từ DW, chính là nguồn dữ liệu của Cube, vì Live connection tới SSAS Multidimensional chỉ dùng được measure có sẵn, không tạo được các dải (band) và cột tính. Looker không có connector SSAS nên dùng snapshot CSV phẳng từ cùng Star Schema (truy vấn JOIN ở [PBI01](Reporting/PBI01.md) mục 9). Số đối chiếu với Cube: Failure rate theo Analysis Sector 66,17% / 68,79% / 63,20%, tổng 65,81%; N theo sector 23.074 / 10.148 / 14.778.

## 7. Mạch kể chuyện Plot → Tension → Action

| Tầng | Báo cáo | Câu hỏi |
|---|---|---|
| Plot (bối cảnh) | PBI00, PBI01 | Bao nhiêu startup, thất bại bao nhiêu, ngành/giai đoạn nào khác nhau, vốn đổ vào đâu? |
| Tension (thách thức) | PBI02, PBI03 | Yếu tố thực thi và tài chính nào đi kèm tỷ lệ thất bại cao? |
| Tension (thách thức) | LS01, LS02, LS03 | Ngành, lý do thất bại, hồ sơ founder và đội ngũ khác nhau ra sao? |
| Action (hành động) | Ô "KEY TAKEAWAY / NEXT CHECK" trên từng báo cáo và phần tổng kết Chương 4 | Nên ưu tiên theo dõi, sàng lọc nhóm nào? |

Next check là gợi ý sàng lọc dựa trên liên hệ mô tả trong dữ liệu mô phỏng, không phải kết luận nhân quả hay khuyến nghị đầu tư.

**Ngôn ngữ khi quay video.** Mọi chữ do báo cáo biên soạn là tiếng Anh. Power BI Desktop hiển thị dấu thập phân/nghìn theo ngôn ngữ của ứng dụng: máy tiếng Việt cho 65,81% và 48.000, máy tiếng Anh cho 65.81% và 48,000 (Looker luôn dùng dạng tiếng Anh với link `?hl=en`). Trước khi quay, chọn **File → Options and settings → Options → Global → Regional settings** và **Language** là English (United States) rồi khởi động lại Desktop, để số trên Power BI cùng dạng với Looker; chưa thử trên máy quay. Chữ mặc định của slicer khi chưa chọn ("Tất cả" / "All"), menu chuột phải và Filters pane cũng theo ngôn ngữ ứng dụng, không đặt được trong report; đó là lý do phải đổi ngôn ngữ Desktop trước khi quay. Các card đã đặt Display units None nên không hiện chữ "nghìn"/"tỷ".
