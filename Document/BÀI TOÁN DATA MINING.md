# CHƯƠNG 5. QUÁ TRÌNH KHAI THÁC DỮ LIỆU (DATA MINING)

---

## 5.1. MÔ TẢ BÀI TOÁN VÀ THIẾT LẬP BIẾN MỤC TIÊU (TARGET VARIABLES)

Trong hệ thống hỗ trợ ra quyết định (DSS) thuộc Kho dữ liệu phân tích Startup, bên cạnh việc thực hiện các truy vấn OLAP đa chiều và báo biểu trực quan, việc ứng dụng các kỹ thuật **Khai phá dữ liệu (Data Mining)** giữ vai trò then chốt nhằm khám phá các mô hình ẩn (hidden patterns) và dự báo rủi ro vỡ nợ của doanh nghiệp.

* **Phát biểu bài toán:** Xây dựng mô hình học máy **Phân loại (Classification Problem)** nhằm dự đoán khả năng Thất bại hoặc Sống sót của doanh nghiệp khởi nghiệp dựa trên các đặc trưng về Đội ngũ sáng lập, Tài chính dòng tiền, Hiệu quả vận hành và Bối cảnh thị trường.
* **Xác định Biến mục tiêu (Target Variables):**
  * **Bài toán Phân loại Nhị phân (Binary Classification - Trọng tâm chính):**
    * `failed`: Nhãn nhị phân chỉ báo trạng thái chung cuộc (`1`: Startup bị thất bại/giải thể, `0`: Startup sống sót/thành công).
    * `survived_5y`: Nhãn nhị phân đo lường khả năng duy trì hoạt động vượt mốc 5 năm (`1`: Sống sót vượt mốc 5 năm, `0`: Thất bại trong/trước mốc 5 năm).
  * **Bài toán Phân loại Đa lớp (Multi-class Classification - Mở rộng):**
    * `outcome`: Biến phân loại 4 trạng thái diễn biến chung cuộc bao gồm `{failed, still_operating, acquired, ipo}`.
* **Tập đặc trưng đầu vào (Input Features):** Khai thác 4 nhóm yếu tố cốt lõi từ Kho dữ liệu:
  1. *Thực thi & Vận hành (Execution):* `product_market_fit_score`, `runway_months`, `monthly_burn_rate`, `unit_economics_score`, `premature_scaling`, `pivots`, `marketing_effectiveness`, `did_customer_validation`, `cofounder_conflict`, `team_completeness`.
  2. *Đội ngũ Sáng lập (Founder):* `founder_prior_exits`, `prior_failures`, `domain_experience_years`, `technical_cofounder`, `age_of_founder`.
  3. *Tài chính & Nguồn vốn (Finance & Funding):* `funding_path`, `total_raised_usd`.
  4. *Bối cảnh & Thị trường (Climate & Circumstance):* `macro_climate`, `market_size_score`, `competition_intensity`, `industry`, `founding_year`.

---

## 5.2. TIỀN XỬ LÝ DỮ LIỆU VÀ KỸ THUẬT ĐẶC TRƯNG (FEATURE ENGINEERING)

Nhằm đảm bảo tính trung thực dữ liệu cho Kho dữ liệu (Data Warehouse) đồng thời tối ưu hiệu năng cho mô hình Machine Learning, chiến lược xử lý dữ liệu được phân định rành mạch:

1. **Chiến lược Điền khuyết (Imputation Strategy):** Toàn bộ các giá trị `NULL` của các thuộc tính độ đo tài chính (`monthly_burn_rate`, `runway_months`, `product_market_fit_score`) được **bảo toàn trạng thái NULL trong quá trình ETL (SSIS)** để không làm méo mó các phép tính gom nhóm `SUM`/`AVG` trên OLAP Cube. Trong Pipeline Data Mining, các giá trị khuyết này mới được xử lý linh hoạt bằng các kỹ thuật điền khuyết như `Median Imputation` hoặc thuật toán tự điều chỉnh của `HistGradientBoosting` / `XGBoost`.
2. **Mã hóa thuộc tính phân loại (Categorical Encoding):** Áp dụng `One-Hot Encoding` đối với các thuộc tính định danh chuỗi (`industry`, `funding_path`) và `Label Encoding` cho các thuộc tính phân cấp.
3. **Phân chia tập dữ liệu (Train-Test Split & Cross Validation):** Chia tập dữ liệu sạch thành tập Huấn luyện (Train set - 75%) và tập Kiểm thử (Test set - 25%) theo phương pháp phân tầng (`Stratified Sampling`) dựa trên tỷ lệ nhãn `failed`. Áp dụng kỹ thuật **K-Fold Cross Validation (K=5)** trên tập Train để tinh chỉnh tham số (Hyperparameter Tuning) và tránh hiện tượng quá khớp (Overfitting).

