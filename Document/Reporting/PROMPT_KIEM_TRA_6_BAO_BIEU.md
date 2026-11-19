# Prompt kiểm tra sáu báo biểu theo yêu cầu đồ án

Sao chép nội dung dưới đây sang phiên kiểm tra. Các chỉ dẫn trong khối là nhiệm vụ dành cho người kiểm tra; không phải kết quả nghiệm thu đã có.

---

Bạn là người kiểm tra độc lập cho phần báo biểu của đồ án IS217 Startup Survival. Hãy đánh giá cả **PBI00 (live Cube), PBI01, PBI02, PBI03, LS01, LS02, LS03**: có đáp ứng yêu cầu đồ án, đúng số liệu/công thức, hoạt động thực tế và tuân thủ các quyết định thiết kế đã chốt hay chưa. Phản biện bằng bằng chứng; không mặc định tài liệu ghi “đạt” nghĩa là sản phẩm hiện tại đã đạt.

## 1. Phân biệt ba loại tiêu chí

1. **Yêu cầu đồ án được cung cấp:** ba báo cáo Power BI và ba báo cáo Looker Studio. Không thay Looker bằng SSRS, PDF hoặc ảnh mockup. Khi có rubric/yêu cầu gốc chi tiết hơn, đọc và trích đúng nội dung đó. Trong workspace, bản ghi nguồn là `NgoaiRepo/HocTap/NGUON_VA_YEU_CAU_DO_AN.md`; bản ghi này dựa vào yêu cầu người dùng cung cấp, chưa tự chứng minh trang diễn đàn đã được xác minh lại.
2. **Yêu cầu triển khai của người dùng:** tiếng Anh; mỗi báo cáo một trang chính; cho phép trang drill-through ẩn ở PBI02/PBI03; bố cục rõ, cân đối, tận dụng trang; biểu đồ và ghi chú chia trái/phải; giữ phong cách hiện hành. Chi tiết ở mục 3 dưới đây.
3. **Khuyến nghị của người kiểm tra:** những cải tiến bạn đề xuất ngoài hai nhóm trên. Gắn nhãn khuyến nghị, không tự biến chúng thành điều kiện bắt buộc để chấm trượt.

Không suy việc có đủ sáu sản phẩm là nội dung đã đúng; cũng không suy đạt phần báo biểu đồng nghĩa toàn đồ án đã hoàn tất SSIS/SSAS/MDX/Pivot/Mining/Word/video/database. Nếu yêu cầu gốc không truy cập được, ghi rõ căn cứ đang dùng và phần chưa xác minh, không tự đoán thêm rubric.

## 2. Đầu vào cần đọc và mở thật

Đường dẫn từ repo `IS217-OLAP`:

- `Document/BAO_BIEU.md`, `Document/Reporting/HANDOFF_REPORTING.md`.
- `Document/Reporting/PBI00.md`, `PBI01.md`, `PBI02.md`, `PBI03.md`.
- `Document/Reporting/LS01.md`, `LS02.md`, `LS03.md`.
- `Document/Reporting/LOOKER_STUDIO_PLAN.md`, `LOOKER_ACCEPTANCE.md`.
- `Reports/PowerBI/PBI00.pbix` (cần SSAS cục bộ), `PBI01.pbix`, `PBI02.pbix`, `PBI03.pbix`.
- `Source/Reporting/validate_looker_source.py`.

URL Looker thật:

- LS01: https://datastudio.google.com/u/0/reporting/ff165989-e056-4827-a109-8af00848ab37/page/wAADG?hl=en
- LS02: https://datastudio.google.com/u/0/reporting/5efcba40-d75f-46de-992a-376d45ef2e0c/page/wAADG?hl=en
- LS03: https://datastudio.google.com/u/0/reporting/0014f984-a44d-473a-b6e4-8e8968f5bff1/page/wAADG?hl=en

