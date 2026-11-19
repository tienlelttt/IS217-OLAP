# Chuyển giao báo biểu Power BI và Looker Studio

Cập nhật **19/11/2026** (thêm PBI00 live Cube, nhãn tiếng Anh, ô KEY TAKEAWAY / NEXT CHECK, drill LS01). Đây là điểm bắt đầu hiện hành; HANDOFF gốc giữ lịch sử. Đã triển khai cả sáu báo cáo. Ngày 18/11 người dùng yêu cầu commit và push theo 8 nhóm nhỏ bên dưới. Chỉ đưa phần quan trọng vào Git; Word/PDF/ảnh QA/ZIP và thay đổi ngoài phạm vi giữ ở máy. Quyền chia sẻ Google không thay đổi.

## Sản phẩm và kết quả

| Báo cáo | Đã làm |
|---|---|
| [PBI00](PBI00.md) | Live connection tới Startup Cube; 4 card measure Cube, Failure Rate % theo Analysis Sector, drill Founding Period → Founding Year, donut Outcome Status |
| [PBI01](PBI01.md) | 7 bảng Import/6 quan hệ Single; hierarchy Sector→Industry; Grouping and totals ngay trang chính; heatmap 11 × 4, notes phải; không drill-through |
| [PBI02](PBI02.md) | Validation/Scaling lọc Dim rồi đếm Fact; chart căn vùng vẽ; Segment details ẩn theo PMF, reason bar/Back |
| [PBI03](PBI03.md) | Chart cân đối, heatmap 15 ô/notes phải; Segment details theo runway; giữ initial runway |
| [LS01](LS01.md) | Ngành/Pareto 8 lý do/stacked 4 nhóm cố định, cam đào; bảo toàn failed từng ngành; lũy kế động kết thúc 100% |
| [LS02](LS02.md) | Founder profile × industry experience; 2 bar/pivot 9 ô rate+N, vàng kem; đúng mã 0/1/2 |
| [LS03](LS03.md) | Conflict × completeness; 2 bar/pivot 25 ô rate+N, hồng phấn; đủ cột/nhãn, means theo dòng startup |

