# Các hierarchy của Startup Cube

Cập nhật 29/10/2026. Các hierarchy được xây trong DSV/SSAS, giữ nguyên bảng SQL, grain Fact và quy ước SSIS `years_to_outcome=DT_I4`.

| Dimension | Hierarchy chính | Key và relationship |
|---|---|---|
| Dim_Outcome | Outcome Breakdown: Outcome Status → Outcome Detail | Status (Survived vs Failed); Detail (Lý do thất bại hoặc hình thức sống sót); Outcome Key → Outcome Detail → Outcome Status |
| Dim_Industry | Industry Breakdown: Analysis Sector → Industry | Sector key=sector_code, caption=sector_name; Industry Key → Analysis Sector |
| Dim_Time | Founding Cohorts: Founding Period → Founding Year | Period key=founding_period_code; Time Key → Founding Year → Founding Period |

Mũi tên trong hierarchy là hướng drill-down từ tổng quan tới chi tiết. Attribute relationships mô tả hướng xác định từ member chi tiết tới member tổng hợp.

## Outcome: phân cấp chuẩn 2 nhánh Survived và Failed

Cây phân cấp `Outcome Breakdown` được thiết kế theo 2 cấp độ trực quan và chuẩn hóa cao nhất:

- **Cấp 1 — Outcome Status (Trạng thái chung cuộc):**
  - **`Failed` (31.587 startup ~ 65,81%):** Nhóm giải thể / dừng cuộc chơi.
  - **`Survived` (16.413 startup ~ 34,19%):** Nhóm duy trì hoạt động hoặc thoái vốn thành công.
- **Cấp 2 — Outcome Detail (Chi tiết kết cục):**
  - Dưới `Survived`: phân rã thành 3 lối thoát/kết cục gồm `still_operating` (14.432 startup ~ 87,93%), `acquired` (1.971 startup ~ 12,01%), và `ipo` (10 startup ~ 0,06%).
  - Dưới `Failed`: phân rã thành 8 nguyên nhân thất bại cụ thể (`no_market_need`, `ran_out_of_cash`, `team_conflict`, `outcompeted`, `poor_marketing`, `pricing_cost`, `product_issues`, `legal_regulatory`).

Nhờ cấu trúc này:
1. Mọi thành viên con ở Cấp 2 chỉ thuộc duy nhất một cấp cha ở Cấp 1, quan hệ 1-N tuyệt đối, không cần dùng mẹo khóa ghép (composite key).
2. Triệt tiêu hoàn toàn các "nhánh cụt 1 con", mỗi nhánh cha khi drill-down đều cung cấp insight phân bổ nội bộ giá trị.
3. Measure **Outcome Share of Parent %** tự động phản ánh chính xác:
   - Ở cấp Status: Tỷ lệ % Thất bại (65,81%) và Tỷ lệ % Sống sót (34,19%) trên tổng thị trường.
   - Ở cấp Detail: Tỷ trọng % của từng lý do/hình thức trong chính nhóm đó (Ví dụ: `no_market_need` chiếm 39,18% trong số các startup thất bại; `acquired` chiếm 12,01% trong số các startup sống sót).

Attribute cũ **Failure Reason** và **Outcome Group (Outcome 1)** vẫn được giữ lại đầy đủ để đảm bảo toàn bộ các truy vấn MDX và báo cáo Excel cũ không bị ảnh hưởng.

## Industry: taxonomy nội bộ của đồ án

DSV bổ sung sector_code và sector_name:

| Code | Analysis Sector | Các industry nguồn |
|---:|---|---|
| 10 | Technology & Life Sciences | tech_saas, fintech, healthtech, biotech, consumer_app |
| 20 | Commerce & Platforms | ecommerce, marketplace |
| 30 | Physical Industries & Services | hardware, food_bev, agriculture, services |
| 0 | Unknown | Record mặc định/giá trị thiếu |
| 99 | Unmapped | Ngành có giá trị nhưng chưa có quy tắc phân loại |

Đây là nhóm phân tích do đồ án định nghĩa, **không phải chuẩn GICS hay một chuẩn quốc tế đã được ánh xạ**. Sector được sắp theo mã. Unknown và ngành mới không tự rơi vào nhóm 30.

Trong CSV hiện tại, số startup của ba nhóm thực lần lượt là 23.074 / 10.148 / 14.778. Tất cả 11 industry đều có mapping.

## Time: nhóm cohort thành lập

DSV bổ sung founding_period_code và founding_period_name:

| Code | Period |
|---:|---|
| 2008 | 2008–2012 |
| 2013 | 2013–2017 |
| 2018 | 2018–2021 |
| 0 | Unknown |
| 9999 | Outside study range |

Hai khoảng đầu dài năm năm, khoảng cuối dài bốn năm. Nhãn chỉ thể hiện khoảng cohort; không gán đồng loạt tên chính sách kinh tế hoặc diễn giải thành tác động nhân quả.

Outcome Year vẫn là attribute độc lập để lọc hoặc lập ma trận với Founding Year. Không thiết lập natural relationship Outcome Year → Founding Year.

**Time Hierarchy cũ** giữ nguyên ID/level, vẫn Enabled nhưng Visible=false **ở Cube**. Đây là đường điều hướng ad hoc được giữ để các MDX/Excel cũ không mất định danh; nó không phải hierarchy thời gian chính. Các workbook hiện có vẫn giữ tên trường cũ và cần refresh để kiểm tra trên server thực.