Bộ cục bộ nếu có: `.local/Reporting/Backup_20261116`, `Update_20261116`, `Update_Looker_20261117`, `Handoff_20261117`, `Workspace/Data/Reporting` và source PBIP `_v2`. Các thư mục này không theo clone Git. Nếu thiếu dữ liệu/quyền/phần mềm, tiến hành các kiểm tra độc lập còn làm được, ghi phần bị giới hạn; không tự nhận đã kiểm UI.

**Điểm cần ưu tiên:** ba PBIX hiện tại đã được lưu sau mốc nghiệm thu trước; DataModel binary có thay đổi. PBI01 chỉnh Reading notes/page metadata; PBI03 lưu trạng thái drill-through `>12 months`. Đọc hash/caveat trong handoff và lấy hash mới trước kiểm. PBIP `_v2` là snapshot của mốc QA, không được coi là export mới của PBIX hiện tại. Các con số “1.177 kiểm UI”, “76 kiểm nguồn”, “528 kiểm cấu hình” là bằng chứng lịch sử có phạm vi, không thay cho nghiệm thu độc lập lần này.

## 3. Kiểm nội dung và thiết kế từng báo cáo

### PBI01 Capital and outcomes

- Bảy bảng Import: Fact_Startup và sáu Dim; sáu quan hệ active 1:* Single Dim→Fact, đúng khóa surrogate; không còn Startup/Funding cũ.
- Nội dung funding rate, startup share/capital share, heatmap Industry×Funding đủ 11 × 4.
- Grouping and totals nằm ngay trang chính: Sector→Industry→Funding, subtotal Sector/Industry và Grand total; tỷ lệ tổng tính từ tổng failed/tổng N.
- H_Industry minh họa Roll-up/Drill-down. PBI01 không cần drill-through và không có trang Grouping riêng.
- Giữ Segoe UI, trắng/đen, màu xanh dương; Reading notes bên phải bảng tổng. Kiểm đặc biệt ghi chú bản lưu mới: đủ nội dung, rõ, không cắt/tràn/cuộn làm mất thông tin.

### PBI02 PMF and execution

- PMF×Scaling, PMF band và Validation×Scaling đúng nhóm, đủ dữ liệu.
- Validation/Scaling rate lọc Dim_Execution rồi đếm Fact, không SUM cờ trên Dim.
- Hai vùng vẽ tỷ lệ cùng đường 0/50/100%; không coi chênh chiều cao container dành cho legend là lệch nếu vùng vẽ thực tế đã căn đúng.
- Segment details ẩn, Keep all filters, reason bar failed-only, Table giữ mọi outcome, nút Back hoạt động. Điểm xuất phát từ series nhận thêm Scaling khác với cả PMF band.
- Segoe UI, xanh lá, một trang chính, heatmap trái/notes phải.

### PBI03 Runway and economics

- Runway là giá trị ban đầu; không diễn giải thành tiền mặt còn lại hiện tại.
- Hai chart cân đối, heatmap Runway×Economics đủ 15 ô, notes bên phải.
- Pivot Rows↔Columns giữ nguyên giá trị ô và bộ lọc; hoàn nguyên bố cục thử.
- Segment details ẩn theo Runway band, Keep all filters, reason share đúng mẫu số, Back hoạt động. Thử chuyển từ band thấp sang band cao và ngược lại để phát hiện filter `>12 months` lưu sẵn gây giữ lọc sai.
- Segoe UI, tím, một trang chính.

### LS01 Industry outcomes and recorded failure reasons

- KPI và industry rate dùng mọi startup trong phạm vi. Chỉ Pareto/stacked reason có failed=1.
- Table bars ngành hiện đủ 11 ngành ở All, rate sort giảm dần, scale 0–100% cố định.
- Pareto đủ 8 reason, count giảm dần sau lọc; đường là Percent of total+Running SUM, Ignore canvas filters in total OFF; điểm cuối 100%.
- Stacked 100% đủ ngành, bốn nhóm cố định: No market need/Ran out of cash/Team conflict/Other recorded reasons. Other gộp 5 reason còn lại, bảo toàn tổng failed từng ngành; không gọi đây là Top 3 động.
- Màu cam đào, Arial, tiếng Anh; notes bên phải khối dưới. Màu category giữ theo nhãn khi thứ tự đổi.