PBIX: tiếng Anh/Segoe UI, một trang chính; PBI02/03 cho phép drill-through ẩn. Looker: tiếng Anh/**Arial do người dùng chọn**, một trang 1280 × 1060/report, notes bên phải khối dưới, ô KEY TAKEAWAY / NEXT CHECK ở đáy; LS01 drill Sector → Industry, pastel mới không lặp xanh dương/xanh lá/tím của PBI. [Plan sau phản biện](LOOKER_STUDIO_PLAN.md) ghi các quyết định đã áp, không còn backlog dựng LS02/03.

Looker đã thử 7 phạm vi, click chart/cross-filter OFF, ca rỗng 1900, reset/mở lại. **1.177 kiểm UI** và **76 kiểm nguồn** đạt; không còn cảnh báo dữ liệu ở chart/KPI. PDF native LS01, LS02, LS03 đều một trang, đã render/kiểm hình; các PDF chỉ giữ cục bộ. [Biên bản Looker](LOOKER_ACCEPTANCE.md).

Power BI có bằng chứng mốc 16–17/11: 72 truy vấn hồi quy/3.292 giá trị không lệch, 33 truy vấn nghiệm thu, 528 kiểm cấu hình/SQL–DAX, 81 thuộc tính model và 68 JSON nhúng đạt; UI Slice/Dice/Roll-up/Drill-down/Pivot/Drill-through/Back đã thử theo từng report. **Các hash đã nghiệm thu khác bản lưu hiện tại**, xem mục dưới; không báo kết quả cũ là kiểm model mới.

## Hash và bản lưu Power BI hiện tại

| File | SHA-256 hiện tại |
|---|---|
| PBI01 | `e45fce5f42c13a7e16e543f841b74b0c982873ae6c23f14f857bcc44f2df991d` |
| PBI02 | `840e4e69e049a188e7f9c9f4330ad34a2392c9a2726027d15aebc4e3f613255d` |
| PBI03 | `7380e0fed5ebe697f8c345511e3f62b75444955cb7ea825351d04f10cf10dd9b` |
| PBI00 (live cube) | `c8896f9015b80ea790f58cdd7a828be407099538c9818661885753d76046ddcf` |

Bản 19/11: nhãn tiếng Anh, ô KEY TAKEAWAY / NEXT CHECK, PBI01 card vốn 0.00, PBI00 mới (chi tiết ở mục cuối PBI01–03.md và PBI00.md). Bản 18/11 (`f6ce78bb…`, `844b90a4…`, `fbe82d1e…`) giữ tại `.local/Reporting/Fix_20261119/Backup`; PBIP và script sửa ở `.local/Reporting/Fix_20261119`.

Sửa trình bày và kiểm lại 18/11 (sau audit độc lập): PBI01 Reading notes về khung 832/668/416/216, nhãn Startup share không đè thanh Capital share; PBI02/03 thêm card band đang drill trên Segment details; gỡ tab DAX query "Query 1" ở cả ba. Model không đổi. Đã mở bản lưu mới và **requery chỉ đọc**: 7 bảng Import/6 quan hệ một chiều, 24/24 số baseline khớp (All, tech_saas, 1900, vốn, 44 ô, Grand total, Validation/Scaling, drill PMF/runway, Pivot 2.145/4.046). Filter `>12 months` lưu trên trang ẩn PBI03 không giữ lọc sai khi drill từ dải khác. Bản lưu 17/11 (`c97084af…`, `2ffaab67…`, `938ff58e…`) giữ tại `.local/Reporting/Fix_P2_20261118/Backup`; bằng chứng `.local/Reporting/Fix_P2_20261118/requery` và `.local/Reporting/Audit_20261118`.

| File | Hash backup trước sửa | Hash tại mốc nghiệm thu |
|---|---|---|
| PBI01 | `8774a949295bfb9dfb3f7548042eafb72a49cac7edaebb8095e3b20afd6b33f6` | `1e292f5e7d09d8935273903e39a76eb4e5f9556972282287a2d794f0cf60453c` |
| PBI02 | `a547d451a5c8149bc945155c149e433bcc3e2334c5d43c350bb1cc6d5bc47638` | `20f22f06df9b0572f376cdb33ed1088226f25b6ee96aa5a9eba740a5c5765ac7` |
| PBI03 | `746d35fcef3676499307521679d1e61c577aeeea25e832d08a24f1a54658d384` | `691810bcf9629155c19d3a6eb1766bb9649837a95d7bac5f9162a4af98f8f0f8` |

Backup `.local/Reporting/Backup_20261116` đã giữ nguyên. Source `.local/Reporting/Workspace/Source/PowerBI/PBI0x_v2` là **snapshot source của mốc nghiệm thu**, không khẳng định phản ánh các thay đổi PBIX lưu sau đó. Khi chỉnh tiếp phải export mới từ PBIX hiện tại; không chạy lại writer `update_reports.py`, `english_layout.py`, `sync_documents.py` hay kiểm snapshot tài liệu cũ để ghi đè bản mới.

## Nguồn Looker và cách kiểm lại

CSV `.local/Reporting/Workspace/Data/Reporting/StartupReporting_DW_20261103.csv`, SHA-256 `3e1eb02e137c2c64ca502a5eb6dc264605b2f2f3a3c4c78a23fa67231003fb0b`. Mỗi ID không thiếu/trùng. Google embedded source cùng snapshot; không tự refresh DW và không upload nối trùng 48.000 dòng.

Native N dùng COUNT(startup_id), rate SUM(failed)/COUNT(startup_id), vì COUNT_DISTINCT tạo cảnh báo reaggregation trong CSV Upload. COUNT bằng distinct ở mọi tập con của grain 1:1; validator chặn ID thiếu/trùng. Giữ grain check trước mọi lần thay snapshot. Không AVG rate nhóm con. Hai chart reason LS01 mới có failed=1. Mean LS03 AVG trên mọi startup sau lọc.

Chạy từ repo bằng Python 3 standard library:

```powershell
python -X utf8 Source/Reporting/validate_looker_source.py --csv .local/Reporting/Workspace/Data/Reporting/StartupReporting_DW_20261103.csv --output-dir .local/Reporting/Handoff_20261117
```

76 kiểm offline/7 phạm vi, `ui_verified=false`. Script `.local/Reporting/Update_Looker_20261117/verify_delivery.py` đối chiếu bằng chứng native với tham chiếu, tạo live manifest `ui_verified=true`/1.177 checks. Hai trạng thái độc lập. Cấu hình nguồn/calculated dimensions/sort/rules/locale nằm trong LS01–03.md. UI kiểm desktop; chưa kiểm mobile/responsive. Link `?hl=en` hỗ trợ UI tiếng Anh, quyền tài khoản vẫn cần cấp riêng.

## Chương 4 và việc tiếp theo

Bản DOCX tổng hợp **cục bộ, không đưa thay đổi Word vào Git** (`Reports/IS217.R11_24521769_24521776.docx`) đã chèn Chương 4 gồm sáu report, hình thật, công thức/nhận xét/demo/nghiệm thu. Kiểm cấu trúc xác nhận **1.234 body elements cũ giữ nguyên thứ tự/nội dung**, gồm Chương 1–3 và các phần khác. Backup trước chèn ở `.local/Reporting/Update_Looker_20261117/Backup/Report_before_chapter4.docx`.

**Chưa nghiệm thu dàn trang Word.** Renderer thiếu LibreOffice; không mở được Word qua Computer Use. Người dùng đã chọn ngày 18/11 **giữ bản Chương 4 để bàn giao kiểm tra sau**. Không coi việc chèn OOXML thành công là đã xem bản in. Người dùng đã yêu cầu không commit báo cáo Word; chỉ bàn giao bản cục bộ để kiểm dàn trang sau. Clone Git không chứa phần Chương 4 mới của bản cục bộ này.

| Ưu tiên | Người tiếp nhận làm | Xong khi |
|---|---|---|
| 1 | Mở DOCX, xuất PDF, kiểm mọi trang mới, caption/hình/ngắt trang/mục lục | Dàn trang sạch; xem lại phần trước/sau Chương 4, lưu bản cuối |
| 2 | Đã requery 3 PBIX ngày 18/11; còn chụp lại ảnh PBI01–03 cho Chương 4 Word nếu cần khớp bố cục mới | Ảnh trong Word thống nhất với bản đang nộp |
| 3 | Kiểm quyền editor của người nhận trên 3 URL, thử máy demo; xác nhận snapshot | Report mở được, controls/Reset đúng; không cần đổi quyền nếu đã có |
| 4 | Hoàn thiện Mining, SSAS/Word tổng và bộ nộp theo kế hoạch chung | Có kết quả thật, không dùng báo biểu đã xong để suy toàn đồ án xong |

Không còn việc “dựng LS02/LS03”. Các thay đổi tiếp theo phải giữ Arial, pastel riêng từng Looker, một trang, chart căn đều, notes phải, rate/N và grain/mẫu số đã chốt. Không thêm feature ngoài câu hỏi phân tích khi chưa cần.

## Bộ cục bộ và dọn tệp

`.local` và `NgoaiRepo` không theo clone Git. Gói bổ sung `.local/Reporting/Handoff_20261117/REPORTING_LOCAL_HANDOFF.zip`, manifest/hash sidecar cùng thư mục; giải nén tại workspace có IS217-OLAP/NgoaiRepo. Gói giữ PBIP source mốc QA, backup, snapshot/SQL/mã tái lập, bằng chứng PBI/Looker, Chương 4/demo/DAX và ghi chú giới hạn. Cache `.pbi`, Temp và preview dư không đóng gói. ZIP không chuyển quyền Google; PBIX có dữ liệu Import, PBIP có thể cần Refresh từ DW.

Đợt Power BI đã dọn 23 preview và đợt bàn giao trước dọn 10 output thừa. Đợt Looker có cleanup manifest riêng; giữ ảnh/bằng chứng cuối, source và dữ liệu. Không coi mọi untracked/ignored là rác. Chỉ xóa tệp tạm đã xác minh, dùng đường dẫn tuyệt đối.

## Phạm vi commit được người dùng chốt ngày 18/11

| Nhóm | Nội dung | Tệp |
|---|---|---|
| 1 | feat(powerbi): optimize capital and outcomes report | PBI01.pbix và PBI01.md |
| 2 | feat(powerbi): optimize PMF and execution report | PBI02.pbix và PBI02.md |
| 3 | feat(powerbi): optimize runway and economics report | PBI03.pbix và PBI03.md |
| 4 | docs(looker): document industry and failure reasons report | LS01.md |
| 5 | docs(looker): document founder experience report | LS02.md |
| 6 | docs(looker): document team conflict report | LS03.md |
| 7 | test(looker): add snapshot grain and metric validation | Source/Reporting/validate_looker_source.py |
| 8 | docs(reporting): consolidate specifications and handoff | README.md, Document/BAO_BIEU.md, HANDOFF_REPORTING.md, LOOKER_STUDIO_PLAN.md, LOOKER_ACCEPTANCE.md, PROMPT_KIEM_TRA_6_BAO_BIEU.md; xóa 2 đặc tả cũ |

PBIX nằm trong Reports/PowerBI; các hồ sơ nằm trong Document/Reporting. Nhóm 8 gỡ `Document/3 Báo cáo trên Power BI.md` và `Document/3 Báo cáo trên Looker Studio (hoặc SSRS).md`, đã thay bằng đặc tả canonical. Các giới hạn model tại bản lưu mới được giữ rõ trong hồ sơ và commit body, không tuyên bố đã requery.

**Không commit:** Word/DOCX, PDF xuất Looker, ảnh QA, ZIP, .local, NgoaiRepo, bản tổng hợp đồ án đang sửa, Reports/.gitkeep và 7 deletion SSIS/SSAS có sẵn của đợt khác. Giữ nguyên chúng ở máy, không tự restore hoặc xóa.

Prompt kiểm tra độc lập sáu báo biểu: [PROMPT_KIEM_TRA_6_BAO_BIEU.md](PROMPT_KIEM_TRA_6_BAO_BIEU.md). Prompt phân biệt yêu cầu đồ án, quyết định người dùng và khuyến nghị; không tự sửa/lưu sản phẩm trong lúc audit.

Looker 18/11: control Funding source của LS01–03 dùng trường tính `Funding source label` (Bootstrapped/Angel/VC Seed/VC Series A+); notes LS01 thêm `Rivals = outcompeted`. Kiểm View lọc Bootstrapped 20,318/11,887/58.50%, Reset về All.