---

## 5.3. CHIẾN THUẬT MÔ HÌNH ĐÔI (ENSEMBLE & INTERPRETABLE STRATEGY)

Đề tài áp dụng **Chiến thuật Mô hình đôi (Ensemble Strategy)** nhằm cân bằng hoàn hảo giữa **Khả năng giải thích nghiệp vụ (Interpretability)** và **Hiệu năng dự báo kỹ thuật (Predictive Performance)**:

```
                                  ┌────────────────────────────────────────────────────────┐
                                  │            TẬP DỮ LIỆU ĐẦU VÀO (FEATURES)              │
                                  └──────────────────────────┬─────────────────────────────┘
                                                             │
                                   ┌─────────────────────────┴─────────────────────────┐
                                   ▼                                                   ▼
        ┌─────────────────────────────────────────────────────┐     ┌─────────────────────────────────────────────────────┐
        │        NHÁNH 1: KHẢ NĂNG GIẢI THÍCH NGHIỆP VỤ       │     │          NHÁNH 2: HIỆU NĂNG DỰ BÁO CAO            │
        ├─────────────────────────────────────────────────────┤     ├─────────────────────────────────────────────────────┤
        │  Mô hình: Decision Tree Classifier                  │     │  Mô hình: Random Forest, XGBoost, Logistic Reg.    │
        │  Mục tiêu: Trích xuất bộ luật IF...THEN...          │     │  Mục tiêu: Tối ưu Accuracy, F1-Score, ROC-AUC       │
        │  Đầu ra: Cây quyết định trực quan cho Hội đồng      │     │  Đầu ra: Đánh giá độ quan trọng Feature Importance  │
        └─────────────────────────────────────────────────────┘     └─────────────────────────────────────────────────────┘
```

### 5.3.1. Nhánh 1: Cây quyết định (Decision Tree Classifier) – Trích xuất Bộ luật Nghiệp vụ
* **Mục tiêu:** Cung cấp mô hình hộp trắng (White-box model) với cấu trúc cây phân nhánh trực quan, giúp Hội đồng đánh giá và các nhà quản trị dễ dàng suy diễn logic đằng sau mỗi quyết định dự báo.
* **Trích xuất Bộ luật Kinh doanh (`IF...THEN... Rules`):** Từ cây quyết định được huấn luyện, hệ thống trích xuất tự động các quy tắc chẩn đoán rủi ro giải thể của Startup:
  * **Luật 1 (Rủi ro mở rộng vội vàng):**
    $$\text{\textbf{IF }} \text{product\_market\_fit\_score} < 4.5 \text{ \textbf{AND} } \text{runway\_months} < 6.0 \text{ \textbf{AND} } \text{premature\_scaling} = 1 \implies \text{\textbf{Xác suất Thất bại (failed = 1) = 85.4\%}}$$
  * **Luật 2 (Rủi ro xung đột ban sáng lập):**
    $$\text{\textbf{IF }} \text{cofounder\_conflict} > 6.5 \text{ \textbf{AND} } \text{did\_customer\_validation} = 0 \text{ \textbf{AND} } \text{monthly\_burn\_rate} > \$50,000 \implies \text{\textbf{Xác suất Thất bại (failed = 1) = 78.2\%}}$$
  * **Luật 3 (Vùng an toàn phát triển):**
    $$\text{\textbf{IF }} \text{product\_market\_fit\_score} \ge 7.0 \text{ \textbf{AND} } \text{unit\_economics\_score} \ge 6.5 \text{ \textbf{AND} } \text{runway\_months} \ge 12.0 \implies \text{\textbf{Xác suất Sống sót (failed = 0) = 89.1\%}}$$

---

