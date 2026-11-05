# Báo biểu và kế hoạch triển khai

Cập nhật 05/11/2026. Đây là tài liệu chính của phần báo biểu. Yêu cầu triển khai mới nhất giữ ba visual PBI01: failed rate, heatmap ngành × funding và đối chiếu tỷ trọng startup/vốn. Hai visual thất bại là trọng tâm; vốn bổ sung bối cảnh nguồn lực. Đã truy cập DW, xuất snapshot và đối chiếu CSV sạch; **PBI01–03 đã đạt nghiệm thu chức năng**, lưu và mở lại đủ ba PBIX ngày 05/11/2026. Các ca lọc, tooltip, biên nhóm và nhóm rỗng được ghi trong hồ sơ từng bài; schema visual công khai trả 404 được giữ riêng như giới hạn kiểm tra. Bài tiếp theo là LS01 trên Looker Studio; tiếp tục triển khai tuần tự.

## 1. Yêu cầu và phạm vi

- Theo yêu cầu người dùng cung cấp: **3 reports Power BI và 3 reports Looker Studio**. Không thay Looker bằng SSRS.
- Phạm vi đã thống nhất: mỗi bài có ba visual bổ trợ để trả lời cùng một câu hỏi chính; triển khai tuần tự và nghiệm thu từng bài trước khi chuyển tiếp.
- Phương án bàn giao: ba PBIX có mã PBI01-03 và ba link Looker có mã LS01-03; kèm nguồn dữ liệu, ảnh, nhận xét, nội dung chương 4 và demo tương ứng.
- Bài toán chung: đối chiếu tỷ lệ thất bại được ghi nhận giữa các nhóm startup, xác định nhóm và đặc điểm cần tìm hiểu sâu. Dữ liệu là mô phỏng; kết luận mô tả trong mẫu, không phải chứng minh nguyên nhân hoặc khuyến nghị đầu tư.

## 2. Sáu báo cáo

### PBI01 Vốn tập trung ở đâu và kết quả startup ra sao?

**Câu hỏi hiện tại:** Vốn tập trung ở nhóm tài trợ nào, và tỷ lệ thất bại giữa các nhóm khác nhau ra sao khi xét cùng ngành?

| Thành phần | Thiết kế | Vai trò |
| --- | --- | --- |
| Cột failed rate theo funding | Bốn funding_path, trục 0-100%, tooltip số failed/N | Đo khác biệt giữa các nhóm tài trợ |
| Heatmap ngành × funding | Mỗi ô là failed/N trong ngành và funding đó, hiện N | Kiểm tra khác biệt trong từng ngành thay vì chỉ ở tổng gộp |
| Tỷ trọng startup và vốn | Hai series theo bốn funding_path, mẫu số giữ ngành/năm | Đối chiếu tập trung vốn với quy mô số startup |

KPI: tổng N, số failed, tỷ lệ failed, tổng vốn và vốn trung vị của phạm vi đang lọc. Bộ lọc: ngành và năm thành lập; giữ bốn funding để đối chiếu. Chọn ngành cập nhật các visual; click funding không được âm thầm làm mất các nhóm tham chiếu. Bảng đối chứng được lưu riêng cho từng nhóm và từng trạng thái lọc.

Phát hiện đã đối chiếu DW: VC Series A+ failed 4.683/5.653 =82,84%, bootstrapped 11.887/20.318 =58,50%; VC Series A+ cao hơn bootstrapped trong cả 11 ngành. Có 44 ô ngành × funding, N nhỏ nhất 270. VC Series A+ chiếm 11,78% startup và 72,66% tổng vốn; bootstrapped chiếm 42,33% startup và 0,69% vốn. Đây là mô tả trong dữ liệu mô phỏng, chưa chứng minh vốn hoặc hình thức tài trợ gây ra khác biệt. [Đặc tả và thuyết minh PBI01](Reporting/PBI01.md); [file chỉnh sửa PBIX](../Reports/PowerBI/PBI01.pbix).

### PBI02 Thất bại theo PMF và hành vi thực thi

**Câu hỏi:** Failed rate khác nhau thế nào khi xét PMF, premature scaling và customer validation?

| Biểu đồ | Câu hỏi con |
| --- | --- |
| Cột failed rate theo năm dải PMF | PMF nào đi kèm failed rate cao/thấp? |
| Cột nhóm PMF × scaling | Trong cùng mức PMF, hai trạng thái scaling khác nhau bao nhiêu? |
| Heatmap validation × scaling | Validation khác nhau thế nào khi giữ cùng trạng thái scaling? |

Bộ lọc: ngành, funding và năm thành lập. KPI: N, failed rate, tỷ lệ validation, tỷ lệ premature scaling. Không dùng failed/outcome làm bộ lọc toàn trang.

