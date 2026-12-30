from construir_painel_transicao import *
p=pd.read_parquet(D/'painel_transicao.parquet')
p['mes']=p.competencia.dt.month
p['ano']=p.competencia.dt.year
s=p[p.mes.isin([4,6,8,10]) & p.ano.isin([2025,2026])].copy()
s['n']=s.aux.where(s.ano==2025,s.familias_beneficiarias)
s['taxa']=100*s.n/s.cadunico_familias.where(s.cadunico_familias>0)
x=s.pivot(index='codigo_ibge',columns=['ano','mes'],values='n')
a,b=x[2025],x[2026]
d=s.drop_duplicates('codigo_ibge').set_index('codigo_ibge')[['municipio','uf','regiao']].copy()
for y,z in [(2025,a),(2026,b)]:
    d[f'n{y}']=z.mean(axis=1,skipna=False)
    d[f't{y}']=s[(s.ano==y)&(s.mes!=4)].pivot(index='codigo_ibge',columns='mes',values='taxa').mean(axis=1,skipna=False)
d['ier']=d.n2026/d.n2025.where(d.n2025>0)
d['cresce4']=(b>a).all(axis=1)
d['cai4']=(b<a).all(axis=1)
d['delta_pp']=d.t2026-d.t2025
d.to_parquet(D/'indicadores_expansao.parquet')
e=d[d.ier.isna()]
print(e.to_string())
save(e.join(x.set_axis([f'f{y}_{m}' for y,m in x],axis=1)).reset_index(),Q/'v2_exclusoes.csv')
u=d.dropna(subset=['ier'])
i=u.ier
r=pd.Series(dict(comparaveis=len(i),expansao=(i>1).sum(),igual=(i==1).sum(),queda=(i<1).sum(),duplica=(i>=2).sum(),triplica=(i>=3).sum(),cresce4=u.cresce4.sum(),cai4=u.cai4.sum(),taxas=u.delta_pp.count()))
print(r)
save(r.rename_axis('indicador').reset_index(name='quantidade'),T/'v2_sintese.csv')
save(d.reset_index(),T/'v2_municipios.csv')
h=s.groupby('competencia')[['n','pessoas_aux','mulheres_aux','pessoas_beneficiarias','responsaveis_mulheres','familias_vale_emitido','gas_retiradas']].sum(min_count=1)
save(h.reset_index(),T/'v2_brasil.csv')
print(h.to_string())

