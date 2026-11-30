"""Reproduce exploratory O*NET extension. Requires numpy, pandas and openpyxl.
Run with --download to refresh the pinned O*NET 31.0 source extract.
"""
from pathlib import Path
import sys,json,hashlib,urllib.request,io
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
FEATURES=['Working with Computers','Analyzing Data or Information','Performing General Physical Activities','Assisting and Caring for Others']
URL='https://www.onetcenter.org/dl_files/database/db_31_0_excel/Work%20Activities.xlsx'
base=json.loads((ROOT/'data/processed/healthcare_workforce_v2.json').read_text())
path=ROOT/'data/reference/onet_31_work_activities.json'
if '--download' in sys.argv:
    import pandas as pd
    raw=urllib.request.urlopen(URL,timeout=60).read()
    frame=pd.read_excel(io.BytesIO(raw))
    codes={r['bls_soc_code']+'.00' for r in base['occupations'] if r['model_eligible']}
    frame=frame[frame['O*NET-SOC Code'].isin(codes)&frame['Element Name'].isin(FEATURES)&(frame['Scale ID']=='IM')]
    records=json.loads(frame.to_json(orient='records'))
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps({'source':URL,'release':'31.0','retrieved':'2026-11-30','sha256_workbook':hashlib.sha256(raw).hexdigest(),'scale':'Importance, 1–5; not percent of time','records':records},indent=2))
source=json.loads(path.read_text());lookup={}
for r in source['records']:
    key=(r['O*NET-SOC Code'],r['Element Name'])
    assert key not in lookup
    if r['Recommend Suppress']!='Y' and r['Data Value'] is not None:
        assert 1<=r['Data Value']<=5
        lookup[key]=r
rows=[];unmatched=[]
for r in base['occupations']:
    if not r['model_eligible']:continue
    code=r['bls_soc_code']+'.00'
    if not all((code,f) in lookup for f in FEATURES):
        unmatched.append({'soc_code':r['soc_code'],'title':r['occupation_title'],'reason':'No complete unsuppressed exact .00 occupation match; no averaging of specializations.'});continue
    rows.append({**r,'onet_code':code,'activities':{f:lookup[(code,f)]['Data Value'] for f in FEATURES},'rating_dates':sorted({lookup[(code,f)]['Date'] for f in FEATURES})})
assert len({r['soc_code'] for r in rows})==len(rows)
education=sorted({r['education'] for r in rows})
reference='High school diploma or equivalent';assert reference in education
education.remove(reference)
def fit(include_exposure,include_tasks):
    names=['Intercept']+[f'Education: {e}' for e in education]+['Healthcare support']
    if include_exposure:names+=['AIOE']
    if include_tasks:names+=FEATURES
    X=np.array([[1]+[int(r['education']==e) for e in education]+[int(r['group']=='Healthcare support')]+([r['aioe']] if include_exposure else [])+([r['activities'][f] for f in FEATURES] if include_tasks else []) for r in rows],dtype=float)
    y=np.log([r['annual_median_wage_usd'] for r in rows]);n,p=X.shape
    assert np.linalg.matrix_rank(X)==p
    b=np.linalg.lstsq(X,y,rcond=None)[0];e=y-X@b;inv=np.linalg.inv(X.T@X);h=np.sum((X@inv)*X,axis=1)
    assert max(h)<1-1e-9
    cov=inv@(X.T@((e/(1-h))[:,None]**2*X))@inv
    cv=[]
    for i in range(n):
        mask=np.arange(n)!=i
        assert np.linalg.matrix_rank(X[mask])==p
        cv.append(y[i]-X[i]@np.linalg.lstsq(X[mask],y[mask],rcond=None)[0])
    assert np.allclose(cv,e/(1-h))
    r2=1-e@e/np.sum((y-y.mean())**2)
    return dict(n=n,p=p,r_squared=r2,adjusted_r_squared=1-(1-r2)*(n-1)/(n-p),loocv_rmse=float(np.sqrt(np.mean(np.array(cv)**2))),coefficients=[dict(term=t,estimate=float(v),hc3_se=float(s)) for t,v,s in zip(names,b,np.sqrt(np.diag(cov)))])
models={name:fit(a,b) for name,a,b in [('Education + group',False,False),('Education + group + exposure',True,False),('Education + group + activities',False,True),('Education + group + activities + exposure',True,True)]}
result={'metadata':{'source':URL,'release':'31.0','scale':'Importance, 1–5; not percent of time','matching':'Exact current BLS SOC plus .00 only; no fuzzy matching or specialization averages','education_reference':reference,'interpretation':'Exploratory cross-sectional associations; current ratings have different dates and cannot establish AI impacts. AIOE itself is derived from occupational abilities, so task measures are conceptually related. LOOCV is internal evaluation, not an external test.'},'features':FEATURES,'occupations':rows,'unmatched':unmatched,'models':models}
(ROOT/'data/processed/work_activities_extension.json').write_text(json.dumps(result,indent=2,allow_nan=False))
report=['# O*NET work activities extension','',f'Added four official O*NET 31.0 importance measures for {len(rows)} of the 62 baseline occupations. This adds explanatory variables, not independent occupations.','',f'Source: {URL}','','Computer use, analyzing information, physical activity and caring for others were selected as interpretable dimensions before fitting these models. Ratings run from 1 to 5 and are not shares of work time. Exact .00 codes only; suppressed ratings are omitted. Dates and source records are retained.','','## Same-sample validation','','All models below use the same complete-case sample, natural log median wages, education categories and occupational group. HC3 robust standard errors are included in the JSON. Leave-one-occupation-out error is verified using both explicit refits and the OLS leverage formula.','','| Specification | N | Adjusted R² | LOOCV RMSE |','|---|---:|---:|---:|']
for k,m in models.items():report.append(f'| {k} | {m["n"]} | {m["adjusted_r_squared"]:.3f} | {m["loocv_rmse"]:.3f} |')
report+=['','## Boundaries','','This exploratory comparison does not replace the original 62-occupation results. More predictors can overfit this small sample. Internal cross-validation is not an independent external validation, especially if future choices are informed by these results. Work ratings describe different collection dates, not a common pre-AI baseline. Neither association nor forecast establishes adoption or causal job displacement.','','Not matched: '+ '; '.join(r['title'] for r in unmatched)+'. No new wage values were imputed.','','## Reproduce','','Install numpy, pandas and openpyxl. Run `python scripts/extend_work_activities.py --download` to fetch the pinned release, or omit `--download` to reproduce from the checked-in source extract. Original workbook SHA-256 is retained.','','O*NET data attribution: O*NET 31.0 Database, U.S. Department of Labor, Employment and Training Administration, developed by the National Center for O*NET Development. Source data licensed under CC BY 4.0: https://www.onetcenter.org/license_db.html . This project filters and joins the original ratings.']
(ROOT/'reports/WORK_ACTIVITIES_EXTENSION.md').write_text('\n'.join(report)+'\n')
print(json.dumps({'matched':len(rows),'unmatched':unmatched,'models':models},indent=2))
