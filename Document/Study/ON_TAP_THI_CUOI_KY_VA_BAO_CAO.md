# Ôn thi cuối kỳ và chuẩn bị báo cáo IS217 từ số 0

Tài liệu chia hai mục tiêu: **ôn thi cuối kỳ theo format đề** (mục 3–6) và **ôn báo cáo đồ án** (mục 1–2, 7 và [tài liệu bảo vệ chuyên sâu](ON_TAP_BAO_VE_DO_AN.md)). Dùng [trang ôn tập tương tác](ON_TAP_TUONG_TAC.html) để học bằng bài tập và tự trả lời. Ba đề gốc: [2017–2018](Exams/DeThiCuoiKy__HK1-2017-2018_De1.pdf), [2023–2024](Exams/DeThiCuoiKy__HK2-2023-2024.pdf), [2025–2026](Exams/DeThiCuoiKy_KhoDLOLAP_HK1-20252026-DeChinhThuc.pdf). Các lược đồ, tên Cube và dữ liệu mẫu trong **lời giải dưới đây là phương án tự đề xuất để luyện thi**, không phải đáp án chính thức hay Cube đã triển khai.

## 1. Học từ đầu: toàn bộ môn học trong một câu chuyện

Một doanh nghiệp có nhiều dòng dữ liệu rời rạc. **Kho dữ liệu** gom và chuẩn hóa chúng để trả lời câu hỏi phân tích. **ETL** lấy dữ liệu, biến đổi, nạp vào kho. **OLAP** cho phép nhìn cùng một con số theo nhiều góc: năm, ngành, địa điểm... **Cube** là mô hình nhiều chiều phục vụ cách nhìn đó; **MDX** là ngôn ngữ hỏi Cube. Báo biểu biến kết quả thành hình dễ đọc. Đồ án của nhóm áp dụng chuỗi này vào 48.000 startup:

`CSV → Python làm sạch → SSIS nạp → SQL Server DW → SSAS Cube/MDX → Power BI, Looker → khai phá dữ liệu`.

| Thuật ngữ | Hiểu bằng lời thường | Câu hỏi tự kiểm |
|---|---|---|
| Grain | Một dòng bảng Fact đại diện **chính xác cho cái gì**. | Một startup, một tour, hay một lượt khách tham gia tour? |
| Fact | Bảng ghi sự kiện cần đếm/cộng, giữ khóa nối đến các chiều. | Ta đang đếm sự kiện nào? |
| Dimension | Bảng mô tả để chia nhóm/lọc, như thời gian, ngành, người hướng dẫn. | Muốn xem số theo yếu tố nào? |
| Measure | Con số cần tính: số tour, doanh thu, tỷ lệ. | Cộng, đếm, hay lấy tỷ số của những gì? |
| Star schema | Fact ở giữa, các Dimension tỏa xung quanh như hình sao. | Mỗi khóa của Fact trỏ đến chiều nào? |
| Surrogate key | Mã nội bộ của kho, ví dụ `time_key`, tách khỏi mã nguồn. | Khi tên/thuộc tính nguồn đổi, khóa kho có ổn định không? |
| Hierarchy | Bậc xem từ rộng đến hẹp: Năm → Quý → Tháng. | Có thể khoan từ bậc nào xuống bậc nào? |
| Roll-up / Drill-down | Gộp lên / đi sâu xuống trong phân cấp. | Từ quý lên năm hay từ năm xuống quý? |
| Slice / Dice | Chọn một lát / chọn nhiều điều kiện để xem một phần Cube. | Lọc năm 2023, hoặc năm 2023 + địa điểm Hà Nội? |
| Pivot | Đổi trục hàng/cột để nhìn lại cùng số liệu. | Đổi ngành từ hàng sang cột có làm đổi tổng không? |
| MDX member / set / tuple | Một thành viên, một tập thành viên, một tọa độ gồm nhiều chiều. | `[Time].[Year].&[2023]` là một thành viên. |
| ETL / SSIS / SSAS | Quy trình lấy-biến đổi-nạp / công cụ làm ETL / công cụ dựng Cube của Microsoft. | SSIS nạp dữ liệu; SSAS xử lý Cube. |

**Ví dụ grain rất quan trọng:** `FactTour` một dòng/tour ⇒ `SUM(Tour Count)` là số tour. Nếu nối thẳng bảng `NHOM` (một dòng/khách/tour), một tour có 5 khách sẽ thành 5 dòng và bị đếm 5 lần. Muốn tính doanh thu theo khách, tạo `FactThamGia` riêng ở grain một khách tham gia một tour. Hai loại sự kiện không được trộn khi cộng.

**Quy tắc tỷ lệ:** tính `SUM(tử số) / SUM(mẫu số)` ở đúng nhóm đang xem. Ví dụ 10/100 và 9/10 có tỷ lệ 10% và 90%; tỷ lệ chung là 19/110 = 17,27%, không phải trung bình 50%.