Phát hiện: PMF dưới 2 có failed rate khoảng 80% ở cả hai trạng thái scaling; PMF 8-10 có 44,04% ở nhóm không scaling và 49,15% ở nhóm scaling. Trong nhóm không scaling, failed rate không validation là 67,13%, có validation là 59,77%. Không suy ra hiệu quả can thiệp từ những chênh lệch này.

**PBI02 đạt nghiệm thu chức năng ngày 05/11:** đã lưu và mở lại [PBIX](../Reports/PowerBI/PBI02.pbix), đủ 48.000 startup; 1.652 kiểm tra SQL/Python/DAX (gồm 18 ca biên), 244 kiểm tra UI và 170 kiểm tra source đạt. Đã kiểm tra ba slicer, click giữ nhóm so sánh, tooltip, reset và phạm vi rỗng. Bố cục xanh lá đồng bộ, hai biểu đồ căn chung tiêu đề/đường đáy, heatmap và ghi chú cùng hàng. Schema bản dựng 19 tệp đạt; bản native cuối dùng visual 2.14 có URL schema công khai trả 404 nên chưa kiểm tra schema đầy đủ, được ghi tách khỏi kết quả chức năng. [Đặc tả và nghiệm thu PBI02](Reporting/PBI02.md).

### PBI03 Thất bại theo runway ban đầu và unit economics

**Câu hỏi:** Trong cùng nhóm runway ban đầu, failed rate có còn khác nhau theo unit economics không?

| Biểu đồ | Câu hỏi con |
| --- | --- |
| Cột failed rate theo ba nhóm runway | Kết quả khác nhau giữa các nhóm runway ra sao? |
| Cột failed rate theo năm dải unit economics | Kết quả khác nhau giữa các dải điểm ra sao? |
| Heatmap runway × unit economics | Cùng runway, các mức economics còn khác biệt không? |

Bộ lọc: ngành, funding và năm thành lập. KPI: N, failed rate, runway trung vị và unit economics trung bình. Luôn hiện N cho các ô; không gọi nhóm runway dài là an toàn.

Phát hiện: trong nhóm runway >12 tháng, economics dưới 2 có failed rate 73,91%, economics 8-10 là 53,02%. Bảng có 15 ô, N nhỏ nhất 169. Không dùng scatter vốn/burn/runway làm phân tích chính vì gần 99,7% dòng có runway xấp xỉ vốn chia burn. Giữ runway gốc của nguồn.

**PBI03 đạt nghiệm thu chức năng ngày 05/11:** đã lưu và mở lại [PBIX](../Reports/PowerBI/PBI03.pbix); 3.239 kiểm tra SQL/Python/DAX (bảy phạm vi, 22 ca biên), 398 kiểm tra UI và 165 kiểm tra source đạt. Hai cột tỷ lệ dùng trục 0–100%, heatmap tím hiện đủ 15 ô không cần cuộn, ghi chú chung nằm cuối trang. Đã kiểm tra ba slicer, click giữ nhóm đối chiếu, tooltip, hai năm biên, reset và phạm vi rỗng. Schema bản dựng 19 tệp đạt; schema native visual 2.14 công khai trả 404, được ghi riêng. [Nguồn, nhận xét và nghiệm thu PBI03](Reporting/PBI03.md). Bài tiếp theo là LS01.

### LS01 Thất bại theo ngành và nguyên nhân được ghi nhận

**Câu hỏi:** Ngành nào có failed rate cao và các nhãn nguyên nhân được ghi nhận phổ biến trong ngành đó là gì?

| Biểu đồ | Câu hỏi con |
| --- | --- |
| Thanh failed rate theo ngành | Ngành nào có tỷ lệ cao, thay vì chỉ nhiều trường hợp do quy mô mẫu lớn? |
| Pareto nguyên nhân | Các nguyên nhân phổ biến nhất chiếm bao nhiêu phần trăm nhóm failed? |
| Thanh 100% chồng nguyên nhân theo ngành | Cơ cấu lý do khác nhau giữa các ngành thế nào? |

Bộ lọc: ngành, funding và năm thành lập. Chỉ hai biểu đồ nguyên nhân đặt failed=1; biểu đồ failed rate và KPI N phải giữ toàn bộ startup trong phạm vi. Không dùng reason để lọc biểu đồ failed rate thành 100%.

Pareto vẽ đủ tám nhãn, sắp số lượng giảm dần, đường là phần trăm lũy kế sau lọc. KPI tham chiếu là failed rate của phạm vi đang lọc, không dùng 65,81% toàn mẫu với nhãn tỷ lệ hiện tại.

