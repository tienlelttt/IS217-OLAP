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

### Đối chiếu ảnh cô chữa bạn gửi: đâu là mẫu cô, đâu là phương án tự giải

| Nội dung trong ảnh | Lời giải trước | Sau đối chiếu |
|---|---|---|
| Đề bất động sản: cô vẽ Fact bán ở giữa, các Dim BĐS, công ty, khách hàng, thời gian; có phân cấp thời gian. | Đã chọn đúng chủ đề và bốn chiều nhưng chỉ mô tả bằng chữ. | Ghi rõ khóa và các cấp `Năm → Quý → Tháng → Ngày` ở mục 4.2. |
| Cô viết measure bằng `SUM`, `COUNT`, `AVG` trên các cột của Fact. | Có `SUM` và trung bình `SUM/COUNT`, nhưng chưa nêu `AVG` theo cách cô trình bày. | Bổ sung `AVG(GiaThoaThuan)` khi giá không NULL; chỉ rõ cách tính lại trung bình sau khi gộp. |
| Cô minh họa `DrillDownLevel` trên phân cấp ngày bán và chạy trong SSMS. | Dùng `.Children`, cùng ý tưởng drill-down nhưng không giống mẫu cô dạy. | Đổi câu mẫu 2017 sang `DrillDownLevel`. |
| Đề du lịch: ảnh cho thấy một Fact trung tâm, các chiều khách, hướng dẫn viên, điểm đến, ngày, loại hình và MDX theo yêu cầu đề. | Từng đề xuất hai Fact rồi đổi sang một Fact. | **Không đọc chắc grain và từng cột Fact từ ảnh**. Mục 5 dùng một Fact ở grain lượt tham gia và `DISTINCTCOUNT(MaTour)` như **một bài giải có giải thích**, không gắn nhãn đây là grain cô đã viết. |
| Đề bán sách: ảnh mới nhìn rõ Fact bán với các chiều khách, sách, khuyến mãi, ngày; ba `SUM` và khuôn `Generate`/`TopCount`, `DrillDownLevel`. | Ba MDX tự chọn của mình khác ví dụ trên bảng. | Mục 6.2 đổi câu tự chọn đầu thành **top sách theo từng tác giả** theo cấu trúc `Generate`/`TopCount` đọc được; tên cấp/measure vẫn là giả định do ảnh lóa. |

Ảnh chụp bảng có chữ nhỏ và bị lóa ở vài vị trí, nên **không thể xác nhận chính xác mọi tên cột/tên Cube hay từng ký tự MDX cô viết**. PDF chỉ cho **đề**, không chứa đáp án cô. Vì vậy các đoạn dưới đây là **bài giải tham khảo đầy đủ**, còn những cấu trúc nhìn rõ trong ảnh được ghi riêng ở bảng trên; không được học tên giả định như thể cô viết đúng từng chữ đó.

## 4. Đề HK1 2017–2018: bất động sản — lời giải tham khảo

**Đọc đề trước, che phần đáp án bên dưới.** [PDF đề gốc, 2 trang](Exams/DeThiCuoiKy__HK1-2017-2018_De1.pdf). Thời gian 90 phút, không sử dụng tài liệu. Phần dưới chép lại **đầy đủ dữ kiện và yêu cầu làm bài** theo PDF; phần tiêu đề hành chính và chữ ký xem trong PDF.

#### Dữ kiện đề cho

- `BatDongSan(MaBDS, Loai, DienTich, ThanhPho, Sophong, Sophongngu)`: mỗi bất động sản có mã duy nhất, loại, diện tích, thành phố, số phòng và phòng ngủ.
- `KhachHang(MaKH, HoTen, DiaChi, ThanhPho, DienThoai)`: mỗi khách có mã duy nhất và thông tin liên hệ.
- `CongTy(MaCT, TenCT, VanPhong, DiaChi, ThanhPho, DienThoai)`: mỗi công ty có mã duy nhất, văn phòng và thông tin liên hệ.
- `Ban(ID, MaBDS, MaKH, MaCT, NgayBan, GiaDeNghi, GiaThoaThuan)`: một giao dịch bán, có giá đề nghị và giá thỏa thuận.
- `ChoThue(ID, MaBDS, MaKH, MaCT, NgayChoThue, GiaThue, SoThangThue)`: một giao dịch cho thuê, có giá thuê một tháng và số tháng thuê.

#### Đầy đủ yêu cầu từng câu

**Phần I: 5 câu trắc nghiệm, 2 điểm.** Các lựa chọn của đề bằng tiếng Anh:

1. OLAP dùng loại mô hình dữ liệu nào? A. Multidimensional; B. Single dimensional; C. Two dimensional; D. Three dimensional.
2. Nguồn metadata của OLAP Cube là gì? A. Star schema; B. Snowflake schema; C. Cả A và B; D. Database.
3. Kho dữ liệu có đặc điểm nào? A. Người dùng cuối cập nhật trực tiếp; B. Có nhiều quy ước tên/định dạng; C. Tổ chức quanh các chủ đề quan trọng; D. Chỉ chứa dữ liệu hiện tại.
4. Sắp thứ tự tạo Cube trong SSAS: (1) Data Source, (2) Deploy/Process, (3) Data Source View, (4) Cube, (5) Dimensions. A. 1-2-3-4-5; B. 1-3-5-4-2; C. 1-3-4-5-2; D. 1-4-3-2-5.
5. Quan hệ từ một bảng chiều đến bảng sự kiện trong star schema? A. Nhiều-nhiều; B. Một-một; C. Một-nhiều; D. Tất cả.

