# PBI01 — Vốn tập trung ở đâu và kết quả startup ra sao?

**Báo cáo:** [PBI01.pbix](../../Reports/PowerBI/PBI01.pbix) · **Phạm vi sáu bài:** [BAO_BIEU.md](../BAO_BIEU.md)

**Trạng thái (05/11/2026): Đạt nghiệm thu chức năng PBI01; được chuyển PBI02.** Kiểm tra schema visual 2.14 còn bị giới hạn bởi URL công khai trả HTTP 404, được ghi riêng bên dưới. Tài liệu này giúp nhóm hiểu, kiểm tra và tiếp tục chỉnh sửa báo cáo.

## 1. Mục đích và nội dung

Câu hỏi chính: **Vốn tập trung ở những nguồn tài trợ nào, và tỷ lệ failed khác nhau thế nào giữa các nguồn, kể cả trong cùng ngành?** Người xem là nhóm đồ án và giảng viên; kết quả hỗ trợ nhận diện các nhóm cần tìm hiểu thêm.

| Visual | Nội dung | Vai trò |
| --- | --- | --- |
| Thanh tỷ trọng startup và vốn | Hai tỷ trọng theo bốn funding | Đối chiếu quy mô startup với mức tập trung vốn |
| Thanh tỷ lệ failed | Failed/N của từng funding; tooltip có N và số failed | So sánh kết quả tổng gộp |
| Heatmap ngành × funding | Mỗi ô hiện tỷ lệ failed và số failed/N | Kiểm tra chênh lệch trong cùng ngành |

KPI: **Số startup, Tổng vốn, Vốn trung vị, Số failed, Tỷ lệ failed**. Bộ lọc: **Ngành / Năm thành lập**. Giữ một trang; không đặt failed=1 cho toàn báo cáo. Tỷ trọng vốn được giữ vì bổ sung câu trả lời về phân bổ nguồn lực mà hai visual failure rate không thể hiện.

## 2. Nguồn dữ liệu và model

- SQL Server `localhost`, database `StartupSurvival_DW`; chế độ **Import**. Phiên bản snapshot: **03/11/2026, 19:51 (UTC+07)**, xuất từ cùng truy vấn trong PBIX.
- Grain: **một dòng/startup_id**. Nguồn đã kiểm tra có **48.000 dòng, 48.000 ID duy nhất**; JOIN sáu dimension không nhân/mất dòng, không có orphan hoặc startup dùng khóa Unknown (-1), không có NULL trong 19 trường xuất.
- Trường dùng: `startup_id` (Text), `industry` và `funding_path` (Text), `founding_year` và `failed` (Whole number), `total_raised_usd` (số USD). `failed` là cờ 0/1; `outcome` dùng đối chiếu nhãn.
- [Dictionary gốc](../../Data/Raw/data_dictionary_startup.csv) là căn cứ diễn giải trường. Truy vấn dùng chung còn giữ các trường cho những bài sau; PBI01 không phân tích toàn bộ các trường đó.

Model có bảng **Startup** và bảng **Funding**. Quan hệ active, hướng Single: `Funding[funding_path]` **(1) → (*)** `Startup[funding_path]`. Sắp `Funding label` theo `Funding order`:

| funding_path | Funding label | Funding order |
| --- | --- | ---: |
| bootstrapped | Bootstrapped | 1 |
| angel | Angel | 2 |
| vc_seed | VC Seed | 3 |
| vc_series_a_plus | VC Series A+ | 4 |

Dùng **Funding label từ bảng Funding** trên trục/cột để giữ nhóm tham chiếu. Nếu quan hệ đã tồn tại thì kiểm tra/sửa quan hệ đó, không tạo trùng.

## 3. Công thức và mẫu số

| Measure | DAX / cách tính |
| --- | --- |
| N | `COALESCE(DISTINCTCOUNT(Startup[startup_id]), 0)` |
| Failed count | `COALESCE(SUM(Startup[failed]), 0)` |
| Failure rate | `DIVIDE([Failed count], [N])` |
| Total capital USD | `SUM(Startup[total_raised_usd])` |
| Median capital USD | `MEDIAN(Startup[total_raised_usd])` |
| Startup share | `DIVIDE([N], CALCULATE([N], REMOVEFILTERS(Funding)))` |
| Capital share | `DIVIDE([Total capital USD], CALCULATE([Total capital USD], REMOVEFILTERS(Funding)))` |

