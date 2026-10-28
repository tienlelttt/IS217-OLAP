-- =====================================================================================
-- HỌC PHẦN: KHO DỮ LIỆU & HỆ THỐNG TRỢ GIÚP QUYẾT ĐỊNH / OLAP (IS217)
-- TẬP LỆNH: DỌN DẸP / RESET DỮ LIỆU KHO DỮ LIỆU TỐI ƯU CHO LUỒNG ETL SSIS
-- =====================================================================================

USE StartupSurvival_DW;

BEGIN TRY
    BEGIN TRANSACTION;

    -- Full reload: xóa dữ liệu Fact trước; TRUNCATE vẫn được ghi log và có thể rollback trong transaction.
    TRUNCATE TABLE dbo.Fact_Startup;

    -- 2. Xóa dữ liệu Bảng Chiều, bảo lưu bản ghi mặc định SK = -1
    DELETE FROM dbo.Dim_Time WHERE time_key <> -1;
    DELETE FROM dbo.Dim_Industry WHERE industry_key <> -1;
    DELETE FROM dbo.Dim_Funding WHERE funding_key <> -1;
    DELETE FROM dbo.Dim_Founder WHERE founder_key <> -1;
    DELETE FROM dbo.Dim_Execution WHERE execution_key <> -1;
    DELETE FROM dbo.Dim_Outcome WHERE outcome_key <> -1;

    -- 3. Reset lại giá trị khởi tạo Identity (Bản ghi mới nạp tiếp theo sẽ bắt đầu từ 1)
    DBCC CHECKIDENT ('dbo.Dim_Time', RESEED, 0);
    DBCC CHECKIDENT ('dbo.Dim_Industry', RESEED, 0);
    DBCC CHECKIDENT ('dbo.Dim_Funding', RESEED, 0);
    DBCC CHECKIDENT ('dbo.Dim_Founder', RESEED, 0);
    DBCC CHECKIDENT ('dbo.Dim_Execution', RESEED, 0);
    DBCC CHECKIDENT ('dbo.Dim_Outcome', RESEED, 0);

    COMMIT TRANSACTION;
    PRINT N'[Thành công] Đã dọn dẹp dữ liệu và bảo tồn bản ghi mặc định SK = -1!';
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0
        ROLLBACK TRANSACTION;
        
    PRINT N'[Lỗi] Quá trình dọn dẹp thất bại: ' + ERROR_MESSAGE();
    THROW;
END CATCH;
