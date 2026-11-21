"""Vẽ hình Chương 5 (chữ tiếng Việt) từ dữ liệu xuất khỏi StartupSurvival_DW.

Usage: python dm_figures.py <dw_dm_h.csv> <out_dir>
Cùng cách chia và tham số với dm_baseline.py; script dừng nếu ROC-AUC lệch số đã chốt trong bản thảo.
"""
import re
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, PercentFormatter
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (average_precision_score, confusion_matrix, precision_recall_curve, roc_auc_score,
                             roc_curve)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier, plot_tree

src, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({'font.family': 'Arial', 'font.size': 10, 'axes.titlesize': 12, 'axes.titleweight': 'bold',
                     'figure.dpi': 100, 'savefig.dpi': 200, 'axes.spines.top': False, 'axes.spines.right': False})
RED, BLUE, GREY = '#C0504D', '#4F81BD', '#7F7F7F'


def vn(x, d=2):
    """Số kiểu Việt Nam: 1.234,56"""
    return f'{x:,.{d}f}'.replace(',', '#').replace('.', ',').replace('#', '.')


pct_axis = FuncFormatter(lambda v, _: vn(100 * v, 0) + '%')
num_axis = FuncFormatter(lambda v, _: vn(v, 0))

VI = {'industry': 'Ngành', 'founding_year': 'Năm thành lập', 'funding_path': 'Nguồn vốn',
      'founder_prior_exits': 'Hồ sơ founder', 'prior_failures': 'Số lần thất bại trước',
      'domain_experience_years': 'Năm kinh nghiệm ngành', 'technical_cofounder': 'Có co-founder kỹ thuật',
      'age_of_founder': 'Tuổi founder', 'did_customer_validation': 'Đã xác thực khách hàng',
      'premature_scaling': 'Mở rộng sớm', 'total_raised_usd': 'Tổng vốn huy động',
      'monthly_burn_rate': 'Chi tiêu hằng tháng', 'runway_months': 'Runway (tháng)', 'n_cofounders': 'Số co-founder',
      'pivots': 'Số lần pivot', 'product_market_fit_score': 'Điểm PMF', 'unit_economics_score': 'Điểm unit economics',
      'marketing_effectiveness': 'Hiệu quả marketing', 'cofounder_conflict': 'Xung đột co-founder',
      'team_completeness': 'Độ hoàn thiện đội ngũ', 'failed': 'Thất bại'}
IND = {'tech_saas': 'Tech / SaaS', 'fintech': 'Fintech', 'healthtech': 'Y tế số', 'biotech': 'Công nghệ sinh học',
       'consumer_app': 'Ứng dụng tiêu dùng', 'ecommerce': 'Thương mại điện tử', 'marketplace': 'Sàn giao dịch',
       'hardware': 'Phần cứng', 'food_bev': 'Thực phẩm & đồ uống', 'agriculture': 'Nông nghiệp', 'services': 'Dịch vụ'}
FUND = {'bootstrapped': 'Tự thân', 'angel': 'Nhà đầu tư thiên thần', 'vc_seed': 'VC vòng hạt giống',
        'vc_series_a_plus': 'VC Series A trở lên'}


def save(fig, name):
    fig.tight_layout()
    fig.savefig(out / name, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print('saved', name)


d = pd.read_csv(src, encoding='utf-8-sig').sort_values('startup_id').reset_index(drop=True)
y = d['failed']
X = d.drop(columns=['startup_id', 'failed'])
CAT = ['industry', 'funding_path']
NUM = [c for c in X.columns if c not in CAT]
lab = y.map({1: 'Thất bại', 0: 'Không thất bại'})

# ---------- 5.1.4 EDA ----------
fig, ax = plt.subplots(figsize=(5.5, 3.6))
cnt = y.value_counts().reindex([1, 0])
bars = ax.bar(['Thất bại', 'Không thất bại'], cnt.values, color=[RED, BLUE], width=0.55)
for b, v in zip(bars, cnt.values):
    ax.text(b.get_x() + b.get_width() / 2, v, f'{vn(v, 0)}\n({vn(100 * v / len(y))}%)', ha='center', va='bottom')
ax.set_ylim(0, cnt.max() * 1.22)
ax.yaxis.set_major_formatter(num_axis)
ax.set_ylabel('Số startup')
ax.set_title('Phân bố biến mục tiêu failed')
save(fig, 'H5_01_phan_bo_nhan.png')

fig, axes = plt.subplots(2, 2, figsize=(9, 6))
for ax, col in zip(axes.flat, ['product_market_fit_score', 'runway_months', 'unit_economics_score', 'cofounder_conflict']):
    sns.kdeplot(data=d.assign(nhan=lab), x=col, hue='nhan', hue_order=['Thất bại', 'Không thất bại'],
                palette=[RED, BLUE], common_norm=False, fill=True, alpha=0.25, ax=ax,
                clip=(d[col].min(), d[col].max()))  # không vẽ mật độ ngoài miền dữ liệu
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: vn(v, 2)))
    ax.set_xlabel(VI[col])
    ax.set_ylabel('Mật độ')
    ax.get_legend().set_title('')
    ax.xaxis.set_major_formatter(num_axis)
