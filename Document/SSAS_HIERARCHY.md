# Các hierarchy của Startup Cube

Cập nhật 29/10/2026. Các hierarchy được xây trong DSV/SSAS, giữ nguyên bảng SQL, grain Fact và quy ước SSIS `years_to_outcome=DT_I4`.

| Dimension | Hierarchy chính | Key và relationship |
|---|---|---|
| Dim_Outcome | Outcome Breakdown: Outcome Group → Outcome Detail | Detail dùng khóa ghép `(outcome, failure_reason)`; Outcome Key → Detail → Outcome Group |
| Dim_Industry | Industry Breakdown: Analysis Sector → Industry | Sector key=sector_code, caption=sector_name; Industry Key → Analysis Sector |
| Dim_Time | Founding Cohorts: Founding Period → Founding Year | Period key=founding_period_code; Time Key → Founding Year → Founding Period |

Mũi tên trong hierarchy là hướng drill-down từ tổng quan tới chi tiết. Attribute relationships mô tả hướng xác định từ member chi tiết tới member tổng hợp.

## Outcome: phân biệt nhãn giống nhau bằng khóa ghép

Trong nguồn, `survived` xuất hiện ở ba outcome: acquired (1.971 startup), ipo (10), still_operating (14.432). Vì vậy không thiết lập `Failure Reason → Outcome Group` bằng key failure_reason đơn.

Attribute mới **Outcome Detail** có KeyColumns gồm outcome rồi failure_reason; NameColumn=failure_reason. Ba caption survived là ba member key khác nhau, mỗi member thuộc đúng một outcome. Tám nguyên nhân thất bại của failed cộng lại thành 31.587 startup trong CSV.

Attribute cũ **Failure Reason** và **Outcome Group** được giữ để truy vấn MDX/Excel hiện có tiếp tục sử dụng. Từ survived ở đây không đồng nghĩa `survived_5y`.

Measure mới **Outcome Share of Parent %** tính Count hiện tại chia Count ở member cha trong Outcome Breakdown:

- Ở trạng thái failed: 31.587 / 48.000 ≈65,81%.
- Ở lý do no_market_need dưới failed: 12.376 / 31.587 ≈39,18%.
- Ở All: NULL vì không có cấp cha.
- Các slicer khác được giữ; đây là tỷ trọng trong cấp cha của phạm vi đang xem.

Không gọi measure này là Failure Rate. Công thức `Failure Rate %` cũ đang có logic đổi mẫu số theo Failure Reason và được giữ để không thay ngầm báo cáo cũ. Khi xem hierarchy mới, dùng Count và Outcome Share of Parent %. Việc chuẩn hóa lại KPI cũ là thay đổi riêng cần kiểm các báo cáo đang dùng nó.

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
- `MDXQuery14.mdx` vẫn dùng hierarchy legacy để giữ kết quả cũ. Các câu kiểm tra mới nằm trong `Query/MDX/HierarchyChecks.mdx`.

Việc thêm Period không đổi bản chất vốn theo cohort thành dòng vốn nhận vào theo lịch. Tên measure `YTD Total Raised` cũ chưa được đổi trong lần chỉnh hierarchy này.

## Triển khai và kiểm chứng

1. Mở project SSAS, kiểm Data Source trỏ đúng DW và tài khoản SSAS có quyền đọc.
2. Nếu DW vẫn chứa kết quả từ package Lookup_Time một năm, phải sửa/nạp lại nguồn theo quy trình phù hợp trước. Sửa file package không tự cập nhật dữ liệu DW đã nạp.
3. Build/Deploy metadata; Process Full các Dimension/Cube bị ảnh hưởng trong môi trường thực hành.
4. Chạy riêng từng câu trong `HierarchyChecks.mdx`; so Count/SUM trước và sau, kiểm Unknown và mẫu số tỷ trọng.
5. Refresh Excel, kiểm lại Q8/Q9/Q14 và các bộ lọc.

Named Calculations không ALTER bảng SQL và không tự chạy SSIS. Deploy/Process SSAS vẫn cần thiết để hierarchy có dữ liệu trên server.

## Kiểm tra có thể chạy không cần server

- `python Source/SSAS_Startup_Cube/Tests/test_hierarchies.py`: kiểm binding, graph quan hệ, khóa ghép, CASE thực trong DSV, ranh giới/Unknown, các tổng từ 48.000 dòng CSV và định danh legacy.
- `Tests/validate_metadata.ps1`: dùng Windows PowerShell 5.1 và thư viện Microsoft AnalysisServices AMO đã cài; đọc toàn bộ project vào một Server object **offline**, kiểm metadata và chạy AMO validation. Không gọi Connect/Update/Deploy/Process.

Các kiểm tra trên không thay thế lần deploy/process và chạy MDX trên SSAS thực. Không ghi các kết quả CSV thành kết quả server nếu chưa chạy.

Tham khảo: [Microsoft - Attribute Relationships](https://learn.microsoft.com/en-us/sql/analysis-services/multidimensional-models-olap-logical-dimension-objects/attribute-relationships), [Composite KeyColumns](https://learn.microsoft.com/en-us/analysis-services/multidimensional-tutorial/lesson-3-2-modifying-the-customer-dimension), [Named Calculations](https://learn.microsoft.com/en-us/analysis-services/multidimensional-models/define-named-calculations-in-a-data-source-view-analysis-services).