**Phần II: 8 điểm.**

1. **3 điểm:** Chọn một chủ đề từ lược đồ bất động sản; thiết kế Fact và Dim. Cho tối thiểu **3 measure**, đặt tên và định nghĩa bằng hàm cụ thể.
2. **3 điểm:** Đề xuất **3 truy vấn MDX**, trong đó ít nhất một câu dùng `TopCount`/`Having`/`Filter`/`Generate`… và ít nhất một câu **roll-up hoặc drill-down**.
3. **2 điểm:** Tự tạo dữ liệu mẫu cho kho ở câu 1 và **biểu diễn kết quả của cả 3 truy vấn**.

Các mục 4.1–4.4 dưới đây là **lời giải luyện thi theo từng câu**, không phải đáp án chính thức được phát hành cùng PDF.

### 4.1. Trắc nghiệm

**Đề bài:** Chọn một đáp án cho từng câu 1–5 ở phần I phía trên.

**Đáp án và lý do:**

| Câu | Chọn | Vì sao |
|---|---|---|
| 1 | A | OLAP dùng mô hình đa chiều. |
| 2 | C | Metadata Cube có thể dựa trên star **hoặc** snowflake schema. Cách hỏi “source of metadata” hơi rộng; đáp án theo các lựa chọn là C. |
| 3 | C | Kho dữ liệu tổ chức quanh chủ đề quan trọng; không phải nơi người dùng cuối cập nhật giao dịch. |
| 4 | B | Data Source → Data Source View → Dimensions → Cube → Deploy/Process. Trong giao diện SSAS có thể tạo Cube trước Dimensions rồi chỉnh tiếp, nhưng theo trình tự đáp án của đề chọn B. |
| 5 | C | Một bản ghi Dim có thể được nhiều dòng Fact tham chiếu: 1–n từ Dim sang Fact. |

### 4.2. Câu 1: thiết kế kho và measure

**Đáp án, bước 1 — chọn chủ đề và grain:** phân tích **bán** bất động sản; một dòng `FactBan` = một giao dịch `Ban.ID`. Không trộn `ChoThue` vào cùng Fact vì sự kiện cho thuê và đơn vị giá khác bán.

**Bước 2 — vẽ bảng:**

- Fact giữ `Ban.ID`, `BDSKey`, `KHKey`, `CTKey`, `NgayBanKey`, `GiaDeNghi`, `GiaThoaThuan`.
- `DimBatDongSan`: loại, diện tích, thành phố BĐS, số phòng.
- `DimKhachHang`: thông tin khách; `DimCongTy`: thông tin công ty.
- `DimNgayBan`: ngày, tháng, quý, năm; hierarchy `Năm → Quý → Tháng → Ngày`.
- Mỗi khóa Fact trỏ tới đúng một dòng Dim.

**Bước 3 — ghi measure bằng hàm cụ thể:**

| Measure | Định nghĩa từ FactBan | Ý nghĩa |
|---|---|---|
| Số giao dịch | `COUNT(Ban.ID)` | Số lần bán, **không phải số BĐS duy nhất**. |
| Doanh số thỏa thuận | `SUM(GiaThoaThuan)` | Tổng tiền bán thực tế. |
| Tổng chênh lệch | `SUM(GiaDeNghi-GiaThoaThuan)` | Tổng tiền giảm so với giá đề nghị. |
| Giá bán bình quân | `AVG(GiaThoaThuan)` khi giá không NULL; tương đương `SUM(GiaThoaThuan)/COUNT(GiaThoaThuan)` | Calculated measure; không cộng các giá bình quân con. |

Tên Cube giả định `[RealEstate Sales]`; Dimension và Measure trong MDX sau **phải được tạo đúng tên này** nếu chạy trên SSAS.

### 4.3. Câu 2: ba truy vấn MDX

**Đề bài:** Tự viết ba MDX trên kho đã thiết kế; có ít nhất một hàm chọn/lọc và một thao tác roll-up hoặc drill-down.

**Bài làm:** Ba truy vấn sau lần lượt trả lời câu hỏi theo thành phố, top theo loại BĐS và đi sâu theo thời gian. Tên Cube/chiều là tên tự đặt của phương án thiết kế.

**Truy vấn 1 — doanh số và số giao dịch theo thành phố BĐS.**

- Câu hỏi có hai số: `Sale Count` và `Agreed Sales`, nên đặt cả hai measure trên `ON COLUMNS`.
- “Theo thành phố BĐS” nghĩa là lấy các thành viên City của **Dim bất động sản** lên `ON ROWS`, không nhầm với thành phố khách hàng/công ty cũng có trong đề.

```mdx
SELECT {[Measures].[Sale Count], [Measures].[Agreed Sales]} ON COLUMNS,
       NON EMPTY [Property].[City].[City].Members ON ROWS
FROM [RealEstate Sales];
```

**Tính tay mẫu:** TP.HCM có B1+B2 → 2 giao dịch, 100+300 = **400**; Hà Nội có B3+B4 → 2 giao dịch, 150+250 = **400**.

**Truy vấn 2 — loại BĐS có doanh số lớn nhất; đáp ứng TopCount.**

- Tập ứng viên là các loại bất động sản; con số xếp hạng là **tổng giá thỏa thuận**, không phải giá đề nghị hay số giao dịch.
- `TopCount(types,1,Agreed Sales)` trả đúng một loại đứng đầu (nếu hòa hạng, cần quy ước thứ tự phụ).