fig.suptitle('Phân phối các thuộc tính thực thi và tài chính theo kết cục', fontweight='bold')
save(fig, 'H5_02_phan_phoi_theo_ket_cuc.png')

fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
for ax, col in zip(axes, ['total_raised_usd', 'monthly_burn_rate']):
    tmp = pd.DataFrame({'v': np.log10(d[col] + 1), 'nhan': lab})
    sns.boxplot(data=tmp, x='nhan', y='v', order=['Thất bại', 'Không thất bại'], hue='nhan',
                palette={'Thất bại': RED, 'Không thất bại': BLUE}, legend=False, fliersize=1, ax=ax)
    ax.set_xlabel('')
    ax.set_ylabel(f'log10({VI[col]} + 1), USD')
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: vn(v, 1)))
fig.suptitle('Vốn huy động và chi tiêu hằng tháng (thang log) theo kết cục', fontweight='bold')
save(fig, 'H5_03_von_va_chi_tieu.png')

corr = d[NUM + ['failed']].corr()
names = [VI[c] for c in corr.columns]
fig, ax = plt.subplots(figsize=(10, 8.5))
sns.heatmap(corr, cmap='RdBu_r', vmin=-1, vmax=1, square=True, annot=corr.map(lambda v: vn(0.0 if abs(v) < 0.005 else v, 2)).values, fmt='',
            annot_kws={'size': 6.5}, xticklabels=names, yticklabels=names, cbar_kws={'shrink': 0.7}, ax=ax)
ax.collections[0].colorbar.ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: vn(v, 2)))
ax.set_title('Ma trận tương quan giữa các thuộc tính số và biến mục tiêu')
save(fig, 'H5_04_ma_tran_tuong_quan.png')

fig, axes = plt.subplots(1, 2, figsize=(10, 4.2), gridspec_kw={'width_ratios': [1.6, 1]})
r = d.groupby('industry')['failed'].mean().sort_values()
axes[0].barh([IND[i] for i in r.index], r.values, color=RED)
for i, v in enumerate(r.values):
    axes[0].text(v + 0.01, i, vn(100 * v) + '%', va='center', fontsize=8)
r2 = d.groupby('funding_path')['failed'].mean().reindex(list(FUND))
axes[1].bar([FUND[i] for i in r2.index], r2.values, color=RED, width=0.6)
for i, v in enumerate(r2.values):
    axes[1].text(i, v + 0.015, vn(100 * v) + '%', ha='center', fontsize=8)
axes[1].set_xticks(range(len(r2)), ['Tự thân', 'Nhà đầu tư\nthiên thần', 'VC vòng\nhạt giống', 'VC Series A\ntrở lên'],
                   fontsize=8.5)
for ax in axes:
    (ax.xaxis if ax is axes[0] else ax.yaxis).set_major_formatter(pct_axis)
axes[0].set_xlim(0, 1)
axes[1].set_ylim(0, 1)
axes[0].set_title('Theo ngành', fontsize=10)
axes[1].set_title('Theo nguồn vốn', fontsize=10)
fig.suptitle('Tỷ lệ thất bại theo ngành và nguồn vốn', fontweight='bold')
save(fig, 'H5_05_ty_le_theo_nganh_nguon_von.png')

band = pd.cut(d['product_market_fit_score'], [-0.01, 2, 4, 6, 8, 10.01], right=False,
              labels=['0–<2', '2–<4', '4–<6', '6–<8', '8–10'])
t = d.assign(band=band).groupby(['band', 'premature_scaling'], observed=True)['failed'].mean().unstack()
fig, ax = plt.subplots(figsize=(7.5, 4))
xs = np.arange(len(t))
for k, (col, name, colr) in enumerate([(0, 'Không mở rộng sớm', BLUE), (1, 'Mở rộng sớm', RED)]):
    ax.bar(xs + (k - 0.5) * 0.38, t[col].values, 0.38, label=name, color=colr)
    for x0, v in zip(xs, t[col].values):
        ax.text(x0 + (k - 0.5) * 0.38, v + 0.012, vn(100 * v, 1) + '%', ha='center', fontsize=7.5)
