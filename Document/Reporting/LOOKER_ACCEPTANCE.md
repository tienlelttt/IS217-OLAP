# Nghiệm thu ba báo cáo Looker Studio

Ngày17–18/11/2026. [LS01](LS01.md), [LS02](LS02.md), [LS03](LS03.md) chứa URL thật, cấu hình và số đối chứng. Đã sửa live và xuất PDF native; không chỉ kiểm offline.

| Nhóm kiểm | Kết quả |
|---|---|
| Nguồn | 76 kiểm offline/7phạmvi; SHA và ID không rỗng/trùng đạt |
| Native UI | 1.177 kiểm dữ liệu chụp từ UI so tham chiếu độc lập đạt |
| KPI/controls | All, ngành, funding, tổ hợp3controls, năm2008/2021 đạt |
| Rỗng1900 | N/F0; rate/meanNo data; đã gỡ filter và xóa cấu hình QA0charts |
| ParetoLS01 | Đủ8, count/sort đổi theo filter, cumulative cuối100% |
| StackedLS01 | Đủ ngành, bốn nhóm cố định; bảo toàn counts theo industry sau lọc |
| Pivot | LS02đủ9ô/LS03đủ25ô All; rate+N khớp ở mọi phạm vi; ô rỗng giữdash |
| Cấu hình | Cross-filterOFF3charts/report; chart/KPI cuối0cảnh báo dữ liệu |
| Lưu/mở lại | All48,000/31,587/65.81%; LS03means4.08/5.33 |
| Hình | Tiếng Anh/Arial; cam đào/vàng kem/hồng phấn; một trang; chart căn đều, notes phải |
| PDF | LS01/02/03mỗi bản1trang; render/kiểm hình, không cắt nhóm/notes |

Các con số checks có cả assertions cấu hình/độ đầy đủ bên cạnh giá trị số; không diễn giải thành1.177startup hay1.177truy vấn dịch vụ. PDF là snapshotAll; dữ liệu Google không tự refresh DW.

Bằng chứng/manifest/script: `.local/Reporting/Update_Looker_20261117`; nguồn tham chiếu `.local/Reporting/Handoff_20261117/looker_references.json`. Offline `ui_verified=false`, live manifest `ui_verified=true`; không dùng kết quả offline thay thửUI. Chưa kiểm mobile, quyền tài khoản khác hoặc DW mới nhất. Chương 4 Word đã chèn nhưng người dùng chọn kiểm dàn trang sau; không nằm trong kết quả nghiệm thu hình PDFLooker này.