Failure rate dùng **N của đúng nhóm trong phạm vi lọc**, không lấy trung bình các tỷ lệ nhóm con. Median tính trực tiếp từ startup. Mẫu số 0 trả BLANK; nhóm không dữ liệu không hiển thị 0% failed.

Hai tỷ trọng chỉ bỏ bộ lọc Funding ở mẫu số, **vẫn giữ ngành/năm**; mỗi series cộng riêng thành 100% khi có mẫu số dương. Không cộng hai series với nhau. KPI tổng vốn chia 1.000.000.000 để hiện tỷ USD; median chia 1.000 để hiện nghìn USD. Tỷ lệ hiện hai số lẻ, ô heatmap một số lẻ; tính toán vẫn dùng số chưa làm tròn.

**Tương tác:** slicer lọc các visual; ba visual phân tích được đặt None/NoFilter đối với các visual khác và KPI. Click một funding không làm mất các funding để so sánh. Trục tỷ lệ và thang heatmap cố định **0–100%**.

## 4. Số đối chứng

### 4.1. KPI theo trạng thái lọc

| Bộ lọc | N | Failed | Failure rate | Tổng vốn USD | Median USD |
| --- | ---: | ---: | ---: | ---: | ---: |
| Tất cả | 48.000 | 31.587 | 65,80625% | 77.163.873.000 | 111.000 |
| tech_saas | 7.709 | 5.139 | 66,66234% | 12.501.780.000 | 110.000 |
| tech_saas + 2017 | 538 | 368 | 68,40149% | 957.310.000 | 128.000 |
| Năm 1900, chỉ dùng kiểm thử | 0 | 0 | BLANK | BLANK | BLANK |

### 4.2. Bốn nguồn tài trợ — không lọc ngành/năm

| Funding | N | Failed | Failure rate | Tổng vốn USD |
| --- | ---: | ---: | ---: | ---: |
| Bootstrapped | 20.318 | 11.887 | 58,50% | 530.359.000 |
| Angel | 10.556 | 7.024 | 66,54% | 2.068.890.000 |
| VC Seed | 11.473 | 7.993 | 69,67% | 18.496.529.000 |
| VC Series A+ | 5.653 | 4.683 | 82,84% | 56.068.095.000 |

| Funding | Median USD | Tỷ trọng startup | Tỷ trọng vốn |
| --- | ---: | ---: | ---: |
| Bootstrapped | 20.000 | 42,33% | 0,69% |
| Angel | 158.000 | 21,99% | 2,68% |
| VC Seed | 1.315.000 | 23,90% | 23,97% |
| VC Series A+ | 8.409.000 | 11,78% | 72,66% |

Các tỷ lệ đã làm tròn có thể không cộng đúng 100,00%. Bảng đối chứng đầy đủ lưu cả 44 ô ngành × funding và các trạng thái lọc; vị trí cục bộ ở mục 8.

## 5. Nhận xét và giới hạn

1. **Vốn tập trung khác quy mô startup.** Không lọc ngành/năm: VC Series A+ có N=5.653, nắm 56.068.095.000 USD, chiếm 11,78% startup và 72,66% vốn. Bootstrapped có N=20.318, nắm 530.359.000 USD, chiếm 42,33% startup và 0,69% vốn. Đây là phân bổ vốn trong mẫu, chưa đo hiệu quả sử dụng vốn.
2. **Failure rate khác nhau giữa các nguồn.** Cùng trạng thái không lọc: VC Series A+ failed 4.683/5.653 = 82,84%, Bootstrapped 11.887/20.318 = 58,50%; chênh lệch **24,34 điểm phần trăm**.
3. **Chênh lệch còn xuất hiện trong cùng ngành.** Lọc tech_saas, không lọc năm: VC Series A+ failed 785/929 = 84,50%, Bootstrapped 1.961/3.268 = 60,01%; chênh lệch **24,49 điểm phần trăm**. Ở trạng thái mặc định, VC Series A+ cao hơn Bootstrapped trong cả 11 ngành; N nhỏ nhất của 44 ô là 270.

