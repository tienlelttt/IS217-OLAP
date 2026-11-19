# Phương án Looker Studio đã phản biện và triển khai

Cập nhật 18/11/2026. **LS01–03 đã triển khai live và nghiệm thu**, thay trạng thái chuẩn bị offline 17/11. Hồ sơ chính thức [LS01](LS01.md), [LS02](LS02.md), [LS03](LS03.md); chuyển giao ở [HANDOFF_REPORTING](HANDOFF_REPORTING.md).

## Quyết định sau phản biện

| Vấn đề | Quyết định đã áp dụng |
|---|---|
| Lặp PBI funding/PMF/runway | LS01 ngành/lý do, LS02 hai loại kinh nghiệm founder, LS03 conflict/completeness |
| Tám màu/88 nhãn stacked LS01 | Ba nhãn cố định+Other gộp 5 nhãn; Pareto đủ 8; màu theo giá trị, không Top 3 động |
| Mẫu số failed-only | Chỉ 2 chart reason LS01 có failed=1; mọi KPI/rate và LS02/03 giữ toàn outcome |
| COUNT_DISTINCT cảnh báo CSV Upload | COUNT sau kiểm grain 1:1; sửa cả source, chart-local và hidden sort; không đổi dữ liệu ép baseline |
| Segoe UI không có | Người dùng chọn Arial cho 3 Looker; PBIX giữ Segoe UI |
| Ba màu PBI đã dùng | Theo người dùng đổi LS01 cam đào, LS02 vàng kem, LS03 hồng phấn |
| Khoảng trắng/font nhỏ | Một trang 1280 × 1060 (từ 19/11, thêm ô KEY TAKEAWAY ở đáy); hai chart căn đều, khối dưới trái 860/notes phải 340; không full ngang |
| Pivot không có chuỗi DAX | Numeric Failure rate+N; 9 ô/25 ô; native resize đủ cột, không bỏ nhóm |
| Heatmap tương đối/copy refs | Năm khoảng rate cố định 0–100%; chỉ rate được tô; rebind 2 conditions và appearance sau copy |
| Profile/score | Mã 2=Prior successful exit; score biên 2/4/6/8/10; experience biên 5/10; Unknown ngoài miền/NULL |
| Rỗng và tương tác | Filter 1900 thử thật rồi gỡ; không coi bỏ chọn tất cả là rỗng; cross-filter OFF |
| Kết luận | Dữ liệu mô phỏng chỉ mô tả liên hệ, không nhân quả/đầu tư; không thêm burn/survived 5Y/gauge/pie |

Giữ DW/ETL/SSAS/MDX/Chương 1–3; không đổi ownership/sharing/dataset. Đã làm LS01→LS02→LS03. Named version trước sửa LS01 được giữ. Đợt dựng ban đầu chưa commit/push; ngày 18/11 người dùng đã yêu cầu công bố các phần quan trọng theo 8 nhóm trong HANDOFF_REPORTING.md, giữ Word/PDF ở máy.

## Nguồn và công thức hiện hành

Embedded source `Startup Survival_DW_20261103`, CSV Upload, snapshot một dòng mỗi startup_id, 48.000 ID không rỗng/duy nhất, 19 trường gốc. CSV SHA-256 `3e1eb02e137c2c64ca502a5eb6dc264605b2f2f3a3c4c78a23fa67231003fb0b`. Mỗi nguồn embedded giữ 36 trường gồm raw fields, Record Count và calculated fields dùng chung. Không upload nối thêm, đổi quyền/chủ sở hữu hay sửa DW. Snapshot không tự refresh theo DW.

| Metric | Công thức |
|---|---|
| N | COUNT(startup_id) |
| Failed count | SUM(failed) |
| Failure rate | SUM(failed) / COUNT(startup_id), Percent/Auto |
| Mean conflict | AVG(cofounder_conflict) |
| Mean team completeness | AVG(team_completeness) |

**Điều chỉnh sau thử native:** COUNT_DISTINCT tạo cảnh báo “bad reaggregation” với CSV Upload; đổi COUNT loại được cảnh báo, giữ mọi số. COUNT bằng COUNT_DISTINCT trong mọi tập con vì grain đã được kiểm. Validator phải chặn ID thiếu/trùng trước khi thay snapshot; không dùng COUNT nếu nguồn đổi grain. Không bình quân tỷ lệ nhóm con. Các means tính lại trên dòng startup sau lọc.

`founding_year`: Number, Default aggregation None. Ba controls Industry / Funding source / Founding year, sort dimension Ascending, metric N. Control Funding source dùng trường tính `Funding source label` (CASE WHEN funding_path = … → Bootstrapped / Angel / VC Seed / VC Series A+, ELSE Unknown), tên hiển thị Funding source; lọc theo nhãn tương đương lọc mã gốc. Không failed-only ở cấp trang. Cross-filtering OFF trên cả ba chart; dùng controls để Slice/Dice. N/F rỗng hiện 0, rate/mean hiện No data. Filter QA năm 1900 đã gỡ trước bàn giao.

## Phong cách đã chốt

Một trang 1280 × 1060, tiếng Anh, **Arial do người dùng chọn** vì Looker không có Segoe UI; PBIX giữ Segoe UI. Nền trắng, chữ đen, không shadow/bo góc. Title 32 px bold; chart title 18 px; control/axis/label/pivot/notes 16 px (bảng ngành LS01 dùng 14 px); KPI title 18 px/value 36 px. Trục rate 0–100%; hai chart LS02/03 cùng kích thước và vùng vẽ. Notes bên phải khối dưới. Classic charts, Modern charts OFF vì bản modern không render ổn định trong trình duyệt nghiệm thu. Không có drill-through Looker.

