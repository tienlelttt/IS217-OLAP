# PBI02 — PMF và hành vi thực thi

**Câu hỏi:** Failed rate khác nhau thế nào khi xét PMF, premature scaling và customer validation?

**Trạng thái 05/11/2026: đạt nghiệm thu chức năng.** Đã lưu và mở lại [PBI02.pbix](../../Reports/PowerBI/PBI02.pbix) bằng Power BI Desktop, có model Import 48.000 startup. Đối chiếu SQL/Python/DAX đạt 1.652 kiểm tra; giao diện đạt 244 kiểm tra số hiển thị, đủ lọc đơn/kết hợp, click, reset, tooltip, phạm vi rỗng và mở lại PBIX. Source cuối đạt 170 kiểm tra tham chiếu/cấu hình và TOM đọc được metadata TMDL. Bố cục đã đổi sang xanh lá theo yêu cầu, căn chung đường đáy hai biểu đồ và nới biểu đồ nhóm. Schema visual 2.14 công khai trả HTTP 404; giới hạn này được ghi riêng, không coi là kiểm tra schema đã đạt trên bản native cuối.

## 1. Phạm vi phân tích

Người xem là nhóm đồ án và giảng viên. Báo cáo nhận diện những nhóm cần tìm hiểu thêm trong dữ liệu mô phỏng; không ước lượng hiệu quả can thiệp.

| Thành phần | Trường và công thức | Vai trò |
| --- | --- | --- |
| Cột failed rate theo PMF | Năm dải PMF; Y = Failure rate; tooltip N, Failed count | So sánh kết quả tổng gộp theo mức PMF |
| Cột nhóm PMF × scaling | Cùng năm dải; hai series Không scaling / Có scaling | Kiểm tra chênh lệch scaling trong cùng PMF |
| Heatmap validation × scaling | Hai trạng thái validation × hai trạng thái scaling; mỗi ô hiện rate và failed/N | So sánh validation trong cùng scaling |
| KPI | N; Failure rate; Validation rate; Scaling rate | Nêu quy mô và cơ cấu của phạm vi đang lọc |
| Slicer | Ngành; nguồn tài trợ; năm thành lập | Áp dụng đồng thời lên các visual và KPI |

Ba visual phân tích đặt NoFilter với các visual khác và KPI. Click một cột không làm mất các nhóm so sánh; slicer là cách lọc phạm vi phân tích. Không có slicer failed/outcome toàn trang. Trục tỷ lệ và thang màu heatmap cố định 0–100%; số failed/N luôn truy được trong tooltip hoặc ô heatmap. Biểu đồ PMF dùng xanh đậm; hai series scaling dùng xanh đậm/nhạt nhất quán. Màu heatmap đậm dần biểu thị tỷ lệ failed cao hơn, không mang ý nghĩa đánh giá tốt/xấu. Hai biểu đồ cùng hàng được căn tiêu đề, vạch 100% và đường đáy; phần chú giải dưới biểu đồ nhóm có khoảng riêng. Heatmap và ghi chú bắt đầu cùng hàng bên dưới.

Phần **Ghi chú chung** trên trang nêu rõ phạm vi từng ý: công thức failed/N áp dụng riêng cho từng cột của hai biểu đồ; heatmap tính failed/N riêng cho từng ô validation × scaling; năm dải PMF áp dụng cho hai biểu đồ cột; giới hạn dữ liệu mô phỏng và không suy ra nhân quả áp dụng cho toàn báo cáo. N là tổng startup trong nhóm tương ứng sau bộ lọc. Ghi chú này không thuộc riêng biểu đồ nằm phía trên nó.

## 2. Nguồn, grain và model

SQL Server `localhost`, database `StartupSurvival_DW`, chế độ **Import**, dùng cùng SELECT 19 trường đã lưu trong hồ sơ [PBI01](PBI01.md). Truy vấn chỉ đọc JOIN fact với sáu dimension. Grain là **một dòng/startup_id**, không phải một founder hay một vòng gọi vốn.