Dữ liệu **mô phỏng**, chỉ cho phép mô tả liên hệ; không chứng minh nhân quả, nhu cầu xã hội hay hiệu quả đầu tư ngoài thực tế. Funding_path là nhãn nhóm, không phải lịch sử vòng vốn. Tổng vốn không phải ROI, định giá, vốn mất hoặc dòng tiền phát sinh theo năm thành lập. Lọc năm không có nghĩa các startup đã được theo dõi đủ năm năm; không dùng survived_5y để khẳng định điều đó.

## 6. Cách mở, chỉnh sửa và demo

1. Mở [PBIX](../../Reports/PowerBI/PBI01.pbix) bằng Power BI Desktop. File chứa dữ liệu Import, Power Query, model, DAX và visual; có thể xem/sửa mà không dựng lại.
2. Nếu cần Refresh, vào **Data source settings**, đổi server đúng máy, giữ database `StartupSurvival_DW`, tự xác thực Windows. Không reset kho hoặc chạy lại ETL chỉ để mở báo cáo.
3. Kiểm tra KPI All/All: **48.000; 77,164 tỷ USD; 111,0 nghìn USD; 31.587; 65,81%**. Sau đó đọc biểu đồ funding và heatmap trong cùng ngành.
4. Lọc tech_saas, rồi thêm năm 2017: **N=538, failed=368, rate=68,40%**; vẫn giữ bốn funding. Click thanh/ô heatmap để kiểm tra nhóm tham chiếu, sau đó xóa lọc và đối chiếu mặc định.
5. Sau chỉnh sửa, lưu vào PBIX chính và mở lại. Khi đổi công thức/nguồn, tính lại bảng đối chứng; chỉ ghi Đạt cho kiểm tra đã thực hiện.

Bố cục một trang **1280 × 800**, Segoe UI, chữ đen, nền trắng; không Shadow/khung ngoài visual. Hai màu thanh: startup `#CBDDEB`, vốn và failed `#8FB4CF`. Bảng có lưới đen 1px; các cạnh chung chỉ vẽ một lần. Thiết lập chi tiết nằm trong phần mở rộng cuối tài liệu.

## 7. Kiểm tra và việc còn lại

Ngày 05/11/2026 đã thao tác lại slicer năm 2008/2021, khôi phục All/All, hiển thị tooltip Bootstrapped và mở lại PBIX. Đối chiếu đạt: 39 hạng mục dữ liệu, 1.400 giá trị SQL/Python, 1.057 giá trị DAX từ model vừa mở và 591 hạng mục số đọc từ UI (gồm bằng chứng cũ và mới). DW hiện tại khớp toàn bộ 48.000 dòng × 19 trường = 912.000 giá trị với snapshot 03/11; không cần xuất bản sao dữ liệu mới.