Nếu tạo phân tích mới:

- Drill-down tự nhiên: dùng Founding Cohorts, mở Period xuống Year.
- Phân tích vòng đời: dùng Founding Year và Outcome Year làm hai attribute trên hàng/cột hoặc dùng MDX cũ.
- `MDXQuery14.mdx` dùng hierarchy chính `Founding Cohorts` cho drilldown Period → Year. Kiểm tra tương thích với Time Hierarchy ẩn vẫn nằm trong câu 7 của `Query/MDX/HierarchyChecks.mdx`.

Việc thêm Period không đổi bản chất vốn theo cohort thành dòng vốn nhận vào theo lịch. Measure hiện được đặt tên `Cumulative Capital by Founding Cohort`; công thức là prefix sum theo founding-year members, không phải YTD theo ngày giao dịch.

## Quy ước grain và diễn giải các query liên quan

- **Fact grain:** một dòng cho một startup. DDL có `UNIQUE(startup_id)` ngoài khóa chính ghép. Trước khi thêm ràng buộc vào DW đã nạp, kiểm tra `GROUP BY startup_id HAVING COUNT(*) > 1`; không suy ra dữ liệu đã sạch chỉ từ cấu trúc DDL.
- **Average/rate:** các measure nền có thể SUM làm tử số. Average hiện dùng SUM/Count theo giả định các metric đó đầy đủ trong nguồn hiện tại; nếu có NULL, cần đếm non-null. Không cộng average/rate ở các child để tạo số của parent.
- **Q7:** Founder Key là hồ sơ theo tổ hợp thuộc tính, không định danh startup hay khẳng định một cá nhân. Query hiện lọc xung đột bình quân > 5 và lấy Top 100 theo average; đây là câu hỏi hồ sơ, không tương đương truy vấn từng startup.
- **Q11:** so sánh nhóm theo cờ `premature_scaling` là mô tả. Hiển thị cỡ mẫu; không dùng từ “gây”, “tác hại” hoặc khẳng định khác biệt có ý nghĩa thống kê nếu chưa có kiểm định/thiết kế phù hợp.
- **Q12:** `Total Raised Usd` theo Founding Year là lifetime raised gắn với cohort thành lập; prefix cộng các cohort trước đó, còn All trả tổng trong phạm vi lọc hiện tại. Không suy diễn là giải ngân trong năm, thanh khoản thị trường hoặc VC dry powder khi chưa có fact sự kiện vốn và ngày.
- **Q13:** loại prior count rỗng/0 trước xếp hạng. `PrevMember` lấy member Founding Year ngay trước theo thứ tự Key; chỉ tương ứng năm lịch N-1 khi các year key liên tục và đúng thứ tự.
- **Failed capital:** tổng `Total Raised Usd` dưới Failed là vốn đã huy động được ghi nhận ở các startup có kết cục Failed. Chỉ số này không đo khoản lỗ ròng của nhà đầu tư, phần tài sản thu hồi hay giá trị thanh lý; không gọi là vốn mất trắng.

## Triển khai và kiểm chứng

1. Mở project SSAS, kiểm Data Source trỏ đúng DW và tài khoản SSAS có quyền đọc.
2. Nếu DW vẫn chứa kết quả từ package Lookup_Time một năm, phải sửa/nạp lại nguồn theo quy trình phù hợp trước. Sửa file package không tự cập nhật dữ liệu DW đã nạp.
3. Build/Deploy metadata; Process Full các Dimension/Cube bị ảnh hưởng trong môi trường thực hành.
4. Chạy riêng từng câu trong `HierarchyChecks.mdx`; so Count/SUM trước và sau, kiểm Unknown và mẫu số tỷ trọng. Chạy lại Q7/Q12/Q13 để xác nhận calculated member, tên measure mới, prior-year và thứ tự year member.
5. Refresh Excel, kiểm Q7–Q14 và cập nhật các truy vấn client còn tham chiếu tên measure cũ trước khi dùng lại.

Named Calculations không ALTER bảng SQL và không tự chạy SSIS. Deploy/Process SSAS vẫn cần thiết để hierarchy có dữ liệu trên server.

## Kiểm tra có thể chạy không cần server

- `python Source/SSAS_Startup_Cube/Tests/test_hierarchies.py`: kiểm binding, graph quan hệ, khóa ghép, CASE thực trong DSV, ranh giới/Unknown, các tổng từ 48.000 dòng CSV và định danh legacy.
- `Source/SSAS_Startup_Cube/Tests/validate_metadata.ps1`: dùng Windows PowerShell 5.1 và thư viện Microsoft AnalysisServices AMO đã cài; đọc toàn bộ project vào một Server object **offline**, kiểm metadata và chạy AMO validation. Không gọi Connect/Update/Deploy/Process.

Các kiểm tra trên không thay thế lần deploy/process và chạy MDX trên SSAS thực. Không ghi các kết quả CSV thành kết quả server nếu chưa chạy.

Tham khảo: [Microsoft - Attribute Relationships](https://learn.microsoft.com/en-us/sql/analysis-services/multidimensional-models-olap-logical-dimension-objects/attribute-relationships), [Composite KeyColumns](https://learn.microsoft.com/en-us/analysis-services/multidimensional-tutorial/lesson-3-2-modifying-the-customer-dimension), [Named Calculations](https://learn.microsoft.com/en-us/analysis-services/multidimensional-models/define-named-calculations-in-a-data-source-view-analysis-services).