```mdx
SELECT {[Measures].[Agreed Sales]} ON COLUMNS,
       TopCount([Property].[Type].[Type].Members, 1,
                [Measures].[Agreed Sales]) ON ROWS
FROM [RealEstate Sales];
```

**Tính tay mẫu:** căn hộ B1+B3 = 100+150 = **250**; biệt thự B2+B4 = 300+250 = **550**. Vì 550 > 250, kết quả là biệt thự.

**Truy vấn 3 — drill-down từ năm 2023 xuống quý; yếu tố là thời gian.** Theo mẫu cô dùng `DrillDownLevel`. Hierarchy `[Calendar]` có các level Year → Quarter → Month → Date; nếu dùng tên tiếng Việt trong Cube, thay bằng tên metadata thật.

- Bắt đầu từ thành viên năm 2023; `DrillDownLevel` thêm **các quý con** vì đó là cấp kế tiếp trong hierarchy, không nhảy thẳng tới tháng.
- Cột vẫn là `Sale Count` và `Agreed Sales`; do vậy bạn có thể đối chiếu tổng năm với các quý.

```mdx
SELECT {[Measures].[Sale Count], [Measures].[Agreed Sales]} ON COLUMNS,
       DrillDownLevel({[Date].[Calendar].[Year].&[2023]}) ON ROWS
FROM [RealEstate Sales];
```

**Tính tay mẫu:** năm 2023 có B1–B4 = **4 giao dịch, 800**; Q1 có B1+B3 = **2, 250**; Q2 có B2+B4 = **2, 550**. `250+550=800` chứng tỏ các quý khớp tổng năm trong mẫu.

### 4.4. Câu 3: dữ liệu mẫu và kết quả tính tay

**Đề bài:** Tự tạo dữ liệu nhất quán với Fact/Dim ở câu 1, rồi ghi **kết quả cả ba MDX** của câu 2.

**Bài làm:**

Đơn vị tiền: **triệu đồng**. Mẫu FactBan sau khi nối Dim:

| Ban.ID | Thành phố BĐS | Loại | Ngày bán | Giá đề nghị | Giá thỏa thuận |
|---|---|---|---|---:|---:|
| B1 | TP.HCM | Căn hộ | 2023-01-10 | 110 | 100 |
| B2 | TP.HCM | Biệt thự | 2023-04-05 | 330 | 300 |
| B3 | Hà Nội | Căn hộ | 2023-02-15 | 160 | 150 |
| B4 | Hà Nội | Biệt thự | 2023-04-20 | 270 | 250 |

**Kết quả truy vấn 1 — theo thành phố:**

- TP.HCM: **2 giao dịch, doanh số 400**.
- Hà Nội: **2 giao dịch, doanh số 400**.
- Kiểm tổng: 4 giao dịch, 800 triệu đồng.

**Kết quả truy vấn 2 — Top 1 loại BĐS:**

- Biệt thự: **550**; căn hộ: 250. Vì 550 > 250, kết quả Top 1 là **biệt thự**.

**Kết quả truy vấn 3 — drill năm xuống quý:**

- Năm 2023: **4 giao dịch, 800**.
- Quý 1: **2 giao dịch, 250**. Quý 2: **2 giao dịch, 550**. Quý 3 và 4 không có dòng trong mẫu.
- Kiểm tổng: 250 + 550 = 800.

## 5. Đề HK2 2023–2024: du lịch — lời giải tham khảo

**Đọc đề trước, che phần đáp án bên dưới.** [PDF đề gốc, 2 trang](Exams/DeThiCuoiKy__HK2-2023-2024.pdf). Thời gian 90 phút, không dùng tài liệu. Công ty du lịch muốn phân tích chuyến đi, địa điểm đã ghé và loại người tham gia.

#### Dữ kiện đề cho

- `KHACHDULICH(MaKDL, HoTenKDL, NgaySinhKDL, DiaChiKDL, QuocGiaKDL)`: khách và quốc gia của khách.
- `HUONGDANVIEN(MaHDL, HoTenHDL, NgaySinhHDL, GioiTinh, QuocGiaHDL)`: người hướng dẫn và quốc gia. **PDF ghi `MaHDL` ở bảng này nhưng `MaHDV` ở bảng tour**; khi thiết kế cần nêu rõ đó là cùng một khóa hướng dẫn viên, không tự tạo hai loại người khác nhau.
- `DIEMDEN(MaDiemDen, Ten, MoTa, LoaiDiemDen, QuocGia)`: điểm đến, loại điểm đến và quốc gia.
- `LOAIHINHDULICH(MaLoaiHinhDL, TenLoaiHinhDL)`: nghỉ dưỡng, sinh thái, văn hóa-lịch sử, thể thao, giải trí, khám phá, MICE, mạo hiểm, ẩm thực, teambuilding…
- `TOURDULICH(MaTour, MaDiemDen, MaHDV, MaLoaiHinhDL, NgayDi, SoNgay)`: một tour có điểm đến, hướng dẫn viên, loại hình, ngày đi và số ngày.
- `NHOM(MaTour, MaKDL, GiaTour)`: mỗi dòng là **một khách tham gia một tour** và giá của khách ấy.

#### Đầy đủ yêu cầu từng câu