| Hạng mục | Kỳ vọng | Thực tế | Kết quả | Bằng chứng cục bộ |
| --- | --- | --- | --- | --- |
| KPI, funding, heatmap mặc định | Khớp nguồn; đủ 4 funding, 44 ô | Đã đối chiếu số hiển thị với SQL | Đạt | SQL/Python/DAX; 01_MacDinh.jpg |
| Lọc đơn và tổ hợp | Khớp mục 4.1; giữ funding | Đã thử tech_saas và tech_saas + 2017 | Đạt | 03_Loc_Nganh_TechSaaS.jpg; 04_Loc_TechSaaS_2017.jpg |
| Click ba visual | Giữ KPI và các nhóm so sánh | Đã click hai biểu đồ và một ô heatmap | Đạt | Log UI; 02_Click_Bootstrapped.jpg |
| Xóa lọc | Trở về All/All | Khôi phục KPI mặc định | Đạt | 05_XoaLoc_VeMacDinh.jpg |
| Không dữ liệu | N/F=0; tỷ lệ/vốn/median trống | Đã thử year=1900, sau đó gỡ lọc kiểm thử | Đạt | 06_KhongCoDuLieu_1900.jpg |
| Lưu/mở lại, trình bày | Mở được; chữ đen; đủ viền/nhãn | PBIX mở lại; người dùng xác nhận đường kẻ | Đạt | 07_MoLai_PBIX.jpg; xác nhận 04/11/2026 |
| Tooltip | Đúng N, failed, vốn của nhóm; đọc được | Bong bóng Bootstrapped: N=20.318; failed=11.887; vốn=530.359.000 USD; median=20.000 USD | Đạt | 10_Tooltip_Bootstrapped.jpg; tooltip_bootstrapped_AX.txt |
| Slicer năm 2008/2021 | KPI, bốn funding, 44 ô khớp đối chứng | Đã thao tác từng năm trên slicer; 2008: N=3.332, F=2.165, 64,98%; 2021: N=3.482, F=2.310, 66,34% | Đạt | 08_Nam_2008.jpg; 09_Nam_2021.jpg; log UI hai năm |
| Schema visual 2.14 | Kiểm tra bằng schema công khai | Chạy lại 05/11: 4 metadata đạt; 11 visual không kiểm tra được vì HTTP 404. PBIX vẫn mở/render; định nghĩa report trong PBIX khớp source | Giới hạn bên ngoài, chưa xác thực schema visual | pbir_schema_validation.json; acceptance_20261105.json |

PBI01 không phân dải điểm nên không có biên phân nhóm cần thử. Ảnh 08_Nam_2008.jpg, 09_Nam_2021.jpg, 10_Tooltip_Bootstrapped.jpg và 11_MoLai_SauKiemTra.jpg cùng log mới được lưu tại thư mục bằng chứng cục bộ. Các ảnh lọc cũ vẫn chứng minh số liệu ở thời điểm chụp.

**Kết luận nghiệm thu 05/11/2026:** đủ ba visual, KPI, slicer, đối chứng, tương tác, ảnh, nhận xét và hướng dẫn tái tạo; không còn sai khác ảnh hưởng kết quả trong phạm vi đã thử. Chuyển PBI02 theo kế hoạch. HTTP 404 của schema không được ghi thành lỗi visual hoặc Đạt schema. Đã mở lại PBIX và xác nhận bố cục/KPI. File có lần lưu native sau phiên thử; 15 định nghĩa report trong PBIX vẫn khớp source, hash hiện tại được ghi trong acceptance_20261105.json. Ảnh 08–09 dùng chứng minh bộ lọc; ảnh 10 dùng chứng minh tooltip; ảnh 11 là bố cục gốc sau mở lại.

## Phần kỹ thuật mở rộng

<details>
<summary><strong>SQL nguồn và DAX đang dùng — mở khi cần tái tạo</strong></summary>

Kết nối database `StartupSurvival_DW`, chế độ Import, dùng SELECT sau. Đổi tên query thành `Startup`. Truy vấn giữ 19 trường dùng chung cho sáu bài.

```sql
-- Read-only source query for Power BI Import and Looker snapshot.
-- Connect to StartupSurvival_DW before executing; one row per startup_id.
-- Check row count and uniqueness after execution before authoring visuals.
SELECT
    f.startup_id,
    i.industry,
    t.founding_year,
    u.funding_path,
    r.founder_prior_exits,
    r.domain_experience_years,
    r.technical_cofounder,
    e.did_customer_validation,
    e.premature_scaling,
    o.outcome,
    o.failure_reason,
    f.total_raised_usd,
    f.monthly_burn_rate,
    f.runway_months,
    f.product_market_fit_score,
    f.unit_economics_score,
    f.cofounder_conflict,
    f.team_completeness,
    f.failed
FROM dbo.Fact_Startup AS f
INNER JOIN dbo.Dim_Industry AS i ON i.industry_key = f.industry_key
INNER JOIN dbo.Dim_Time AS t ON t.time_key = f.time_key
INNER JOIN dbo.Dim_Funding AS u ON u.funding_key = f.funding_key
INNER JOIN dbo.Dim_Founder AS r ON r.founder_key = f.founder_key
INNER JOIN dbo.Dim_Execution AS e ON e.execution_key = f.execution_key
INNER JOIN dbo.Dim_Outcome AS o ON o.outcome_key = f.outcome_key;
```

