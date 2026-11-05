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
| `Document` | Tài liệu thiết kế, SSIS, SSAS, MDX và hướng dẫn phân tích |
| `Reports` | Báo cáo đồ án và báo cáo bài tập |
| `Reports/PowerBI` | File PBIX chứa báo cáo, model, công thức và dữ liệu Import để nhóm chỉnh sửa và nộp |
| `Images` | Lược đồ và nguồn DBML |
| `Video` | Vị trí dành cho video; MP4 tại đây bị Git ignore |

## Mở project

- Báo biểu: [đặc tả và kế hoạch triển khai](Document/BAO_BIEU.md). Đây là tài liệu chính cho PBI01-03 và LS01-03.
- PBI01: [file chỉnh sửa PBI01.pbix](Reports/PowerBI/PBI01.pbix) và [nguồn, công thức, số đối chiếu và hướng dẫn làm tiếp](Document/Reporting/PBI01.md).
- Phần PBI01 chỉ cần hai tệp trên khi đưa lên GitHub. PBIP, snapshot, công cụ và ảnh được giữ cục bộ tại `.local/Reporting/Workspace`; kết quả kiểm thử ở `.local/Reporting/PBI01/Validation`. `.local/` được Git bỏ qua. PBI01 đạt nghiệm thu chức năng ngày 05/11/2026; giới hạn schema công khai được ghi riêng trong tài liệu.

- PBI02: [PBIX](Reports/PowerBI/PBI02.pbix), [đặc tả và nghiệm thu](Document/Reporting/PBI02.md). Đã mở lại PBIX; 1.652 kiểm tra dữ liệu/DAX và 244 kiểm tra UI đạt. Bố cục xanh lá, căn hai biểu đồ; schema visual 2.14 công khai trả 404 được ghi riêng.

- PBI03: [PBIX](Reports/PowerBI/PBI03.pbix), [nguồn, số đối chứng và nghiệm thu](Document/Reporting/PBI03.md). Runway ban đầu và unit economics: hai biểu đồ cột, heatmap 15 ô, ba slicer. Đã mở lại PBIX; 3.239 kiểm tra dữ liệu/DAX, 398 kiểm tra UI và 165 kiểm tra source đạt. Bài tiếp theo là LS01 trên Looker Studio.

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