1. **3 điểm:** Thiết kế Fact và Dim; đặt tên và định nghĩa bằng hàm cụ thể tối thiểu **3 measure**.
2. **3 điểm:** Viết **3 MDX tự chọn**, không trùng hai câu ở câu 3. Có ít nhất một câu dùng `TopCount`/`Having`/`Filter`/`Generate`… và một câu **roll-up hoặc drill-down**, ghi rõ đi theo yếu tố nào.
3. **2 điểm:** (a) Với **mỗi quý năm 2023**, lấy **2 loại hình** có số tour nhiều nhất. (b) Top **3 hướng dẫn viên** hướng dẫn nhiều tour nhất trong **hai năm 2022 và 2023**.
4. **2 điểm:** Tự tạo dữ liệu mẫu cho kho câu 1 và trình bày **kết quả đủ 5 MDX** của câu 2 và 3.

Các mục 5.1–5.4 là **lời giải luyện thi**, có một phương án Fact nhất quán và dữ liệu mẫu tự tạo. Đây không phải đáp án chính thức của PDF.

### 5.1. Câu 1: thiết kế lược đồ và tránh đếm lặp tour

**Đáp án, bước 1 — grain:** một dòng `FactDuLich` = **một lượt khách tham gia một tour**, khóa tự nhiên `(MaTour, MaKDL)` lấy từ `NHOM`. Một tour có ba khách tạo ba dòng Fact, vì thế số tour không thể lấy bằng `COUNT(*)`.

**Bước 2 — Fact và Dim:** nối `NHOM` với `TOURDULICH` để lấy `NgayDi`, `MaHDV`, `MaDiemDen`, `MaLoaiHinhDL`. Fact giữ `MaTour`, `GiaTour` và khóa đến `DimKhachDuLich`, `DimHuongDanVien`, `DimDiemDen`, `DimLoaiHinh`, `DimNgay`; chiều ngày có `Năm → Quý → Tháng → Ngày`. Đây là phương án **một Fact** gần sơ đồ trong ảnh cô chữa; `MaTour` vẫn được giữ để đếm tour duy nhất.

**Bước 3 — định nghĩa measure:**

| Measure | Hàm trên FactDuLich | Tại sao |
|---|---|---|
| Số lượt tham gia | `COUNT(*)` hoặc `COUNT(MaKDL)` | Đếm mỗi dòng khách/tour. |
| Doanh thu | `SUM(GiaTour)` | Mỗi dòng là giá của một khách; cộng được. |
| **Số tour** | **`DISTINCTCOUNT(MaTour)`** (aggregation DistinctCount trong SSAS) | Một tour nhiều khách chỉ đếm một lần. Đây là measure cho mọi truy vấn “số tour” của đề. |
| Giá vé bình quân | `SUM(GiaTour)/COUNT(*)` | Tính lại theo tổng, không cộng các trung bình. |

**Lỗi quan trọng cần tránh:** `COUNT(MaTour)` trên Fact grain khách/tour trả **số lượt tham gia**, không phải số tour. Nếu cô chọn grain **một dòng/tour**, có thể dùng `COUNT(MaTour)` cho số tour nhưng phải tính doanh thu khách từ Fact khác hoặc tổng hợp `NHOM` trước khi nạp. Thiết kế hai Fact (`FactTour` một tour, `FactThamGia` một khách/tour) trong lời giải cũ **không sai về nguyên lý**, nhưng dài hơn format một Fact cô vẽ. Ở bài thi, ghi một grain và hàm đếm nhất quán với grain đó.

### 5.2. Câu 2: ba MDX tự chọn, không trùng hai câu 3

**Đề bài:** Viết ba truy vấn khác hai truy vấn bắt buộc; trong đó có hàm top/lọc và một roll-up hoặc drill-down nêu rõ yếu tố.

**Bài làm:** A hỏi loại hình, B xếp điểm đến, C đi từ năm xuống quý.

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

**Đề bài:** (a) Với **từng quý 2023**, lấy hai loại hình có số tour lớn nhất. (b) Xếp ba hướng dẫn viên dẫn nhiều tour nhất trong **2022–2023**.

**Bài làm:** Mỗi ý có truy vấn và giải thích ngay sau đây.

**3a. Với mỗi quý năm 2023, top 2 loại hình theo số tour.**

1. Lấy bốn quý là `[Year].&[2023].Children`.
2. Với **quý đang xét**, bỏ loại hình không có tour bằng `NONEMPTY`, rồi xếp các loại còn lại bằng `TopCount(...,2,Tour Count)`.
3. `Generate` lặp bước 2 cho từng quý; `CrossJoin` gắn nhãn quý để hàng kết quả không mất ngữ cảnh.
4. `Tour Count` phải là số `MaTour` **duy nhất**, không phải số khách tham gia.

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

**Tính tay trên mẫu câu 4:** Q1/2023 có T3,T4 văn hóa (**2**) và T5 sinh thái (**1**); Q2 có T6 sinh thái (**1**) và T7 nghỉ dưỡng (**1**); Q3 chỉ T8 thể thao (**1**); Q4 chỉ T9 khám phá (**1**). Không lấy `TopCount` toàn năm một lần: Q1 và Q2 có top khác nhau. Quý rỗng không có top 2; khi hòa hạng, thứ tự cần quy ước thêm nếu đề đòi thứ hạng xác định.

Nếu công cụ SSAS không chấp nhận `CurrentMember` khi dùng trong tập `Generate`, đặt tập quý và phần TopCount trong `WITH SET` có ngữ cảnh rõ, hoặc trình bày thuật toán “với từng quý q, `TopCount(types,2,(Tour Count,q))`” và kiểm lại trên Cube. Đây là cú pháp luyện thi, chưa có Cube Travel để chạy đối chứng.