Ngày 05/11 đã đối chiếu DW hiện tại với snapshot 03/11: 48.000 dòng, 48.000 ID duy nhất, 19 trường/dòng; 912.000 giá trị khớp. Giữ snapshot hiện có vì nội dung không đổi. Các trường chính PBI02: `product_market_fit_score`, `premature_scaling`, `did_customer_validation`, `failed`; các trường lọc là `industry`, `funding_path`, `founding_year`.

Model gồm Startup và Funding. Quan hệ active: `Funding[funding_path]` (1) → (*) `Startup[funding_path]`, hướng Single. Funding label có thứ tự Bootstrapped, Angel, VC Seed, VC Series A+. Dải PMF và hai nhãn hành vi là calculated columns của Startup, không làm thay đổi dữ liệu nguồn.

| Dải PMF | Điều kiện | Thứ tự |
| --- | --- | ---: |
| 0–<2 | 0 ≤ x < 2 | 1 |
| 2–<4 | 2 ≤ x < 4 | 2 |
| 4–<6 | 4 ≤ x < 6 | 3 |
| 6–<8 | 6 ≤ x < 8 | 4 |
| 8–10 | 8 ≤ x ≤ 10 | 5 |
| Unknown | NULL hoặc ngoài [0,10] | 6 |

Các cờ 0/1 được đổi thành Không/Có scaling và Không/Có validation. NULL/ngoài miền giữ Unknown; không tự coi là 0. Nguồn hiện tại không có nhóm Unknown trong các trường này. Các khoảng PMF dùng mô tả phân bố, không phải ngưỡng chất lượng đã kiểm định.

## 3. Công thức và mẫu số

```dax
N = COALESCE(DISTINCTCOUNT(Startup[startup_id]), 0)
Failed count = COALESCE(SUM(Startup[failed]), 0)
Failure rate = DIVIDE([Failed count], [N])
Validation rate = DIVIDE(SUM(Startup[did_customer_validation]), [N])
Scaling rate = DIVIDE(SUM(Startup[premature_scaling]), [N])
Heat cell = IF([N] = 0, BLANK(), FORMAT([Failure rate], "0.0%") & " | " & FORMAT([Failed count], "0") & "/" & FORMAT([N], "0"))
```

Failure rate tính tổng failed chia N của đúng nhóm sau lọc. Hai tỷ lệ hành vi dùng N của phạm vi hiện tại; nguồn phải vượt kiểm tra cờ 0/1 trước refresh. Không lấy trung bình đơn giản các tỷ lệ nhóm con. Mẫu số 0 trả BLANK, N/Failed count trả 0; không gán 0% cho nhóm rỗng. KPI và cột PMF hiện hai số lẻ; biểu đồ nhóm và heatmap một số lẻ để nhãn không chạm nhau. Số liệu tính không làm tròn trước.

## 4. Số đối chứng

### KPI theo trạng thái lọc

| Bộ lọc | N | Failed | Failure rate | Validation rate | Scaling rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| Tất cả | 48.000 | 31.587 | 65,80625% | 42,83125% | 49,81250% |
| tech_saas | 7.709 | 5.139 | 66,66234% | 42,70333% | 49,95460% |
| tech_saas + Bootstrapped + 2017 | 211 | 136 | 64,45498% | 36,49289% | 47,86730% |
| Năm 1900, chỉ dùng kiểm thử | 0 | 0 | BLANK | BLANK | BLANK |

### PMF — tất cả ngành/funding/năm

| PMF | N | Failed | Failure rate |
| --- | ---: | ---: | ---: |
| 0–<2 | 6.025 | 4.858 | 80,63% |
| 2–<4 | 12.701 | 9.217 | 72,57% |
| 4–<6 | 15.795 | 10.320 | 65,34% |
| 6–<8 | 10.039 | 5.587 | 55,65% |
| 8–10 | 3.440 | 1.605 | 46,66% |

### Validation × scaling — tất cả ngành/funding/năm

| Validation | Scaling | N | Failed | Failure rate |
| --- | --- | ---: | ---: | ---: |
| Không | Không | 13.788 | 9.256 | 67,13% |
| Không | Có | 13.653 | 9.665 | 70,79% |
| Có | Không | 10.302 | 6.157 | 59,77% |
| Có | Có | 10.257 | 6.509 | 63,46% |

