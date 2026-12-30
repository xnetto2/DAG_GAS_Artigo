from construir_painel_transicao import *
import statsmodels.api as sm
p=pd.read_parquet(D/'painel_transicao.parquet')
s=p.groupby('competencia')[['aux','familias_beneficiarias']].sum(min_count=1)
save(s.reset_index(),T/'v2_historico.csv')
rows=[]
for inicio in ['2021-12','2023-02','2024-02']:
    y=pd.concat([s.loc[inicio:'2025-10','aux'].dropna(),s.loc['2026-04':'2026-10','familias_beneficiarias'].iloc[::2]])/1e6
    t=((y.index.year-2026)*12+y.index.month-4)/2
    x=pd.DataFrame(dict(constante=1,tempo=t,nivel=(t>=0).astype(int),mudanca=np.maximum(t,0)),index=y.index)
    m=sm.OLS(y,x).fit(cov_type='HAC',cov_kwds={'maxlags':1})
    for c in x:
        rows.append(dict(inicio=inicio,n=len(y),termo=c,coef=m.params[c],ep=m.bse[c],inf=m.conf_int().loc[c,0],sup=m.conf_int().loc[c,1]))
z=pd.DataFrame(rows)
print(z.to_string())
save(z,M/'v2_segmentada.csv')