**3b. Top 3 HDV theo tổng số tour trong hai năm 2022 và 2023.**

1. Cắt đúng hai thành viên năm 2022 và 2023; không lấy 2021 hoặc 2024.
2. Với từng HDV, cộng `Tour Count` của hai năm thành `Tours 2022 2023`.
3. `TopCount(HDV.Members,3,Tours 2022 2023)` xếp trên cùng con số tổng đó.
4. Hiểu “trong cả hai năm” là **cộng số tour hai năm**, không buộc HDV phải có tour ở từng năm. Nếu giảng viên yêu cầu HDV có tour ở **mỗi** năm, thêm `FILTER` kiểm từng năm > 0 trước khi xếp.

```mdx
WITH MEMBER [Measures].[Tours 2022 2023] AS
  SUM({[Date].[Calendar].[Year].&[2022],
       [Date].[Calendar].[Year].&[2023]}, [Measures].[Tour Count])
SELECT {[Measures].[Tours 2022 2023]} ON COLUMNS,
       TopCount([Guide].[Name].[Name].Members, 3,
                [Measures].[Tours 2022 2023]) ON ROWS
FROM [Travel];
```

**Tính tay trên mẫu câu 4:** A dẫn T1,T3,T5,T6 → **4 tour**; B dẫn T2,T4,T8 → **3**; C dẫn T7,T9 → **2**. T1 có hai khách nhưng vẫn là một tour của A. Kết quả top ba: A, B, C theo thứ tự 4, 3, 2.

### 5.4. Câu 4: dữ liệu mẫu và kết quả của **cả năm** truy vấn

**Đề bài:** Tạo dữ liệu cho kho câu 1 và trình bày kết quả ba MDX tự chọn cùng hai MDX bắt buộc.

**Bài làm:**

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

**Kết quả câu 2A — số tour theo loại hình:**

- Văn hóa: T1,T3,T4 → **3**; Sinh thái: T2,T5,T6 → **3**.
- Nghỉ dưỡng: T7 → **1**; Thể thao: T8 → **1**; Khám phá: T9 → **1**.
- Tổng 3 + 3 + 1 + 1 + 1 = **9 tour khác nhau**.

**Kết quả câu 2B — Top 2 điểm đến:**

- D1 có T1,T3,T4,T8 → **4 tour**; D2 có T2,T5,T6 → **3 tour**; D3 có T7,T9 → 2. Kết quả: **D1 và D2**.

**Kết quả câu 2C — drill năm xuống quý:**

- 2022: T1,T2 → **2 tour**; Q1 có T1 = 1, Q3 có T2 = 1.
- 2023: T3–T9 → **7 tour**; Q1 T3,T4,T5 = 3; Q2 T6,T7 = 2; Q3 T8 = 1; Q4 T9 = 1.

**Kết quả câu 3a — Top 2 loại hình theo từng quý 2023:**

- Q1: Văn hóa **2**, Sinh thái **1**.
- Q2: Sinh thái **1**, Nghỉ dưỡng **1**; hòa hạng trong mẫu.
- Q3: Thể thao **1**. Q4: Khám phá **1**. Mỗi quý này chỉ có một loại hình có dữ liệu, không bịa thêm loại thứ hai.

**Kết quả câu 3b — Top 3 hướng dẫn viên của 2022–2023:**

- A: **4 tour** (T1, T3, T5, T6).
- B: **3 tour** (T2, T4, T8).
- C: **2 tour** (T7, T9).

**Tự kiểm:** Fact có **10 lượt tham gia**, **9 tour khác nhau**, doanh thu **1.010**; 2022 có 2 tour + 2023 có 7 tour = 9. Tổng số tour theo loại hình, điểm đến và HDV đều bằng 9 vì mỗi tour thuộc đúng một loại/điểm đến/HDV. Câu 3a của Q3/Q4 chỉ có một loại hình nên không tự bịa loại hình thứ hai có 0 tour.

## 6. Đề HK1 2025–2026: bán sách — đối chiếu bài cô sửa và lời giải luyện thi

**Đọc đề trước, che phần đáp án bên dưới.** [PDF đề gốc, 2 trang](Exams/DeThiCuoiKy_KhoDLOLAP_HK1-20252026-DeChinhThuc.pdf). Thời gian 90 phút, không dùng tài liệu. Phần dưới trình bày đầy đủ dữ kiện và bốn câu cần làm.

#### Dữ kiện đề cho

- `KHACHHANG(MAKH, HOTENKH, DIACHI, THANHPHO, SODT, EMAIL)`: khách hàng, thành phố và liên hệ; `MAKH` duy nhất.
- `SACH(MASACH, TENSACH, TACGIA, NHAXUATBAN)`: tên sách, tác giả, nhà xuất bản.
- `KHUYENMAI(MAKM, TENKM, PHANTRAMKM, LOAIKM)`: chương trình giảm trực tiếp, combo, chiết khấu số lượng, theo dịp, thành viên/VIP, sách cũ/tái chế…
- `BAN(SOHD, MASACH, MAKH, MAKM, NGAYBAN, SOLUONG, DONGIA, TIENKHUYENMAI, TIENTHANHTOAN)`: một dòng bán sách, có số hóa đơn, sách, khách, khuyến mãi, ngày, số lượng, đơn giá, tiền giảm và tiền thanh toán.

#### Đầy đủ yêu cầu từng câu