Bảng đối chứng cục bộ giữ thêm toàn bộ 10 nhóm PMF × scaling cho từng trạng thái, gồm N, failed và ba tỷ lệ; không chỉ giữ các nhóm cực trị.

## 5. Nhận xét có số liệu

1. **PMF đi kèm khác biệt trong tỷ lệ failed tổng gộp.** Không lọc ngành/funding/năm, PMF 0–<2 có 4.858/6.025 failed (80,63%); PMF 8–10 có 1.605/3.440 (46,66%), chênh 33,97 điểm phần trăm. Các nhóm khác nhau cả về cơ cấu; chưa suy ra tác động nhân quả của PMF.
2. **Khác biệt scaling không đồng nhất ở mọi dải PMF.** Cùng trạng thái không lọc, PMF 0–<2 có 80,89% ở nhóm không scaling (2.417/2.988) và 80,38% ở nhóm scaling (2.441/3.037). Ở PMF 8–10, các tỷ lệ là 44,04% (739/1.678) và 49,15% (866/1.762), chênh 5,11 điểm phần trăm. Không kết luận scaling luôn có cùng liên hệ ở mọi mức PMF.
3. **Validation còn đi kèm chênh lệch khi giữ cùng scaling.** Không lọc ngành/funding/năm, trong nhóm không scaling: không validation có 9.256/13.788 failed (67,13%), có validation là 6.157/10.302 (59,77%), chênh 7,37 điểm phần trăm tính từ số chưa làm tròn. Đây là liên hệ mô tả trong mẫu, không phải hiệu quả can thiệp.

Dữ liệu mô phỏng, nhãn cờ theo dictionary nguồn. Chia dải làm mất chi tiết điểm liên tục; nhóm nhỏ sau lọc cần đọc kèm N. Không dùng `survived_5y` để khẳng định startup đã được quan sát đủ năm năm. Năm trên slicer là năm thành lập.

## 6. Dựng lại và demo

Bản demo đã hoàn tất: [Reports/PowerBI/PBI02.pbix](../../Reports/PowerBI/PBI02.pbix). Source native cục bộ: `.local/Reporting/Workspace/Source/PowerBI/PBI02/PBI02.pbip`, model hiện lưu theo TMDL sau khi Desktop chuyển đổi từ TMSL. Mở bằng Desktop; model Import có dữ liệu đã lưu. Khi cần dữ liệu mới, Refresh từ DW bằng Windows Authentication đã có; nếu máy khác, thay server theo môi trường. Sau khi nạp thành công, kiểm tra các số ở mục 4. PBIX được tạo qua Save As của Desktop, không đổi tên PBIP thành PBIX.

Kịch bản demo: All/All/All → đọc bốn KPI và năm dải PMF → đối chiếu hai cột scaling trong cùng dải → đọc failed/N trong heatmap → chọn tech_saas → thêm Bootstrapped và 2017 → kiểm tra N=211, failure rate=64,45% → xóa slicer và xác nhận trở về 48.000. Click các visual phải giữ KPI và nhóm tham chiếu. Thử trường hợp rỗng bằng page filter founding_year=1900, rồi gỡ page filter trước khi bàn giao.

## 7. Kết quả kiểm tra

