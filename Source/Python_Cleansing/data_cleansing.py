"""
ETL DATA CLEANSING & PREPARATION PIPELINE
Đề tài: Phân tích khả năng sống sót của Startup (Startup & Founder Survival Analysis)
Kho dữ liệu & OLAP
"""

import os
import sys
import pandas as pd
import numpy as np

# Đảm bảo console Windows in ký tự tiếng Việt không bị lỗi cp1252
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

def run_pipeline():
    input_file = os.path.join("Data", "startup_survival_master.csv")
    if not os.path.exists(input_file):
        input_file = "startup_survival_master.csv"
        
    print(f"[1/6] Đọc tệp dữ liệu nguồn: {input_file}")
    df_raw = pd.read_csv(input_file, encoding="utf-8")
    print(f"      -> Tổng số bản ghi gốc: {len(df_raw):,} dòng | {df_raw.shape[1]} cột")

    # 2. Chọn các trường dữ liệu nạp vào Data Warehouse
    selected_columns = [
        'startup_id', 'industry', 'founding_year',
        'n_cofounders', 'technical_cofounder', 'founder_prior_exits', 'age_of_founder',
        'funding_path', 'total_raised_usd', 'monthly_burn_rate', 'runway_months',
        'premature_scaling', 'pivots', 'years_to_outcome',
        'outcome', 'failure_reason', 'failed'
    ]
    df = df_raw[selected_columns].copy()

    # 3. Chuẩn hóa chuỗi văn bản (Loại bỏ khoảng trắng, chuẩn hóa chữ thường)
    text_cols = ['industry', 'funding_path', 'outcome', 'failure_reason']
    for col in text_cols:
        df[col] = df[col].astype(str).str.strip().str.lower()

    # 4. Sửa triệt để lỗi chuẩn hóa failure_reason
    # Khi outcome thuộc nhóm thành công/đang hoạt động hoặc failure_reason == 'survived'
    print("[2/6] Chuẩn hóa nhãn failure_reason cho startup còn sống/thành công...")
    mask_survived = df['outcome'].isin(['still_operating', 'acquired', 'ipo']) | (df['failure_reason'] == 'survived')
    df.loc[mask_survived, 'failure_reason'] = 'Not Applicable / Survived'

    # 5. Kiểm tra tính toàn vẹn (Data Integrity Validation)
    print("[3/6] Kiểm tra ràng buộc tính toàn vẹn...")
    valid_mask = (
        (df['total_raised_usd'] >= 0) &
        (df['monthly_burn_rate'] >= 0) &
        (df['runway_months'] >= 0) &
        (df['years_to_outcome'] >= 0) &
        (df['founding_year'] >= 2000)
    )
    df = df[valid_mask].copy()

    # 6. Tạo các trường dẫn xuất phân tầng kinh doanh (Vectorized Feature Engineering)
    print("[4/6] Phân tầng kinh doanh và tạo các trường khóa liên kết Dimension...")

    # 6.1 Phân tầng vốn huy động (Funding Tier)
    funding_bins = [-np.inf, 500_000, 2_000_000, 10_000_000, np.inf]
    funding_labels = ['Micro / Seed (< $500K)', 'Early Stage ($500K - $2M)', 'Growth Stage ($2M - $10M)', 'Late Stage / Mega (> $10M)']
    df['funding_tier'] = pd.cut(df['total_raised_usd'], bins=funding_bins, labels=funding_labels, right=False).astype(str)

    # 6.2 Phân tầng rủi ro thanh khoản dòng tiền (Runway Risk Tier)
    runway_bins = [-np.inf, 6, 12, 24, np.inf]
    runway_labels = ['Critical (< 6m)', 'Warning (6 - 12m)', 'Safe (12 - 24m)', 'Extended (> 24m)']
    df['runway_risk_tier'] = pd.cut(df['runway_months'], bins=runway_bins, labels=runway_labels, right=False).astype(str)

    # 6.3 Phân nhóm tuổi nhà sáng lập (Founder Age Group)
    age_bins = [-np.inf, 30, 45, np.inf]
    age_labels = ['Young (< 30)', 'Prime (30 - 45)', 'Senior (> 45)']
    df['founder_age_group'] = pd.cut(df['age_of_founder'], bins=age_bins, labels=age_labels, right=False).astype(str)

    # 6.4 Phân loại quy mô đội ngũ sáng lập (Team Size Category cho Dim_Founder_Team)
    team_bins = [-np.inf, 1, 2, np.inf]
    team_labels = ['Solo Founder', 'Duo Team (2)', 'Large Team (3+)']
    df['team_size_category'] = pd.cut(df['n_cofounders'], bins=team_bins, labels=team_labels, right=True).astype(str)

    # 6.5 Phân tầng kinh nghiệm thoái vốn (Prior Exits Tier cho Dim_Founder_Team)
    exit_bins = [-np.inf, 0, 1, np.inf]
    exit_labels = ['Chua tung thoai von', '1 lan thoai von', 'Nhieu lan thoai von (2+)']
    df['prior_exits_tier'] = pd.cut(df['founder_prior_exits'], bins=exit_bins, labels=exit_labels, right=True).astype(str)

    # 6.6 Nhãn có Co-founder kỹ thuật dạng text cho Dimension
    df['has_tech_cofounder_desc'] = np.where(df['technical_cofounder'] == 1, 'Yes', 'No')

    # 6.7 Khóa ngày đại diện liên kết Dim_Date: YYYY0101
    df['date_key'] = (df['founding_year'] * 10000 + 101).astype(int)

    # 6.8 Các trường Measure hỗ trợ SSAS Cube Fact
    df['startup_count'] = 1
    df['failed_count'] = df['failed'].astype(int)
    df['premature_scaling_count'] = df['premature_scaling'].astype(int)

    # 7. Ép kiểu dữ liệu tương thích 100% với SQL Server và SSIS
    print("[5/6] Chuẩn hóa kiểu dữ liệu cho SQL Server...")
    int_columns = [
        'founding_year', 'n_cofounders', 'founder_prior_exits', 'age_of_founder',
        'technical_cofounder', 'premature_scaling', 'pivots', 'failed',
        'date_key', 'startup_count', 'failed_count', 'premature_scaling_count'
    ]
    for col in int_columns:
        df[col] = df[col].astype(int)

    float_columns = ['total_raised_usd', 'monthly_burn_rate', 'runway_months', 'years_to_outcome']
    for col in float_columns:
        df[col] = df[col].round(2)

    # 8. Xuất ra file sạch phục vụ SSIS ETL và nạp Kho dữ liệu
    output_clean = os.path.join("Data", "startup_survival_cleaned.csv")
    print(f"[6/6] Đang xuất dữ liệu sạch ra: {output_clean}...")
    df.to_csv(output_clean, index=False, encoding="utf-8-sig")
    
    # Đồng thời lưu 1 bản ở thư mục gốc để tương thích đường dẫn code cũ nếu có
    df.to_csv("startup_survival_cleaned.csv", index=False, encoding="utf-8-sig")

    print("\n" + "=" * 60)
    print("HOÀN THÀNH TIỀN XỬ LÝ VÀ LÀM SẠCH DỮ LIỆU THÀNH CÔNG!")
    print(f"Tổng số bản ghi đạt chuẩn: {len(df):,} / {len(df_raw):,}")
    print(f"Tổng số thuộc tính sau làm sạch: {df.shape[1]}")
    print("\nThống kê nguyên nhân thất bại sau chuẩn hóa:")
    print(df['failure_reason'].value_counts())
    print("\nThống kê phân tầng quy mô vốn:")
    print(df['funding_tier'].value_counts())
    print("=" * 60)

if __name__ == "__main__":
    run_pipeline()