1. **3 điểm:** Thiết kế kho gồm Fact và Dim; cho tối thiểu **3 measure**, đặt tên và nêu hàm tính cụ thể.
2. **3 điểm:** Viết **3 MDX tự chọn** khác hai câu 3; có ít nhất một câu dùng `TopCount`/`Having`/`Filter`/`Generate`… và một câu **roll-up hoặc drill-down**, nói rõ theo yếu tố nào.
3. **2 điểm:** (a) Top **3 khách có nhiều hóa đơn nhất theo từng thành phố**. (b) Trong **tháng 12/2025**, top **2 khuyến mãi có doanh số cao nhất** và **số hóa đơn > 5**.
4. **2 điểm:** Tự tạo dữ liệu mẫu của kho câu 1, trình bày **kết quả đủ 5 MDX**.

Các mục 6.1–6.5 là lời giải luyện thi. Ảnh cô sửa giúp đối chiếu cấu trúc, nhưng không thay PDF đề gốc và không đọc rõ mọi ký tự MDX.

Ảnh cô sửa cho thấy Fact bán ở giữa bốn Dim (khách, sách, khuyến mãi, ngày), ba measure dùng `SUM`, và MDX dùng `Generate`, `TopCount`, `DrillDownLevel`. **Tên Cube và measure bên dưới là tên giả định nhất quán để luyện**, không khẳng định chép đúng từng ký tự bị lóa trong ảnh.

### 6.1. Câu 1 (3 điểm): thiết kế kho và ít nhất ba measure

**Đáp án, bước 1 — grain:** chủ đề là bán sách theo khách, sách, khuyến mãi, thời gian. Một dòng `BAN` = **một dòng sách trong một hóa đơn**. `SOHD` có thể xuất hiện nhiều lần nếu hóa đơn chứa nhiều sách; đề không cho mã dòng hóa đơn, nên không tự nhận `SOHD` là khóa duy nhất của Fact.

**Bước 2 — Fact và Dim:**

| Bảng | Khóa và dữ liệu cần giữ | Vai trò |
|---|---|---|
| `Fact_Ban` | Khóa đến bốn Dim; giữ `SOHD`, `SOLUONG`, `DONGIA`, `TIENKHUYENMAI`, `TIENTHANHTOAN` | Mỗi dòng là một dòng bán sách. |
| `Dim_KhachHang` | `MaKH`, tên, thành phố, địa chỉ, số điện thoại, email | Phân tích theo Thành phố → Khách hàng. |
| `Dim_Sach` | `MaSach`, tên sách, tác giả, nhà xuất bản | Phân tích theo Tác giả → Sách và theo nhà xuất bản. |
| `Dim_KhuyenMai` | `MaKM`, tên, phần trăm, loại khuyến mãi | Phân tích theo chương trình. |
| `Dim_Ngay` | khóa ngày, ngày, tháng, quý, năm | Hierarchy `Năm → Quý → Tháng → Ngày`; mã tháng nên chứa cả năm, ví dụ `2025-12`. |

**Bước 3 — measure ghi rõ phép tính:**

| Measure trong Cube giả định `[Book Sales]` | Định nghĩa | Cách hiểu |
|---|---|---|
| `[Measures].[Sales]` | `SUM(Fact_Ban.TIENTHANHTOAN)` | Tổng tiền thực khách trả. |
| `[Measures].[Books Sold]` | `SUM(Fact_Ban.SOLUONG)` | Tổng cuốn sách bán. |
| `[Measures].[Discount]` | `SUM(Fact_Ban.TIENKHUYENMAI)` | Tổng tiền giảm. |
| `[Measures].[Invoice Count]` | `DISTINCTCOUNT(Fact_Ban.SOHD)` | Số **hóa đơn khác nhau**, dùng cho câu 3a/3b. |

Trong ảnh cô có ba độ đo `SUM`; ba độ đo đầu đáp ứng yêu cầu “tối thiểu 3”. **Thêm `Invoice Count` là cần thiết để trả lời đúng hai câu 3**, vì `COUNT(SOHD)` sẽ đếm dòng sách thay vì hóa đơn nếu một hóa đơn có nhiều dòng. Nếu dữ liệu bảo đảm đúng một dòng/hóa đơn thì `COUNT(SOHD)` và `DISTINCTCOUNT(SOHD)` mới bằng nhau. Nếu một hóa đơn áp dụng nhiều khuyến mãi, số hóa đơn theo từng khuyến mãi có thể chồng nhau; không cộng các số nhóm để suy tổng toàn kho.

### 6.2. Câu 2 (3 điểm): ba MDX tự chọn, khác hai câu bắt buộc

**Đề bài:** Tạo ba MDX khác câu 3a/3b; có hàm top/lọc và một drill-down hoặc roll-up ghi rõ yếu tố.

**Bài làm:** A theo mẫu `Generate`/top sách **trong từng tác giả** thấy trên bảng cô; B đi sâu theo thời gian bằng `DrillDownLevel`; C là câu top nhà xuất bản **tự chọn để hoàn tất đủ ba MDX**, vì phần chữ của câu thứ ba trong ảnh không đọc đủ rõ. Tên các chiều là tên giả định tự đặt; không xem ba câu dưới là bản chép nguyên văn đáp án cô.

**A — với mỗi tác giả, lấy tối đa 3 sách có số lượng bán lớn nhất.** Trước tiên tạo hierarchy `[Book].[Author Title]` có cấp `Author → Title` trong câu 1. `Generate` đi qua từng tác giả; với mỗi tác giả, `CurrentMember.Children` lấy các sách của riêng người ấy; `TopCount` xếp sách theo `Books Sold`. Đây là cách viết cùng **ý tưởng** với mẫu cô sửa, không chép nguyên tên metadata không đọc rõ trong ảnh.

