from construir_painel_transicao import *
d=pd.read_parquet(D/'indicadores_expansao.parquet').dropna(subset=['ier'])
p=pd.read_parquet(D/'painel_transicao.parquet')
p=p[p.codigo_ibge.isin(d.index)]
p['mes']=p.competencia.dt.month
z=[]
for omit in [0,4,6,8,10]:
    s=p[p.mes.isin({4,6,8,10}-{omit})]
    a,b=[s[s.competencia.dt.year==y].groupby('codigo_ibge')[c].mean() for y,c in [(2025,'aux'),(2026,'familias_beneficiarias')]]
    z.append(dict(excluido=omit,expansao=(b>a).sum(),variacao=100*(b.sum()/a.sum()-1)))
print(z)
save(pd.DataFrame(z),Q/'v2_robustez.csv')