### LS02 Founder experience and outcomes

- Hai bar Founder profile/Industry experience và pivot 3 × 3 Failure rate+N.
- Mã 0=First-time,1=Prior venture,2=Prior successful exit; không đổi mã 2 thành 2+exits. Đếm startup mang hồ sơ, không founder duy nhất.
- Experience [0,5),[5,10),[10,+∞); âm/NULL→Unknown; sort đúng thứ tự, không alphabetical hoặc SUM làm đổi thứ tự theo quy mô nhóm.
- Không còn failed-only filter thừa từ LS01. Pivot chỉ tô rate theo 5 khoảng cố định; N trắng; đọc cùng N.
- Màu vàng kem, Arial, hai chart căn đều, notes phải.

### LS03 Team conflict and completeness

- Hai bar conflict/completeness; pivot 5 × 5 Failure rate+N; KPI N/rate/Mean conflict/Mean team completeness.
- Score bands [0,2),[2,4),[4,6),[6,8),[8,10], gồm 10 ở nhóm cuối; NULL/ngoài miền→Unknown.
- Means là AVG trên startup sau lọc. Đủ 5 hàng/5 nhóm cột và các metric columns, không cắt nhóm cuối để vừa khung.
- Kiểm conditional rules sau copy: điều kiện và appearance metric phải trỏ field hiện tại; rate có màu, N trắng, missing không thành 0%. Customformat tối đa 2 số lẻ được chấp nhận nếu tránh cắt 100%.
- Màu hồng phấn, Arial, hai chart căn đều, pivot trái/notes phải.

Với cả ba Looker: một trang chính 1280 × 1060 (ô KEY TAKEAWAY / NEXT CHECK ở đáy), trắng/đen, không shadow/bo góc trang trí, ba controls Industry/Funding source/Founding year. Không dùng lại xanh dương/xanh lá/tím PBI. Người dùng đã chọn Arial cho Looker, không yêu cầu đổi PBIX sang Arial. Link `?hl=en` hỗ trợ UI tiếng Anh; phân biệt chữ do report biên soạn với chrome dịch vụ phụ thuộc locale tài khoản. Các tỷ lệ dùng trục 0–100%; click chart không làm đổi mẫu số/KPI khi cross-filter đã chốt OFF.

Thang rate LS02/LS03 và heatmap PBI: [0,20%),[20,40%),[40,60%),[60,80%),[80,100%]. Tô đậm hơn chỉ mô tả rate cao hơn, không tự gọi là ngưỡng đầu tư/nguy hiểm đã kiểm định. Category colors của LS01 không phải thang rate.

## 4. Kiểm nguồn, công thức và ngữ nghĩa

- Xác nhận nguồn/grain: một dòng mỗi startup_id, JOIN không nhân dòng, ID không thiếu/trùng; model PBI không dùng quan hệ lọc hai chiều gây đếm sai.
- N, Failed count và Failure rate đúng từng nhóm/bộ lọc; rate=SUM(failed)/N, tổng tính lại tử/mẫu; không AVG các tỷ lệ con. Mean/median tính lại từ startup.
- Looker native N dùng COUNT(startup_id), rate SUM(failed)/COUNT(startup_id). Đây là workaround CSV Upload đã ghi nhận để tránh cảnh báo reaggregation; chỉ đúng khi grain 1:1 được kiểm. Không chấm sai chỉ vì không dùng COUNT_DISTINCT; kiểm điều kiện tương đương thực tế, rồi kiểm warning và số sau lọc.
- Reason share dùng failed trong đúng phân đoạn/ngành; mẫu số bỏ riêng reason filter khi cần, giữ outcome=failed và các điều kiện khác. Không biến global failure rate thành 100% do lọc reason.
- `founding_year` là năm thành lập, không SUM, không gọi là thời gian thu thập/quan sát. Không dùng survived_5y để khẳng định mọi startup đã được theo dõi đủ 5 năm.
- Dữ liệu synthetic; nhận xét mô tả liên hệ, không nhân quả/khuyến nghị đầu tư. Nhãn failure_reason chưa được kiểm định độc lập như nguyên nhân thực tế.