Bảng Funding có bốn dòng như mục 2. Tạo từng measure riêng trong Startup; các công thức dưới đây được chép từ model nguồn hiện tại:

```dax
N = COALESCE(DISTINCTCOUNT(Startup[startup_id]), 0)

Failed count = COALESCE(SUM(Startup[failed]), 0)

Failure rate = DIVIDE([Failed count], [N])

Total capital USD = SUM(Startup[total_raised_usd])

Median capital USD = MEDIAN(Startup[total_raised_usd])

Total capital billion USD = DIVIDE([Total capital USD], 1000000000)

Median capital thousand USD = DIVIDE([Median capital USD], 1000)

Startup share = DIVIDE([N], CALCULATE([N], REMOVEFILTERS(Funding)))

Capital share = DIVIDE([Total capital USD], CALCULATE([Total capital USD], REMOVEFILTERS(Funding)))

Heat cell = IF([N] = 0, BLANK(), FORMAT([Failure rate], "0.0%") & " | " & FORMAT([Failed count], "0") & "/" & FORMAT([N], "0"))

Heat color = VAR r = [Failure rate] RETURN IF(ISBLANK(r), "#FFFFFF", SWITCH(TRUE(), r < 0.2, "#F1F6FA", r < 0.4, "#E2EDF5", r < 0.6, "#D0E1EE", r < 0.8, "#B7D0E3", "#8FB4CF"))

Heat font = "#000000"
```

Định dạng N/Failed count là số nguyên; ba tỷ lệ là Percentage hai số lẻ; vốn tỷ USD ba số lẻ, median nghìn USD một số lẻ. Heat cell là văn bản; màu nền/font dùng Field value của Heat color/Heat font. Filter context và Data state còn trong model nhưng không đặt lên trang.

</details>

<details>
<summary><strong>Gán trường, tọa độ và định dạng — mở khi sửa bố cục</strong></summary>

| Visual | Gán trường |
| --- | --- |
| Slicer Dropdown | Startup[industry]; Startup[founding_year] |
| Năm Card một giá trị | N; Total capital billion USD; Median capital thousand USD; Failed count; Failure rate |
| Clustered bar failure rate | Y: Funding[Funding label]; X: Failure rate; tooltip N, Failed count, Total capital USD, Median capital USD |
| Clustered bar hai tỷ trọng | Y: Funding[Funding label]; X: Startup share và Capital share; legend dưới |
| Matrix | Rows: Startup[industry]; Columns: Funding[Funding label]; Values: Heat cell; tắt subtotals/grand totals |

Chọn visual → **Format visual → General → Properties → Position / Size**. Chọn đối tượng visual, không chọn nền trang.

| Thành phần | X | Y | Width | Height |
| --- | ---: | ---: | ---: | ---: |
| Tiêu đề | 32 | 8 | 1216 | 60 |
| Slicer ngành | 32 | 76 | 596 | 88 |
| Slicer năm | 652 | 76 | 596 | 88 |
| KPI N | 32 | 176 | 232 | 72 |
| KPI tổng vốn | 278 | 176 | 232 | 72 |
| KPI vốn trung vị | 524 | 176 | 232 | 72 |
| KPI số failed | 770 | 176 | 232 | 72 |
| KPI tỷ lệ failed | 1016 | 176 | 232 | 72 |
| Thanh failure rate | 32 | 264 | 476 | 192 |
| Thanh hai tỷ trọng | 32 | 472 | 476 | 304 |
| Heatmap | 532 | 264 | 716 | 512 |

Cỡ chữ: tiêu đề báo cáo 24 Bold; tiêu đề visual 14 Bold; tiêu đề KPI 12 Regular; giá trị KPI 26; nhãn/matrix 12; dropdown 16. Card legacy: Category label Off, Title On, Display units None. Viền matrix: Column headers bỏ Bottom; Row headers bỏ Right; Values giữ cạnh chung để tránh chồng nét.

</details>
