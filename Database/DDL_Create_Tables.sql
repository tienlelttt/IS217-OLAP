-- =====================================================================================
-- HỌC PHẦN: KHO DỮ LIỆU & HỆ THỐNG TRỢ GIÚP QUYẾT ĐỊNH / OLAP
-- ĐỀ TÀI: PHÂN TÍCH KHẢ NĂNG SỐNG SÓT CỦA DOANH NGHIỆP KHỞI NGHIỆP
--          (STARTUP & FOUNDER SURVIVAL ANALYSIS)
-- TẬP LỆNH DDL: KHỞI TẠO CẤU TRÚC KHO DỮ LIỆU STAR SCHEMA TRÊN MICROSOFT SQL SERVER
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
IF OBJECT_ID(N'dbo.Fact_Startup_Survival', N'U') IS NOT NULL DROP TABLE dbo.Fact_Startup_Survival;
IF OBJECT_ID(N'dbo.Dim_Date', N'U') IS NOT NULL DROP TABLE dbo.Dim_Date;
IF OBJECT_ID(N'dbo.Dim_Industry', N'U') IS NOT NULL DROP TABLE dbo.Dim_Industry;
IF OBJECT_ID(N'dbo.Dim_Funding', N'U') IS NOT NULL DROP TABLE dbo.Dim_Funding;
IF OBJECT_ID(N'dbo.Dim_Founder_Team', N'U') IS NOT NULL DROP TABLE dbo.Dim_Founder_Team;
IF OBJECT_ID(N'dbo.Dim_Outcome', N'U') IS NOT NULL DROP TABLE dbo.Dim_Outcome;
GO

-- =====================================================================================
-- 2. KHỞI TẠO CÁC BẢNG CHIỀU (DIMENSION TABLES) VỚI SURROGATE KEY
-- =====================================================================================

-- 2.1 BẢNG CHIỀU THỜI GIAN THÀNH LẬP (DIM_DATE)
CREATE TABLE dbo.Dim_Date (
    DateKey         INT NOT NULL PRIMARY KEY,            -- Định dạng YYYYMMDD (ví dụ: 20150101)
    FullDate        DATE NOT NULL,                       -- Ngày đại diện (01/01/YYYY)
    Year            INT NOT NULL,                        -- Năm thành lập (2008 - 2021)
    Decade          VARCHAR(10) NOT NULL,                -- Thập kỷ (2000s, 2010s, 2020s)
    Economic_Era    NVARCHAR(50) NOT NULL                -- Chu kỳ kinh tế (Post-Crisis 2008-2011, Tech Boom 2012-2019, Covid 2020-2021)
);
GO

-- 2.2 BẢNG CHIỀU LĨNH VỰC HOẠT ĐỘNG (DIM_INDUSTRY)
CREATE TABLE dbo.Dim_Industry (
    IndustryKey     INT IDENTITY(1,1) NOT NULL PRIMARY KEY,
    Industry_Name   NVARCHAR(50) NOT NULL,               -- tech_saas, fintech, ecommerce, healthtech, biotech, etc.
    Sector_Group    NVARCHAR(50) NOT NULL                -- DeepTech, Digital Services, Bio & Health, Consumer
);
GO

-- 2.3 BẢNG CHIỀU KÊNH & PHÂN KHÚC HUY ĐỘNG VỐN (DIM_FUNDING)
CREATE TABLE dbo.Dim_Funding (
    FundingKey      INT IDENTITY(1,1) NOT NULL PRIMARY KEY,
    Funding_Path    NVARCHAR(50) NOT NULL,               -- bootstrapped, angel, vc_seed, vc_series_a_plus
    Funding_Tier    NVARCHAR(50) NOT NULL,               -- Micro/Seed (<$500K), Early Stage ($500K-$2M), Growth ($2M-$10M), Late (> $10M)
    Capital_Backing NVARCHAR(50) NOT NULL                -- Tự lực vốn (Bootstrapped) vs Có nhà đầu tư (External Capital)
);
GO

-- 2.4 BẢNG CHIỀU ĐỘI NGŨ SÁNG LẬP (DIM_FOUNDER_TEAM)
CREATE TABLE dbo.Dim_Founder_Team (
    FounderTeamKey      INT IDENTITY(1,1) NOT NULL PRIMARY KEY,
    Team_Size_Category  NVARCHAR(30) NOT NULL,           -- Solo Founder, Duo Team (2), Large Team (3+)
    Has_Tech_Cofounder  VARCHAR(10) NOT NULL,            -- Yes / No
    Prior_Exits_Tier    NVARCHAR(50) NOT NULL,           -- Chưa từng thoái vốn, 1 lần thoái vốn, Nhiều lần thoái vốn
    Founder_Age_Group   NVARCHAR(30) NOT NULL            -- Young (< 30), Prime (30 - 45), Senior (> 45)
);
GO

