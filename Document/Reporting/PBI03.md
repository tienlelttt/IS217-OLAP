# PBI03 — Thất bại theo runway ban đầu và unit economics

Cập nhật 05/11/2026. **Đạt nghiệm thu chức năng:** đã lưu và mở lại [PBI03.pbix](../../Reports/PowerBI/PBI03.pbix), có model và dữ liệu Import. Nguồn, bảng đối chứng và ảnh minh chứng giữ cục bộ trong `.local/Reporting`; phần bàn giao Git gồm PBIX và tài liệu này.

## 1. Câu hỏi và cách đọc

**Trong cùng nhóm runway ban đầu, tỷ lệ thất bại có còn khác nhau theo unit economics không?**

| Thành phần | Nội dung | Mẫu số |
| --- | --- | --- |
| Cột theo runway | Ba nhóm <6, 6–12, >12 tháng | N của từng nhóm runway sau lọc |
| Cột theo unit economics | Năm dải [0,2), [2,4), [4,6), [6,8), [8,10] | N của từng dải điểm sau lọc |
| Heatmap runway × economics | 15 tổ hợp; mỗi ô hiện tỷ lệ và số failed/N | N của chính tổ hợp hàng/cột sau lọc |

Bốn KPI: số startup, tỷ lệ thất bại, runway trung vị (tháng), điểm economics trung bình (/10). Ba bộ lọc: ngành, nguồn tài trợ và **năm thành lập**. Màu tím của heatmap theo các khoảng tỷ lệ 0–20–40–60–80–100%, không tự đổi thang theo bộ lọc. Hai trục tỷ lệ cố định 0–100%.

Điều chỉnh theo góp ý ngày 05/11: giá trị KPI runway trung vị dùng cỡ **20 pt**, ghi chú chung dùng **18 pt**. Khung ghi chú cao 152 px, hiển thị đầy đủ nội dung không cần cuộn. Ảnh sau điều chỉnh: `.local/Reporting/PBI03/Validation/UI/font_sizes.png`.

Click một cột hay ô chỉ chọn điểm trong visual, không lọc mất nhóm tham chiếu ở visual khác hoặc đổi KPI. Các slicer lọc toàn trang. Ghi chú cuối trang áp dụng cho cả báo cáo, nêu công thức, biên nhóm và giới hạn diễn giải.

## 2. Nguồn và model

SQL Server `localhost`, database `StartupSurvival_DW`, chế độ Import, Windows Authentication. Dùng cùng SELECT 19 trường và JOIN sáu dimension đã công bố trong [PBI01](PBI01.md). Một dòng là một `startup_id`; không đếm founder hay vòng gọi vốn. DW ngày 05/11 được đối chiếu đầy đủ với snapshot `StartupReporting_DW_20261103.csv`: 48.000 ID duy nhất, 912.000 giá trị, không sai khác.

Model gồm hai bảng `Startup` và `Funding`; quan hệ nhiều–một từ Startup tới Funding, lọc một chiều từ Funding. Bốn calculated columns dùng để chia và sắp nhóm; tám measures. Giữ `runway_months` gốc, không tính lại từ vốn/burn và không dùng scatter vốn/burn/runway làm phân tích chính. Nguồn định nghĩa runway tại lúc thành lập; đây không phải số dư tiền mặt hay runway ở thời điểm hiện tại.

| Nhóm | Quy tắc | Thứ tự |
| --- | --- | ---: |
| <6 tháng | 0 ≤ runway <6 | 1 |
| 6–12 tháng | 6 ≤ runway ≤12 | 2 |
| >12 tháng | runway >12 | 3 |
| Unknown | runway NULL hoặc âm | 4 |
| 0–<2 … 8–10 | Các dải điểm; mốc 2/4/6/8 thuộc dải kế tiếp, 10 thuộc dải cuối | 1–5 |
| Unknown | economics NULL, <0 hoặc >10 | 6 |

Không điền NULL bằng 0. Ở dữ liệu hiện tại, hai trường này không khuyết và không có giá trị ngoài miền. Các ca NULL/ngoài miền vẫn được kiểm tra bằng bảng DAX tạm, không thêm startup giả vào DW.

## 3. Công thức

