-- =====================================================================================
-- HỌC PHẦN: KHO DỮ LIỆU & HỆ THỐNG TRỢ GIÚP QUYẾT ĐỊNH / OLAP (IS217)
-- TẬP LỆNH: DỌN DẸP / RESET DỮ LIỆU KHO DỮ LIỆU ĐỂ PHỤC VỤ LUỒNG ETL SSIS
-- LƯU Ý: XÓA DỮ LIỆU THEO THỨ TỰ FACT TRƯỚC, DIMENSION SAU ĐỂ TRÁNH LỖI KHÓA NGOẠI (FK)
--        BẢO TỒN CÁC BẢN GHI MẶC ĐỊNH (UNKNOWN MEMBERS - SK = -1)
-- =====================================================================================

USE StartupSurvival_DW;
GO

-- 1. Xóa toàn bộ dữ liệu trong Bảng Sự kiện (Fact)
DELETE FROM dbo.Fact_Startup;
GO

-- 2. Xóa dữ liệu các Bảng Chiều (Dimension), bảo lưu bản ghi mặc định SK = -1
DELETE FROM dbo.Dim_Time WHERE time_key <> -1;
DELETE FROM dbo.Dim_Industry WHERE industry_key <> -1;
DELETE FROM dbo.Dim_Funding WHERE funding_key <> -1;
DELETE FROM dbo.Dim_Founder WHERE founder_key <> -1;
DELETE FROM dbo.Dim_Execution WHERE execution_key <> -1;
DELETE FROM dbo.Dim_Outcome WHERE outcome_key <> -1;
GO

-- 3. Reset lại giá trị khởi tạo Identity (bắt đầu lại từ 1 khi nạp mới)
DBCC CHECKIDENT ('dbo.Dim_Time', RESEED, 0);
DBCC CHECKIDENT ('dbo.Dim_Industry', RESEED, 0);
DBCC CHECKIDENT ('dbo.Dim_Funding', RESEED, 0);
DBCC CHECKIDENT ('dbo.Dim_Founder', RESEED, 0);
DBCC CHECKIDENT ('dbo.Dim_Execution', RESEED, 0);
DBCC CHECKIDENT ('dbo.Dim_Outcome', RESEED, 0);
GO

PRINT N'Đã dọn dẹp sạch dữ liệu và bảo toàn bản ghi mặc định SK = -1 cho toàn bộ kho dữ liệu!';
GO
