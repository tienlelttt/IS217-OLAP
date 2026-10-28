-- =====================================================================================
-- HỌC PHẦN: KHO DỮ LIỆU & HỆ THỐNG TRỢ GIÚP QUYẾT ĐỊNH / OLAP (IS217)
-- ĐỀ TÀI: PHÂN TÍCH KHẢ NĂNG SỐNG SÓT CỦA DOANH NGHIỆP KHỞI NGHIỆP
--          (STARTUP & FOUNDER SURVIVAL ANALYSIS)
-- TẬP LỆNH DDL: KHỞI TẠO CẤU TRÚC KHO DỮ LIỆU STAR SCHEMA TRÊN MICROSOFT SQL SERVER
-- CHUẨN HÓA: BÁM SÁT 100% CẤU TRÚC STAR SCHEMA VÀ TÊN THUỘC TÍNH NGUỒN (SNAKE_CASE)
-- =====================================================================================

USE master;
GO

IF NOT EXISTS (SELECT name FROM sys.databases WHERE name = N'StartupSurvival_DW')
BEGIN
    CREATE DATABASE StartupSurvival_DW;
END
GO

USE StartupSurvival_DW;
GO

-- =====================================================================================
-- 1. XÓA BẢNG NẾU ĐÃ TỒN TẠI (THEO THỨ TỰ FACT TRƯỚC, DIMENSION SAU ĐỂ TRÁNH LỖI FK)
-- =====================================================================================
IF OBJECT_ID(N'dbo.Fact_Startup', N'U') IS NOT NULL DROP TABLE dbo.Fact_Startup;
IF OBJECT_ID(N'dbo.Fact_Startup_Survival', N'U') IS NOT NULL DROP TABLE dbo.Fact_Startup_Survival; -- Bảng cũ (dọn dẹp)

IF OBJECT_ID(N'dbo.Dim_Time', N'U') IS NOT NULL DROP TABLE dbo.Dim_Time;
IF OBJECT_ID(N'dbo.Dim_Date', N'U') IS NOT NULL DROP TABLE dbo.Dim_Date; -- Bảng cũ (dọn dẹp)
IF OBJECT_ID(N'dbo.Dim_Industry', N'U') IS NOT NULL DROP TABLE dbo.Dim_Industry;
IF OBJECT_ID(N'dbo.Dim_Funding', N'U') IS NOT NULL DROP TABLE dbo.Dim_Funding;
IF OBJECT_ID(N'dbo.Dim_Founder', N'U') IS NOT NULL DROP TABLE dbo.Dim_Founder;
IF OBJECT_ID(N'dbo.Dim_Founder_Team', N'U') IS NOT NULL DROP TABLE dbo.Dim_Founder_Team; -- Bảng cũ (dọn dẹp)
IF OBJECT_ID(N'dbo.Dim_Execution', N'U') IS NOT NULL DROP TABLE dbo.Dim_Execution;
IF OBJECT_ID(N'dbo.Dim_Outcome', N'U') IS NOT NULL DROP TABLE dbo.Dim_Outcome;
GO

-- =====================================================================================
-- 2. KHỞI TẠO CÁC BẢNG CHIỀU (DIMENSION TABLES) VỚI SURROGATE KEY (INT IDENTITY)
-- =====================================================================================

-- 2.1 BẢNG CHIỀU THỜI GIAN (DIM_TIME)
-- Cung cấp trục phân tích chu kỳ lịch sử qua Năm thành lập và Năm kết thúc
CREATE TABLE dbo.Dim_Time (
    time_key        INT IDENTITY(1,1) NOT NULL,
    founding_year   INT NOT NULL,                        -- Năm thành lập Startup (2008 - 2021)
    outcome_year    INT NOT NULL,                        -- Năm kết thúc/đạt kết quả (founding_year + years_to_outcome)
    CONSTRAINT PK_Dim_Time PRIMARY KEY CLUSTERED (time_key)
);
GO