ax.set_xticks(xs, t.index)
ax.set_xlabel('Dải điểm PMF')
ax.set_ylabel('Tỷ lệ thất bại')
ax.set_ylim(0, 1)
ax.yaxis.set_major_formatter(pct_axis)
ax.legend(frameon=False)
ax.set_title('Tỷ lệ thất bại theo dải PMF và việc mở rộng sớm')
save(fig, 'H5_06_pmf_va_mo_rong_som.png')

# ---------- Mô hình (cùng cấu hình dm_baseline.py) ----------
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
pre_s = ColumnTransformer([('cat', OneHotEncoder(handle_unknown='ignore'), CAT), ('num', StandardScaler(), NUM)])
pre_t = ColumnTransformer([('cat', OneHotEncoder(handle_unknown='ignore'), CAT), ('num', 'passthrough', NUM)])
lr = Pipeline([('p', pre_s), ('m', LogisticRegression(max_iter=2000))])
dt = Pipeline([('p', pre_t), ('m', DecisionTreeClassifier(max_depth=8, min_samples_leaf=200, random_state=42))])
hgb = Pipeline([('p', pre_t), ('m', HistGradientBoostingClassifier(learning_rate=0.05, max_iter=400, early_stopping=True, random_state=42))])
lrb = Pipeline([('p', pre_s), ('m', LogisticRegression(max_iter=2000, class_weight='balanced'))])
MODELS = [('Logistic Regression', lr, 0.7233), ('Decision Tree', dt, 0.6747), ('Gradient Boosting (histogram)', hgb, 0.7144)]
proba = {}
for name, m, expected in MODELS:
    m.fit(Xtr, ytr)
    proba[name] = m.predict_proba(Xte)[:, 1]
    auc = roc_auc_score(yte, proba[name])
    assert abs(auc - expected) < 6e-5, f'{name}: ROC-AUC {auc:.4f} khác số đã chốt {expected}'
    print(f'{name}: ROC-AUC {auc:.4f} OK')
lrb.fit(Xtr, ytr)

COL = {'Logistic Regression': RED, 'Decision Tree': '#9BBB59', 'Gradient Boosting (histogram)': '#F79646'}
fig, axes = plt.subplots(1, 2, figsize=(10, 5.6))
for name, p in proba.items():
    fpr, tpr, _ = roc_curve(yte, p)
    axes[0].plot(fpr, tpr, color=COL[name], lw=1.6, label=f'{name} (AUC = {vn(roc_auc_score(yte, p), 4)})')
    pr, rc, _ = precision_recall_curve(yte, p)
    axes[1].plot(rc, pr, color=COL[name], lw=1.6, label=f'{name} (AP = {vn(average_precision_score(yte, p), 4)})')
axes[0].plot([0, 1], [0, 1], ls='--', color=GREY, lw=1, label='Đoán ngẫu nhiên (AUC = 0,5)')
axes[1].axhline(yte.mean(), ls='--', color=GREY, lw=1, label=f'Tỷ lệ thất bại ({vn(100 * yte.mean())}%)')
axes[0].set(xlabel='Tỷ lệ dương tính giả (1 − specificity)', ylabel='Tỷ lệ dương tính thật (recall)', title='Đường ROC')
axes[1].set(xlabel='Recall (lớp thất bại)', ylabel='Precision (lớp thất bại)', title='Đường Precision–Recall')
axes[1].set_ylim(0.6, 1.0)
for ax in axes:
    ax.legend(fontsize=7.5, frameon=False, loc='upper center', bbox_to_anchor=(0.5, -0.18), ncol=2)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: vn(v, 1)))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: vn(v, 2)))
fig.suptitle('So sánh ba mô hình trên tập kiểm thử (9.600 startup)', fontweight='bold')
save(fig, 'H5_07_roc_pr.png')

fig, axes = plt.subplots(1, 2, figsize=(9.5, 4))
for ax, (title, m) in zip(axes, [('Không đặt trọng số lớp', lr), ("class_weight = 'balanced'", lrb)]):
    cm = confusion_matrix(yte, m.predict(Xte), labels=[0, 1])
    rate = cm / cm.sum(axis=1, keepdims=True)
    ann = np.array([[f'{vn(cm[i, j], 0)}\n({vn(100 * rate[i, j], 1)}%)' for j in range(2)] for i in range(2)])
    sns.heatmap(rate, annot=ann, fmt='', cmap='Blues', vmin=0, vmax=1, cbar=False, ax=ax,
                xticklabels=['Dự đoán: không thất bại', 'Dự đoán: thất bại'],
                yticklabels=['Thực tế: không thất bại', 'Thực tế: thất bại'])
    ax.set_title(title, fontsize=10)
fig.suptitle('Ma trận nhầm lẫn của Logistic Regression (ngưỡng 0,5)', fontweight='bold')
save(fig, 'H5_08_ma_tran_nham_lan.png')