Đối chiếu SQL SELECT độc lập nếu DW có sẵn, kiểm đúng phiên bản trước so với snapshot. Chạy validator nguồn nếu CSV có sẵn. `ui_verified=false` trong tham chiếu offline không phải lỗi; đó là sự phân biệt cần thiết với UI. Chạy script offline không chứng minh báo cáo Google hiện tại đã đọc cùng dữ liệu.

## 5. Chạy nghiệm thu thực tế

Với từng report: mở bản thật, ghi hash/URL và thời điểm; kiểm All; lọc đơn; lọc tổ hợp; reset; thử rỗng bằng filter tạm hợp lệ; kiểm thiếu/Unknown/biên; thử thao tác tương ứng rồi phục hồi; đóng/mở lại và kiểm All. Looker bỏ chọn mọi năm có thể được hiểu là All, không dùng thao tác đó để kết luận rỗng.

Các số sau là baseline snapshot đã ghi nhận, phải xác nhận nguồn/version trước áp dụng:

| Ca | Kỳ vọng |
|---|---|
| All bảy report | N 48.000, failed 31.587, rate 65,80625% |
| PBI00 drill Founding Period 2013–2017 | N 17.351, failed 11.451, rate 66,00% |
| Sector (PBI00, LS01 drill up) | Technology & Life Sciences 66,17%, Commerce & Platforms 68,79%, Physical Industries & Services 63,20% |
| tech_saas | N 7.709, failed 5.139 |
| tech_saas+bootstrapped+2017, ở report có đủ 3 controls | N 211, failed 136, rate 64,45498% |
| PBI01 tech_saas+2017, chỉ 2 slicer | N 538, failed 368 |
| PBI01 vốn All | 77,163873 tỷ USD |
| PBI02 Validation/Scaling | 42,83125% /49,8125% |
| PBI02 drill PMF 0–<2, All slicers | N 6.025/F 4.858; market≈62,02%, cash≈17,60% |
| PBI03 >12 months/economics 8–10 | F 2.145/N 4.046, cả sau Pivot |
| PBI03 drill runway<6 months, All slicers | N 2.770/F 2.151; cash≈51,88% |
| LS01 Pareto All | counts 12.376,8.981,4.008,2.225,1.577,1.232,799,389; ba đầu 80,30%; cuối 100% |
| LS01 Pareto tổ hợp 211 startup | counts 56,36,16,10,8,5,4,1; Pricing trước Mktg; ba đầu 79,41%; cuối 100% |
| LS02 profiles 0/1/2 | N 37.504/8.586/1.910; rate 66,54/63,70/60,84% |
| LS02 experience 10+ × First-time/Prior successful exit | F/N 2.821/4.676 và 136/261; rate 60,33/52,11% |
| LS03 completeness 8–10 × conflict 0–<2/8–10 | F/N 507/966 và 186/265; rate 52,48/70,19% |
| LS03 means All | conflict 4,0758520833; completeness 5,3269395833 |
| Năm 1900 tạm | N/F 0; rate/meanBLANK hoặc No data; gỡ trước kết thúc |

Nếu dữ liệu khác, tìm nguyên nhân/version và báo chênh lệch; không sửa công thức hoặc nguồn để ép khớp số. Tách sai số do làm tròn hiển thị khỏi sai công thức. Bổ sung các ca trong hồ sơ PBI/LS nếu cần để kiểm đủ nội dung, không chỉ chọn vài con số thuận lợi.