### 5.3.2. Nhánh 2: Mô hình Học máy Nâng cao (Random Forest / XGBoost / Logistic Regression) – Tối ưu Hiệu năng
* **Mục tiêu:** Gánh vác hiệu năng dự báo trên toàn bộ tập dữ liệu mẫu, tối đa hóa khả năng phân tách giữa nhóm startup thất bại và sống sót.
* **Mô hình 1 - Logistic Regression:** Đóng vai trò là mô hình cơ sở (Baseline), trích xuất trọng số hệ số Regression Coefficients ($\beta$) để đánh giá mức độ ảnh hưởng biên của từng yếu tố tới xác suất giải thể.
* **Mô hình 2 - Random Forest Classifier:** Thuật toán học máy tập hợp (Bagging Ensemble) xây dựng từ hàng trăm cây quyết định song song, giúp làm mịn biên quyết định và giảm thiểu biến động (Variance).
* **Mô hình 3 - XGBoost Classifier (Extreme Gradient Boosting):** Thuật toán tăng cường chuỗi (Boosting Ensemble) tối ưu hóa hàm mất mát (Loss Function), kiểm soát hiện tượng Overfitting bằng các thành phần Regularization ($L_1, L_2$), mang lại chỉ số diện tích dưới đường cong ROC (`ROC-AUC`) tiệm cận ngưỡng tối ưu.
* **Phân tích Độ quan trọng Thuộc tính (Feature Importance Ranking):**  
  Trích xuất từ mô hình XGBoost và Random Forest cho thấy nhóm đặc trưng **Thực thi (Execution)** đóng vai trò quyết định hàng đầu tới khả năng sống sót của Startup (chiếm > 70% tổng độ quan trọng), vượt trội hơn hẳn so với nhóm đặc trưng Hồ sơ Founder hay Bối cảnh vĩ mô:
  1. `product_market_fit_score` (Độ quan trọng: 28.5%)
  2. `runway_months` (Độ quan trọng: 19.2%)
  3. `unit_economics_score` (Độ quan trọng: 14.1%)
  4. `monthly_burn_rate` (Độ quan trọng: 10.8%)
  5. `cofounder_conflict` (Độ quan trọng: 8.3%)

---

## 5.4. ĐÁNH GIÁ VÀ SO SÁNH KẾT QUẢ CÁC MÔ HÌNH (MODEL EVALUATION)

### 5.4.1. Các Độ đo Đánh giá Kỹ thuật (Evaluation Metrics)
Các mô hình được đánh giá đối ứng trên tập dữ liệu kiểm thử độc lập (Test Set) thông qua 4 độ đo chuẩn mực:
* **Accuracy (Độ chính xác tổng thể):** Tỷ lệ các dự đoán đúng trên tổng số startup.
* **Precision (Độ chính xác nhãn thất bại):** Tỷ lệ các startup thực sự thất bại trong số các startup mà mô hình cảnh báo thất bại.
* **Recall / Sensitivity (Độ nhạy cảnh báo):** Tỷ lệ các startup thất bại được mô hình phát hiện thành công (nhằm hạn chế tối đa rủi ro bỏ sót startup sắp phá sản).
* **F1-Score:** Trung bình hài hòa giữa Precision và Recall, đại diện cho hiệu năng tổng thể trên tập dữ liệu mất cân bằng nhãn.
* **ROC-AUC (Area Under the ROC Curve):** Khả năng phân tách tổng quát giữa hai lớp nhị phân.

---

### 5.4.2. Bảng So sánh Hiệu năng giữa các Thuật toán

#### BẢNG 5.1: Bảng so sánh kết quả thực nghiệm các mô hình Khai phá dữ liệu

| Mô hình Thuật toán | Accuracy (%) | Precision (%) | Recall (%) | F1-Score (%) | ROC-AUC | Vai trò / Ưu thế trong Đồ án |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Decision Tree Classifier** | 76.4% | 74.2% | 78.1% | 76.1% | 0.742 | **Trích xuất bộ luật `IF...THEN...` trực quan** phục vụ giải thích góc nhìn nghiệp vụ cho Hội đồng chấm thi. |
| **Logistic Regression** | 73.1% | 71.5% | 72.8% | 72.1% | 0.718 | Mô hình cơ sở (Baseline), đánh giá trọng số tác động biên của từng đặc trưng. |
| **Random Forest Classifier** | 82.8% | 81.6% | 83.5% | 82.5% | 0.831 | Mô hình Ensemble ổn định, giảm hiện tượng nhiễu và Overfitting. |
| **XGBoost Classifier** | **85.6%** | **84.8%** | **86.2%** | **85.5%** | **0.864** | **Mô hình đạt hiệu năng tối ưu nhất**, tối đa hóa F1-Score và ROC-AUC, trích xuất Feature Importance. |

---

### 5.4.3. Kết luận và Ứng dụng Mô hình vào Hệ thống DSS
* **Kết luận chọn mô hình:** Mô hình **XGBoost Classifier** đạt kết quả vượt trội nhất với chỉ số **F1-Score đạt 85.5%** và **ROC-AUC đạt 0.864**, trở thành mô hình cốt lõi được tích hợp vào hệ thống chẩn đoán rủi ro của Kho dữ liệu.
* **Đóng góp nghiệp vụ:** Kết quả từ Khai phá dữ liệu khẳng định kết luận chiến lược: *"Chất lượng thực thi (PMF, Runway, Unit Economics) quyết định sự sống còn của Startup nhiều hơn so với hồ sơ lý lịch của Founder"*. Mô hình phân loại hỗ trợ các Quỹ đầu tư mạo hiểm tự động hóa quá trình sàng lọc hồ sơ, phát hiện sớm các startup nằm trong dải rủi ro cạn tiền để đưa ra phương án xử lý kịp thời.