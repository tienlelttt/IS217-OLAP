# Startup Survival — IS217.R11

Kho dữ liệu và phân tích OLAP về Startup Survival: CSV → Python làm sạch → SSIS ETL → SQL Server → SSAS → MDX/Excel và báo cáo.

## Cấu trúc

| Thư mục | Nội dung |
|---|---|
| `Data/Raw` | Dữ liệu nguồn và data dictionary |
| `Data/Processed` | CSV đã làm sạch, được SSIS và các kiểm tra sử dụng |
| `Database` | SQL tạo bảng và reset dữ liệu kho |
| `Source/Python_Cleansing` | Script làm sạch dữ liệu |
| `Source/SSIS_Startup_ETL` | Project SSIS chính |
| `Source/SSAS_Startup_Cube` | Project SSAS, truy vấn, workbook, ảnh manual và kiểm tra metadata |
| `Document` | Tài liệu thiết kế, SSIS, SSAS, MDX và hướng dẫn phân tích; `Document/Study` là bộ ôn tập và đề thi |
| `Reports` | Báo cáo đồ án và báo cáo bài tập |
| `Reports/PowerBI` | File PBIX chứa báo cáo, model, công thức và dữ liệu Import để nhóm chỉnh sửa và nộp |
| `Images` | Lược đồ và nguồn DBML |
| `Video` | Vị trí dành cho video; MP4 tại đây bị Git ignore |

## Mở project

- Bắt đầu tại [mục lục ôn tập và đề thi](Document/Study/README.md), gồm hai lộ trình: thi cuối kỳ và báo cáo đồ án.
- [Trang ôn tập tương tác](Document/Study/ON_TAP_TUONG_TAC.html) có bài tập, thẻ nhớ và câu hỏi tự kiểm; mở trực tiếp trong trình duyệt, không cần mạng.
- Báo biểu: [đặc tả và kế hoạch triển khai](Document/BAO_BIEU.md). Đây là tài liệu chính cho PBI00-03 và LS01-03.
- Chuyển giao phần báo biểu: [đã làm, việc tiếp theo, tệp Git và nội dung commit](Document/Reporting/HANDOFF_REPORTING.md). [LS01–03 đã triển khai theo plan phản biện](Document/Reporting/LOOKER_STUDIO_PLAN.md), giữ bố cục trắng/đen, Arial và ba màu pastel mới. [Validator snapshot](Source/Reporting/validate_looker_source.py) chạy offline bằng Python standard library; chưa thay cho nghiệm thu UI Looker.
- Power BI cập nhật 19/11/2026: [PBI00.pbix](Reports/PowerBI/PBI00.pbix) (live connection tới Cube SSAS, drill Founding Period → Founding Year), [PBI01.pbix](Reports/PowerBI/PBI01.pbix), [PBI02.pbix](Reports/PowerBI/PBI02.pbix), [PBI03.pbix](Reports/PowerBI/PBI03.pbix). Mỗi file một trang chính tiếng Anh, Segoe UI; PBI02/PBI03 có drill-through ẩn. Model 7 bảng Import/6 quan hệ Single; PBI01 có Grouping and totals ngay trang chính. Bản 19/11 dùng nhãn tiếng Anh thay mã thô và có ô KEY TAKEAWAY / NEXT CHECK ở đáy trang.
- Hồ sơ [PBI00](Document/Reporting/PBI00.md), [PBI01](Document/Reporting/PBI01.md), [PBI02](Document/Reporting/PBI02.md), [PBI03](Document/Reporting/PBI03.md) ghi công thức, field binding, tọa độ, số đối chứng và hash. Đã đóng/mở lại cả ba; 3.292 giá trị hồi quy không lệch và 528 kiểm tra cấu hình/SQL–DAX đạt. Biên bản nghiệm thu cục bộ: `.local/Reporting/Update_20261116/BAO_CAO_NGHIEM_THU.md`; bản PBIX hiện hành đã sửa trình bày và requery model ngày 18/11 (hash trong HANDOFF_REPORTING).
- PBIP snapshot tại mốc nghiệm thu ở `.local/Reporting/Workspace/Source/PowerBI/PBI0x_v2`; backup ở `.local/Reporting/Backup_20261116`; bằng chứng/mã ở `.local/Reporting/Update_20261116`. Các thư mục này bị Git ignore nhưng cần giữ khi chuyển máy. Word/PDF/ảnh QA và bộ cục bộ không đưa vào Git theo phạm vi người dùng chốt.

- Looker hoàn tất 18/11/2026: [LS01](Document/Reporting/LS01.md) cam đào, [LS02](Document/Reporting/LS02.md) vàng kem, [LS03](Document/Reporting/LS03.md) hồng phấn. Một trang 1280 × 1060/report, tiếng Anh/Arial, có ô KEY TAKEAWAY / NEXT CHECK; LS01 drill Sector → Industry; chart cân đối, notes phải. 1.177 kiểm UI/76 kiểm nguồn đạt. PDF native mỗi report một trang được giữ cục bộ; URL live và cấu hình trong từng hồ sơ.
- Bản Word tổng hợp cục bộ đã bổ sung Chương 4 sáu report; người dùng chọn kiểm dàn trang sau và không commit thay đổi Word. Bản clone Git chưa có phần chèn này. Bộ bàn giao/hướng tiếp tục ở HANDOFF_REPORTING.

- SSIS: `Source/SSIS_Startup_ETL/StartupSurvival_SSIS/StartupSurvival_SSIS.slnx`.
- SSAS: `Source/SSAS_Startup_Cube/StartupSurvival_SSAS/StartupSurvival_SSAS.slnx`.
- MDX: `Source/SSAS_Startup_Cube/Query/MDX`.
- Workbook: `Source/SSAS_Startup_Cube/Query/Pivot Excel`.

Giữ nguyên thư mục solution/project lồng nhau vì đây là cấu trúc Visual Studio và được các tệp cấu hình tham chiếu. Trước khi chạy ETL hoặc deploy, kiểm tra kết nối SQL Server/SSAS của máy.

## Kiểm tra offline

Chạy từ thư mục repo, với Python 3:

```powershell
python Source/SSAS_Startup_Cube/Tests/test_hierarchies.py
```

Kiểm tra metadata bằng Windows PowerShell 5.1 trên máy có thư viện Microsoft Analysis Services AMO:

```powershell
powershell.exe -NoProfile -File Source/SSAS_Startup_Cube/Tests/validate_metadata.ps1
```

Hai kiểm tra trên đọc metadata/CSV và không deploy hoặc process cube. Tài liệu học, project tham khảo và video cục bộ nằm ngoài repo tại `../NgoaiRepo`; xem `../README.md` để tìm vị trí.

Chương 4 Word cục bộ, không đưa vào Git, đã chèn đủ sáu báo cáo nhưng **chưa kiểm dàn trang**, theo lựa chọn bàn giao của người dùng. Ba PBIX hiện hành đã requery model ngày 18/11 sau đợt sửa trình bày; hash và kết quả trong HANDOFF_REPORTING.

Kiểm tra độc lập cả sáu báo biểu: [prompt audit](Document/Reporting/PROMPT_KIEM_TRA_6_BAO_BIEU.md).
