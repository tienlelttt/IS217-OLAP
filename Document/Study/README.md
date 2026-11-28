# Bắt đầu ôn tập IS217

Thư mục này có **hai lộ trình riêng**. Nếu sắp thi viết, bắt đầu ở mục 1. Nếu sắp báo cáo đồ án, bắt đầu ở mục 2. Trang tương tác giúp tự kiểm tra sau mỗi phần; các file Markdown dùng để đọc kỹ và tra lại lời giải.

## 1. Ôn thi cuối kỳ

1. Đọc [cấu trúc đề, cách phân bổ thời gian và ba lời giải](ON_TAP_THI_CUOI_KY_VA_BAO_CAO.md).
2. Mở đề gốc: [2017–2018 (bất động sản)](Exams/DeThiCuoiKy__HK1-2017-2018_De1.pdf), [2023–2024 (du lịch)](Exams/DeThiCuoiKy__HK2-2023-2024.pdf), [2025–2026 (bán sách)](Exams/DeThiCuoiKy_KhoDLOLAP_HK1-20252026-DeChinhThuc.pdf).
3. Dùng mục **Ôn thi cuối kỳ** của [trang tương tác](ON_TAP_TUONG_TAC.html): đọc liên tục, dùng mục lục để đến đề cần luyện. Mở từng đề, tự viết MDX và tính bảng kết quả trước khi xem gợi ý. [Bản chữ của ba đề và lời giải tách từng câu](ON_TAP_THI_CUOI_KY_VA_BAO_CAO.md#4-đề-hk1-20172018-bất-động-sản--lời-giải-tham-khảo) nằm ngay trong tài liệu để không phải đọc chữ nhỏ từ PDF.

Các câu trả lời được dựng để luyện theo đề và ảnh bài cô sửa; nơi ảnh không đọc rõ, tài liệu ghi rõ giả định. Không xem các bảng dữ liệu mẫu tự tạo là đáp án chính thức.

## 2. Ôn báo cáo đồ án

1. Nếu chưa học môn này, bắt đầu ở [từ điển thuật ngữ](ON_TAP_BAO_VE_DO_AN.md#16-từ-điển-thuật-ngữ-bằng-lời-thường), rồi đọc [ví dụ đi từ CSV đến kết luận](ON_TAP_BAO_VE_DO_AN.md#17-đi-theo-một-startup-từ-csv-đến-kết-luận).
2. Đọc [tài liệu bảo vệ đồ án](ON_TAP_BAO_VE_DO_AN.md) theo luồng: dữ liệu nguồn → làm sạch → kho dữ liệu → SSIS → SSAS → MDX → báo biểu → khai phá dữ liệu. Mỗi phần đều có số liệu, tên file và câu hỏi phản biện.
3. Tập nói bằng [kịch bản 5–7 phút và bảng tự kiểm từng chương](ON_TAP_BAO_VE_DO_AN.md#18-kịch-bản-báo-cáo-và-tự-kiểm-từng-chương).
4. Dùng mục **Báo cáo đồ án** của [trang tương tác](ON_TAP_TUONG_TAC.html) theo thứ tự tổng quan → dữ liệu → kho → SSIS → SSAS → MDX → báo biểu → khai phá → tập báo cáo. Các chương nối tiếp trên một trang; mục lục chỉ để nhảy nhanh.
5. Khi cần đối chiếu chi tiết triển khai, quay về [README repo](../../README.md), [mã nguồn](../../Source/) và [tài liệu thiết kế](../).

## Cấu trúc thư mục môn học

Từ thư mục gốc `IS217.R11 (OLAP)`:

| Khu vực | Dùng để làm gì |
|---|---|
| `IS217-OLAP/` | Repo GitHub: mã nguồn, dữ liệu đồ án, thiết kế, báo cáo, bộ ôn tập này |
| `IS217-OLAP/Document/Study/` | Hai lộ trình ôn tập và ba đề PDF đi cùng repo |
| `NgoaiRepo/TaiLieuMonHoc/` | Bài giảng và tài liệu tham khảo gốc, chỉ có trên máy này |
| `NgoaiRepo/HocTap/` | Ghi chú học, kế hoạch, hướng dẫn SSIS/SSAS và reporting cục bộ |
| `NgoaiRepo/Setup_SSIS/`, `NgoaiRepo/SSIS_ThamKhao/` | Script thiết lập và project mẫu |
| `NgoaiRepo/Quay_SSAS/`, `NgoaiRepo/Quay_BaoBieu/`, `NgoaiRepo/Video/` | Công cụ và video trình diễn; giữ đường dẫn hiện tại để script hoạt động |

`IS217-OLAP/.local/` chứa snapshot, bản dự phòng và bằng chứng làm việc cục bộ, không được đưa lên GitHub. Trên máy này, xem `IS217.R11 (OLAP)/README.md` để tìm đường dẫn chi tiết.