| Hạng mục | Kỳ vọng | Thực tế ngày 05/11 | Kết quả | Bằng chứng cục bộ |
| --- | --- | --- | --- | --- |
| Nguồn DW hiện tại | Grain/từng giá trị khớp snapshot | 48.000 ID, 912.000 giá trị khớp | Đạt | PBI01/Validation/dw_current_validation.json |
| Bảng đối chứng | SQL và Python khớp mọi nhóm/KPI; tổng nhóm bảo toàn N/failed; tỷ lệ đúng mẫu số | 309 đối chiếu + 664 kiểm tra tính hợp lệ = 973 đạt; 4 trạng thái | Đạt | PBI02/Validation/reference_validation.json |
| Tham chiếu và cấu hình source | Trường tồn tại, đúng nguồn SQL, click giữ nhóm; tọa độ trong canvas và không chồng container | 170 kiểm tra source cuối đạt; các tham chiếu Q&A Desktop sinh lại đều trỏ trường còn tồn tại | Đạt | source_validation.json |
| Model metadata | Thư viện TOM của Desktop đọc được TMDL và liên kết cột sắp thứ tự | Hai bảng, một quan hệ, 6 calculated columns, 8 measures | Đạt ở metadata | model_metadata_validation.json; model_metadata.json |
| Biên PMF và cờ hành vi | NULL/ngoài miền giữ Unknown; các mốc PMF đúng | Đã chạy 13 ca PMF và 5 ca cờ trong engine DAX; đúng nhãn và thứ tự | Đạt ở Python/DAX | DAX/boundary_pmf.csv; DAX/boundary_flags.csv |
| Schema source | Cấu trúc JSON hợp lệ | Bản dựng trước native save: 19 tệp, 12 schema, 0 lỗi. Bản cuối do Desktop lưu visual 2.14: URL schema Microsoft trả 404 | Bản dựng đạt; bản native cuối chưa kiểm tra schema đầy đủ | pbir_schema_validation.json; schema_current_availability.json |
| Nạp model và DAX đang chạy | Hai bảng Ready; mọi nhóm/KPI khớp đối chứng | Refresh qua TOM API gốc; 1.652 kiểm tra tổng hợp SQL/Python/DAX đạt, gồm bốn phạm vi lọc và 18 ca biên | Đạt ở runtime | model_refresh.json; DAX/manifest.json; reference_validation.json |
| Visual, slicer, click, reset, tooltip | Khớp số, giữ mẫu số, đọc rõ | 244 kiểm tra UI đạt, không thiếu ca; ảnh cuối xác minh xanh lá, nhãn và các đường trục đã căn | Đạt | ui_numeric_validation.json; UI/*.txt; ảnh ở mục 8 |
| Không dữ liệu | Rate BLANK, N=0; không hiển thị 0% | Year=1900: UI N=0, ba tỷ lệ BLANK, hai biểu đồ không có cột và heatmap không có ô dữ liệu. Sau thử đã gỡ page filter | Đạt ở dữ liệu và UI | UI/empty_year_1900_AX.txt; 05_KhongDuLieu.jpg |
| PBIX và mở lại | File thật có model Import, mở được | 1.143.416 byte; DataModel 1.127.894 byte; ZIP không lỗi; 16 JSON báo cáo khớp source; đã đóng/mở lại và chạy lại DAX | Đạt | pbix_validation.json; UI/reopened_pbix_AX.txt; 06_MoLaiPBIX.jpg |

Công cụ tái lập giữ ở `.local/Reporting/Workspace/Source/Reporting/`: `build_pbi02.py`, `style_pbi02.py`, `PBI02_Reference.sql`, `Export_PBI02_Reference.ps1`, `Export_PBI02_DAX.ps1`, `validate_pbi02.py`, `validate_pbi02_ui.py`, `validate_pbir.py`, `audit_pbi02_source.py`, `Validate_PBI02_Model.ps1`, `Refresh_PBI02_Model.ps1`. Đối chứng và kết quả ở `.local/Reporting/PBI02/Validation`. `style_pbi02.py` chỉ chạy khi dự án đã đóng; mặc định gỡ page filter kiểm thử, cờ `--empty-test` chỉ dùng trong QA. Không để bộ lọc thử trong PBIX bàn giao. PBI02 đã đạt chức năng để tiếp tục PBI03.


<details>
<summary><strong>DAX phân nhóm đang dùng trong model</strong></summary>

Tạo từng calculated column riêng. Sắp PMF band theo PMF order, Scaling label theo Scaling order, Validation label theo Validation order.

```dax
PMF band = VAR x = Startup[product_market_fit_score] RETURN SWITCH(TRUE(), ISBLANK(x) || x < 0 || x > 10, "Unknown", x < 2, "0–<2", x < 4, "2–<4", x < 6, "4–<6", x < 8, "6–<8", "8–10")

PMF order = VAR x = Startup[product_market_fit_score] RETURN SWITCH(TRUE(), ISBLANK(x) || x < 0 || x > 10, 6, x < 2, 1, x < 4, 2, x < 6, 3, x < 8, 4, 5)

Scaling label = IF(ISBLANK(Startup[premature_scaling]), "Unknown", SWITCH(Startup[premature_scaling], 0, "Không scaling", 1, "Có scaling", "Unknown"))

Scaling order = IF(ISBLANK(Startup[premature_scaling]), 3, SWITCH(Startup[premature_scaling], 0, 1, 1, 2, 3))

Validation label = IF(ISBLANK(Startup[did_customer_validation]), "Unknown", SWITCH(Startup[did_customer_validation], 0, "Không validation", 1, "Có validation", "Unknown"))

Validation order = IF(ISBLANK(Startup[did_customer_validation]), 3, SWITCH(Startup[did_customer_validation], 0, 1, 1, 2, 3))
```

</details>

## 8. Kiểm tra lại và ảnh minh họa

Các lệnh dưới đây chạy từ thư mục repo. Với source TMDL, chạy trình đọc metadata trước source audit và exporter DAX để có metadata JSON mới nhất:

```powershell
& .local/Reporting/Workspace/Source/Reporting/Validate_PBI02_Model.ps1
python -B .local/Reporting/Workspace/Source/Reporting/audit_pbi02_source.py
```

Mở đúng PBI02.pbix trong Desktop, tránh mở đồng thời nhiều bản PBI02, rồi đối chiếu DAX và bằng chứng UI:

```powershell
& .local/Reporting/Workspace/Source/Reporting/Export_PBI02_DAX.ps1
python -B .local/Reporting/Workspace/Source/Reporting/validate_pbi02.py --require-dax
python -B .local/Reporting/Workspace/Source/Reporting/validate_pbi02_ui.py --require-all
```

Exporter chỉ đọc model đang chạy, dùng bảng DAX tạm để thử biên; không chèn startup giả vào DW/model. Cờ `--require-dax` trả lỗi nếu thiếu kết quả DAX hoặc chưa chạy hai bộ ca biên. Chế độ offline mặc định vẫn bắt buộc đủ bốn bộ đối chứng Python và SQL; thiếu tệp không được coi là kiểm tra đạt.

Trình kiểm tra UI đọc các capture đã chụp thực tế; chạy lệnh không tự thao tác lại slicer hoặc chụp ảnh mới. Khi thay đổi công thức, trường hoặc tương tác, phải thực hiện lại các ca ở mục 4 và 6 rồi thay capture tương ứng.

Ảnh ở `.local/Reporting/Workspace/Images/Reporting/PBI02/`:

- `01_MacDinh.jpg`, `06_MoLaiPBIX.jpg`: bố cục xanh lá cuối, đủ 48.000 startup; bản 06 chụp từ PBIX đã mở lại.
- `02_Tooltip_PMF.jpg`: tooltip nhóm PMF 0–<2, N=6.025 và failed=4.858.
- `03_Loc_TechSaaS.jpg`, `04_Loc_KetHop.jpg`: bằng chứng lọc ngành và ba slicer kết hợp; chụp trước lần chỉnh màu cuối. Cấu hình dữ liệu/tương tác giữ nguyên, bố cục và màu cuối xem ảnh 01/06.
- `07_GhiChuChung.jpg`: ghi chú cuối đã ghi rõ phạm vi hai biểu đồ cột, heatmap, dải PMF và toàn báo cáo; giữ bố cục biểu đồ nhóm bên trái theo điều chỉnh của người dùng.
- `05_KhongDuLieu.jpg`: page filter năm 1900, N=0 và tỷ lệ BLANK.

PBIX SHA-256 lúc bàn giao: `a547d451a5c8149bc945155c149e433bcc3e2334c5d43c350bb1cc6d5bc47638`. Các capture cũ còn phục vụ đối chiếu số liệu được giữ làm bằng chứng; không phải tệp tạm.
