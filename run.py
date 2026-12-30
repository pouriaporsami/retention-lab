"""Run from the project folder. All included records are synthetic."""
from html import escape
import json
from pathlib import Path
import sqlite3
import numpy as np
import pandas as pd

title,question,axis,notes,color = ["Customer retention","Can prior usage identify subscribers at risk of leaving?","Observed churn by risk band (%)","The last 400 accounts are held out. Standardization uses training rows only. A logistic model ranks simulated cancellations. The synthetic relationship is known and cannot establish real-world performance.","#584bae"]
rng = np.random.default_rng(42)
db = sqlite3.connect('analysis.sqlite')

def money(n):
    return f'${n:,.2f}'



tenure = rng.integers(1,61,2000)
tickets = rng.poisson(2,2000)
sessions = rng.poisson(7,2000)
target = (rng.random(2000) < 1/(1+np.exp(-(.6*tickets-.19*sessions-.035*tenure+.2)))).astype(int)
features = np.column_stack([tenure,tickets,sessions,tickets/(1+sessions)])
train = features[:1600]
x = (features-train.mean(axis=0))/train.std(axis=0)
y = target[:1600]
test = target[1600:]
try:
    from sklearn.linear_model import LogisticRegression
except ImportError:
    # Batch gradient descent on standardized inputs, with a free intercept.
    model = 'NumPy logistic regression'
    design = np.column_stack([np.ones(len(x)),x])
    weights = np.zeros(design.shape[1])
    for step in range(1500):
        p = 1/(1+np.exp(-design[:1600]@weights))
        weights -= .12*design[:1600].T@(p-y)/len(y)
    scores = 1/(1+np.exp(-design[1600:]@weights))
else:
    model = 'scikit-learn logistic regression'
    scores = LogisticRegression(max_iter=1000).fit(x[:1600],y).predict_proba(x[1600:])[:,1]
threshold = .5
pred = scores >= threshold
tp = int((pred & (test==1)).sum())
auc = (scores[test==1,None] > scores[test==0]).mean()+.5*(scores[test==1,None] == scores[test==0]).mean()
assert 0<=auc<=1 and len(scores)==400 and np.isfinite(scores).all()
metrics = {'ROC AUC':f'{auc:.3f}', 'Precision':f'{tp/max(1,pred.sum()):.1%}', 'Recall':f'{tp/test.sum():.1%}'}
frame = pd.DataFrame({'risk':scores,'churn':test})
table = frame.groupby(pd.cut(scores,[0,.2,.4,.6,.8,1],include_lowest=True),observed=True).agg(accounts=('risk','size'),observed_pct=('churn','mean')).reset_index()
table.columns=['band','accounts','observed_pct']
table['observed_pct']=(table.observed_pct*100).round(1)
bars = dict(zip(table.band.astype(str),table.observed_pct))
story = f'{model} flagged {pred.sum()} of 400 accounts at {threshold:.0%}. {pred.sum()-tp} were false positives. Compare outreach cost with the cost of a missed cancellation.'

db.commit()
db.close()
table.to_csv('results.csv',index=False)
Path('metrics.json').write_text(json.dumps(metrics,indent=2,default=str),encoding='utf8')
scale=max([abs(float(v)) for v in bars.values()]+[1])
chart=''.join(f'<div class="row"><span>{escape(str(k))}</span><div><i style="width:{100*abs(v)/scale:.2f}%;background:{"#b2472c" if v<0 else color}"></i></div><b>{v:,.2f}</b></div>' for k,v in bars.items())
cards=''.join(f'<section>{k}<strong>{v}</strong></section>' for k,v in metrics.items())
style="""
*{box-sizing:border-box}body{background:#eff2f6;color:#13263b;font:16px/1.5 'Segoe UI',sans-serif;margin:0}main{max-width:1100px;margin:auto;padding:40px 5%}h1{font-size:clamp(36px,5vw,64px);line-height:1;margin:20px 0;letter-spacing:-.055em}nav{display:flex;flex-wrap:wrap;gap:14px;margin:28px 0}section,article{background:white;padding:22px;border-radius:18px}section{flex:1;min-width:155px;color:#536379}strong{display:block;font-size:32px;color:#142338;letter-spacing:-1px}article{margin-bottom:20px}h2{font-size:21px;margin:0 0 18px}.row{display:grid;grid-template-columns:160px 1fr 100px;gap:14px;align-items:center;padding:5px 0;font-size:14px}.row div{background:#edf1f5;border-radius:5px}.row i{display:block;height:16px;border-radius:5px}.row b{text-align:right;font-variant-numeric:tabular-nums}small{font-weight:bold;letter-spacing:.08em}table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:right;padding:9px;border-bottom:1px solid #e0e6eb}td:first-child,th:first-child{text-align:left}summary{cursor:pointer}p{max-width:76ch}input{font:inherit;padding:8px;border:1px solid #bdc9d2;border-radius:8px;max-width:100%}@media(max-width:600px){main{padding:24px 4%}.row{grid-template-columns:95px 1fr 76px;gap:5px;font-size:12px}article,section{padding:14px}strong{font-size:25px}section{min-width:130px}}
"""
script="""function filterRows(q){for(const r of document.querySelectorAll('tbody tr'))r.hidden=!r.textContent.toLowerCase().includes(q.toLowerCase())}"""
html=f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{style}</style><main>
<small style="color:{color}">ANALYSIS / SYNTHETIC DATA</small><h1>{title}</h1><p>{question}</p>
<nav>{cards}</nav><article><h2>{axis}</h2>{chart}<p>{story}</p></article>
<article><h2>Method and limits</h2>{notes}</article>
<article><h2>Results</h2><input aria-label="Filter rows" oninput="filterRows(this.value)" placeholder="Filter table"><div style="overflow:auto">{table.to_html(index=False,border=0)}</div></article></main><script>{script}</script></html>"""
Path('index.html').write_text(html,encoding='utf8')
print(title,metrics,story)
