from construir_painel_transicao import *
d=pd.read_parquet(D/'indicadores_expansao.parquet').dropna(subset=['ier'])
assert d.delta_pp.notna().all()
r=d.groupby('regiao').agg(municipios=('ier','size'),antes=('n2025','sum'),depois=('n2026','sum'),taxa25=('t2025','mean'),taxa26=('t2026','mean'))
r['variacao']=100*(r.depois/r.antes-1)
print(r.to_string())
save(r.reset_index(),T/'v2_regioes.csv')
def stats(x):
    a=np.sort(np.asarray(x,float))
    n=len(a)
    lo,hi=np.percentile(a,[10,90])
    return dict(media=a.mean(),p10=lo,p90=hi,amplitude=hi-lo,razao=hi/lo,cv=a.std()/a.mean(),gini=np.dot(2*np.arange(n)+1-n,a)/(n*a.sum()))
p=pd.read_parquet(D/'painel_transicao.parquet')
base=p[p.competencia=='2025-10-01'].set_index('codigo_ibge').cadunico_familias.loc[d.index]
assert (base>0).all()
rows=[]
for y,c in [(2025,'aux'),(2026,'familias_beneficiarias')]:
    n=p[(p.competencia.dt.year==y)&p.competencia.dt.month.isin([6,8,10])].groupby('codigo_ibge')[c].mean().loc[d.index]
    for tipo,x in [('mensal',d[f't{y}']),('fixo_out25',100*n/base)]:
        rows.append(dict(ano=y,base=tipo,**stats(x)))
z=pd.DataFrame(rows)
print(z.to_string())
save(z,T/'v2_dispersao.csv')
