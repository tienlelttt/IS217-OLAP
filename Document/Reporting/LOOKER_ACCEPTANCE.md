# Nghiệm thu ba báo cáo Looker Studio

Ngày 17–18/11/2026. [LS01](LS01.md), [LS02](LS02.md), [LS03](LS03.md) chứa URL thật, cấu hình và số đối chứng. Đã sửa live và xuất PDF native; không chỉ kiểm offline.

| Nhóm kiểm | Kết quả |
|---|---|
| Nguồn | 76 kiểm offline/7 phạm vi; SHA và ID không rỗng/trùng đạt |
| Native UI | 1.177 kiểm dữ liệu chụp từ UI so tham chiếu độc lập đạt |
| KPI/controls | All, ngành, funding, tổ hợp 3 controls, năm 2008/2021 đạt |
| Rỗng 1900 | N/F 0; rate/meanNo data; đã gỡ filter và xóa cấu hình QA 0 charts |
| Pareto LS01 | Đủ 8, count/sort đổi theo filter, cumulative cuối 100% |
| Stacked LS01 | Đủ ngành, bốn nhóm cố định; bảo toàn counts theo industry sau lọc |
| Pivot | LS02 đủ 9 ô/LS03 đủ 25 ô All; rate+N khớp ở mọi phạm vi; ô rỗng giữdash |
| Cấu hình | Cross-filter OFF 3 charts/report; chart/KPI cuối 0 cảnh báo dữ liệu |
| Lưu/mở lại | All 48,000/31,587/65.81%; LS03 means 4.08/5.33 |
| Hình | Tiếng Anh/Arial; cam đào/vàng kem/hồng phấn; một trang; chart căn đều, notes phải |
| PDF | LS01/02/03 mỗi bản 1 trang; render/kiểm hình, không cắt nhóm/notes |

Các con số checks có cả assertions cấu hình/độ đầy đủ bên cạnh giá trị số; không diễn giải thành 1.177 startup hay 1.177 truy vấn dịch vụ. PDF là snapshot All; dữ liệu Google không tự refresh DW.

Bằng chứng/manifest/script: `.local/Reporting/Update_Looker_20261117`; nguồn tham chiếu `.local/Reporting/Handoff_20261117/looker_references.json`. Offline `ui_verified=false`, live manifest `ui_verified=true`; không dùng kết quả offline thay thử UI. Chưa kiểm mobile, quyền tài khoản khác hoặc DW mới nhất. Chương 4 Word đã chèn nhưng người dùng chọn kiểm dàn trang sau; không nằm trong kết quả nghiệm thu hình PDF Looker này.