-- 2.2 BẢNG CHIỀU LĨNH VỰC HOẠT ĐỘNG (DIM_INDUSTRY)
-- Phân loại lĩnh vực kinh doanh của Startup (tech_saas, fintech, healthtech, ecommerce, etc.)
CREATE TABLE dbo.Dim_Industry (
    industry_key    INT IDENTITY(1,1) NOT NULL,
    industry        NVARCHAR(100) NOT NULL,              -- Lĩnh vực hoạt động
    CONSTRAINT PK_Dim_Industry PRIMARY KEY CLUSTERED (industry_key)
);
GO

-- 2.3 BẢNG CHIỀU HÌNH THỨC HUY ĐỘNG VỐN (DIM_FUNDING)
-- Phân loại lộ trình tài trợ vốn ban đầu (bootstrapped, angel, vc_seed, vc_series_a_plus)
CREATE TABLE dbo.Dim_Funding (
    funding_key     INT IDENTITY(1,1) NOT NULL,
    funding_path    NVARCHAR(50) NOT NULL,               -- Kênh huy động vốn chính
    CONSTRAINT PK_Dim_Funding PRIMARY KEY CLUSTERED (funding_key)
);
GO

-- 2.4 BẢNG CHIỀU NHÀ SÁNG LẬP & ĐỘI NGŨ (DIM_FOUNDER)
-- Lưu trữ hồ sơ, kinh nghiệm thực chiến và đặc điểm của ban sáng lập
CREATE TABLE dbo.Dim_Founder (
    founder_key              INT IDENTITY(1,1) NOT NULL,
    founder_prior_exits      INT NOT NULL,               -- Số lần thoái vốn thành công trước đó (0: Chưa, 1: 1 lần, 2+: Nhiều lần)
    prior_failures           INT NOT NULL,               -- Số lần thất bại ở các dự án khởi nghiệp trước
    domain_experience_years  DECIMAL(5,2) NOT NULL,      -- Số năm kinh nghiệm làm việc trong ngành của Lead Founder (Dùng DECIMAL để hỗ trợ SSIS Lookup)
    technical_cofounder      INT NOT NULL,               -- Cờ nhị phân: 1 nếu có Co-founder kỹ thuật, 0 nếu không
    age_of_founder           INT NOT NULL,               -- Độ tuổi của Lead Founder tại thời điểm thành lập
    CONSTRAINT PK_Dim_Founder PRIMARY KEY CLUSTERED (founder_key)
);
GO

-- 2.5 BẢNG CHIỀU THỰC THI & RỦI RO CHIẾN LƯỢC (DIM_EXECUTION)
-- Đo lường các hành vi thực thi cốt lõi (Khảo sát khách hàng, Mở rộng vội vã)
CREATE TABLE dbo.Dim_Execution (
    execution_key            INT IDENTITY(1,1) NOT NULL,
    did_customer_validation  INT NOT NULL,               -- Cờ nhị phân: 1 nếu đã kiểm chứng nhu cầu khách hàng trước khi làm sản phẩm
    premature_scaling        INT NOT NULL,               -- Cờ nhị phân: 1 nếu mở rộng quy mô vội vã khi chưa đạt chuẩn PMF
    CONSTRAINT PK_Dim_Execution PRIMARY KEY CLUSTERED (execution_key)
);
GO

-- 2.6 BẢNG CHIỀU KẾT CỤC VÒNG ĐỜI & NGUYÊN NHÂN THẤT BẠI (DIM_OUTCOME)
-- Ghi nhận trạng thái chung cuộc và nguyên nhân giải thể cụ thể
CREATE TABLE dbo.Dim_Outcome (
    outcome_key     INT IDENTITY(1,1) NOT NULL,
    outcome         NVARCHAR(50) NOT NULL,               -- Trạng thái kết quả: failed, still_operating, acquired, ipo
    failure_reason  NVARCHAR(100) NOT NULL,              -- Nguyên nhân thất bại: no_market_need, ran_out_of_cash, team_conflict, etc.
    CONSTRAINT PK_Dim_Outcome PRIMARY KEY CLUSTERED (outcome_key)
);
GO