-- 2.5 BẢNG CHIỀU KẾT QUẢ VÒNG ĐỜI & NGUYÊN NHÂN THẤT BẠI (DIM_OUTCOME)
CREATE TABLE dbo.Dim_Outcome (
    OutcomeKey          INT IDENTITY(1,1) NOT NULL PRIMARY KEY,
    Outcome_Type        NVARCHAR(30) NOT NULL,           -- failed, still_operating, acquired, ipo
    Success_Category    NVARCHAR(30) NOT NULL,           -- Thành công / Sống sót vs Thất bại
    Failure_Reason      NVARCHAR(100) NOT NULL           -- no_market_need, ran_out_of_cash, team_conflict, Not Applicable / Survived, etc.
);
GO

-- =====================================================================================
-- 3. KHỞI TẠO BẢNG THỰC TẾ (FACT_STARTUP_SURVIVAL)
-- =====================================================================================
CREATE TABLE dbo.Fact_Startup_Survival (
    -- Foreign Keys liên kết các bảng Dimension
    DateKey                 INT NOT NULL,
    IndustryKey             INT NOT NULL,
    FundingKey              INT NOT NULL,
    FounderTeamKey          INT NOT NULL,
    OutcomeKey              INT NOT NULL,

    -- Degenerate Dimension (Khóa suy biến dùng đếm và truy vết)
    Startup_ID              VARCHAR(20) NOT NULL,

    -- Các Measures định lượng (Measures nạp SSAS Cube)
    Total_Raised_USD        DECIMAL(18,2) NOT NULL DEFAULT 0.00,
    Monthly_Burn_Rate       DECIMAL(18,2) NOT NULL DEFAULT 0.00,
    Runway_Months           DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    Years_To_Outcome        DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    Pivots_Count            INT NOT NULL DEFAULT 0,
    
    -- Các cờ chỉ số phục vụ tính tỷ lệ (Additive Flag Measures)
    Premature_Scaling_Count INT NOT NULL DEFAULT 0,
    Failed_Count            INT NOT NULL DEFAULT 0,
    Startup_Count           INT NOT NULL DEFAULT 1,

    -- Khóa chính hợp thành (Composite Primary Key)
    CONSTRAINT PK_Fact_Startup_Survival PRIMARY KEY (DateKey, IndustryKey, FundingKey, FounderTeamKey, OutcomeKey, Startup_ID),

    -- Các ràng buộc khóa ngoại (Foreign Key Constraints)
    CONSTRAINT FK_Fact_Date FOREIGN KEY (DateKey) REFERENCES dbo.Dim_Date (DateKey),
    CONSTRAINT FK_Fact_Industry FOREIGN KEY (IndustryKey) REFERENCES dbo.Dim_Industry (IndustryKey),
    CONSTRAINT FK_Fact_Funding FOREIGN KEY (FundingKey) REFERENCES dbo.Dim_Funding (FundingKey),
    CONSTRAINT FK_Fact_FounderTeam FOREIGN KEY (FounderTeamKey) REFERENCES dbo.Dim_Founder_Team (FounderTeamKey),
    CONSTRAINT FK_Fact_Outcome FOREIGN KEY (OutcomeKey) REFERENCES dbo.Dim_Outcome (OutcomeKey)
);
GO

-- =====================================================================================
-- 4. TẠO CÁC CHỈ MỤC NON-CLUSTERED TỐI ƯU TRUY VẤN OLAP VÀ JOIN
-- =====================================================================================
CREATE NONCLUSTERED INDEX IX_Fact_DateKey ON dbo.Fact_Startup_Survival(DateKey);
CREATE NONCLUSTERED INDEX IX_Fact_IndustryKey ON dbo.Fact_Startup_Survival(IndustryKey);
CREATE NONCLUSTERED INDEX IX_Fact_FundingKey ON dbo.Fact_Startup_Survival(FundingKey);
CREATE NONCLUSTERED INDEX IX_Fact_FounderTeamKey ON dbo.Fact_Startup_Survival(FounderTeamKey);
CREATE NONCLUSTERED INDEX IX_Fact_OutcomeKey ON dbo.Fact_Startup_Survival(OutcomeKey);
CREATE NONCLUSTERED INDEX IX_Fact_StartupID ON dbo.Fact_Startup_Survival(Startup_ID);
GO

PRINT N'Kho dữ liệu Star Schema [StartupSurvival_DW] đã được khởi tạo hoàn tất!';
GO