Kiểm trên UI: Slice/Dice; PBI00 Drill-down/Drill-up Founding Period → Founding Year; LS01 Drill up Industry → Sector; mọi chữ trên báo cáo là tiếng Anh và có ô KEY TAKEAWAY / NEXT CHECK; PBI01 Roll-up/Drill-down/Grouping and totals; PBI03 Pivot; PBI02/03 Drill-through/Back; Looker Pareto đổi thứ tự, cross-filter OFF, pivot rate/N. Không bắt mỗi report lặp mọi thao tác của cả bộ nếu không có yêu cầu gốc như vậy.

## 6. Giới hạn thao tác

- Đây là **kiểm tra độc lập**, không tự sửa/lưu đè PBIX, report Google, DAX hay tài liệu sản phẩm; không đổi quyền, upload/append CSV, refresh nguồn mới, chạy ETL, process/deploy Cube, ghi DW, commit hoặc push.
- SQL chỉ SELECT, DAX query chỉ EVALUATE. Có thể export bản kiểm tra riêng vào thư mục tạm của nhiệm vụ khi cần xem cấu hình hiện tại, không dùng PBIP cũ thay PBIX mới.
- Thao tác lọc/Pivot thử phải khôi phục; ca rỗng tạm phải tháo và xóa cấu hình QA không còn dùng trước kết thúc. Không lưu trạng thái test vào sản phẩm.
- Chỉ ghi báo cáo audit và bằng chứng mới trong thư mục nhiệm vụ riêng. Tệp temp do mình tạo phải dọn sau khi kiểm; giữ bằng chứng cần cho kết luận, không xóa dữ liệu/source/backup hiện có.
- Người dùng đã chọn để dàn trang Word kiểm sau và không commit báo cáo Word/PDF. Ghi Word là hạng mục tài liệu riêng chưa kiểm; không giả vờ đã xem bản in và không biến nó thành lỗi của công thức chart. Không tự đưa Word/PDF/ảnh QA vào Git.
- Không truy cập được UI/model/nguồn thì ghi **chưa đủ bằng chứng**, nêu đúng quyền/phần mềm/dữ liệu đang thiếu. Không lấy ảnh cũ hoặc file có chữ“pass” để lấp phần chưa chạy.

## 7. Kết quả phải trả về

1. Bảng truy vết: tiêu chí → thuộc yêu cầu đồ án/người dùng/khuyến nghị → report → kỳ vọng → thực tế → đạt/không đạt/chưa kiểm → bằng chứng và thời điểm/hash.
2. Bảng kết luận riêng 6 report: **Đạt / Đạt có điều kiện / Chưa đạt / Chưa đủ bằng chứng**, lý do cụ thể. Không “Đạt” khi chưa xác minh phần cốt lõi như nguồn, mẫu số hoặc UI; “Đạt có điều kiện” chỉ dùng khi điều kiện còn lại được nêu rõ và không che lỗi nghiêm trọng.
3. Danh sách phát hiện theo mức độ: P0 sai dữ liệu/mẫu số; P1 thiếu yêu cầu/chức năng quan trọng; P2 bố cục/nhãn/khả năng đọc; cải tiến tùy chọn ghi riêng. Mỗi lỗi có report/object, bước tái hiện, expected/actual, ảnh/query, cách sửa nhỏ nhất và cách nghiệm thu lại.
4. Bảng các ca số liệu đã chạy và chênh lệch; các ca chưa chạy và lý do; phạm vi/version nguồn thực sự đã so.
5. Kết luận chung: sáu báo biểu đáp ứng phần yêu cầu nào, còn thiếu gì trước nộp, việc nên làm theo thứ tự. Phân biệt “chưa làm” với “đã làm nhưng chưa xác minh lại bản lưu hiện tại”.
6. Danh sách tệp audit/bằng chứng được tạo, temp đã xóa, trạng thái filter/layout đã phục hồi. Nêu rõ không thay sản phẩm nếu đúng là chỉ kiểm.

Trả lời bằng tiếng Việt, dùng đúng nhãn tiếng Anh của UI để người dùng tìm được object. Dẫn chứng ngắn, cụ thể và kiểm lại được; không khen chung chung hoặc đề nghị làm lại toàn bộ khi chỉ cần một sửa nhỏ.