-- =====================================================================================
-- 3. NẠP BẢN GHI MẶC ĐỊNH (UNKNOWN MEMBERS - SK = -1) CHO CÁC BẢNG CHIỀU
-- Đảm bảo toàn vẹn tham chiếu, không bị đứt luồng ETL khi dữ liệu nguồn bị NULL/khuyết
-- =====================================================================================

SET IDENTITY_INSERT dbo.Dim_Time ON;
INSERT INTO dbo.Dim_Time (time_key, founding_year, outcome_year)
VALUES (-1, 0, 0);
SET IDENTITY_INSERT dbo.Dim_Time OFF;

SET IDENTITY_INSERT dbo.Dim_Industry ON;
INSERT INTO dbo.Dim_Industry (industry_key, industry)
VALUES (-1, N'Unknown Industry');
SET IDENTITY_INSERT dbo.Dim_Industry OFF;

SET IDENTITY_INSERT dbo.Dim_Funding ON;
INSERT INTO dbo.Dim_Funding (funding_key, funding_path)
VALUES (-1, N'Unknown Funding');
SET IDENTITY_INSERT dbo.Dim_Funding OFF;

SET IDENTITY_INSERT dbo.Dim_Founder ON;
INSERT INTO dbo.Dim_Founder (founder_key, founder_prior_exits, prior_failures, domain_experience_years, technical_cofounder, age_of_founder)
VALUES (-1, -1, -1, -1.0, -1, -1);
SET IDENTITY_INSERT dbo.Dim_Founder OFF;

SET IDENTITY_INSERT dbo.Dim_Execution ON;
INSERT INTO dbo.Dim_Execution (execution_key, did_customer_validation, premature_scaling)
VALUES (-1, -1, -1);
SET IDENTITY_INSERT dbo.Dim_Execution OFF;

SET IDENTITY_INSERT dbo.Dim_Outcome ON;
INSERT INTO dbo.Dim_Outcome (outcome_key, outcome, failure_reason)
VALUES (-1, N'Unknown', N'Not Applicable');
SET IDENTITY_INSERT dbo.Dim_Outcome OFF;
GO

