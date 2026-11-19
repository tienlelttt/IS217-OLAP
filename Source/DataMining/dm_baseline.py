"""Preliminary baseline for Chapter 5 (failed 1/0). Usage: python dm_baseline.py <csv> <out.json>. Leakage columns removed."""
import json, sys, time
import numpy as np, pandas as pd
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score, GridSearchCV
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier, StackingClassifier
from sklearn.dummy import DummyClassifier
from sklearn.inspection import permutation_importance
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score, roc_auc_score,
                             average_precision_score, confusion_matrix)

d = pd.read_csv(sys.argv[1], encoding='utf-8-sig')  # PowerShell 5.1 writes a BOM
d = d.sort_values('startup_id').reset_index(drop=True)  # same split whatever the export order
LEAK = ['outcome', 'failure_reason', 'years_to_outcome', 'survived_5y']
CAT = ['industry', 'funding_path']
X = d.drop(columns=['startup_id', 'failed'] + LEAK, errors='ignore')  # DW export has no leakage columns
y = d['failed']
NUM = [c for c in X.columns if c not in CAT]
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
cv = StratifiedKFold(5, shuffle=True, random_state=42)
pre_scaled = ColumnTransformer([('cat', OneHotEncoder(handle_unknown='ignore'), CAT), ('num', StandardScaler(), NUM)])
pre_tree = ColumnTransformer([('cat', OneHotEncoder(handle_unknown='ignore'), CAT), ('num', 'passthrough', NUM)])

dt = GridSearchCV(Pipeline([('p', pre_tree), ('m', DecisionTreeClassifier(random_state=42))]),
                  {'m__max_depth': [3, 4, 5, 6, 8], 'm__min_samples_leaf': [50, 200]}, cv=cv, scoring='roc_auc', n_jobs=-1)
models = {
    'Majority baseline': Pipeline([('p', pre_tree), ('m', DummyClassifier(strategy='most_frequent'))]),
    'Logistic Regression': Pipeline([('p', pre_scaled), ('m', LogisticRegression(max_iter=2000))]),
    'Decision Tree': dt,
    'Random Forest': Pipeline([('p', pre_tree), ('m', RandomForestClassifier(n_estimators=300, min_samples_leaf=5, n_jobs=-1, random_state=42))]),
    'HistGradientBoosting': Pipeline([('p', pre_tree), ('m', HistGradientBoostingClassifier(learning_rate=0.05, max_iter=400, early_stopping=True, random_state=42))]),
}
models['Stacking (LR+RF+HGB -> LR)'] = StackingClassifier(
    [('lr', models['Logistic Regression']), ('rf', models['Random Forest']), ('hgb', models['HistGradientBoosting'])],
    final_estimator=LogisticRegression(max_iter=2000), cv=5, n_jobs=-1)

out = {'rows': len(d), 'train': len(Xtr), 'test': len(Xte), 'features': list(X.columns), 'results': {}}
for name, m in models.items():
    t = time.time()
    cvauc = cross_val_score(m, Xtr, ytr, cv=cv, scoring='roc_auc', n_jobs=-1).mean() if name not in ('Decision Tree', 'Stacking (LR+RF+HGB -> LR)') else None
    m.fit(Xtr, ytr)
    p = m.predict_proba(Xte)[:, 1]; yh = (p >= 0.5).astype(int)
    out['results'][name] = {k: round(float(v), 4) for k, v in {
        'cv_auc': cvauc if cvauc is not None else np.nan, 'accuracy': accuracy_score(yte, yh),
        'precision': precision_score(yte, yh, zero_division=0), 'recall': recall_score(yte, yh),
        'f1': f1_score(yte, yh), 'roc_auc': roc_auc_score(yte, p), 'pr_auc': average_precision_score(yte, p),
        'seconds': time.time() - t}.items()}
    out['results'][name]['confusion'] = confusion_matrix(yte, yh).tolist()
    print(name, out['results'][name], flush=True)

out['dt_best'] = dt.best_params_
out['dt_cv_auc'] = round(dt.best_score_, 4)
best_dt = dt.best_estimator_
names = list(best_dt.named_steps['p'].get_feature_names_out())
shallow = Pipeline([('p', pre_tree), ('m', DecisionTreeClassifier(max_depth=3, min_samples_leaf=200, random_state=42))]).fit(Xtr, ytr)
out['dt_rules_depth3'] = export_text(shallow.named_steps['m'], feature_names=list(shallow.named_steps['p'].get_feature_names_out()), show_weights=True)
out['dt_importance'] = sorted(zip(names, best_dt.named_steps['m'].feature_importances_.round(4).tolist()), key=lambda x: -x[1])[:10]
lr = models['Logistic Regression']
out['lr_coef'] = sorted(zip(lr.named_steps['p'].get_feature_names_out(), lr.named_steps['m'].coef_[0].round(3).tolist()), key=lambda x: -abs(x[1]))[:12]
pi = permutation_importance(models['HistGradientBoosting'], Xte, yte, scoring='roc_auc', n_repeats=5, random_state=42, n_jobs=-1)
out['hgb_perm_importance'] = sorted(zip(X.columns, pi.importances_mean.round(4).tolist()), key=lambda x: -x[1])[:12]
rf = models['Random Forest']
out['rf_importance'] = sorted(zip(rf.named_steps['p'].get_feature_names_out(), rf.named_steps['m'].feature_importances_.round(4).tolist()), key=lambda x: -x[1])[:10]
json.dump(out, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
print('saved')