def feat_name(n):
    kind, col = n.split('__', 1)
    for base, mp in (('industry', IND), ('funding_path', FUND)):
        if kind == 'cat' and col.startswith(base + '_'):
            return f'{VI[base]}: {mp[col[len(base) + 1:]]}'
    return VI[col]


coef = pd.Series(lr.named_steps['m'].coef_[0], index=[feat_name(n) for n in lr.named_steps['p'].get_feature_names_out()])
top = coef.reindex(coef.abs().sort_values(ascending=False).index[:12]).sort_values()
fig, ax = plt.subplots(figsize=(7.5, 4.6))
ax.barh(top.index, top.values, color=[RED if v > 0 else BLUE for v in top.values])
for i, v in enumerate(top.values):
    ax.text(v + (0.01 if v > 0 else -0.01), i, vn(v, 3), va='center', ha='left' if v > 0 else 'right', fontsize=8)
ax.axvline(0, color='black', lw=0.8)
ax.set_xlim(top.min() - 0.15, top.max() + 0.15)
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: vn(v, 1)))
ax.set_xlabel('Hệ số chuẩn hóa (dương = tăng rủi ro thất bại)')
ax.set_title('12 hệ số lớn nhất của Logistic Regression')
save(fig, 'H5_09_he_so_logistic.png')

pi = permutation_importance(hgb, Xte, yte, scoring='roc_auc', n_repeats=5, random_state=42, n_jobs=-1)
imp = pd.Series(pi.importances_mean, index=[VI[c] for c in X.columns]).sort_values().tail(12)
fig, ax = plt.subplots(figsize=(7.5, 4.6))
ax.barh(imp.index, imp.values, color='#F79646')
for i, v in enumerate(imp.values):
    ax.text(v + 0.0008, i, vn(v, 3), va='center', fontsize=8)
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: vn(v, 2)))
ax.set_xlabel('Mức giảm ROC-AUC khi xáo trộn thuộc tính')
ax.set_title('Độ quan trọng thuộc tính (Gradient Boosting, permutation)')
save(fig, 'H5_10_do_quan_trong_thuoc_tinh.png')

shallow = Pipeline([('p', pre_t), ('m', DecisionTreeClassifier(max_depth=3, min_samples_leaf=200, random_state=42))]).fit(Xtr, ytr)
fn = [feat_name(n) for n in shallow.named_steps['p'].get_feature_names_out()]
fig, ax = plt.subplots(figsize=(14, 6.2))
plot_tree(shallow.named_steps['m'], feature_names=fn, class_names=['Không thất bại', 'Thất bại'], filled=True,
          proportion=True, impurity=False, rounded=True, fontsize=10, ax=ax)


def vn_num(m):
    v = float(m.group(0))
    return vn(v, 0) if v >= 1000 else vn(v, len(m.group(0).split('.')[1]))


def node_text(s):
    """Rút gọn nhãn plot_tree: điều kiện, % mẫu, % thất bại, dự đoán (tiếng Việt)."""
    out = []
    for line in s.split('\n'):
        if line.startswith('samples = '):
            out.append('Mẫu: ' + line.split('= ')[1])
        elif line.startswith('value = '):
            out.append('Thất bại: ' + vn(100 * float(line.split(',')[1].strip(' ]')), 1) + '%')
        elif line.startswith('class = '):
            out.append('→ ' + line.split('= ')[1])
        else:
            out.append(line.replace('True', 'Đúng').replace('False', 'Sai'))
    return re.sub(r'\d+\.\d+', vn_num, '\n'.join(out))


for txt in ax.texts:  # nhãn tiếng Việt, số kiểu Việt Nam
    txt.set_text(node_text(txt.get_text()))
ax.set_title('Cây quyết định độ sâu 3 dùng để rút luật sàng lọc (tập huấn luyện)', fontsize=12,
             fontweight='bold')
save(fig, 'H5_11_cay_quyet_dinh.png')

dimp = pd.Series(dt.named_steps['m'].feature_importances_,
                 index=[feat_name(n) for n in dt.named_steps['p'].get_feature_names_out()]).sort_values().tail(10)
fig, ax = plt.subplots(figsize=(7.5, 4.2))
ax.barh(dimp.index, dimp.values, color='#9BBB59')
for i, v in enumerate(dimp.values):
    ax.text(v + 0.004, i, vn(v, 3), va='center', fontsize=8)
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: vn(v, 2)))
ax.set_xlabel('Gini importance')
ax.set_title('Độ quan trọng thuộc tính của Decision Tree (độ sâu 8)')
save(fig, 'H5_12_do_quan_trong_cay.png')