-- =====================================================================================
-- 4. KHỞI TẠO BẢNG SỰ KIỆN TRUNG TÂM (FACT_STARTUP)
-- Mức độ chi tiết (Grain): Mỗi dòng đại diện cho đúng 1 Startup trong toàn bộ vòng đời
-- =====================================================================================
CREATE TABLE dbo.Fact_Startup (
    -- Khóa định danh gốc của Startup - Khóa thoái hóa (Degenerate Key)
    startup_id                  VARCHAR(50) NOT NULL,

    -- Khóa ngoại (Surrogate Foreign Keys) liên kết 6 bảng Dimension
    time_key                    INT NOT NULL,
    industry_key                INT NOT NULL,
    funding_key                 INT NOT NULL,
    founder_key                 INT NOT NULL,
    execution_key               INT NOT NULL,
    outcome_key                 INT NOT NULL,

    -- 11 Độ đo định lượng (Numeric Measures) - Bảo toàn NULL trong DW theo chuẩn Kimball
    total_raised_usd            FLOAT NULL,              -- Tổng vốn huy động lũy kế (USD)
    monthly_burn_rate           FLOAT NULL,              -- Mức chi tiêu dòng tiền bình quân hàng tháng (USD)
    runway_months               FLOAT NULL,              -- Số tháng dự phòng an toàn dựa trên tiền mặt
    n_cofounders                INT NULL,                -- Số lượng thành viên đồng sáng lập
    pivots                      INT NULL,                -- Số lần thay đổi/chuyển hướng mô hình kinh doanh
    years_to_outcome            FLOAT NULL,              -- Số năm hoạt động cho đến khi có kết quả chung cuộc
    product_market_fit_score    FLOAT NULL,              -- Thang điểm phù hợp Sản phẩm - Thị trường (0.0 - 10.0)
    unit_economics_score        FLOAT NULL,              -- Thang điểm sức khỏe kinh tế đơn vị (0.0 - 10.0)
    marketing_effectiveness     FLOAT NULL,              -- Thang điểm hiệu quả tiếp thị (0.0 - 10.0)
    cofounder_conflict          FLOAT NULL,              -- Thang điểm mâu thuẫn ban sáng lập (0.0 - 10.0)
    team_completeness           FLOAT NULL,              -- Thang điểm độ hoàn thiện đội ngũ (0.0 - 10.0)

    -- 2 Độ đo đếm cộng dồn (Additive Count Flags) - Dùng tính % Tỷ lệ Sống sót / Thất bại
    failed                      INT NOT NULL DEFAULT 0,  -- Cờ nhị phân: 1 nếu Startup thất bại/đóng cửa, 0 nếu sống sót
    survived_5y                 INT NOT NULL DEFAULT 0,  -- Cờ nhị phân: 1 nếu Startup duy trì hoạt động vượt mốc 5 năm

    -- Ràng buộc Khóa chính hợp thành (Composite Primary Key)
    CONSTRAINT PK_Fact_Startup PRIMARY KEY CLUSTERED (
        startup_id,
        time_key,
        industry_key,
        funding_key,
        founder_key,
        execution_key,
        outcome_key
    ),
    -- Enforce the declared grain: one fact row per startup.
    -- For an existing DW, check duplicates before adding this constraint.
    CONSTRAINT UQ_Fact_Startup_ID UNIQUE (startup_id),

    -- Các ràng buộc Khóa ngoại (Foreign Key Constraints)
    CONSTRAINT FK_Fact_Time FOREIGN KEY (time_key) REFERENCES dbo.Dim_Time (time_key),
    CONSTRAINT FK_Fact_Industry FOREIGN KEY (industry_key) REFERENCES dbo.Dim_Industry (industry_key),
    CONSTRAINT FK_Fact_Funding FOREIGN KEY (funding_key) REFERENCES dbo.Dim_Funding (funding_key),
    CONSTRAINT FK_Fact_Founder FOREIGN KEY (founder_key) REFERENCES dbo.Dim_Founder (founder_key),
    CONSTRAINT FK_Fact_Execution FOREIGN KEY (execution_key) REFERENCES dbo.Dim_Execution (execution_key),
    CONSTRAINT FK_Fact_Outcome FOREIGN KEY (outcome_key) REFERENCES dbo.Dim_Outcome (outcome_key)
);
GO

-- =====================================================================================
-- 5. TẠO CÁC CHỈ MỤC NON-CLUSTERED TỐI ƯU HIỆU NĂNG JOIN VÀ TRUY VẤN OLAP
-- =====================================================================================
CREATE NONCLUSTERED INDEX IX_Fact_Startup_TimeKey ON dbo.Fact_Startup(time_key);
CREATE NONCLUSTERED INDEX IX_Fact_Startup_IndustryKey ON dbo.Fact_Startup(industry_key);
CREATE NONCLUSTERED INDEX IX_Fact_Startup_FundingKey ON dbo.Fact_Startup(funding_key);
CREATE NONCLUSTERED INDEX IX_Fact_Startup_FounderKey ON dbo.Fact_Startup(founder_key);
CREATE NONCLUSTERED INDEX IX_Fact_Startup_ExecutionKey ON dbo.Fact_Startup(execution_key);
CREATE NONCLUSTERED INDEX IX_Fact_Startup_OutcomeKey ON dbo.Fact_Startup(outcome_key);
-- UQ_Fact_Startup_ID already creates an index that supports startup_id lookups.
GO

PRINT N'=====================================================================================';
PRINT N'Khởi tạo thành công Kho dữ liệu Star Schema [StartupSurvival_DW]!';
PRINT N' - Bảng Fact: Fact_Startup (1 Degenerate Key, 6 Foreign Keys, 11 Measures, 2 Flags)';
PRINT N' - 6 Bảng Dim: Dim_Time, Dim_Industry, Dim_Funding, Dim_Founder, Dim_Execution, Dim_Outcome';
PRINT N' - Đã nạp thành viên mặc định SK = -1 cho toàn bộ 6 Dimension để xử lý NULL ETL';
PRINT N'=====================================================================================';
GO