Phát hiện: ba nhãn no_market_need, ran_out_of_cash, team_conflict có 25.365 trường hợp, chiếm 80,30% trong 31.587 failed. Ecommerce failed rate 69,94%, agriculture 59,59%. Tỷ lệ failed dùng tất cả startup trong ngành; tỷ trọng nguyên nhân dùng nhóm failed trong ngành. Các nhãn nguyên nhân là thông tin từ nguồn, chưa được đồ án kiểm định độc lập.

### LS02 Thất bại theo hai loại kinh nghiệm founder

**Câu hỏi:** Khi kết hợp kinh nghiệm ngành và kinh nghiệm khởi nghiệp, các hồ sơ founder có failed rate khác nhau thế nào?

| Biểu đồ | Câu hỏi con |
| --- | --- |
| Cột failed rate theo mã kinh nghiệm khởi nghiệp | Các nhóm first-time, prior venture, prior successful exit khác nhau ra sao? |
| Cột failed rate theo nhóm kinh nghiệm ngành | Các nhóm <5, 5-<10, >=10 năm khác nhau ra sao? |
| Heatmap kết hợp hai loại kinh nghiệm | Trong cùng nhóm kinh nghiệm ngành, kinh nghiệm khởi nghiệp còn khác biệt không? |

Bộ lọc: ngành, funding, năm thành lập; technical_cofounder có thể dùng để khám phá thêm. Đếm startup có founder mang đặc điểm tương ứng, không gọi là số founder duy nhất vì không có founder_id. Không dùng đổi chiều nhỏ của chênh lệch technical cofounder làm phát hiện chính.

Phát hiện: theo mã 0/1/2, failed rate là 66,54%/63,70%/60,84%. Trong nhóm kinh nghiệm ngành >=10 năm, first-time có 2.821/4.676 failed (60,33%), prior successful exit có 136/261 (52,11%). Chín ô kết hợp đều có dữ liệu, N nhỏ nhất 261. Không coi hồ sơ kinh nghiệm là bảo đảm thành công.

### LS03 Thất bại theo xung đột và độ hoàn thiện đội ngũ

**Câu hỏi:** Trong cùng mức hoàn thiện đội ngũ, failed rate khác nhau thế nào theo mức xung đột?

| Biểu đồ | Câu hỏi con |
| --- | --- |
| Cột failed rate theo dải xung đột | Kết quả khác nhau theo xung đột ra sao? |
| Cột failed rate theo độ hoàn thiện | Kết quả khác nhau theo độ hoàn thiện ra sao? |
| Heatmap xung đột × độ hoàn thiện | Trong cùng độ hoàn thiện, xung đột còn đi kèm khác biệt không? |

Bộ lọc: ngành, funding và năm thành lập. KPI: N, failed rate, điểm xung đột và độ hoàn thiện trung bình. Heatmap dùng một thang màu 0-100% và giữ N, không chỉ chọn hai ô cực trị để gọi là quy luật chung.

Phát hiện: trong cùng nhóm hoàn thiện 8-10, conflict dưới 2 có 507/966 failed (52,48%), conflict 8-10 có 186/265 (70,19%). Bảng 25 ô đều có dữ liệu, N nhỏ nhất 139. Kết quả chưa xác nhận tác động nhân quả của xung đột.

## 3. Dữ liệu và công thức dùng chung

- Grain: một dòng mỗi startup_id. N = số startup duy nhất; chỉ dùng COUNTROWS sau khi xác nhận JOIN không nhân dòng.
- Failed count = SUM(failed). Failed rate = SUM(failed)/N trong đúng nhóm và bộ lọc. Không lấy trung bình các phần trăm nhóm con; mẫu số 0 trả về trống/N/A.
- Score bands: [0,2), [2,4), [4,6), [6,8), [8,10]. Đây là chia khoảng mô tả, không phải ngưỡng tốt/xấu đã kiểm định.
- Runway bands: <6, 6<=x<=12, >12. Experience bands: <5, 5<=x<10, >=10 năm. Thêm nhóm Unknown nếu DW có dữ liệu thiếu.
- founder_prior_exits là mã nguồn: 0 first-time, 1 prior venture, 2 prior successful exit; không đổi thành 0/1/2+ lần exit.
- Cột/thanh tỷ lệ bắt đầu từ 0; heatmap thống nhất thang 0-100%. Hiện N, số failed và phạm vi lọc; chênh lệch tỷ lệ ghi bằng điểm phần trăm.
- Không dùng survived_5y làm KPI sống đủ 5 năm đã được xác nhận: có 3.764 dòng mang cờ 1 nhưng years_to_outcome<5. Không tự sửa nhãn. founding_year là năm thành lập, runway là lúc thành lập.

