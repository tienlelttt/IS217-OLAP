# =============================================================
# BƯỚC 1: IMPORT THƯ VIỆN VÀ ĐỌC DỮ LIỆU NGUỒN
# =============================================================
import os
import sys
import numpy as np
import pandas as pd

# Đảm bảo console Windows in ký tự tiếng Việt không bị lỗi encoding
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

# Đọc file dataset gốc
possible_inputs = [
    os.path.join("Data", "Raw", "startup_survival_master.csv"),
    os.path.join("Data", "startup_survival_master.csv"),
    os.path.join(os.path.dirname(__file__), "..", "..", "Data", "Raw", "startup_survival_master.csv"),
    os.path.join(os.path.dirname(__file__), "..", "..", "Data", "startup_survival_master.csv"),
    "startup_survival_master.csv",
]
input_path = next((p for p in possible_inputs if os.path.exists(p)), "startup_survival_master.csv")

df_raw = pd.read_csv(input_path)
print(f"Kích thước ban đầu: {df_raw.shape} dòng, {df_raw.shape} cột")

# =============================================================
# BƯỚC 2: KIỂM TRA KIỂU DỮ LIỆU VÀ GIÁ TRỊ KHUYẾT (MISSING VALUES)
# =============================================================
print(df_raw.info())
print("Số lượng giá trị NULL ở từng cột:")
print(df_raw.isnull().sum()[df_raw.isnull().sum() > 0])

# =============================================================
# BƯỚC 3: XÓA CỘT DƯ THỪA / KHÔNG THAM GIA TRUY VẤN FACT
# =============================================================
# Cột 'weekly_hours' xác định là dư thừa, không tham gia vào các truy vấn Fact/OLAP
df_clean = df_raw.drop(columns=["weekly_hours"])

# =============================================================
# BƯỚC 4: CHIẾN LƯỢC XỬ LÝ NULL (MẮT XÍCH QUAN TRỌNG DW VS DATA MINING)
# =============================================================
# 1. Các thuộc tính Độ đo (Measures - Tài chính/Số điểm): BẢO TOÀN NULL trong DW
# Không điền Mean/Median/0 để tránh làm sai lệch phép gom nhóm SUM/AVG trên OLAP.
# Việc Imputation sẽ thực hiện riêng ở Pipeline Machine Learning.
# 2. Các thuộc tính Bảng Chiều (Dimensions): Gán nhãn 'Unknown' hoặc -1 cho SK
dim_string_cols = ["industry", "funding_path", "failure_reason", "outcome"]
for col in dim_string_cols:
    df_clean[col] = df_clean[col].fillna("Unknown")

# =============================================================
# BƯỚC 5: XÓA CÁC DÒNG TRÙNG LẶP (DUPLICATES)
# =============================================================
duplicates_count = df_clean.duplicated(subset=["startup_id"]).sum()
print(f"Số dòng trùng lặp startup_id: {duplicates_count}")
df_clean = df_clean.drop_duplicates(subset=["startup_id"])

# =============================================================
# BƯỚC 6: CHUYỂN ĐỔI KIỂU DỮ LIỆU CHUẨN HÓA
# =============================================================
df_clean["founding_year"] = df_clean["founding_year"].astype(int)
df_clean["total_raised_usd"] = df_clean["total_raised_usd"].astype(float)
df_clean["monthly_burn_rate"] = df_clean["monthly_burn_rate"].astype(float)

# =============================================================
# BƯỚC 7: LỌC DỮ LIỆU THEO PHẠM VI NGHIÊN CỨU
# =============================================================
# Chỉ lấy các Startup thành lập từ năm 2008 đến 2021 theo phạm vi đồ án
df_clean = df_clean[(df_clean["founding_year"] >= 2008) & (df_clean["founding_year"] <= 2021)]

# =============================================================
# BƯỚC 8: XUẤT FILE DỮ LIỆU SẠCH SẴN SÀNG CHO SSIS ETL
# =============================================================
output_dir = os.path.join("Data", "Processed")
if not os.path.exists(output_dir):
    alt_output_dir = os.path.join(os.path.dirname(__file__), "..", "..", "Data", "Processed")
    if os.path.exists(os.path.dirname(alt_output_dir)):
        output_dir = alt_output_dir

os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "startup_survival_cleaned.csv")

df_clean.to_csv(output_path, index=False)
print(f"Kích thước sau làm sạch: {df_clean.shape} dòng, {df_clean.shape} cột")
