# PBI00 — Executive overview (cube)

Cập nhật **19/11/2026**: báo cáo mới, live connection tới Cube SSAS. [PBIX](../../Reports/PowerBI/PBI00.pbix) · [Phạm vi báo biểu](../BAO_BIEU.md) · [PBI01](PBI01.md) · [PBI02](PBI02.md) · [PBI03](PBI03.md).

Trang mở đầu (Plot) của mạch kể chuyện: bao nhiêu startup, thất bại bao nhiêu, ngành và giai đoạn thành lập nào khác nhau? Mọi con số lấy thẳng từ measure và hierarchy của Cube, không qua model Import, nên chứng minh báo biểu đọc được trực tiếp kho OLAP. PBI01–03 vẫn Import từ DW vì cần cột tính và dải (band) mà live connection không cho tạo.

## 1. Kết nối

| Mục | Giá trị |
|---|---|
| Kiểu | `analysisServicesDatabaseLive` (SSAS Multidimensional) |
| Server / Database / Cube | `localhost` / `StartupSurvival_SSAS` / `Startup Cube` |
| Mở file | Cần instance SSAS cục bộ đang chạy và cube đã process; không cần SQL Server hay refresh |

Máy khác phải đổi server trong **Transform data → Data source settings** sang instance SSAS của máy đó. Live connection không lưu dữ liệu trong PBIX (file ~18 KB).

## 2. Nội dung và giao diện

Một trang tiếng Anh **Executive overview (cube)**, canvas **1280 × 924**, Segoe UI, chữ đen, cột màu `#6C8EAD`.

| Object | Gán trường (Cube) |
|---|---|
| 4 cards | `Fact Startup Count`; `Failed`; `Failure Rate %`; `Total Raised Usd` |
| SectorChart | X `Dim_Industry.Industry Breakdown` level `Analysis Sector`; Y `Failure Rate %`; trục 0–100% |
| CohortChart | X hierarchy `Dim_Time.Founding Cohorts`: `Founding Period` → `Founding Year`; Y `Fact Startup Count` |
| OutcomeDonut | Legend `Dim_Outcome.Outcome Breakdown` level `Outcome Status`; Values `Fact Startup Count`; nhãn Category, percent of total |
| ReadingNote | Nguồn Cube, công thức Failure Rate %, các hierarchy, hướng dẫn drill, số đối chiếu, giới hạn dữ liệu mô phỏng |
| Takeaway | KEY TAKEAWAY / NEXT CHECK |

`Failure Rate %` là calculated measure của Cube (`Failed / Fact Startup Count`, format Percent). Hai measure đếm và vốn không có format string trong Cube; các card và nhãn cột đặt Display units **None** để không phụ thuộc ngôn ngữ của Desktop (đơn vị tự động in "nghìn"/"tỷ" trên máy tiếng Việt). Vì vậy card vốn hiện số đầy đủ 77163873000; Reading notes ghi 77.16 billion.

Ô tóm tắt:

- KEY TAKEAWAY: Of 48,000 startups, 31,587 failed (65.81%). Commerce & Platforms has the highest sector failure rate (68.79%) and Physical Industries & Services the lowest (63.20%).
- NEXT CHECK: Open the diagnostic reports (capital, PMF, runway, founders, team) to see which factors go with these failures.

## 3. Drill-down và tương tác

CohortChart lưu ở mức **Founding Period**. Nhấp phải một cột → **Drill down** (hoặc bật Drill mode rồi nhấp cột) để xem từng năm trong giai đoạn; **Drill up** quay lại. `drillFilterOtherVisuals` bật nên các card, SectorChart và donut lọc theo giai đoạn đang drill.

## 4. Số kiểm (MDX chỉ đọc và UI Desktop, 19/11/2026)

| Phạm vi | Startups | Failed | Failure rate | Vốn (USD) |
|---|---:|---:|---:|---:|
| All | 48,000 | 31,587 | 65.81% | 77,163,873,000 |
| 2008–2012 | 16,965 | 11,158 | 65.77% | 27,161,282,000 |
| 2013–2017 | 17,351 | 11,451 | 66.00% | 27,702,935,000 |
| 2018–2021 | 13,684 | 8,978 | 65.61% | 22,299,656,000 |

Sector: Technology & Life Sciences 66.17%, Commerce & Platforms 68.79%, Physical Industries & Services 63.20%. Outcome Status: Failed 65.81%, Survived 34.19%. Drill down 2013–2017 trong Desktop cho card 17351 / 11451 / 66.00 %, đúng dòng 2013–2017 của MDX; Drill up trả về 48000 / 31587 / 65.81 %. Tổng khớp PBI01–03 (Import từ DW): 48,000 / 31,587 / 65.81%.

## 5. Bố cục

| Object | X | Y | Width | Height |
|---|---:|---:|---:|---:|
| Title | 32 | 8 | 1216 | 48 |
| KPI 0–3 | 32 / 342 / 652 / 962 | 64 | 286 | 96 |
| SectorChart | 32 | 176 | 596 | 336 |
| CohortChart | 652 | 176 | 596 | 336 |
| OutcomeDonut | 32 | 528 | 596 | 300 |
| ReadingNote | 652 | 528 | 596 | 300 |
| Takeaway | 32 | 844 | 1216 | 64 |

## 6. Tái lập

Source PBIP: `.local/Reporting/Fix_20261119/PBI00/PBI00.pbip`; trang được sinh bằng `build_pbi00.py` cùng thư mục (mượn style card/text/cột của PBI01–02), chỉ chạy khi Desktop đã đóng. PBIX lưu bằng Save As native của Desktop. SHA-256 `c8896f9015b80ea790f58cdd7a828be407099538c9818661885753d76046ddcf`. Kiểm số bằng `check_cube_meta.ps1` (ADOMD, chỉ đọc).

Giới hạn: dữ liệu mô phỏng, chỉ mô tả liên hệ; không suy nhân quả. Cube không có median và không có dải điểm, nên các phân tích đó nằm ở PBI01–03. Dấu thập phân/nghìn theo ngôn ngữ của Desktop (xem `../BAO_BIEU.md`, mục 7).