```mdx
SELECT {[Measures].[Books Sold]} ON COLUMNS,
       NON EMPTY Generate(
         [Book].[Author Title].[Author].Members,
         TopCount(
           [Book].[Author Title].CurrentMember.Children,
           3,
           [Measures].[Books Sold]
         )
       ) ON ROWS
FROM [Book Sales];
```

**Vì sao không dùng `TopCount` một lần trên mọi sách?** Cách đó lấy ba sách toàn cửa hàng, không đảm bảo tác giả nào cũng có kết quả. Nếu một tác giả chỉ có một hoặc hai sách trong dữ liệu mẫu, kết quả của tác giả ấy chỉ có bấy nhiêu dòng, không tự tạo sách còn thiếu.

**B — drill-down Năm 2025 → Tháng, yếu tố thời gian.** Hierarchy ví dụ có cấp Năm → Tháng; nếu tạo đủ Năm → Quý → Tháng, `DrillDownLevel` từ Năm chỉ xuống **Quý**, muốn thấy Tháng cần drill thêm một cấp.

```mdx
SELECT {[Measures].[Sales]} ON COLUMNS,
       DrillDownLevel({[Date].[Year Month].[Year].&[2025]}) ON ROWS
FROM [Book Sales];
```

**C — nhà xuất bản có doanh số cao nhất, dùng `TopCount`.** Đây là **câu tự chọn của lời giải**, không khẳng định trùng câu 3 trên bảng cô.

```mdx
SELECT {[Measures].[Sales]} ON COLUMNS,
       TopCount([Book].[Publisher].[Publisher].Members, 1,
                [Measures].[Sales]) ON ROWS
FROM [Book Sales];
```

Ba truy vấn này không lặp lại câu 3a (top khách theo thành phố) hoặc 3b (top khuyến mãi tháng 12). Khi viết trên giấy, ghi rõ hierarchy dùng trong B là `Year Month: Year → Month`; đây là một hierarchy hợp lệ bên cạnh `Calendar: Year → Quarter → Month → Day`.

### 6.3. Câu 3a (1 điểm): top 3 khách nhiều hóa đơn nhất **theo từng thành phố**

**Đề bài:** Top ba khách có nhiều **số hóa đơn** nhất **riêng cho mỗi thành phố**.

**Bài làm và cách nghĩ:**

1. **Đọc chữ “theo từng thành phố”:** kết quả phải có top riêng cho TP.HCM, Hà Nội, …; top ba toàn bộ kho là sai phạm vi.
2. **Tạo đường phân cấp:** `[Customer].[City Customer]` có hai cấp `City → Customer`; mỗi khách thuộc đúng một thành phố trong bài mẫu. Khóa khách phải duy nhất dù hai người trùng tên.
3. **Chọn con số để xếp:** `Invoice Count = DISTINCTCOUNT(SOHD)`, vì H1 có thể chứa hai dòng sách nhưng chỉ là một lần mua.
4. **Dịch sang MDX:** `Generate` lần lượt xét từng City; `CurrentMember.Children` lấy khách của City hiện tại; `TopCount(...,3,Invoice Count)` chọn tối đa ba khách trong **chính** tập đó.

```mdx
SELECT {[Measures].[Invoice Count]} ON COLUMNS,
       Generate(
         [Customer].[City Customer].[City].Members,
         TopCount([Customer].[City Customer].CurrentMember.Children,
                  3, [Measures].[Invoice Count])
       ) ON ROWS
FROM [Book Sales];
```

**Tính tay trên mẫu câu 4:** TP.HCM có K1 = `H1,H2,H3` → **3 hóa đơn**, K2 = `H4,H5` → 2, K3 = `H6,H7` → 2, K7 = `H16` → 1. Vì vậy top ba là K1, K2, K3. Hà Nội: K4 = `H8,H9,H10` → 3; K6 = `H13,H14,H15` → 3; K5 = `H11,H12` → 2. Nếu hòa hạng, thứ tự hai người cùng số hóa đơn tùy khóa/sort; ghi rõ điều này khi trình bày.

**Không** dùng một `TopCount(Customer.Members,3,...)` cho toàn kho: cách đó chỉ cho top 3 chung và có thể bỏ hết khách của một thành phố. Nếu Cube có City và Customer là hai hierarchy riêng, phải viết tập và điều kiện quan hệ phù hợp với metadata thực tế; câu trên dựa vào hierarchy City → Customer đã định nghĩa ở câu 1.

### 6.4. Câu 3b (1 điểm): tháng 12/2025, top 2 khuyến mãi doanh số cao nhất **và có hơn 5 hóa đơn**

**Đề bài:** Chỉ xét tháng 12/2025; khuyến mãi phải có **hơn 5 hóa đơn**, rồi mới chọn hai chương trình có doanh số lớn nhất.

**Bài làm và cách nghĩ:**

