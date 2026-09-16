# BÁO CÁO ĐỒ ÁN MÔN HỌC: KHO DỮ LIỆU & OLAP

**ĐỀ TÀI:** XÂY DỰNG KHO DỮ LIỆU VÀ HỆ THỐNG OLAP PHÂN TÍCH KHẢ NĂNG SỐNG SÓT CỦA DOANH NGHIỆP KHỞI NGHIỆP (STARTUP & FOUNDER SURVIVAL ANALYSIS)  
**HỌC PHẦN:** KHO DỮ LIỆU & HỆ THỐNG TRỢ GIÚP QUYẾT ĐỊNH / OLAP  
**ĐỐI TƯỢNG THỰC HIỆN:** NHÓM 3 SINH VIÊN  
**BỘ DỮ LIỆU SỬ DỤNG:** [Startup & Founder Survival — Who Makes It, Folds (Kaggle)](https://www.kaggle.com/datasets/sergionefedov/startup-and-founder-survival-who-makes-it-folds/data)

---

## MỤC LỤC
- [1. LÝ DO CHỌN ĐỀ TÀI](#1-lý-do-chọn-đề-tài)
- [2. PHÁT BIỂU VỀ DỮ LIỆU](#2-phát-biểu-về-dữ-liệu)
  - [2.1 Tổng quan dataset](#21-tổng-quan-dataset)
  - [2.2 Mô tả về dữ liệu](#22-mô-tả-về-dữ-liệu)
  - [2.3 Thuộc tính của kho dữ liệu gốc (30 thuộc tính)](#23-thuộc-tính-của-kho-dữ-liệu-gốc)
  - [2.4 Quy trình làm sạch và chuyển đổi dữ liệu (ETL)](#24-quy-trình-làm-sạch-và-chuyển-đổi-dữ-liệu)
  - [2.5 Danh mục thuộc tính tích hợp sau tiền xử lý (24 thuộc tính)](#25-danh-mục-thuộc-tính-tích-hợp-sau-tiền-xử-lý)
  - [2.6 Hướng chủ đề & 4 Trụ cột phân tích nghiệp vụ](#26-hướng-chủ-đề--4-trụ-cột-phân-tích-nghiệp-vụ)
- [3. THIẾT KẾ KHO DỮ LIỆU & HỆ THỐNG OLAP](#3-thiết-kế-kho-dữ-liệu--hệ-thống-olap)
  - [3.1 Thiết kế Lược đồ hình sao (Star Schema)](#31-thiết-kế-lược-đồ-hình-sao-star-schema)
  - [3.2 Từ điển dữ liệu chi tiết các bảng (Data Dictionary)](#32-từ-điển-dữ-liệu-chi-tiết-các-bảng)
- [4. BỘ CÂU HỎI TRUY VẤN VÀ PHÂN TÍCH NGHIỆP VỤ](#4-bộ-câu-hỏi-truy-vấn-và-phân-tích-nghiệp-vụ)
  - [4.1 15 câu hỏi truy vấn nghiệp vụ (Manual SQL / Analysis)](#41-15-câu-hỏi-truy-vấn-nghiệp-vụ-manual-sql--analysis)
  - [4.2 15 câu hỏi truy vấn đa chiều (MDX Queries)](#42-15-câu-hỏi-truy-vấn-đa-chiều-mdx-queries)
  - [4.3 5 kịch bản phân tích PivotTable trong Microsoft Excel](#43-5-kịch-bản-phân-tích-pivottable-trong-microsoft-excel)
- [5. KẾ HOẠCH BÀN GIAO VÀ PHÂN CÔNG CÔNG VIỆC](#5-kế-hoạch-bàn-giao-và-phân-công-công-việc)

---

### 1. LÝ DO CHỌN ĐỀ TÀI

Trong bối cảnh nền kinh tế tri thức và chuyển đổi số toàn cầu, khởi nghiệp đổi mới sáng tạo (Startup) đóng vai trò là một trong những động lực quan trọng nhất thúc đẩy sự phát triển công nghệ, tạo việc làm chất lượng cao và tăng trưởng kinh tế bền vững. Tuy nhiên, thị trường khởi nghiệp luôn được xem là môi trường có mức độ đào thải khốc liệt hàng đầu, với ước tính khoảng **80% đến 90% các doanh nghiệp phải giải thể hoặc dừng hoạt động trong vòng 3 đến 5 năm đầu tiên**. Thực tế này đặt ra bài toán hóc búa cho cả các quỹ đầu tư mạo hiểm (làm thế nào nhận diện được rủi ro tiềm ẩn để giải ngân hiệu quả) lẫn các nhà sáng lập (làm thế nào để cân bằng giữa cấu trúc đội ngũ, mô hình kinh doanh và kiểm soát tốc độ đốt tiền).

Nhận thức được tầm quan trọng sống còn của vấn đề, nhóm quyết định chọn đề tài **"Xây dựng kho dữ liệu và hệ thống OLAP phân tích khả năng sống sót của doanh nghiệp khởi nghiệp (Startup & Founder Survival Analysis)"**. Mục tiêu của đề tài là xây dựng một hệ thống phân tích đa chiều, giúp nhìn nhận toàn diện vòng đời của một startup từ thời điểm thành lập, lộ trình huy động vốn, hồ sơ năng lực của đội ngũ sáng lập, cho đến các yếu tố thực thi trên thị trường. Thông qua đó, đề tài hỗ trợ bóc tách các lát cắt rủi ro, chỉ ra các nguyên nhân thất bại điển hình và cung cấp căn cứ định lượng phục vụ việc ra quyết định đầu tư và hoạch định chiến lược kinh doanh.

Thông qua việc triển khai giải pháp Kho dữ liệu kết hợp OLAP, nhóm hướng đến việc vận dụng toàn diện kiến thức của học phần:
1. **Quy trình ETL chuyên sâu với SSIS / Python:** Xây dựng quy trình trích xuất, làm sạch, chuẩn hóa chuỗi dữ liệu, phân tầng kinh doanh và ánh xạ khóa tự tăng (Surrogate Keys).
2. **Thiết kế Kho dữ liệu chuẩn Star Schema:** Áp dụng mô hình Lược đồ hình sao (Star Schema - Accumulating Snapshot Fact Table) theo phương pháp luận Ralph Kimball, tối ưu hóa hiệu năng truy vấn phân tích.
3. **Mô hình hóa đa chiều trên Microsoft SSAS Cube:** Thiết lập Cube với các cây phân cấp nghiệp vụ (Hierarchies), định nghĩa các độ đo cộng gộp (Measures) và chỉ số hiệu năng (KPIs).
4. **Khai thác dữ liệu phân tích:** Triển khai **15 câu truy vấn SQL Manual**, **15 câu truy vấn ngôn ngữ MDX**, và **5 báo cáo PivotTable đa chiều trên Microsoft Excel**.
5. **Trực quan hóa Business Intelligence:** Xây dựng Dashboard phân tích chuyên sâu trên **Microsoft Power BI** và **Google Looker Studio**.
6. **Khai phá dữ liệu (Data Mining):** Xây dựng mô hình Phân loại (Classification) dự báo nguy cơ giải thể của startup, đóng vai trò như một hệ thống cảnh báo sớm (Early Warning System) cho nhà đầu tư.

---

### 2. PHÁT BIỂU VỀ DỮ LIỆU

#### 2.1 Tổng quan dataset
* **Tên bộ dữ liệu:** Startup & Founder Survival — Who Makes It, Folds.
* **Nguồn cung cấp:** Dataset được thu thập và tổng hợp bởi tác giả Sergio Nefedov trên nền tảng khoa học dữ liệu **Kaggle**.
* **Bản chất dữ liệu:** Dữ liệu dạng cắt ngang tích lũy vòng đời (Cross-sectional / Accumulating Snapshot Data). Hạt dữ liệu (Granularity): mỗi dòng đại diện cho đúng một thực thể startup đơn lẻ xuyên suốt vòng đời từ khi thành lập đến khi có kết quả chung cuộc (được định danh bởi `startup_id`).
* **Quy mô:** Gồm **48.000 bản ghi** và **30 thuộc tính gốc**, ghi nhận các doanh nghiệp khởi nghiệp thành lập từ năm **2008 đến năm 2021**.
* **Định dạng:** Tệp phẳng dưới dạng `.csv`, thuận lợi cho việc tiền xử lý qua Python và nạp dữ liệu ETL qua SSIS.
* **Đường dẫn dataset gốc:** [Kaggle Dataset Link](https://www.kaggle.com/datasets/sergionefedov/startup-and-founder-survival-who-makes-it-folds/data)

#### 2.2 Mô tả về dữ liệu
Dữ liệu phản ánh toàn diện các khía cạnh xoay quanh vận mệnh của một doanh nghiệp khởi nghiệp, được phân bổ vào 6 nhóm thuộc tính chính:
1. **Thông tin định danh & phân loại:** Mã định danh doanh nghiệp (`startup_id`), lĩnh vực hoạt động (`industry`), năm thành lập (`founding_year`).
2. **Môi trường vĩ mô & thị trường:** Điểm bối cảnh kinh tế vĩ mô (`macro_climate`), quy mô thị trường (`market_size_score`), áp lực cạnh tranh (`competition_intensity`).
3. **Hồ sơ đội ngũ sáng lập:** Kinh nghiệm thoái vốn (`founder_prior_exits`), số lần thất bại trước đây (`prior_failures`), số năm kinh nghiệm chuyên môn (`domain_experience_years`), co-founder kỹ thuật (`technical_cofounder`), số thành viên sáng lập (`n_cofounders`), mức độ xung đột (`cofounder_conflict`), độ hoàn thiện nhân sự (`team_completeness`), độ tuổi nhà sáng lập (`age_of_founder`).
4. **Tài chính & dòng tiền:** Kênh huy động vốn (`funding_path`), tổng vốn gọi lũy kế (`total_raised_usd`), tốc độ đốt tiền hàng tháng (`monthly_burn_rate`), thời gian dự phòng tiền mặt (`runway_months`).
5. **Năng lực thực thi & vận hành:** Điểm phù hợp sản phẩm - thị trường (`product_market_fit_score`), kiểm chứng khách hàng (`did_customer_validation`), sai lầm mở rộng non nớt (`premature_scaling`), số lần chuyển hướng mô hình (`pivots`), điểm số kinh tế đơn vị (`unit_economics_score`), hiệu quả tiếp thị (`marketing_effectiveness`), số giờ làm việc tuần (`weekly_hours`).
6. **Kết quả & vòng đời:** Số năm hoạt động đến khi có kết quả (`years_to_outcome`), nguyên nhân thất bại cụ thể (`failure_reason`), kết quả chung cuộc (`outcome`), nhãn sống sót trên 5 năm (`survived_5y`), nhãn thất bại nhị phân (`failed`).

#### 2.3 Thuộc tính của kho dữ liệu gốc
Dưới đây là bảng đặc tả chi tiết 30 thuộc tính từ bộ dữ liệu gốc:

##### BẢNG 1.1: Danh mục thuộc tính dữ liệu gốc (30 thuộc tính)
| STT | Tên thuộc tính | Kiểu dữ liệu gốc | Ý nghĩa nghiệp vụ |
| :---: | :--- | :---: | :--- |
| **1** | `startup_id` | String | Mã định danh duy nhất của từng doanh nghiệp khởi nghiệp (`STP000000` - `STP047999`). |
| **2** | `industry` | String | Lĩnh vực hoạt động kinh doanh (services, marketplace, tech_saas, fintech,...). |
| **3** | `founding_year` | Integer | Năm chính thức thành lập doanh nghiệp (giai đoạn quan sát 2008 - 2021). |
| **4** | `macro_climate` | Float | Điểm đánh giá điều kiện vốn và bối cảnh vĩ mô tại thời điểm khởi nghiệp (0.0 - 10.0). |
| **5** | `market_size_score` | Float | Điểm số đánh giá dung lượng và quy mô thị trường tiềm năng (0.0 - 10.0). |
| **6** | `competition_intensity` | Float | Mức độ cạnh tranh thị trường tại thời điểm gia nhập (0.0 - 10.0). |
| **7** | `founder_prior_exits` | Integer | Số lần thoái vốn thành công (Exit/M&A/IPO) trước đây của founder chính (0, 1, 2). |
| **8** | `prior_failures` | Integer | Số lần khởi nghiệp thất bại trong quá khứ của founder chính. |
| **9** | `domain_experience_years` | Float | Số năm kinh nghiệm làm việc chuyên sâu trong ngành của founder chính. |
| **10** | `technical_cofounder` | Integer (0/1) | Cờ nhị phân: 1 nếu có Co-founder kỹ thuật, 0 nếu không. |
| **11** | `n_cofounders` | Integer | Tổng số lượng thành viên trong ban đồng sáng lập (từ 1 đến 4 người). |
| **12** | `cofounder_conflict` | Float | Điểm đánh giá mức độ xung đột nội bộ trong ban sáng lập (0.0 - 10.0). |
| **13** | `team_completeness` | Float | Mức độ hoàn thiện về cơ cấu chức năng của bộ máy nhân sự (0.0 - 10.0). |
| **14** | `age_of_founder` | Integer | Độ tuổi của nhà sáng lập chính tại thời điểm thành lập (19 - 65 tuổi). |
| **15** | `funding_path` | String | Lộ trình tài trợ vốn chính (bootstrapped, angel, vc_seed, vc_series_a_plus). |
| **16** | `total_raised_usd` | Float | Tổng số vốn tài trợ đã huy động lũy kế (USD). |
| **17** | `monthly_burn_rate` | Float | Mức chi tiêu dòng tiền ròng bình quân mỗi tháng (USD/tháng). |
| **18** | `runway_months` | Float | Số tháng hoạt động dự phòng dựa trên lượng tiền mặt khả dụng chia cho burn rate. |
| **19** | `product_market_fit_score` | Float | Điểm số đo lường mức độ phù hợp sản phẩm - thị trường (0.0 - 10.0). |
| **20** | `did_customer_validation` | Integer (0/1) | Startup có thực hiện phỏng vấn/kiểm chứng nhu cầu khách hàng hay không (1/0). |
| **21** | `premature_scaling` | Integer (0/1) | Startup có phạm phải sai lầm mở rộng quy mô quá sớm khi chưa đạt chuẩn PMF (1/0). |
| **22** | `pivots` | Integer | Số lần thay đổi toàn diện mô hình kinh doanh hoặc định vị sản phẩm (0 - 3 lần). |
| **23** | `unit_economics_score` | Float | Điểm số đánh giá tính bền vững của mô hình kinh tế trên từng đơn vị sản phẩm (0.0 - 10.0). |
| **24** | `marketing_effectiveness` | Float | Hiệu suất chuyển đổi của các chiến dịch truyền thông và tiếp thị (0.0 - 10.0). |
| **25** | `weekly_hours` | Integer | Số giờ làm việc bình quân mỗi tuần của đội ngũ sáng lập cốt lõi. |
| **26** | `years_to_outcome` | Float | Số năm từ khi thành lập cho đến khi đạt kết quả chung cuộc (0.3 - 18.0 năm). |
| **27** | `failure_reason` | String | Nguyên nhân dẫn đến giải thể hoặc nhãn 'survived' đối với doanh nghiệp còn sống. |
| **28** | `outcome` | String | Kết quả chung cuộc của doanh nghiệp (failed, still_operating, acquired, ipo). |
| **29** | `survived_5y` | Integer (0/1) | Doanh nghiệp có duy trì hoạt động vượt qua cột mốc 5 năm hay không (1/0). |
| **30** | `failed` | Integer (0/1) | Nhãn phân loại nhị phân trạng thái thất bại (1: Thất bại; 0: Sống sót). |

---

#### 2.4 Quy trình làm sạch và chuyển đổi dữ liệu

##### 1. Tiêu chí sàng lọc đặc trưng (Feature Selection for DWH)
Để tối ưu hóa kiến trúc Kho dữ liệu, tránh phình to bảng Fact và loại bỏ các biến có tính chủ quan cao hoặc tương quan tuyến tính quá lớn (`weekly_hours`, `team_completeness`, `product_market_fit_score`, `survived_5y`), nhóm tập trung vào các thuộc tính cốt lõi đại diện cho 4 trụ cột: Bối cảnh, Đội ngũ sáng lập, Tài chính & Dòng tiền, và Kết quả vòng đời.

##### 2. Chuẩn hóa nhãn `failure_reason`
Trong dữ liệu gốc, các doanh nghiệp sống sót hoặc thành công (`still_operating`, `acquired`, `ipo`) mang nhãn `failure_reason = 'survived'`. Nhóm chuẩn hóa toàn diện giá trị này thành chuỗi nghiệp vụ thống nhất: `'Not Applicable / Survived'`.

##### 3. Kiểm tra tính toàn vẹn kinh tế (Data Integrity)
Lọc và kiểm tra các ràng buộc logic: `total_raised_usd >= 0`, `monthly_burn_rate >= 0`, `runway_months >= 0`, `years_to_outcome >= 0` và `founding_year >= 2000`. Toàn bộ 48.000 bản ghi gốc đều thỏa mãn tính toàn vẹn.

##### 4. Phân tầng kinh doanh (Business Feature Engineering)
* **Phân tầng quy mô vốn (`funding_tier`):**
  - `< $500K`: Micro / Seed (< $500K)
  - `$500K - $2M`: Early Stage ($500K - $2M)
  - `$2M - $10M`: Growth Stage ($2M - $10M)
  - `> $10M`: Late Stage / Mega (> $10M)
* **Phân tầng an toàn dòng tiền (`runway_risk_tier`):**
  - `< 6 tháng`: Critical (< 6m) — Báo động đỏ cạn tiền
  - `6 - 12 tháng`: Warning (6 - 12m) — Vùng rủi ro thanh khoản cao
  - `12 - 24 tháng`: Safe (12 - 24m) — Vùng an toàn vận hành
  - `> 24 tháng`: Extended (> 24m) — Dư dả tiền mặt dự trữ
* **Phân nhóm độ tuổi sáng lập (`founder_age_group`):**
  - `< 30 tuổi`: Young (< 30)
  - `30 - 45 tuổi`: Prime (30 - 45)
  - `> 45 tuổi`: Senior (> 45)
* **Phân loại ban sáng lập (`team_size_category`):** Solo Founder (1 người), Duo Team (2 người), Large Team (3+ người).
* **Phân tầng kinh nghiệm thoái vốn (`prior_exits_tier`):** Chưa từng thoái vốn, 1 lần thoái vốn, Nhiều lần thoái vốn (2+).
* **Khóa ngày đại diện (`date_key`):** Định dạng `YYYY0101` (`founding_year * 10000 + 101`) liên kết `Dim_Date`.
* **Cờ Measure phục vụ SSAS Cube:** Tạo sẵn `startup_count = 1`, `failed_count = failed`, `premature_scaling_count = premature_scaling`.

##### 5. Đoạn mã Python tiền xử lý chuẩn hóa (Đồng nhất 100% với file `Source/Python_Cleansing/data_cleansing.py`)

```python
"""STARTUP & FOUNDER SURVIVAL - ETL DATA CLEANSING PIPELINE

Kho dữ liệu & Hệ thống OLAP - Chuẩn hóa nạp Star Schema
"""

import numpy as np
import pandas as pd

# 1. Đọc dữ liệu thô
df_raw = pd.read_csv("startup_survival_master.csv", encoding="utf-8")

# 2. Lựa chọn 17 thuộc tính nghiệp vụ cốt lõi
selected_columns = [
    "startup_id",
    "industry",
    "founding_year",
    "n_cofounders",
    "technical_cofounder",
    "founder_prior_exits",
    "age_of_founder",
    "funding_path",
    "total_raised_usd",
    "monthly_burn_rate",
    "runway_months",
    "premature_scaling",
    "pivots",
    "years_to_outcome",
    "outcome",
    "failure_reason",
    "failed",
]
df = df_raw[selected_columns].copy()

# 3. Chuẩn hóa chuỗi văn bản (strip whitespace, lowercase)
text_cols = ["industry", "funding_path", "outcome", "failure_reason"]
for col in text_cols:
  df[col] = df[col].astype(str).str.strip().str.lower()

# 4. Chuẩn hóa nhãn failure_reason cho các doanh nghiệp sống sót / thành công
mask_survived = df["outcome"].isin(["still_operating", "acquired", "ipo"]) | (
    df["failure_reason"] == "survived"
)
df.loc[mask_survived, "failure_reason"] = "Not Applicable / Survived"

# 5. Kiểm tra tính toàn vẹn kinh tế (không âm)
valid_mask = (
    (df["total_raised_usd"] >= 0)
    & (df["monthly_burn_rate"] >= 0)
    & (df["runway_months"] >= 0)
    & (df["years_to_outcome"] >= 0)
    & (df["founding_year"] >= 2000)
)
df = df[valid_mask].copy()

# 6. Phân tầng dữ liệu kinh doanh bằng Vectorized pd.cut & np.where
# 6.1 Phân tầng vốn (Funding Tier)
funding_bins = [-np.inf, 500_000, 2_000_000, 10_000_000, np.inf]
funding_labels = [
    "Micro / Seed (< $500K)",
    "Early Stage ($500K - $2M)",
    "Growth Stage ($2M - $10M)",
    "Late Stage / Mega (> $10M)",
]
df["funding_tier"] = pd.cut(
    df["total_raised_usd"],
    bins=funding_bins,
    labels=funding_labels,
    right=False,
).astype(str)

# 6.2 Phân tầng an toàn dòng tiền (Runway Risk Tier)
runway_bins = [-np.inf, 6, 12, 24, np.inf]
runway_labels = [
    "Critical (< 6m)",
    "Warning (6 - 12m)",
    "Safe (12 - 24m)",
    "Extended (> 24m)",
]
df["runway_risk_tier"] = pd.cut(
    df["runway_months"], bins=runway_bins, labels=runway_labels, right=False
).astype(str)

# 6.3 Phân nhóm tuổi Founder (Founder Age Group)
age_bins = [-np.inf, 30, 45, np.inf]
age_labels = ["Young (< 30)", "Prime (30 - 45)", "Senior (> 45)"]
df["founder_age_group"] = pd.cut(
    df["age_of_founder"], bins=age_bins, labels=age_labels, right=False
).astype(str)

# 6.4 Phân loại quy mô đội ngũ sáng lập (Team Size Category)
team_bins = [-np.inf, 1, 2, np.inf]
team_labels = ["Solo Founder", "Duo Team (2)", "Large Team (3+)"]
df["team_size_category"] = pd.cut(
    df["n_cofounders"], bins=team_bins, labels=team_labels, right=True
).astype(str)

# 6.5 Phân tầng kinh nghiệm thoái vốn (Prior Exits Tier)
exit_bins = [-np.inf, 0, 1, np.inf]
exit_labels = [
    "Chua tung thoai von",
    "1 lan thoai von",
    "Nhieu lan thoai von (2+)",
]
df["prior_exits_tier"] = pd.cut(
    df["founder_prior_exits"], bins=exit_bins, labels=exit_labels, right=True
).astype(str)

# 6.6 Nhãn có Co-founder kỹ thuật & Khóa ngày đại diện Dim_Date (YYYY0101)
df["has_tech_cofounder_desc"] = np.where(
    df["technical_cofounder"] == 1, "Yes", "No"
)
df["date_key"] = (df["founding_year"] * 10000 + 101).astype(int)

# 6.7 Độ đo phụ trợ cho SSAS Fact table
df["startup_count"] = 1
df["failed_count"] = df["failed"].astype(int)
df["premature_scaling_count"] = df["premature_scaling"].astype(int)

# 7. Ép kiểu chuẩn hóa cho SQL Server (giữ 1/0 cho kiểu BIT/TINYINT)
int_cols = [
    "founding_year",
    "n_cofounders",
    "founder_prior_exits",
    "age_of_founder",
    "technical_cofounder",
    "premature_scaling",
    "pivots",
    "failed",
    "date_key",
    "startup_count",
    "failed_count",
    "premature_scaling_count",
]
for col in int_cols:
  df[col] = df[col].astype(int)

float_cols = [
    "total_raised_usd",
    "monthly_burn_rate",
    "runway_months",
    "years_to_outcome",
]
for col in float_cols:
  df[col] = df[col].round(2)

# 8. Lưu tệp sạch phục vụ SSIS ETL và nạp Kho dữ liệu
df.to_csv("startup_survival_cleaned.csv", index=False, encoding="utf-8-sig")
```

---

#### 2.5 Danh mục thuộc tính tích hợp sau tiền xử lý
Bảng dữ liệu sau tiền xử lý bao gồm **24 thuộc tính tích hợp** đảm bảo cung cấp đầy đủ thông tin cho toàn bộ 5 bảng Dimension và 1 bảng Fact trung tâm:

##### BẢNG 1.2: Danh mục thuộc tính tích hợp của Kho dữ liệu sau tiền xử lý (24 thuộc tính)
| STT | Tên thuộc tính | Kiểu dữ liệu | Vai trò trong DWH | Ý nghĩa nghiệp vụ |
| :---: | :--- | :---: | :--- | :--- |
| **1** | `startup_id` | `VARCHAR(20)` | Degenerate Dimension | Mã định danh duy nhất của startup (dùng đếm, đối soát và drill-through). |
| **2** | `date_key` | `INT` | Foreign Key (`Dim_Date`) | Khóa ngày đại diện thành lập định dạng `YYYY0101` (`founding_year * 10000 + 101`). |
| **3** | `founding_year` | `INT` | Dimension Attribute | Năm thành lập chính thức của doanh nghiệp (2008 – 2021). |
| **4** | `industry` | `NVARCHAR(50)` | Dimension Attribute | Lĩnh vực hoạt động kinh doanh đã chuẩn hóa danh mục. |
| **5** | `funding_path` | `NVARCHAR(50)` | Dimension Attribute | Kênh huy động vốn chính (Bootstrapped, Angel, VC Seed, VC Series A+). |
| **6** | `funding_tier` | `NVARCHAR(50)` | Dimension Attribute | Phân tầng quy mô vốn gọi (<$500K, $500K-$2M, $2M-$10M, >$10M). |
| **7** | `n_cofounders` | `INT` | Dimension Attribute | Số lượng thành viên trong ban sáng lập (1 đến 4 người). |
| **8** | `team_size_category` | `NVARCHAR(30)` | Dimension Attribute | Phân nhóm quy mô ban sáng lập (Solo Founder, Duo Team, Large Team 3+). |
| **9** | `technical_cofounder` | `BIT / TINYINT` | Dimension Attribute / Flag | Cờ xác định có Co-founder kỹ thuật hay không (1: Có, 0: Không). |
| **10** | `founder_prior_exits` | `INT` | Dimension Attribute | Số lần thoái vốn thành công trong quá khứ của founder chính (0, 1, 2+). |
| **11** | `prior_exits_tier` | `NVARCHAR(50)` | Dimension Attribute | Phân loại mức độ kinh nghiệm thoái vốn của nhà sáng lập. |
| **12** | `age_of_founder` | `INT` | Dimension Attribute | Độ tuổi của nhà sáng lập tại thời điểm thành lập (19 – 65 tuổi). |
| **13** | `founder_age_group` | `NVARCHAR(30)` | Dimension Attribute | Phân nhóm độ tuổi Founder (<30 tuổi: Young, 30-45 tuổi: Prime, >45 tuổi: Senior). |
| **14** | `outcome` | `NVARCHAR(30)` | Dimension Attribute | Kết quả chung cuộc của vòng đời doanh nghiệp (failed, still_operating, acquired, ipo). |
| **15** | `failure_reason` | `NVARCHAR(100)` | Dimension Attribute | Nguyên nhân giải thể cụ thể hoặc "Not Applicable / Survived" nếu sống sót. |
| **16** | `total_raised_usd` | `DECIMAL(18,2)` | Fact Measure (Additive) | Tổng số vốn tài trợ đã huy động lũy kế (USD). |
| **17** | `monthly_burn_rate` | `DECIMAL(18,2)` | Fact Measure (Additive) | Tốc độ tiêu hao dòng tiền mặt ròng bình quân hàng tháng (USD/tháng). |
| **18** | `runway_months` | `DECIMAL(10,2)` | Fact Measure (Semi-Additive / Avg) | Số tháng dự phòng tiền mặt khả dụng (Runway). |
| **19** | `runway_risk_tier` | `NVARCHAR(30)` | Dimension Attribute | Mức độ an toàn dòng tiền (<6m: Critical, 6-12m: Warning, 12-24m: Safe, >24m: Extended). |
| **20** | `years_to_outcome` | `DECIMAL(10,2)` | Fact Measure (Average) | Số năm hoạt động từ lúc thành lập đến khi có kết quả chung cuộc. |
| **21** | `pivots` | `INT` | Fact Measure (Additive) | Số lần thay đổi toàn diện mô hình kinh doanh hoặc sản phẩm (0 – 3 lần). |
| **22** | `premature_scaling` | `BIT / TINYINT` | Fact Measure / Flag | Cờ cảnh báo sai lầm mở rộng quy mô quá sớm khi chưa đạt chuẩn PMF (1 / 0). |
| **23** | `failed` | `BIT / TINYINT` | Fact Measure / Target | Nhãn trạng thái thất bại (1: Thất bại; 0: Sống sót). |
| **24** | `startup_count` | `INT` | Fact Measure (Additive) | Cờ đếm doanh nghiệp (= 1 cho mỗi bản ghi, phục vụ tính tỷ lệ thất bại chuẩn xác). |

---

#### 2.6 Hướng chủ đề & 4 Trụ cột phân tích nghiệp vụ
* **Tên đề tài chính thức:** **"Xây dựng kho dữ liệu và hệ thống OLAP phân tích khả năng sống sót của doanh nghiệp khởi nghiệp (Startup & Founder Survival Analysis)"**.
* **4 Trụ cột phân tích nghiệp vụ trọng tâm:**
  1. **Trụ cột 1: Quản trị Tài chính & Dòng tiền:** Đánh giá mối tương quan giữa tổng lượng vốn huy động, tốc độ đốt tiền hàng tháng và vùng an toàn của thời gian duy trì dòng tiền (Runway buffer) đối với khả năng sống sót.
  2. **Trụ cột 2: Cấu trúc Đội ngũ & Năng lực Sáng lập:** Phân tích ảnh hưởng của quy mô nhóm founder, sự góp mặt của thành viên công nghệ cốt lõi (Technical Co-founder), độ tuổi và kinh nghiệm thoái vốn thành công trước đó lên tỷ lệ thành công/thất bại.
  3. **Trụ cột 3: Năng lực Thực thi & Bối cảnh Thị trường:** Khảo sát tác động tiêu cực của cạm bẫy mở rộng quy mô quá sớm (Premature Scaling), hiệu quả chiến lược chuyển hướng (Pivots) và đặc thù rủi ro theo từng phân ngành kinh doanh.
  4. **Trụ cột 4: Khai phá dữ liệu & Dự báo nguy cơ:** Xây dựng mô hình phân lớp Data Mining dự đoán khả năng thất bại (`failed = 1/0`) nhằm cung cấp công cụ cảnh báo sớm (Early Warning System) cho các quỹ đầu tư mạo hiểm.

---

### 3. THIẾT KẾ KHO DỮ LIỆU & HỆ THỐNG OLAP

#### 3.1 Thiết kế Lược đồ hình sao (Star Schema)

Mô hình Kho dữ liệu được thiết kế theo chuẩn **Lược đồ hình sao (Star Schema - Accumulating Snapshot Architecture)** gồm 1 bảng Fact trung tâm kết nối trực tiếp với 5 bảng Dimension vệ tinh:

##### 1. Sơ đồ Mermaid Lược đồ hình sao
```mermaid
erDiagram
    DIM_DATE ||--o{ FACT_STARTUP_SURVIVAL : "1 : N"
    DIM_INDUSTRY ||--o{ FACT_STARTUP_SURVIVAL : "1 : N"
    DIM_FUNDING ||--o{ FACT_STARTUP_SURVIVAL : "1 : N"
    DIM_FOUNDER_TEAM ||--o{ FACT_STARTUP_SURVIVAL : "1 : N"
    DIM_OUTCOME ||--o{ FACT_STARTUP_SURVIVAL : "1 : N"

    DIM_DATE {
        int DateKey PK "YYYYMMDD"
        date FullDate "01/01/YYYY"
        int Year "2008 - 2021"
        string Decade "2000s, 2010s, 2020s"
        string Economic_Era "Post-Crisis, Tech Boom, Pandemic"
    }

    DIM_INDUSTRY {
        int IndustryKey PK "Surrogate Key"
        string Industry_Name "tech_saas, fintech, ecommerce..."
        string Sector_Group "DeepTech, Digital Services, Bio/Health..."
    }

    DIM_FUNDING {
        int FundingKey PK "Surrogate Key"
        string Funding_Path "bootstrapped, angel, vc_seed, vc_series_a"
        string Funding_Tier "Micro, Early, Growth, Late Stage"
        string Capital_Backing "Self-funded vs Venture-backed"
    }

    DIM_FOUNDER_TEAM {
        int FounderTeamKey PK "Surrogate Key"
        string Team_Size_Category "Solo, Duo, Large Team (3+)"
        string Has_Tech_Cofounder "Yes / No"
        string Prior_Exits_Tier "Chua tung, 1 lan, Nhieu lan (2+)"
        string Founder_Age_Group "Young (<30), Prime (30-45), Senior (>45)"
    }

    DIM_OUTCOME {
        int OutcomeKey PK "Surrogate Key"
        string Outcome_Type "failed, still_operating, acquired, ipo"
        string Success_Category "Thanh cong / Song sot vs That bai"
        string Failure_Reason "no_market_need, ran_out_of_cash, Not Applicable..."
    }

    FACT_STARTUP_SURVIVAL {
        int DateKey FK "References Dim_Date"
        int IndustryKey FK "References Dim_Industry"
        int FundingKey FK "References Dim_Funding"
        int FounderTeamKey FK "References Dim_Founder_Team"
        int OutcomeKey FK "References Dim_Outcome"
        string Startup_ID "Degenerate Dimension"
        decimal Total_Raised_USD "Additive Measure (USD)"
        decimal Monthly_Burn_Rate "Additive Measure (USD/month)"
        decimal Runway_Months "Semi-Additive / Avg Measure"
        decimal Years_To_Outcome "Average Measure (years)"
        int Pivots_Count "Additive Measure"
        int Premature_Scaling_Count "Additive Flag Measure"
        int Failed_Count "Additive Flag Measure"
        int Startup_Count "Additive Unit Measure (= 1)"
    }
```

##### 2. Sơ đồ ASCII Lược đồ hình sao chuẩn căn chỉnh
```text
                                 +-------------------------------------+
                                 |              DIM_DATE               |
                                 +-------------------------------------+
                                 | PK  DateKey           INT (YYYYMMDD)|
                                 |     FullDate          DATE          |
                                 |     Year              INT           |
                                 |     Decade            VARCHAR(10)   |
                                 |     Economic_Era      NVARCHAR(50)  |
                                 +------------------+------------------+
                                                    | 1
                                                    |
                                                    | N
+-----------------------------------+               |               +-----------------------------------+
|           DIM_INDUSTRY            |               v               |            DIM_FUNDING            |
+-----------------------------------+       +-------+-------+       +-----------------------------------+
| PK  IndustryKey      INT (Identity)       |               |       | PK  FundingKey       INT (Identity)
|     Industry_Name    NVARCHAR(50) |       |               |       |     Funding_Path     NVARCHAR(50) |
|     Sector_Group     NVARCHAR(50) |       |               |       |     Funding_Tier     NVARCHAR(50) |
+-----------------+-----------------+       |               |       |     Capital_Backing  NVARCHAR(50) |
                  | 1                       |               |       +-----------------+-----------------+
                  |                         |               |                         | 1
                  | N                       |               |                         | N
                  +------------------------>|     FACT_     |<------------------------+
                                            |    STARTUP_   |
                  +------------------------>|    SURVIVAL   |<------------------------+
                  | N                       |               |                         | N
                  |                         |               |                         |
                  | 1                       |               |                         | 1
+-----------------+-----------------+       |               |       +-----------------+-----------------+
|         DIM_FOUNDER_TEAM          |       |               |       |            DIM_OUTCOME            |
+-----------------------------------+       +-------+-------+       +-----------------------------------+
| PK  FounderTeamKey   INT (Identity)               |               | PK  OutcomeKey       INT (Identity)
|     Team_Size_Category NVARCHAR(30)               |               |     Outcome_Type     NVARCHAR(30) |
|     Has_Tech_Cofounder VARCHAR(10)|               |               |     Success_Category NVARCHAR(30) |
|     Prior_Exits_Tier NVARCHAR(50) |               |               |     Failure_Reason   NVARCHAR(100)|
|     Founder_Age_Group  NVARCHAR(30)               |               +-----------------------------------+
+-----------------------------------+               |
                                                    |
       +--------------------------------------------+--------------------------------------------+
       |                                FACT_STARTUP_SURVIVAL                                    |
       +-----------------------------------------------------------------------------------------+
       | FK  DateKey                 INT             (Tham chiếu Dim_Date.DateKey)               |
       | FK  IndustryKey             INT             (Tham chiếu Dim_Industry.IndustryKey)       |
       | FK  FundingKey              INT             (Tham chiếu Dim_Funding.FundingKey)         |
       | FK  FounderTeamKey          INT             (Tham chiếu Dim_Founder_Team.FounderTeamKey)|
       | FK  OutcomeKey              INT             (Tham chiếu Dim_Outcome.OutcomeKey)         |
       | DD  Startup_ID              VARCHAR(20)     (Degenerate Dimension - Mã startup gốc)     |
       | M   Total_Raised_USD        DECIMAL(18,2)   (Tổng vốn gọi lũy kế - Additive Measure)     |
       | M   Monthly_Burn_Rate       DECIMAL(18,2)   (Tốc độ đốt tiền tháng - Additive Measure)  |
       | M   Runway_Months           DECIMAL(10,2)   (Số tháng dự phòng tiền mặt - Semi-Additive)|
       | M   Years_To_Outcome        DECIMAL(10,2)   (Số năm hoạt động đến kết quả - Avg Measure)|
       | M   Pivots_Count            INT             (Số lần xoay trục mô hình - Additive)       |
       | M   Premature_Scaling_Count INT             (Số startup mở rộng sớm - Additive Flag)    |
       | M   Failed_Count            INT             (Số startup thất bại - Additive Flag)       |
       | M   Startup_Count           INT             (Số lượng startup đơn vị = 1 - Additive)    |
       +-----------------------------------------------------------------------------------------+
```

---

#### 3.2 Từ điển dữ liệu chi tiết các bảng

##### BẢNG 1.3: Đặc tả bảng chiều DIM_DATE
| STT | Phân loại | Tên thuộc tính | Kiểu dữ liệu | Ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :---: | :--- |
| **1** | Khóa chính (PK) | `DateKey` | `INT` | Khóa đại diện thay thế xác định ngày thành lập dạng `YYYY0101` (ví dụ `20150101`). |
| **2** | Thuộc tính | `FullDate` | `DATE` | Ngày đại diện thành lập (`01/01/YYYY`). |
| **3** | Thuộc tính | `Year` | `INT` | Năm thành lập doanh nghiệp (2008 – 2021). |
| **4** | Thuộc tính | `Decade` | `VARCHAR(10)` | Thập kỷ thành lập (2000s, 2010s, 2020s). |
| **5** | Thuộc tính | `Economic_Era` | `NVARCHAR(50)` | Chu kỳ kinh tế (Khủng hoảng 2008-2011, Bùng nổ công nghệ 2012-2019, Covid 2020-2021). |

##### BẢNG 1.4: Đặc tả bảng chiều DIM_INDUSTRY
| STT | Phân loại | Tên thuộc tính | Kiểu dữ liệu | Ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :---: | :--- |
| **1** | Khóa chính (PK) | `IndustryKey` | `INT (Identity)` | Khóa đại diện thay thế tự tăng định danh từng ngành nghề. |
| **2** | Thuộc tính | `Industry_Name` | `NVARCHAR(50)` | Tên lĩnh vực hoạt động (services, marketplace, tech_saas, fintech, healthtech,...). |
| **3** | Thuộc tính | `Sector_Group` | `NVARCHAR(50)` | Nhóm ngành kinh tế vĩ mô (Enterprise Tech, Consumer Tech, Healthcare, Industrial). |

##### BẢNG 1.5: Đặc tả bảng chiều DIM_FUNDING
| STT | Phân loại | Tên thuộc tính | Kiểu dữ liệu | Ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :---: | :--- |
| **1** | Khóa chính (PK) | `FundingKey` | `INT (Identity)` | Khóa đại diện thay thế tự tăng định danh cấu trúc tài trợ vốn. |
| **2** | Thuộc tính | `Funding_Path` | `NVARCHAR(50)` | Kênh huy động vốn chính (bootstrapped, angel, vc_seed, vc_series_a_plus). |
| **3** | Thuộc tính | `Funding_Tier` | `NVARCHAR(50)` | Phân tầng quy mô vốn gọi (Micro/Seed, Early Stage, Growth Stage, Late Stage). |
| **4** | Thuộc tính | `Capital_Backing` | `NVARCHAR(50)` | Phân loại vốn (Tự chủ tài chính / Bootstrapped vs Có quỹ đầu tư / External Capital). |

##### BẢNG 1.6: Đặc tả bảng chiều DIM_FOUNDER_TEAM
| STT | Phân loại | Tên thuộc tính | Kiểu dữ liệu | Ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :---: | :--- |
| **1** | Khóa chính (PK) | `FounderTeamKey` | `INT (Identity)` | Khóa đại diện thay thế tự tăng định danh hồ sơ ban sáng lập. |
| **2** | Thuộc tính | `Team_Size_Category` | `NVARCHAR(30)` | Quy mô ban sáng lập (Solo Founder, Duo Team, Large Team 3+). |
| **3** | Thuộc tính | `Has_Tech_Cofounder` | `VARCHAR(10)` | Sự hiện diện của Co-founder công nghệ (Yes / No). |
| **4** | Thuộc tính | `Prior_Exits_Tier` | `NVARCHAR(50)` | Kinh nghiệm thoái vốn (Chưa từng thoái vốn, 1 lần thoái vốn, Nhiều lần thoái vốn). |
| **5** | Thuộc tính | `Founder_Age_Group` | `NVARCHAR(30)` | Nhóm độ tuổi Founder chính (Young <30, Prime 30-45, Senior >45). |

##### BẢNG 1.7: Đặc tả bảng chiều DIM_OUTCOME
| STT | Phân loại | Tên thuộc tính | Kiểu dữ liệu | Ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :---: | :--- |
| **1** | Khóa chính (PK) | `OutcomeKey` | `INT (Identity)` | Khóa đại diện thay thế tự tăng định danh kết quả vòng đời. |
| **2** | Thuộc tính | `Outcome_Type` | `NVARCHAR(30)` | Kết quả kinh doanh chung cuộc (failed, still_operating, acquired, ipo). |
| **3** | Thuộc tính | `Success_Category` | `NVARCHAR(30)` | Phân loại thành công (Thành công / Sống sót vs Thất bại). |
| **4** | Thuộc tính | `Failure_Reason` | `NVARCHAR(100)` | Nguyên nhân giải thể cụ thể hoặc "Not Applicable / Survived". |

##### BẢNG 1.8: Đặc tả bảng thực tế FACT_STARTUP_SURVIVAL
| STT | Phân loại | Tên thuộc tính | Kiểu dữ liệu | Ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :---: | :--- |
| **1** | Khóa ngoại (FK) | `DateKey` | `INT` | Khóa ngoại tham chiếu đến `Dim_Date.DateKey`. |
| **2** | Khóa ngoại (FK) | `IndustryKey` | `INT` | Khóa ngoại tham chiếu đến `Dim_Industry.IndustryKey`. |
| **3** | Khóa ngoại (FK) | `FundingKey` | `INT` | Khóa ngoại tham chiếu đến `Dim_Funding.FundingKey`. |
| **4** | Khóa ngoại (FK) | `FounderTeamKey` | `INT` | Khóa ngoại tham chiếu đến `Dim_Founder_Team.FounderTeamKey`. |
| **5** | Khóa ngoại (FK) | `OutcomeKey` | `INT` | Khóa ngoại tham chiếu đến `Dim_Outcome.OutcomeKey`. |
| **6** | Khóa suy biến | `Startup_ID` | `VARCHAR(20)` | Mã định danh gốc của startup (Degenerate Dimension). |
| **7** | Fact Measure | `Total_Raised_USD` | `DECIMAL(18,2)` | Tổng số vốn tài trợ đã huy động lũy kế của startup (USD). |
| **8** | Fact Measure | `Monthly_Burn_Rate` | `DECIMAL(18,2)` | Mức chi tiêu tiền mặt ròng bình quân hàng tháng (USD/tháng). |
| **9** | Fact Measure | `Runway_Months` | `DECIMAL(10,2)` | Số tháng dự phòng tiền mặt an toàn của doanh nghiệp. |
| **10** | Fact Measure | `Years_To_Outcome` | `DECIMAL(10,2)` | Thời gian hoạt động từ khi thành lập đến khi có kết quả (năm). |
| **11** | Fact Measure | `Pivots_Count` | `INT` | Số lần thay đổi toàn diện mô hình kinh doanh hoặc sản phẩm. |
| **12** | Fact Measure | `Premature_Scaling_Count` | `INT` | Chỉ số đếm số lượng doanh nghiệp mắc sai lầm mở rộng non nớt. |
| **13** | Fact Measure | `Failed_Count` | `INT` | Chỉ số đếm số lượng doanh nghiệp rơi vào trạng thái thất bại. |
| **14** | Fact Measure | `Startup_Count` | `INT` | Chỉ số đếm số lượng doanh nghiệp khởi nghiệp (mặc định = 1 cho mỗi dòng Fact). |

---

### 4. BỘ CÂU HỎI TRUY VẤN VÀ PHÂN TÍCH NGHIỆP VỤ

#### 4.1 15 câu hỏi truy vấn nghiệp vụ (Manual SQL / Analysis)

##### Nhóm 1: Trụ cột Quản trị Tài chính & Dòng tiền
1. **[Tỷ lệ sống sót theo Phân khúc vốn & Hình thức huy động vốn]:** Doanh nghiệp khởi nghiệp tiếp cận nguồn vốn theo từng hình thức (`funding_path`) và phân khúc vốn (`Funding_Tier`) có tỷ lệ thất bại (`Failure Rate %`) và tỷ lệ thoái vốn thành công (`Acquired/IPO %`) chênh lệch như thế nào? Liệu việc gọi được vòng vốn lớn (`VC Series A+`) có đảm bảo tỷ lệ sống sót cao hơn nhóm tự lực cánh sinh (`Bootstrapped`) hay không?
2. **[Tương quan giữa Tốc độ đốt tiền và Nguy cơ cạn kiệt vốn]:** Mức đốt tiền trung bình hàng tháng (`monthly_burn_rate`) của các startup bị giải thể do lý do "hết tiền mặt" (`ran_out_of_cash`) cao hơn bao nhiêu phần trăm so với các startup vẫn đang duy trì hoạt động (`still_operating`), xét riêng theo từng phân khúc vốn huy động?
3. **[Vùng an toàn của thời gian duy trì dòng tiền (Runway Safety Buffer)]:** Mức dự phòng thời gian duy trì dòng tiền tại thời điểm ban đầu (`runway_months`) phân bổ theo các ngưỡng rủi ro (`< 6 tháng`, `6 - 12 tháng`, `12 - 24 tháng`, `> 24 tháng`) tác động như thế nào đến tuổi thọ trung bình (`years_to_outcome`) của startup trước khi đóng cửa?
4. **[Hiệu suất sử dụng vốn (Capital Efficiency Ratio)]:** Tỷ số giữa tổng vốn huy động trên mỗi năm tồn tại (`total_raised_usd / years_to_outcome`) của các startup thành công (IPO/Acquired) so với các startup thất bại khác biệt như thế nào giữa các ngành đòi hỏi vốn lớn (Biotech, Hardware) và các ngành phần mềm tinh gọn (Tech SaaS)?

##### Nhóm 2: Trụ cột Đội ngũ Sáng lập & Năng lực Nhân sự
5. **[Vai trò cốt lõi của Co-founder Kỹ thuật]:** Sự hiện diện của co-founder có chuyên môn kỹ thuật (`technical_cofounder = 1`) giúp làm giảm tỷ lệ thất bại bao nhiêu phần trăm trong các lĩnh vực công nghệ cao (Tech SaaS, Fintech, Biotech) so với nhóm không có co-founder kỹ thuật?
6. **[Quy mô nhóm sáng lập tối ưu (Solo Founder vs Co-founding Teams)]:** Tỷ lệ thất bại của các startup được vận hành bởi một sáng lập viên duy nhất (Solo Founder - `n_cofounders = 1`) có cao hơn đáng kể so với các nhóm đồng sáng lập (2, 3 hoặc 4 người) không, và số lượng thành viên đồng sáng lập nào mang lại tỷ lệ đạt trạng thái IPO cao nhất?
7. **[Ảnh hưởng của Kinh nghiệm thoái vốn quá khứ (Serial Entrepreneur Effect)]:** Các nhà sáng lập đã từng có lịch sử thoái vốn thành công trước đó (`founder_prior_exits >= 1`) có thời gian sống sót trung bình và tỷ lệ gọi vốn thành công ở các vòng lớn (`> 5M USD`) vượt trội hơn bao nhiêu lần so với các nhà sáng lập khởi nghiệp lần đầu (`founder_prior_exits = 0`)?
8. **[Mối liên hệ giữa Độ tuổi nhà sáng lập và Kết quả vòng đời]:** Nhóm độ tuổi nào của nhà sáng lập (`< 30`, `30 - 45`, `> 45`) chiếm tỷ trọng thành công (Exit qua Acquired/IPO) lớn nhất, và tỷ lệ mở rộng quy mô sai lầm (`premature_scaling`) có xu hướng tập trung nhiều hơn ở nhóm sáng lập viên trẻ tuổi hay không?

##### Nhóm 3: Trụ cột Năng lực Thực thi & Bối cảnh Thị trường
9. **[Cạm bẫy mở rộng quy mô quá sớm (The Premature Scaling Trap)]:** Những startup mắc phải sai lầm mở rộng quy mô trước hạn (`premature_scaling = 1`) có tỷ lệ thất bại chênh lệch như thế nào so với nhóm mở rộng đúng thời điểm, và lý do giải thể chính của nhóm này có phải là cạn kiệt dòng tiền (`ran_out_of_cash`) hay không?
10. **[Hiệu quả của chiến lược Chuyển hướng mô hình kinh doanh (Pivoting Strategy)]:** Số lần chuyển hướng mô hình (`pivots` từ 0 đến 3 lần) tác động như thế nào đến xác suất sống sót của startup? Có tồn tại một "ngưỡng chuyển hướng vàng" (ví dụ 1–2 lần) giúp tối ưu hóa khả năng tồn tại so với việc kiên định không đổi hướng (0 lần) hoặc chuyển hướng quá nhiều (3 lần)?
11. **[Bản đồ rủi ro theo Lĩnh vực kinh doanh (Industry Risk Profiling)]:** Trong số 11 ngành nghề kinh doanh, 3 ngành nghề nào có tỷ lệ thất bại cao nhất và 3 ngành nghề nào có tỷ lệ sống sót cao nhất? Lý do thất bại phổ biến nhất (Top Failure Reason) của từng ngành nghề cụ thể là gì?
12. **[Tác động của Chu kỳ Kinh tế vĩ mô theo Năm thành lập (Cohort Analysis)]:** Các thế hệ startup (Cohorts) thành lập trong giai đoạn khủng hoảng tài chính (2008 - 2011) và giai đoạn đại dịch Covid-19 (2020 - 2021) có thời gian cầm cự (`years_to_outcome`) và lượng vốn huy động trung bình khác biệt như thế nào so với thế hệ thành lập trong kỷ nguyên bùng nổ vốn rẻ (Tech Bull Run 2012 - 2019)?

##### Nhóm 4: Trụ cột Khai phá Dữ liệu, Phân loại & Chỉ số Đột phá
13. **[Phân tích cấu trúc nguyên nhân sụp đổ theo Thời gian hoạt động]:** Trong các giai đoạn tuổi thọ khác nhau (`Năm 1 - 2`, `Năm 3 - 5`, `Trên 5 năm`), cơ cấu nguyên nhân thất bại (`failure_reason`) biến động ra sao? Nguyên nhân do "Xung đột nội bộ" (`team_conflict`) hay "Không có nhu cầu thị trường" (`no_market_need`) diễn ra sớm hơn so với việc "Bị đối thủ đè bẹp" (`outcompeted`)?
14. **[Đặc trưng của Top 1% Siêu Startup đạt trạng thái Niêm yết (IPO Profile)]:** Nhóm các startup đặc biệt thành công đạt tới ngưỡng IPO (chiếm tỷ lệ thiểu số trong tập dữ liệu) sở hữu những đặc trưng chung nào nổi bật nhất về: cơ cấu đội ngũ sáng lập, hình thức huy động vốn, số lần chuyển hướng mô hình và lượng vốn huy động trung bình so với toàn bộ phần còn lại?
15. **[Đánh giá bộ chỉ số cảnh báo sớm nguy cơ phá sản phục vụ Data Mining]:** Khi kết hợp đồng thời 3 yếu tố rủi ro cao: *Không có co-founder kỹ thuật*, *Mắc bẫy Premature Scaling* và *Runway dưới 6 tháng*, xác suất doanh nghiệp bị giải thể (`failed = 1`) đạt mức bao nhiêu phần trăm? Đây có phải là tổ hợp thuộc tính có lực phân tách mạnh nhất trong mô hình phân lớp nhị phân hay không?

---

#### 4.2 15 câu hỏi truy vấn đa chiều (MDX Queries)

1. **[MDX 01 - Tổng vốn và số lượng theo lĩnh vực]:** Viết truy vấn MDX tính tổng số vốn huy động (`[Measures].[Total Raised USD]`) và số lượng startup (`[Measures].[Startup Count]`) theo từng ngành nghề kinh doanh (`[Dim Industry].[Industry Name]`).
2. **[MDX 02 - Xếp hạng tỷ lệ thất bại theo năm thành lập]:** Viết truy vấn MDX tính tỷ lệ thất bại (`[Measures].[Failure Rate %]`) theo từng năm thành lập và sắp xếp thứ tự giảm dần (`ORDER(..., BDESC)`).
3. **[MDX 03 - Top 3 lĩnh vực đốt tiền cao nhất thời kỳ bùng nổ công nghệ]:** Viết truy vấn MDX dùng hàm `TOPCOUNT` xác định 3 lĩnh vực có tốc độ đốt tiền trung bình hàng tháng cao nhất trong giai đoạn kinh tế `Bùng nổ Công nghệ 2012-2019`.
4. **[MDX 04 - Ma trận so sánh tỷ lệ thất bại theo quy mô đội ngũ và kênh vốn]:** Viết truy vấn MDX sử dụng `CROSSJOIN` so sánh tỷ lệ thất bại giữa các nhóm quy mô ban sáng lập (`[Dim Founder Team].[Team Size Category]`) theo từng kênh tài trợ vốn (`[Dim Funding].[Funding Path]`).
5. **[MDX 05 - Thời gian sống sót và số thương vụ thoái vốn theo thập kỷ]:** Viết truy vấn MDX tính thời gian tồn tại trung bình và số lượng doanh nghiệp đã thực hiện M&A hoặc IPO (`Outcome_Type IN ('acquired', 'ipo')`) theo từng thập kỷ thành lập (`2000s`, `2010s`, `2020s`).
6. **[MDX 06 - Cơ cấu nguyên nhân thất bại trong ngành SaaS và AI]:** Viết truy vấn MDX hiển thị cơ cấu các nguyên nhân thất bại chính (`[Dim Outcome].[Failure Reason]`) của các doanh nghiệp trong lĩnh vực phần mềm (`tech_saas`).
7. **[MDX 07 - Tỷ trọng phân bổ dòng vốn theo phân tầng quy mô]:** Viết truy vấn MDX tính tỷ lệ phần trăm số vốn đầu tư chảy vào từng phân tầng vốn (`Funding_Tier`) so với tổng vốn toàn thị trường (`[Dim Funding].[Funding Tier].CurrentMember / [Dim Funding].[Funding Tier].[All]`).
8. **[MDX 08 - Lọc ngành có tỷ lệ Premature Scaling vượt ngưỡng 40%]:** Viết truy vấn MDX dùng hàm `FILTER` lọc danh sách các ngành có tỷ lệ mắc bẫy mở rộng non nớt (`Premature Scaling Rate %`) vượt trên mức 40%.
9. **[MDX 09 - Phân tích Runway trung bình theo Co-founder kỹ thuật và nhóm tuổi]:** Viết truy vấn MDX phân tích số tháng dự phòng tiền mặt trung bình của startup có và không có Co-founder kỹ thuật theo từng nhóm tuổi Founder (`Young`, `Prime`, `Senior`).
10. **[MDX 10 - Tỷ lệ thất bại lũy kế theo số lần thoái vốn quá khứ]:** Viết truy vấn MDX tính tỷ lệ thất bại theo các phân tầng kinh nghiệm thoái vốn của nhà sáng lập (`Chưa từng thoái vốn`, `1 lần`, `Nhiều lần 2+`).
11. **[MDX 11 - So sánh chi tiêu tiền mặt giữa Bootstrapped và Venture Capital]:** Viết truy vấn MDX so sánh mức chi tiêu tiền mặt hàng tháng (`Monthly Burn Rate`) giữa nhóm tự thân vận động (`bootstrapped`) và nhóm nhận vốn đầu tư mạo hiểm (`vc_seed`, `vc_series_a_plus`).
12. **[MDX 12 - Số lần xoay trục mô hình giữa startup đóng cửa và còn hoạt động]:** Viết truy vấn MDX xác định số lần chuyển hướng mô hình (`Pivots`) trung bình của nhóm doanh nghiệp đã giải thể (`failed`) so với nhóm vẫn đang duy trì hoạt động (`still_operating`).
13. **[MDX 13 - Top 5 năm thành lập sản sinh nhiều startup thành công nhất]:** Viết truy vấn MDX tìm 5 năm thành lập có số lượng startup đạt trạng thái thành công (`Success_Category = 'Thành công / Sống sót'`) cao nhất cùng số vốn huy động tương ứng.
14. **[MDX 14 - Chỉ số rủi ro thanh khoản dòng tiền theo kênh tài trợ]:** Viết truy vấn MDX tính toán chỉ số rủi ro thanh khoản (tỷ số giữa tốc độ đốt tiền hàng tháng và vốn huy động) theo từng kênh tài trợ vốn.
15. **[MDX 15 - Ma trận đa chiều chéo xác định tỷ lệ thành công cao nhất]:** Viết truy vấn MDX phân tích ma trận đa chiều chéo giữa nhóm tuổi của nhà sáng lập và các nhóm ngành nhằm xác định tổ hợp có tỷ lệ thành công cao nhất.

---

#### 4.3 5 kịch bản phân tích PivotTable trong Microsoft Excel

1. **[PivotTable 01 - Ma trận Ngành vs Kênh vốn]:** Xây dựng bảng PivotTable phân tích ma trận hai chiều giữa Lĩnh vực hoạt động (Hàng) và Lộ trình huy động vốn (Cột) để so sánh Tốc độ đốt tiền hàng tháng và Số tháng dự phòng tiền mặt trung bình.
2. **[PivotTable 02 - Cơ cấu Ban sáng lập vs Tỷ lệ thất bại]:** Thiết lập PivotTable thể hiện mối liên hệ giữa Quy mô ban sáng lập cùng Sự hiện diện của Co-founder công nghệ (Hàng) với Tỷ lệ thất bại chung và Số lượng startup tương ứng (Giá trị).
3. **[PivotTable 03 - Phân tầng Vốn vs Nguyên nhân sụp đổ kèm Slicer Năm]:** Xây dựng PivotTable kết hợp Slicer lọc theo Năm thành lập để phân tích Các nguyên nhân thất bại chính (Hàng) theo từng Phân tầng quy mô vốn (Cột) nhằm làm rõ nguyên nhân gây đổ vỡ dòng tiền.
4. **[PivotTable 04 - Bẫy Premature Scaling kết hợp Pivots vs Tuổi thọ trung bình]:** Tạo bảng PivotTable trực quan hóa mức độ ảnh hưởng của Sai lầm mở rộng quy mô quá sớm kết hợp cùng Số lần thay đổi mô hình kinh doanh đối với Thời gian tồn tại trung bình của doanh nghiệp.
5. **[PivotTable 05 - Báo cáo Đa cấp Phân bổ Vốn & Thương vụ Thoái vốn]:** Thiết lập báo cáo PivotTable đa cấp phân tích sự phân bổ của Tổng số vốn đầu tư đã huy động và Số lượng doanh nghiệp đạt kết quả thoái vốn (M&A/IPO) theo Nhóm ngành và Kinh nghiệm thoái vốn trước đây của nhà sáng lập.

---

### 5. KẾ HOẠCH BÀN GIAO VÀ PHÂN CÔNG CÔNG VIỆC

#### 5.1 Cấu trúc thư mục bàn giao chuẩn (Final Project Deliverables)
```text
FINAL_PROJECT_DWH_OLAP/
│
├── Data/
│   ├── startup_survival_master.csv        # File dữ liệu gốc 48.000 dòng, 30 cột từ Kaggle
│   ├── data_dictionary_startup.csv        # Từ điển dữ liệu mô tả thuộc tính
│   └── startup_survival_cleaned.csv       # File dữ liệu sạch 48.000 dòng, 24 thuộc tính sau tiền xử lý
│
├── Database/
│   ├── StartupSurvival_DW.mdf             # Data file của Kho dữ liệu SQL Server
│   ├── StartupSurvival_DW.ldf             # Log file của Kho dữ liệu SQL Server
│   └── DDL_Create_Tables.sql              # Script tạo bảng Star Schema, khóa chính, khóa ngoại và chỉ mục
│
├── Source/
│   ├── Python_Cleansing/
│   │   └── data_cleansing.py              # Pipeline Python tiền xử lý và chuẩn hóa dữ liệu
│   ├── SSIS_Startup_ETL/                  # Solution ETL Microsoft SSIS (.sln & .dtsx)
│   ├── SSAS_Startup_Cube/                 # Solution Cube Microsoft SSAS Multidimensional (.sln)
│   └── Excel_Pivot_Analysis.xlsx          # File 5 PivotTable & PivotChart kết nối SSAS
│
├── Reports/
│   ├── PowerBI_Reports.pbix               # 3 Dashboard phân tích chuyên sâu trên Power BI
│   └── LookerStudio_Links.txt             # Link truy cập 3 Dashboard trên Google Looker Studio
│
├── Video/
│   └── Demo_System_Walkthrough.mp4        # Video quay luồng SSIS, SSAS Cube, Power BI và Data Mining
│
├── Document/
│   └── BAO_CAO_DO_AN_KHO_DU_LIEU_OLAP.md  # Báo cáo đồ án hoàn chỉnh theo chuẩn Markdown
│
└── group_members.txt                      # Thông tin sinh viên, MSSV và phân công công việc
```

#### 5.2 Phân công nhiệm vụ nhóm 3 sinh viên

| STT | Họ và tên sinh viên | Vai trò chính | Nhiệm vụ kỹ thuật cụ thể | Tỷ lệ đóng góp |
| :---: | :--- | :--- | :--- | :---: |
| **1** | **Sinh viên 1** (Trưởng nhóm) | Data Engineer & SSIS Lead | - Khảo sát và tiền xử lý dữ liệu thô (Python ETL).<br>- Thiết kế DDL Star Schema trên SQL Server.<br>- Xây dựng Package SSIS ETL hoàn chỉnh nạp Dim/Fact.<br>- Soạn 15 câu truy vấn SQL Manual. | 34% |
| **2** | **Sinh viên 2** | SSAS Architect & MDX Specialist | - Xây dựng SSAS Multidimensional Project.<br>- Thiết kế Hierarchies, Measures, KPIs trên Cube.<br>- Soạn 15 câu truy vấn MDX nâng cao.<br>- Xây dựng 5 PivotTable trên Excel kết nối Cube. | 33% |
| **3** | **Sinh viên 3** | BI Analyst & Data Mining Lead | - Thiết kế 3 Dashboard trên Power BI Desktop.<br>- Thiết kế 3 Dashboard trên Looker Studio.<br>- Xây dựng mô hình Data Mining (Classification).<br>- Tổng hợp tài liệu báo cáo và quay Video demo. | 33% |