## 2. Lộ trình ôn gấp trước báo cáo

1. **15 phút:** học thuộc luồng dữ liệu ở mục 1; mở [tổng quan đồ án](ON_TAP_BAO_VE_DO_AN.md#1-đồ-án-trong-một-trang). Tự nói lại mà không nhìn tài liệu.
2. **25 phút:** đọc mục 2–5 của tài liệu bảo vệ. Với mỗi bước, trả lời: đầu vào là gì, xử lý gì, đầu ra là gì, kiểm bằng gì. Nhớ `Fact_Startup` một dòng/startup, 6 Dimension, 48.000 dòng Fact.
3. **30 phút:** đọc mục 6–7 và 10 của tài liệu bảo vệ; gõ lại một câu MDX đơn giản, một `TopCount`, một drill-down. Tra đúng tên metadata; đừng học thuộc câu truy vấn dài.
4. **20 phút:** đọc mục 11–14, tập nói 3 phát hiện và 3 hạn chế. Nhớ 48.000 startup, 31.587 thất bại, tỷ lệ 65,81%; Logistic Regression test ROC-AUC 0,7233. Đây là số từ tài liệu dự án, không phải số của đề thi cũ.
5. **30–45 phút:** giải lại mục 4–5 dưới đây trên giấy, che lời giải. Ưu tiên grain, 3 measure, top, drill-down, biểu diễn kết quả mẫu.

**Bài nói 90 giây:** “Nhóm phân tích khả năng sống sót của 48.000 startup. Dữ liệu CSV được làm sạch, SSIS nạp vào kho hình sao gồm một Fact ở mức một startup và sáu Dimension. SSAS dựng Cube để phân tích theo thời gian, ngành, vốn, nhà sáng lập, thực thi và kết cục; MDX và Excel Pivot kiểm các truy vấn. Power BI và Looker trình bày kết quả; chương khai phá so sánh ba mô hình và chọn Logistic Regression theo ROC-AUC. Trong mẫu, 31.587 startup thất bại, khoảng 65,81%. Dữ liệu là mô phỏng nên đây là mối liên hệ quan sát, không chứng minh nguyên nhân.”

**Khi bị hỏi sâu:** nói theo thứ tự *định nghĩa → vị trí trong đồ án → ví dụ số/câu truy vấn → giới hạn*. Ví dụ “Grain là ý nghĩa một dòng Fact; `Fact_Startup` có một dòng cho một startup; vì thế đếm startup không bị nhân khi nối đúng khóa; nếu nối sai tạo trùng, các tỷ lệ sẽ sai”. Chỉ nói “đã chạy/đã nghiệm thu” nếu chỉ được bằng chứng cụ thể trong tài liệu dự án.

## 3. Khuôn làm bài thi 90 phút

Ba đề gốc đều yêu cầu thiết kế kho + ít nhất 3 độ đo + 3 MDX + **tự cho dữ liệu mẫu và tính kết quả**; hai đề 2023–2024 và 2025–2026 còn có 2 câu MDX bắt buộc. Không có dữ liệu mẫu thì không thể suy ra con số kết quả từ đề: phải tự dựng một mẫu nhất quán.

1. Gạch chân sự kiện cần đếm, chọn grain trước khi đặt bảng. Viết một câu “một dòng Fact = ...”.
2. Vẽ Fact và Dim; ghi khóa và phân cấp thời gian. Nêu cách xử lý quan hệ nhiều-nhiều nếu có.
3. Ghi ít nhất ba measure với **hàm cụ thể**: `SUM(1)` cho số sự kiện, `SUM(Gia)` cho tiền, `SUM(Gia)/SUM(1)` cho trung bình. Phân biệt cộng được với tỷ lệ phải tính lại.
4. Viết MDX theo khung `SELECT {measure} ON COLUMNS, {members} ON ROWS FROM [Cube] WHERE (slicer)`. `TopCount(set, n, measure)` chọn top; `.Children` đi xuống một bậc. `NON EMPTY` chỉ bỏ hàng không có dữ liệu, không thay điều kiện lọc.
5. Tạo 4–10 dòng dữ liệu mẫu, cộng tay từng ô, ghi rõ khi có hòa hạng và quý không có dữ liệu. Kiểm tổng hàng = tổng Fact tương ứng.

**Phân bổ thời gian gợi ý:** 20 phút thiết kế, 20 phút measure và truy vấn tự chọn, 20 phút truy vấn bắt buộc, 20 phút dữ liệu và bảng kết quả, 10 phút rà grain/tổng/tên. Đề 2017–2018 có 5 câu trắc nghiệm; nên làm trước trong khoảng 5 phút.

### Đối chiếu 11 ảnh cô chữa ngày bạn gửi

| Nội dung trong ảnh | Lời giải trước | Sau đối chiếu |
|---|---|---|
| Đề bất động sản: cô vẽ Fact bán ở giữa, các Dim BĐS, công ty, khách hàng, thời gian; có phân cấp thời gian. | Đã chọn đúng chủ đề và bốn chiều nhưng chỉ mô tả bằng chữ. | Ghi rõ khóa và các cấp `Năm → Quý → Tháng → Ngày` ở mục 4.2. |
| Cô viết measure bằng `SUM`, `COUNT`, `AVG` trên các cột của Fact. | Có `SUM` và trung bình `SUM/COUNT`, nhưng chưa nêu `AVG` theo cách cô trình bày. | Bổ sung `AVG(GiaThoaThuan)` khi giá không NULL; chỉ rõ cách tính lại trung bình sau khi gộp. |
| Cô minh họa `DrillDownLevel` trên phân cấp ngày bán và chạy trong SSMS. | Dùng `.Children`, cùng ý tưởng drill-down nhưng không giống mẫu cô dạy. | Đổi câu mẫu 2017 sang `DrillDownLevel`. |
| Đề du lịch: lược đồ có khách, tour, hướng dẫn viên, điểm đến, ngày, loại hình; truy vấn top theo quý và top HDV hai năm. | Đề xuất hai Fact để tránh đếm lặp tour, nhưng chưa giải theo cách một Fact thường vẽ trên bảng. | Mục 5.1 đưa ra **một Fact ở grain lượt tham gia** và measure `DISTINCTCOUNT(MaTour)`; hai Fact là phương án mở rộng. |

Ảnh chụp bảng có chữ nhỏ và bị lóa ở vài vị trí, nên **không thể xác nhận chính xác mọi tên cột/tên Cube hay từng ký tự MDX cô viết**. Những chỗ đó được đối chiếu với PDF đề gốc và đánh dấu là thiết kế/cú pháp đề xuất, không chép thành “đáp án cô” khi chưa đọc rõ.

## 4. Đề HK1 2017–2018: bất động sản — lời giải tham khảo

### 4.1. Trắc nghiệm

| Câu | Chọn | Vì sao |
|---|---|---|
| 1 | A | OLAP dùng mô hình đa chiều. |
| 2 | C | Metadata Cube có thể dựa trên star **hoặc** snowflake schema. Cách hỏi “source of metadata” hơi rộng; đáp án theo các lựa chọn là C. |
| 3 | C | Kho dữ liệu tổ chức quanh chủ đề quan trọng; không phải nơi người dùng cuối cập nhật giao dịch. |
| 4 | B | Data Source → Data Source View → Dimensions → Cube → Deploy/Process. Trong giao diện SSAS có thể tạo Cube trước Dimensions rồi chỉnh tiếp, nhưng theo trình tự đáp án của đề chọn B. |
| 5 | C | Một bản ghi Dim có thể được nhiều dòng Fact tham chiếu: 1–n từ Dim sang Fact. |

### 4.2. Câu 1: thiết kế kho và measure

Chọn chủ đề **phân tích bán bất động sản**, giống sơ đồ cô minh họa. `FactBan` có grain **một giao dịch bán (`Ban.ID`)**. Fact giữ `Ban.ID`, `BDSKey`, `KHKey`, `CTKey`, `NgayBanKey`, `GiaDeNghi`, `GiaThoaThuan`. Các chiều: `DimBatDongSan` (loại, diện tích, thành phố BĐS, số phòng), `DimKhachHang` (thông tin khách), `DimCongTy` (thông tin công ty), `DimNgayBan` (ngày, tháng, quý, năm; hierarchy `Năm → Quý → Tháng → Ngày`). Mỗi khóa Fact trỏ tới đúng một dòng Dim. Không dùng `ChoThue` trong Fact này vì cho thuê có grain và giá theo tháng khác.

| Measure | Định nghĩa từ FactBan | Ý nghĩa |
|---|---|---|
| Số giao dịch | `COUNT(Ban.ID)` | Số lần bán, **không phải số BĐS duy nhất**. |
| Doanh số thỏa thuận | `SUM(GiaThoaThuan)` | Tổng tiền bán thực tế. |
| Tổng chênh lệch | `SUM(GiaDeNghi-GiaThoaThuan)` | Tổng tiền giảm so với giá đề nghị. |
| Giá bán bình quân | `AVG(GiaThoaThuan)` khi giá không NULL; tương đương `SUM(GiaThoaThuan)/COUNT(GiaThoaThuan)` | Calculated measure; không cộng các giá bình quân con. |

Tên Cube giả định `[RealEstate Sales]`; Dimension và Measure trong MDX sau **phải được tạo đúng tên này** nếu chạy trên SSAS.

### 4.3. Câu 2: ba truy vấn MDX

**Truy vấn 1 — doanh số và số giao dịch theo thành phố BĐS.**

```mdx
SELECT {[Measures].[Sale Count], [Measures].[Agreed Sales]} ON COLUMNS,
       NON EMPTY [Property].[City].[City].Members ON ROWS
FROM [RealEstate Sales];
```

**Truy vấn 2 — loại BĐS có doanh số lớn nhất; đáp ứng TopCount.**

```mdx
SELECT {[Measures].[Agreed Sales]} ON COLUMNS,
       TopCount([Property].[Type].[Type].Members, 1,
                [Measures].[Agreed Sales]) ON ROWS
FROM [RealEstate Sales];
```

**Truy vấn 3 — drill-down từ năm 2023 xuống quý; yếu tố là thời gian.** Theo mẫu cô dùng `DrillDownLevel`. Hierarchy `[Calendar]` có các level Year → Quarter → Month → Date; nếu dùng tên tiếng Việt trong Cube, thay bằng tên metadata thật.

```mdx
SELECT {[Measures].[Sale Count], [Measures].[Agreed Sales]} ON COLUMNS,
       DrillDownLevel({[Date].[Calendar].[Year].&[2023]}) ON ROWS
FROM [RealEstate Sales];
```

### 4.4. Câu 3: dữ liệu mẫu và kết quả tính tay

Đơn vị tiền: **triệu đồng**. Mẫu FactBan sau khi nối Dim:

| Ban.ID | Thành phố BĐS | Loại | Ngày bán | Giá đề nghị | Giá thỏa thuận |
|---|---|---|---|---:|---:|
| B1 | TP.HCM | Căn hộ | 2023-01-10 | 110 | 100 |
| B2 | TP.HCM | Biệt thự | 2023-04-05 | 330 | 300 |
| B3 | Hà Nội | Căn hộ | 2023-02-15 | 160 | 150 |
| B4 | Hà Nội | Biệt thự | 2023-04-20 | 270 | 250 |

| Truy vấn | Kết quả | Kiểm nhanh |
|---|---|---|
| 1 | TP.HCM: **2 giao dịch, 400**; Hà Nội: **2, 400** | Tổng 4 giao dịch, 800. |
| 2 | Biệt thự: **550** | Căn hộ 250, nên top 1 là biệt thự. |
| 3 | 2023: **4, 800** → Q1: **2, 250**; Q2: **2, 550** | Q1 + Q2 = năm 2023; Q3/Q4 không có dòng. |

## 5. Đề HK2 2023–2024: du lịch — lời giải tham khảo

### 5.1. Câu 1: thiết kế lược đồ và tránh đếm lặp tour

Ảnh cô chữa trình bày một Fact trung tâm và các chiều khách, hướng dẫn viên, điểm đến, thời gian, loại hình. Một cách triển khai **một Fact** bám bố cục đó là `FactDuLich` ở grain **một lượt khách tham gia một tour**, khóa tự nhiên `(MaTour, MaKDL)` lấy từ `NHOM`. Nối `NHOM` với `TOURDULICH` để lấy `NgayDi`, `MaHDV`, `MaDiemDen`, `MaLoaiHinhDL`; Fact giữ `MaTour`, khóa đến `DimKhachDuLich`, `DimHuongDanVien`, `DimDiemDen`, `DimLoaiHinh`, `DimNgay` (`Năm → Quý → Tháng → Ngày`) và `GiaTour`. `MaTour` là mã giao dịch giữ trong Fact để đếm tour duy nhất.

| Measure | Hàm trên FactDuLich | Tại sao |
|---|---|---|
| Số lượt tham gia | `COUNT(*)` hoặc `COUNT(MaKDL)` | Đếm mỗi dòng khách/tour. |
| Doanh thu | `SUM(GiaTour)` | Mỗi dòng là giá của một khách; cộng được. |
| **Số tour** | **`DISTINCTCOUNT(MaTour)`** (aggregation DistinctCount trong SSAS) | Một tour nhiều khách chỉ đếm một lần. Đây là measure cho mọi truy vấn “số tour” của đề. |
| Giá vé bình quân | `SUM(GiaTour)/COUNT(*)` | Tính lại theo tổng, không cộng các trung bình. |

**Lỗi quan trọng cần tránh:** `COUNT(MaTour)` trên Fact grain khách/tour trả **số lượt tham gia**, không phải số tour. Nếu cô chọn grain **một dòng/tour**, có thể dùng `COUNT(MaTour)` cho số tour nhưng phải tính doanh thu khách từ Fact khác hoặc tổng hợp `NHOM` trước khi nạp. Thiết kế hai Fact (`FactTour` một tour, `FactThamGia` một khách/tour) trong lời giải cũ **không sai về nguyên lý**, nhưng dài hơn format một Fact cô vẽ. Ở bài thi, ghi một grain và hàm đếm nhất quán với grain đó.

### 5.2. Câu 2: ba MDX tự chọn, không trùng hai câu 3

Cube giả định `[Travel]`. `[Measures].[Tour Count]` được định nghĩa bằng `DISTINCTCOUNT(MaTour)` như mục 5.1. Các tên `[Date]`, `[Tour Type]`, `[Destination]`, `[Guide]` là tên thiết kế đề xuất; thay bằng tên metadata thật khi triển khai. Dữ liệu mẫu ở mục 5.4.

**Truy vấn A — số tour theo loại hình trong toàn bộ mẫu.**

```mdx
SELECT {[Measures].[Tour Count]} ON COLUMNS,
       NON EMPTY [Tour Type].[Type].[Type].Members ON ROWS
FROM [Travel];
```

**Truy vấn B — Top 2 điểm đến có nhiều tour nhất.**

```mdx
SELECT {[Measures].[Tour Count]} ON COLUMNS,
       TopCount([Destination].[Name].[Name].Members, 2,
                [Measures].[Tour Count]) ON ROWS
FROM [Travel];
```

**Truy vấn C — drill-down Năm → Quý theo thời gian.**

```mdx
SELECT {[Measures].[Tour Count]} ON COLUMNS,
       DrillDownLevel({[Date].[Calendar].[Year].&[2022],
                       [Date].[Calendar].[Year].&[2023]}) ON ROWS
FROM [Travel];
```

### 5.3. Câu 3: hai MDX bắt buộc

**3a. Với mỗi quý năm 2023, top 2 loại hình theo số tour.** `Generate` duyệt từng quý; `TopCount` tính trong ngữ cảnh của chính quý đó. Tuple `(quý, loại hình)` tránh mất nhãn quý khi kết quả gộp thành một trục.

```mdx
SELECT {[Measures].[Tour Count]} ON COLUMNS,
       Generate(
         [Date].[Calendar].[Year].&[2023].Children,
         CrossJoin(
           { [Date].[Calendar].CurrentMember },
           TopCount(
             NONEMPTY([Tour Type].[Type].[Type].Members,
                      ([Measures].[Tour Count], [Date].[Calendar].CurrentMember)),
             2,
             ([Measures].[Tour Count], [Date].[Calendar].CurrentMember)
           )
         )
       ) ON ROWS
FROM [Travel];
```

Nếu công cụ SSAS không chấp nhận `CurrentMember` khi dùng trong tập `Generate`, đặt tập quý và phần TopCount trong `WITH SET` có ngữ cảnh rõ, hoặc trình bày thuật toán “với từng quý q, `TopCount(types,2,(Tour Count,q))`” và kiểm lại trên Cube. Không lấy `TopCount(types,2,Tour Count)` một lần cho cả năm: nó không trả top **riêng từng quý**. Quý rỗng không có top 2; khi hòa hạng, `TopCount(...,2,...)` chỉ chọn hai theo thứ tự Cube.

**3b. Top 3 HDV theo tổng số tour trong hai năm 2022 và 2023.** Hiểu “trong cả hai năm” là **cộng số tour của hai năm**, không buộc HDV phải có tour ở từng năm. Nếu giảng viên muốn điều kiện có tour ở *mỗi* năm, thêm `FILTER` kiểm hai năm đều > 0.

```mdx
WITH MEMBER [Measures].[Tours 2022 2023] AS
  SUM({[Date].[Calendar].[Year].&[2022],
       [Date].[Calendar].[Year].&[2023]}, [Measures].[Tour Count])
SELECT {[Measures].[Tours 2022 2023]} ON COLUMNS,
       TopCount([Guide].[Name].[Name].Members, 3,
                [Measures].[Tours 2022 2023]) ON ROWS
FROM [Travel];
```

### 5.4. Câu 4: dữ liệu mẫu và kết quả của **cả năm** truy vấn

Mỗi dòng sau là **một khách tham gia một tour** trong `FactDuLich`. `T1` có hai khách để thấy rõ `COUNT(MaTour)=10` sẽ sai, còn `DISTINCTCOUNT(MaTour)=9` là đúng. Đơn vị `GiaTour` là giả định để minh họa.

| Tour | Khách | Ngày đi | Quý | Loại hình | HDV | Điểm đến | GiaTour |
|---|---|---|---|---|---|---|---:|
| T1 | K1 | 2022-01-10 | Q1 | Văn hóa | A | D1 | 100 |
| T1 | K10 | 2022-01-10 | Q1 | Văn hóa | A | D1 | 110 |
| T2 | K2 | 2022-07-10 | Q3 | Sinh thái | B | D2 | 100 |
| T3 | K3 | 2023-01-10 | Q1 | Văn hóa | A | D1 | 100 |
| T4 | K4 | 2023-02-10 | Q1 | Văn hóa | B | D1 | 100 |
| T5 | K5 | 2023-03-10 | Q1 | Sinh thái | A | D2 | 100 |
| T6 | K6 | 2023-04-10 | Q2 | Sinh thái | A | D2 | 100 |
| T7 | K7 | 2023-05-10 | Q2 | Nghỉ dưỡng | C | D3 | 100 |
| T8 | K8 | 2023-07-10 | Q3 | Thể thao | B | D1 | 100 |
| T9 | K9 | 2023-10-10 | Q4 | Khám phá | C | D3 | 100 |

| Truy vấn | Kết quả mẫu |
|---|---|
| A | Văn hóa **3**, Sinh thái **3**, Nghỉ dưỡng **1**, Thể thao **1**, Khám phá **1**. Tổng 9. |
| B | D1 **4**, D2 **3** (D3 có 2); top 2 = D1, D2. |
| C | 2022 **2** → Q1 **1**, Q3 **1**; 2023 **7** → Q1 **3**, Q2 **2**, Q3 **1**, Q4 **1**. |
| 3a | 2023 Q1: Văn hóa **2**, Sinh thái **1**; Q2: Sinh thái **1**, Nghỉ dưỡng **1**; Q3: Thể thao **1**; Q4: Khám phá **1**. |
| 3b | A **4** (T1,T3,T5,T6), B **3** (T2,T4,T8), C **2** (T7,T9). |

**Tự kiểm:** Fact có **10 lượt tham gia**, **9 tour khác nhau**, doanh thu **1.010**; 2022 có 2 tour + 2023 có 7 tour = 9. Tổng số tour theo loại hình, điểm đến và HDV đều bằng 9 vì mỗi tour thuộc đúng một loại/điểm đến/HDV. Câu 3a của Q3/Q4 chỉ có một loại hình nên không tự bịa loại hình thứ hai có 0 tour.

## 6. Đề HK1 2025–2026: bán sách — đối chiếu bài cô sửa và lời giải luyện thi

Đề [bán sách](Exams/DeThiCuoiKy_KhoDLOLAP_HK1-20252026-DeChinhThuc.pdf) cho `KHACHHANG`, `SACH`, `KHUYENMAI`, `BAN`; 90 phút, không tài liệu. Ảnh cô sửa cho thấy một Fact bán ở giữa bốn Dim (khách, sách, khuyến mãi, ngày), ba measure dùng `SUM`, và MDX dùng `Generate`, `TopCount`, `DrillDownLevel`. Ảnh 480×360, vài chữ trên bảng bị lóa: **tên Cube/tên measure trong các ví dụ dưới là tên giả định nhất quán để luyện**, không khẳng định chép đúng từng ký tự cô viết.

### 6.1. Câu 1 (3 điểm): thiết kế kho và ít nhất ba measure

Chủ đề là **bán sách theo khách, sách, khuyến mãi, thời gian**. Chọn grain: **một dòng `BAN` ứng với một dòng sách được bán trong một hóa đơn**. `SOHD` có thể xuất hiện ở nhiều dòng nếu hóa đơn chứa nhiều sách; đề không cho mã dòng hóa đơn, nên không tự nhận `SOHD` là khóa duy nhất của Fact.

| Bảng | Khóa và dữ liệu cần giữ | Vai trò |
|---|---|---|
| `Fact_Ban` | Khóa đến bốn Dim; giữ `SOHD`, `SOLUONG`, `DONGIA`, `TIENKHUYENMAI`, `TIENTHANHTOAN` | Mỗi dòng là một dòng bán sách. |
| `Dim_KhachHang` | `MaKH`, tên, thành phố, địa chỉ, số điện thoại, email | Phân tích theo thành phố → khách hàng. |
| `Dim_Sach` | `MaSach`, tên sách, tác giả, nhà xuất bản | Phân tích theo sách, tác giả, NXB. |
| `Dim_KhuyenMai` | `MaKM`, tên, phần trăm, loại khuyến mãi | Phân tích theo chương trình. |
| `Dim_Ngay` | khóa ngày, ngày, tháng, quý, năm | Hierarchy `Năm → Quý → Tháng → Ngày`; mã tháng nên chứa cả năm, ví dụ `2025-12`. |

| Measure trong Cube giả định `[Book Sales]` | Định nghĩa | Cách hiểu |
|---|---|---|
| `[Measures].[Sales]` | `SUM(Fact_Ban.TIENTHANHTOAN)` | Tổng tiền thực khách trả. |
| `[Measures].[Books Sold]` | `SUM(Fact_Ban.SOLUONG)` | Tổng cuốn sách bán. |
| `[Measures].[Discount]` | `SUM(Fact_Ban.TIENKHUYENMAI)` | Tổng tiền giảm. |
| `[Measures].[Invoice Count]` | `DISTINCTCOUNT(Fact_Ban.SOHD)` | Số **hóa đơn khác nhau**, dùng cho câu 3a/3b. |

Trong ảnh cô có ba độ đo `SUM`; ba độ đo đầu đáp ứng yêu cầu “tối thiểu 3”. **Thêm `Invoice Count` là cần thiết để trả lời đúng hai câu 3**, vì `COUNT(SOHD)` sẽ đếm dòng sách thay vì hóa đơn nếu một hóa đơn có nhiều dòng. Nếu dữ liệu bảo đảm đúng một dòng/hóa đơn thì `COUNT(SOHD)` và `DISTINCTCOUNT(SOHD)` mới bằng nhau. Nếu một hóa đơn áp dụng nhiều khuyến mãi, số hóa đơn theo từng khuyến mãi có thể chồng nhau; không cộng các số nhóm để suy tổng toàn kho.

### 6.2. Câu 2 (3 điểm): ba MDX tự chọn, khác hai câu bắt buộc

**A — số sách và doanh số theo tên sách.**

```mdx
SELECT {[Measures].[Books Sold], [Measures].[Sales]} ON COLUMNS,
       NON EMPTY [Book].[Title].[Title].Members ON ROWS
FROM [Book Sales];
```

**B — nhà xuất bản có doanh số cao nhất, dùng `TopCount`.**

```mdx
SELECT {[Measures].[Sales]} ON COLUMNS,
       TopCount([Book].[Publisher].[Publisher].Members, 1,
                [Measures].[Sales]) ON ROWS
FROM [Book Sales];
```

**C — drill-down Năm 2025 → Tháng, yếu tố thời gian.** Hierarchy ví dụ có cấp Năm → Tháng; nếu tạo đủ Năm → Quý → Tháng, `DrillDownLevel` từ Năm chỉ xuống **Quý**, muốn thấy Tháng cần drill thêm một cấp.

```mdx
SELECT {[Measures].[Sales]} ON COLUMNS,
       DrillDownLevel({[Date].[Year Month].[Year].&[2025]}) ON ROWS
FROM [Book Sales];
```

Ba truy vấn này không lặp lại câu 3a (top khách theo thành phố) hoặc 3b (top khuyến mãi tháng 12). Khi viết trên giấy, ghi rõ hierarchy dùng trong C là `Year Month: Year → Month`; đây là một hierarchy hợp lệ bên cạnh `Calendar: Year → Quarter → Month → Day`.

### 6.3. Câu 3a (1 điểm): top 3 khách nhiều hóa đơn nhất **theo từng thành phố**

Tạo hierarchy `[Customer].[City Customer]` với hai cấp `City → Customer`. `Generate` lần lượt xét từng thành phố; `.CurrentMember.Children` lấy khách của chính thành phố đó; `TopCount(...,3,Invoice Count)` xếp khách trong thành phố. Khóa khách phải duy nhất dù hai người trùng tên.

```mdx
SELECT {[Measures].[Invoice Count]} ON COLUMNS,
       Generate(
         [Customer].[City Customer].[City].Members,
         TopCount([Customer].[City Customer].CurrentMember.Children,
                  3, [Measures].[Invoice Count])
       ) ON ROWS
FROM [Book Sales];
```

**Không** dùng một `TopCount(Customer.Members,3,...)` cho toàn kho: cách đó chỉ cho top 3 chung và có thể bỏ hết khách của một thành phố. Nếu Cube có City và Customer là hai hierarchy riêng, phải viết tập và điều kiện quan hệ phù hợp với metadata thực tế; câu trên dựa vào hierarchy City → Customer đã định nghĩa ở câu 1.

### 6.4. Câu 3b (1 điểm): tháng 12/2025, top 2 khuyến mãi doanh số cao nhất **và có hơn 5 hóa đơn**

Lọc `Invoice Count > 5` **trong tháng 12/2025**, sau đó mới xếp theo `Sales` **cùng tháng**. Month key `2025-12` là ví dụ thiết kế để tránh gộp tháng 12 của nhiều năm.

```mdx
SELECT {[Measures].[Sales], [Measures].[Invoice Count]} ON COLUMNS,
       TopCount(
         Filter([Promotion].[Name].[Name].Members,
                ([Measures].[Invoice Count],
                 [Date].[Year Month].[Month].&[2025-12]) > 5),
         2,
         ([Measures].[Sales],
          [Date].[Year Month].[Month].&[2025-12])
       ) ON ROWS
FROM [Book Sales]
WHERE ([Date].[Year Month].[Month].&[2025-12]);
```

`> 5` nghĩa là **ít nhất 6**, không phải `>= 5`. Đặt điều kiện `Invoice Count` sau `TopCount` có thể chỉ còn ít hơn hai khuyến mãi dù còn ứng viên hợp lệ khác; vì vậy phải `Filter` trước. Measure `Invoice Count` phải đếm **SOHD duy nhất**.

### 6.5. Câu 4 (2 điểm): dữ liệu mẫu và kết quả của đủ năm truy vấn

Mẫu dưới là **dữ liệu tự tạo để minh họa**, đơn vị tiền giả định. `S1` thuộc NXB `P1`, `S2` thuộc NXB `P2`. Khách `K1,K2,K3,K7` ở TP.HCM; `K4,K5,K6` ở Hà Nội. Mỗi dòng bán 1 cuốn, `TIENKHUYENMAI=0`, `DONGIA=TIENTHANHTOAN`; H1 có **hai dòng sách nhưng một hóa đơn**. Ngày `2025-12-02` ở các hàng gộp nghĩa là từng hóa đơn trong hàng đều bán ngày đó.

| Hóa đơn | Khách | Khuyến mãi | Ngày | Sách/dòng | Thành tiền |
|---|---|---|---|---|---:|
| H1 | K1 | KM1 | 2025-12-01 | S1 | 100 |
| H1 | K1 | KM1 | 2025-12-01 | S2 | 100 |
| H2, H3 | K1 | KM1 | 2025-12-02 | S1, mỗi HĐ 1 dòng | 200 mỗi HĐ |
| H4, H5 | K2 | KM1 | 2025-12-02 | S1, mỗi HĐ 1 dòng | 200 mỗi HĐ |
| H6 | K3 | KM1 | 2025-12-02 | S1 | 200 |
| H7 | K3 | KM2 | 2025-12-02 | S2 | 150 |
| H8, H9, H10 | K4 | KM2 | 2025-12-02 | S2, mỗi HĐ 1 dòng | 150 mỗi HĐ |
| H11, H12 | K5 | KM2 | 2025-12-02 | S2, mỗi HĐ 1 dòng | 150 mỗi HĐ |
| H13, H14, H15 | K6 | KM3 | 2025-12-02 | S1, mỗi HĐ 1 dòng | 200 mỗi HĐ |
| H16 | K7 | KM3 | 2025-11-30 | S2 | 50 |

Mỗi mã hóa đơn được ngăn bằng dấu phẩy trong bảng là **những hóa đơn riêng**. Kết quả tính tay:

| Truy vấn | Kết quả từ mẫu | Cách kiểm |
|---|---|---|
| 2A | S1: **9 cuốn, 1.700**; S2: **8 cuốn, 1.050** | 17 cuốn, tổng 2.750. |
| 2B | Top 1 NXB: **P1, 1.700** | P2 = 1.050. |
| 2C | Năm 2025: **2.750** → tháng 11: **50**, tháng 12: **2.700** | 50 + 2.700 = 2.750. |
| 3a | TP.HCM: K1 **3**, K2 **2**, K3 **2** (K7 có 1 nên ngoài top 3); Hà Nội: K4 **3**, K6 **3**, K5 **2** | H1 hai dòng chỉ tính **một** hóa đơn của K1. |
| 3b | KM1 **1.200 / 6 HĐ**, KM2 **900 / 6 HĐ** | KM3 tháng 12: 600 / **3 HĐ**, loại vì không >5. |

**Tự kiểm:** 17 dòng bán, 16 số hóa đơn (`H1` đến `H16`), 15 hóa đơn tháng 12. `COUNT(SOHD)` của KM1 trong tháng 12 sẽ sai thành **7 dòng**, còn `DISTINCTCOUNT(SOHD)` đúng **6 hóa đơn**. Trong mẫu này cả 7 và 6 đều qua ngưỡng >5, nhưng với dữ liệu khác chúng có thể dẫn đến chọn sai khuyến mãi. Tổng doanh số KM1 + KM2 + KM3 tháng 12 = 1.200 + 900 + 600 = 2.700.

## 7. Những chỗ dễ mất điểm và dễ bị hỏi khi báo cáo

- **Nhầm số tour với số lượt tham gia:** luôn nhìn grain, như mục 5.1.
- **Nhầm số hóa đơn với số dòng sách:** đề 2025–2026 dùng `SOHD`; nếu hóa đơn nhiều dòng, dùng số hóa đơn duy nhất cho câu 3.
- **Nhầm tỷ lệ chung với trung bình tỷ lệ nhóm:** tính lại từ tử/mẫu cộng gộp.
- **Nhầm OLAP với SQL giao dịch:** OLAP phục vụ phân tích tổng hợp, còn OLTP phục vụ ghi và xử lý giao dịch hằng ngày.
- **Nhầm `TOPCOUNT` toàn kỳ với top từng quý:** phải tính lại trong ngữ cảnh mỗi quý.
- **Nhầm drill-down với filter:** drill-down đi sâu theo hierarchy; filter chỉ thu hẹp tập dữ liệu.
- **Nhầm tương quan với nguyên nhân:** tỷ lệ thất bại khác nhau theo nhóm vốn/PMF trong dữ liệu mô phỏng chưa chứng minh vốn/PMF gây thất bại.
- **Nhầm số dự án với số ví dụ thi:** 48.000 và 65,81% chỉ thuộc Startup Survival; các bảng B1–B4, T1–T9 là dữ liệu giả định để làm bài.
- **Nhầm báo cáo đã có với đã kiểm trên máy hôm nay:** hướng dẫn bảo vệ ghi kết quả kiểm trước đây; trước buổi trình diễn cần mở project/Cube/report trên máy sẽ dùng và kiểm kết nối.

Muốn luyện thêm, học [15 truy vấn và 24 bài MDX](ON_TAP_BAO_VE_DO_AN.md#8-15-câu-truy-vấn-của-đồ-án), rồi tự thay chiều/measure để tạo đề mới. Đừng học thuộc cú pháp mà không nói được ô kết quả đang đếm/cộng những dòng nào.