Link `?hl=en` mở UI tiếng Anh; chrome dịch vụ còn phụ thuộc locale người xem. Mọi chữ do báo cáo biên soạn là tiếng Anh. Link không tự cấp quyền editor; quyền chia sẻ giữ nguyên.

## Bảng màu và layout

| Report | Bar/line/category | Nền rate thấp đến cao |
|---|---|---|
| LS01 | Bar #E7AB8F; line #C98262; Cash #F2C6AC; Team #D99578; Other #F9E7DC | Category không phải thang rủi ro |
| LS02 | #E6CF82 | #FFFCF0;#FAF3D9;#F3E5B5;#E6CF82;#D9B95F |
| LS03 | #DCA4BC | #FCF5F8;#F5E5ED;#EBC7D7;#DCA4BC;#CB88A6 |

Khoảng [0,.2),[.2,.4),[.4,.6),[.6,.8),[.8,1]; thiếu trắng, N trắng. Custom color cần nhập hex rồi Tab để commit RGB. Tọa độ actual trong LS01–03.md. LS01 hai chart 600 × 430 tại y 220, khối dưới 860 × 270/notes 340 × 270 tại y 670. LS02/03 hai chart 600 × 380 tại y 220; pivot 860 × 320(LS02)/330(LS03), notes 340 × 320 tại y 620. Cả ba title/controls/KPI tại y 10/70/140; cặp chart x 30/650, khối dưới x 30/910. Đây là cấu hình đã lưu, không prototype.

## Tái lập và giới hạn

Chạy từ repo: `python -X utf8 Source/Reporting/validate_looker_source.py --csv .local/Reporting/Workspace/Data/Reporting/StartupReporting_DW_20261103.csv --output-dir .local/Reporting/Handoff_20261117`. Python stdlib, chỉ đọc CSV, không Google/DW. ID thiếu/trùng hay baseline khác trả lỗi; phải tìm nguyên nhân/version trước đổi công thức. Mọi tập con của grain 1:1 giữ COUNT=COUNT_DISTINCT.

Calculated dimensions: Founder profile CASE mã 0/1/2; Industry experience CASE 0≤x<5/5≤x<10/x≥10; hai score CASE 0≤x<2/2≤x<4/4≤x<6/6≤x<8/8≤x≤10; ELSE Unknown. Numeric order fields default aggregation None. LS02 sort MIN raw numeric ASC; LS03 displayed band ASC; LS01 industry sort common source rate DESC. Không AVG các phần trăm. Pareto Percent of total+RunningSUM, Ignore canvas filters OFF, phải đổi thứ tự theo count sau lọc.

## Nghiệm thu 17–18/11/2026

Đã chạy UI All, tech_saas, bootstrapped, tổ hợp ba controls, năm 2008, năm 2021 và filter tạm 1900; click chart giữ KPI; Reset/mở lại All. Cả ba chart và các KPI không còn cảnh báo dữ liệu trong Edit. Bộ đối chiếu native UI đạt **1.177 kiểm tra cho cả ba report**; validator nguồn đạt **76 kiểm tra offline/7 phạm vi**. Offline `ui_verified=false` giữ riêng với live manifest `ui_verified=true`.

| Ca | N | Failed | Rate hiển thị |
|---|---:|---:|---:|
| All | 48,000 | 31,587 | 65.81% |
| tech_saas | 7,709 | 5,139 | 66.66% |
| bootstrapped | 20,318 | 11,887 | 58.50% |
| tech_saas + bootstrapped + 2017 | 211 | 136 | 64.45% |
| 2008 | 3,332 | 2,165 | 64.98% |
| 2021 | 3,482 | 2,310 | 66.34% |
| 1900, đã gỡ | 0 | 0 | No data |

LS03 không có card Failed riêng; số đó thuộc đối chứng nguồn. Bằng chứng: `.local/Reporting/Update_Looker_20261117/UI`, các `<report>_<scope>.json`, AX, ảnh, ConfigAudit và Before/AfterFormula. Manifest `live_ui_validation.json` và script `verify_delivery.py` chỉ đọc bằng chứng, không tự truy cập dịch vụ. PDF xuất native mỗi report đúng một trang, đã render/kiểm hình. Không coi snapshot này là bằng chứng DW hiện tại đã refresh cùng phiên bản; chưa kiểm mobile vì đây là fixed canvas desktop.

Tài liệu Google: [calculated fields](https://docs.cloud.google.com/data-studio/about-calculated-fields), [running calculations](https://docs.cloud.google.com/data-studio/add-comparison-metrics-and-running-totals), [pivot](https://docs.cloud.google.com/data-studio/pivot-table-reference), [ratio aggregation](https://docs.cloud.google.com/data-studio/what-does-the-unable-to-aggregate-ratio-metrics-error-mean), [UI language](https://docs.cloud.google.com/data-studio/change-user-interface-language). COUNT/CSV Upload là chẩn đoán A/B trong phiên, không suy Google khẳng định mọi connector gặp lỗi đó. PDF là snapshot All, không thay tương tác; cần quyền editor Google riêng cho người nhận, chưa thay quyền trong đợt này.