```dax
N = COALESCE(DISTINCTCOUNT(Startup[startup_id]), 0)
Failed count = COALESCE(SUM(Startup[failed]), 0)
Failure rate = DIVIDE([Failed count], [N])
Median runway months = MEDIAN(Startup[runway_months])
Mean economics score = AVERAGE(Startup[unit_economics_score])
Heat cell = IF([N] = 0, BLANK(), FORMAT([Failure rate], "0.0%") & " | " & FORMAT([Failed count], "0") & "/" & FORMAT([N], "0"))

Runway band = VAR x = Startup[runway_months] RETURN SWITCH(TRUE(), ISBLANK(x) || x < 0, "Unknown", x < 6, "<6 tháng", x <= 12, "6–12 tháng", ">12 tháng")
Economics band = VAR x = Startup[unit_economics_score] RETURN SWITCH(TRUE(), ISBLANK(x) || x < 0 || x > 10, "Unknown", x < 2, "0–<2", x < 4, "2–<4", x < 6, "4–<6", x < 8, "6–<8", "8–10")
```

Sắp hai cột nhãn theo cột thứ tự số tương ứng. Rate rỗng là BLANK; không dùng giá trị thay thế 0 trong DIVIDE. Trung vị và trung bình tính lại trên startup trong phạm vi lọc, không lấy trung bình của các trung vị/trung bình nhóm.

## 4. Số đối chứng và nhận xét

Mặc định: **48.000 startup, 31.587 failed, tỷ lệ 65,80625%, runway trung vị 18,8 tháng, economics trung bình 5,16446/10**.

| Runway | N | Failed | Tỷ lệ thất bại |
| --- | ---: | ---: | ---: |
| <6 tháng | 2.770 | 2.151 | 77,65% |
| 6–12 tháng | 7.781 | 5.684 | 73,05% |
| >12 tháng | 37.449 | 23.752 | 63,42% |

| Economics | N | Failed | Tỷ lệ thất bại |
| --- | ---: | ---: | ---: |
| 0–<2 | 3.752 | 2.846 | 75,85% |
| 2–<4 | 10.486 | 7.458 | 71,12% |
| 4–<6 | 16.242 | 10.877 | 66,97% |
| 6–<8 | 12.154 | 7.384 | 60,75% |
| 8–10 | 5.366 | 3.022 | 56,32% |

Ba nhận xét để dùng trong báo cáo/demo:

1. Không lọc ngành/funding/năm, nhóm runway <6 tháng có 2.151/2.770 failed (77,65%); >12 tháng có 23.752/37.449 (63,42%), chênh **14,23 điểm phần trăm** tính từ số chưa làm tròn. Cơ cấu startup giữa các nhóm có thể khác nhau; không kết luận kéo dài runway sẽ làm giảm thất bại.
2. Ngay trong nhóm runway >12 tháng, economics 0–<2 có 2.246/3.039 failed (73,91%), economics 8–10 có 2.145/4.046 (53,02%), chênh **20,89 điểm phần trăm**. Khác biệt theo economics vẫn hiện diện khi giữ cùng nhóm runway; runway dài không đồng nghĩa với an toàn.
3. 15 ô mặc định đều có dữ liệu, N nhỏ nhất 169. Khi lọc tech_saas + Bootstrapped + 2017, còn **211 startup, 136 failed (64,45%)**; ô runway <6/economics <2 rỗng, một số ô chỉ có N=2. Cần đọc kèm N và tránh diễn giải mạnh từ nhóm nhỏ.

Dữ liệu mô phỏng; đây là liên hệ mô tả trong mẫu, không phải quan hệ nhân quả, hiệu quả can thiệp hoặc khuyến nghị đầu tư. Chia dải làm mất chi tiết điểm liên tục. Không sử dụng `survived_5y` để khẳng định đã theo dõi đủ năm năm.

## 5. Demo và tái lập

Mở PBIX → All/All/All → đọc bốn KPI → so ba nhóm runway → so các dải economics → chọn cùng một hàng heatmap để đối chiếu → chọn tech_saas, Bootstrapped, 2017 → xác nhận N=211, failed rate=64,45% và ô rỗng → xóa ba slicer, trở về N=48.000. Slicer hỗ trợ nhiều lựa chọn; xóa lựa chọn trước khi kiểm tra riêng một năm.

Source chỉnh sửa cục bộ: `.local/Reporting/Workspace/Source/PowerBI/PBI03/PBI03.pbip`. File PBIX được tạo bằng Save As của Desktop. Import giữ dữ liệu để mở offline; Refresh cần SQL Server đúng cấu hình. Không mở nhiều bản PBI03 cùng lúc khi chạy exporter DAX.

Chạy từ thư mục repo:

```powershell
& .local/Reporting/Workspace/Source/Reporting/Check_PBI03_DW.ps1
& .local/Reporting/Workspace/Source/Reporting/Validate_PBI03_Model.ps1
python -B -X utf8 .local/Reporting/Workspace/Source/Reporting/audit_pbi03_source.py
& .local/Reporting/Workspace/Source/Reporting/Export_PBI03_Reference.ps1
& .local/Reporting/Workspace/Source/Reporting/Export_PBI03_DAX.ps1
python -B -X utf8 .local/Reporting/Workspace/Source/Reporting/validate_pbi03.py --require-dax
python -B -X utf8 .local/Reporting/Workspace/Source/Reporting/validate_pbi03_ui.py
```

Python tham chiếu dùng `statistics.median`/`fmean`; SQL dùng `PERCENTILE_CONT(0.5)`/`AVG`; DAX dùng `MEDIAN`/`AVERAGE`. Bảy trạng thái: mặc định, tech_saas, Bootstrapped, ba slicer kết hợp, 2008, 2021 và năm 1900 chỉ dùng QA. Công cụ UI đọc các capture đã chụp, không tự chạy lại thao tác hoặc chụp mới.

## 6. Hồ sơ kiểm chứng

| Kiểm tra | Kết quả ngày 05/11 |
| --- | --- |
| Grain và DW hiện tại | 48.000 ID duy nhất; 912.000 giá trị khớp snapshot |
| Python–SQL–DAX | 3.239 kiểm tra đạt; đủ bảy phạm vi và 22 ca biên |
| Source | 165 kiểm tra đạt, đúng tham chiếu và tương tác, không chồng container |
| UI | 398 kiểm tra đạt, không thiếu ca; đủ ba slicer, click ba visual, tooltip, reset, hai năm biên và phạm vi rỗng |
| Model metadata | Hai bảng, một quan hệ, bốn calculated columns, tám measures; TOM đọc được |
| PBIX | 1.146.586 byte; DataModel 1.131.275 byte; ZIP hợp lệ; 16 JSON report khớp source; đã mở lại bản hiện tại và chạy lại DAX trước commit |
| Heatmap | Hiện đủ 15 ô không cần cuộn; nhóm rỗng sau lọc giữ BLANK |

PBIX SHA-256: `73046e95d025717daa07eb328b40a23901023d4e26d3b1a3a88078c9e3bdd0c2`. Bản cuối mặc định All/All/All, không có page filter năm 1900. Bài tiếp theo là LS01; DOCX tổng hợp có ảnh được hoàn thiện cùng bộ sáu báo cáo theo kế hoạch chung.

Kết quả và ảnh: `.local/Reporting/PBI03/Validation/`. Ảnh `UI/default.png`, `tooltip_runway.png`, `industry_tech_saas.png`, `combined.png`, `year_2008.png`, `year_2021.png`, `empty_year_1900.png`, `reopened_pbix.png` được giữ làm bằng chứng; không phải tệp tạm. Các tệp `_AX.txt` lưu số đọc thực tế từ Desktop để đối chiếu tự động.

Các ảnh trên được chụp ở mốc nghiệm thu dữ liệu ban đầu; bố cục sau góp ý cỡ chữ xem `UI/font_sizes.png`, chụp từ PBIX đã mở lại. `reopened_pbix_AX.txt` đã cập nhật theo bản cuối.

- `dw_current_validation.json`: từng giá trị DW và grain khớp snapshot.
- `reference_validation.json`: SQL/Python/DAX, bảo toàn N/failed, trung vị/trung bình và 22 ca biên.
- `source_validation.json`: trường, công thức, nguồn SQL, quan hệ, bố cục và tương tác.
- `model_metadata_validation.json`: thư viện TOM của Desktop đọc được model, liên kết cột sắp thứ tự đúng.
- `ui_numeric_validation.json`: số hiển thị, slicer, click, reset, năm biên, ô rỗng, tooltip và mở lại PBIX.
- `pbix_validation.json`, `acceptance.json`: tính toàn vẹn PBIX, model Import và trạng thái nghiệm thu cuối.

Schema bản dựng: 19 tệp, 12 schema Microsoft, không lỗi. Desktop lưu visualContainer 2.14; URL schema công khai tương ứng trả HTTP 404 ngày 05/11. Vì vậy bản native cuối chưa được xác minh schema đầy đủ; kết quả mở file, DAX và UI được ghi riêng, không dùng chúng để tuyên bố schema đã đạt.