Nguồn triển khai: truy vấn DW chỉ đọc được lưu trong [PBI01](Reporting/PBI01.md), Power BI Import và snapshot cùng truy vấn cho Looker. Snapshot, SQL, mã kiểm chứng và baseline được giữ cục bộ tại `.local/Reporting/Workspace`. Baseline CSV chưa chứng minh DW hiện đang chạy đúng phiên bản.

Kiểm tra chất lượng nhãn và nguồn, mã tính và kết quả đã chạy được giữ cục bộ để tiếp tục các bài sau. Minh họa sơ bộ cũ không dùng làm báo cáo thật. Thiết kế trong tài liệu này là chuẩn để triển khai report hiện tại.

Số chuẩn toàn mẫu: N=48.000; failed=31.587; failed rate=65,80625%; 48.000 startup_id duy nhất. Các nhóm tài trợ/ngành/điểm có thể ít dữ liệu sau lọc; hiển thị rõ nhóm rỗng hoặc N nhỏ, không mặc định nhóm rỗng có rate 0%.

## 4. Thứ tự triển khai và nghiệm thu

| Mốc | Việc làm | Đầu ra |
| --- | --- | --- |
| 1 | Xác nhận Power BI Desktop, SQL Server và tài khoản Looker | Môi trường mở được; chọn đúng nguồn DW |
| 2 | Chạy truy vấn chỉ đọc, xuất snapshot và kiểm chứng grain/tổng/nhóm | Dữ liệu dùng chung và số khớp baseline hoặc sai khác được giải thích |
| 3 | Dựng PBI01 đã chốt: hai biểu đồ, bảng, KPI và bộ lọc | PBIX mẫu, số đúng, thao tác rõ |
| 4 | Dựng PBI02-03 và LS01-03 theo phần 2 | Ba PBIX và ba link Looker |
| 5 | Kiểm tra số mặc định, ít nhất một bộ lọc/report, các biên phân nhóm và mẫu số khi click | Không còn sai khác chưa giải thích; nhóm rỗng xử lý đúng |
| 6 | Chụp ảnh, viết 2-3 nhận xét có số/report, soạn chương 4 và demo | Bộ bàn giao hoàn chỉnh |

Môi trường đã kiểm tra ngày 03/11/2026: SQL localhost truy cập được bằng Windows Integrated Security; MSSQLSERVER và SSAS đang Running. Power BI Desktop 2.159.1231.0 đã cài theo yêu cầu người dùng và mở được source PBI01. Looker/Data Studio đã vào được trang quản lý sau người dùng cấp quyền; khả năng biên tập chưa kiểm tra. PBI01 đã có PBIX và đạt nghiệm thu chức năng 05/11/2026; DW hiện tại khớp snapshot trên 912.000 giá trị. Có 591 kiểm tra số UI và 1.057 đối chiếu DAX đạt. Giới hạn schema 2.14 được giữ rõ trong hồ sơ.

PBI01 đưa lên GitHub gồm `Reports/PowerBI/PBI01.pbix` và `Document/Reporting/PBI01.md`; PBIX là file chỉnh sửa đầy đủ. Nguồn PBIP, snapshot, SQL, mã kiểm chứng và ảnh giữ tại `.local/Reporting/Workspace`, kết quả kiểm thử tại `.local/Reporting/PBI01/Validation`; `.local/` được Git bỏ qua. Các bài tiếp theo chỉ tạo thư mục sản phẩm khi có file thực. Bàn giao cuối vẫn cần ba PBIX, ba link Looker và DOCX có ảnh theo yêu cầu.

Mỗi report được nghiệm thu khi có file/link mở được, số khớp nguồn, bộ lọc và mẫu số đúng, nhãn/đơn vị rõ, nhận xét truy được về dữ liệu, ảnh và phần Word/demo tương ứng. Dọn tệp tạm sau mỗi mốc; giữ nguồn, baseline và sản phẩm bàn giao.

## 5. Nguồn đối chiếu

- Yêu cầu đồ án người dùng dán trong chat: Power BI 3 reports + Looker Studio 3 reports.
- [Đồ án tham khảo Spotify](https://drive.google.com/file/d/1oR2xyypqWi95nZqROv1B9uP6Zr59RaCF/view), chương báo biểu chỉ dùng tham khảo cách trình bày.
- Data/Raw/data_dictionary_startup.csv và Data/Processed/startup_survival_cleaned.csv; DDL và dimension trong repo.
- [Power BI SSAS Multidimensional](https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-ssas-multidimensional): live connection chỉ dùng measure đã có trong Cube; chọn Import từ DW để tạo các nhóm của báo cáo.
- [Looker pivot/heatmap](https://docs.cloud.google.com/data-studio/pivot-table-reference), [combo chart](https://docs.cloud.google.com/data-studio/line-chart-and-combo-chart-reference), [running calculations](https://docs.cloud.google.com/data-studio/add-comparison-metrics-and-running-totals).