1. **Chốt lát thời gian:** chỉ lấy tháng 12/2025, không gộp mọi tháng 12. Month key `2025-12` là ví dụ thiết kế.
2. **Chọn điều kiện đủ tư cách:** `Invoice Count > 5` nghĩa là **từ 6 hóa đơn khác nhau trở lên**. Tính điều kiện ngay trong lát tháng 12/2025.
3. **Xếp hạng:** sau khi lọc, dùng `TopCount(...,2,Sales)` với doanh số **cùng tháng**. Nếu xếp trước rồi lọc, có thể bỏ sót ứng viên hợp lệ.
4. **Hiển thị để tự kiểm:** đưa cả `Sales` và `Invoice Count` lên cột; nhìn kết quả phải thấy cả doanh số lẫn số hóa đơn của hai chương trình.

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

**Tính tay trên mẫu câu 4:** KM1 có H1–H6 = **6 hóa đơn** và `100+100+4×200+200 = 1.200`; KM2 có H7–H12 = **6 hóa đơn**, `6×150 = 900`; KM3 tháng 12 chỉ có H13–H15 = **3 hóa đơn**, doanh số 600. Sau bước lọc còn KM1/KM2, rồi xếp 1.200 > 900. H16 thuộc tháng 11 nên không được tính vào KM3 tháng 12.

`> 5` nghĩa là **ít nhất 6**, không phải `>= 5`. Measure `Invoice Count` phải đếm **SOHD duy nhất**.

### 6.5. Câu 4 (2 điểm): dữ liệu mẫu và kết quả của đủ năm truy vấn

**Đề bài:** Tạo dữ liệu cho kho câu 1, rồi trình bày kết quả ba câu 2A–2C và hai câu 3a–3b.

**Bài làm:**

Mẫu dưới là **dữ liệu tự tạo để minh họa**, đơn vị tiền giả định. `S1,S3,S4` cùng tác giả `TG1`, NXB `P1`; `S2` thuộc `TG2`, NXB `P2`. Như vậy có đủ **ba sách của TG1** để thấy thật sự thứ tự top 3 theo tác giả. Khách `K1,K2,K3,K7` ở TP.HCM; `K4,K5,K6` ở Hà Nội. Mỗi dòng bán 1 cuốn, `TIENKHUYENMAI=0`, `DONGIA=TIENTHANHTOAN`; H1 có **hai dòng sách nhưng một hóa đơn**. Ngày `2025-12-02` ở các hàng gộp nghĩa là từng hóa đơn trong hàng đều bán ngày đó.

| Hóa đơn | Khách | Khuyến mãi | Ngày | Sách/dòng | Thành tiền |
|---|---|---|---|---|---:|
| H1 | K1 | KM1 | 2025-12-01 | S1 | 100 |
| H1 | K1 | KM1 | 2025-12-01 | S2 | 100 |
| H2, H3 | K1 | KM1 | 2025-12-02 | S1, mỗi HĐ 1 dòng | 200 mỗi HĐ |
| H4, H5 | K2 | KM1 | 2025-12-02 | S1, mỗi HĐ 1 dòng | 200 mỗi HĐ |
| H6 | K3 | KM1 | 2025-12-02 | S4 | 200 |
| H7 | K3 | KM2 | 2025-12-02 | S2 | 150 |
| H8, H9, H10 | K4 | KM2 | 2025-12-02 | S2, mỗi HĐ 1 dòng | 150 mỗi HĐ |
| H11, H12 | K5 | KM2 | 2025-12-02 | S2, mỗi HĐ 1 dòng | 150 mỗi HĐ |
| H13, H14, H15 | K6 | KM3 | 2025-12-02 | S3, mỗi HĐ 1 dòng | 200 mỗi HĐ |
| H16 | K7 | KM3 | 2025-11-30 | S2 | 50 |

Mỗi mã hóa đơn được ngăn bằng dấu phẩy trong bảng là **những hóa đơn riêng**. Kết quả tính tay:

**Kết quả câu 2A — top sách theo từng tác giả:**

- TG1: **S1 = 5 cuốn** (H1,H2,H3,H4,H5), **S3 = 3** (H13–H15), **S4 = 1** (H6). Vậy top 3 của TG1 theo thứ tự là S1, S3, S4.
- TG2: **S2 = 8 cuốn** (H1,H7–H12,H16). Tác giả này chỉ có một sách trong mẫu nên kết quả của TG2 chỉ có một dòng.
- Kiểm từ Fact: 5 + 3 + 1 + 8 = **17 cuốn**. Đây là **top trong từng tác giả**; nếu xếp toàn cửa hàng một lần, S2=8 sẽ đứng đầu chung và không trả đủ ba sách của TG1.

**Kết quả câu 2B — drill năm xuống tháng:**

- Năm 2025: **2.750** → tháng 11: **50**, tháng 12: **2.700**.
- Kiểm tổng: 50 + 2.700 = 2.750.

**Kết quả câu 2C — Top 1 nhà xuất bản:**

- P1: S1 `100+4×200 = 900`, S3 `3×200 = 600`, S4 `200` → **1.700**. P2 (S2): 1.050. Vì vậy Top 1 là **P1**.

**Kết quả câu 3a — Top 3 khách theo từng thành phố:**

- TP.HCM: K1 **3 hóa đơn**, K2 **2**, K3 **2**. K7 có 1 nên ngoài top 3.
- Hà Nội: K4 **3**, K6 **3**, K5 **2**.
- H1 có hai dòng sách nhưng chỉ là **một hóa đơn** của K1.

**Kết quả câu 3b — Top 2 khuyến mãi tháng 12/2025:**

- KM1: **6 hóa đơn, doanh số 1.200**.
- KM2: **6 hóa đơn, doanh số 900**.
- KM3: **3 hóa đơn, doanh số 600**; loại vì không thỏa điều kiện **> 5 hóa đơn**.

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
