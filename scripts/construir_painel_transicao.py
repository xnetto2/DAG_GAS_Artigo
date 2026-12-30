from pathlib import Path
import pandas as pd, numpy as np
R=Path(__file__).resolve().parents[1]
D=R/'data/processed'
T=R/'outputs/tabelas'
Q=R/'outputs/diagnosticos'
M=R/'outputs/modelos'
F=R/'outputs/figuras'
for path in [T,Q,M,F]: path.mkdir(exist_ok=True,parents=True)
def save(df,path):
    df.to_csv(path,index=False,encoding='utf-8-sig',sep=';',decimal=',')
if __name__=='__main__':
    k=['codigo_ibge','competencia']
    p=pd.read_parquet(D/'painel_medicao.parquet',columns=k+['municipio','uf','regiao','cadunico_familias','gas_retiradas','aux_familias_beneficiarias'])
    p['cod']=p.codigo_ibge.str[:6]
    a=pd.read_csv(R/'data/raw/mds_visdata/auxilio_gas_municipio_202112_202512.csv',dtype=str,encoding='latin1').iloc[:,[0,3,4,7,8]]
    a.columns=['cod','competencia','aux','pessoas_aux','mulheres_aux']
    a.competencia=pd.to_datetime(a.competencia,format='%m/%Y')
    for c in a.columns[2:]: a[c]=pd.to_numeric(a[c])
    p=p.merge(a,on=['cod','competencia'],how='outer',validate='1:1')
    assert p.codigo_ibge.notna().all() and np.allclose(p.aux,p.aux_familias_beneficiarias,equal_nan=True)
    v=pd.read_parquet(D/'visdata_gas_povo_municipio_mes.parquet')
    b=pd.read_parquet(D/'visdata_gas_povo_brasil_mes.parquet').set_index('competencia')
    cols=['familias_beneficiarias','pessoas_beneficiarias','responsaveis_mulheres','familias_vale_emitido']
    v=v.rename(columns={'vis_'+c:c for c in cols})
    tot=v.groupby('competencia')[cols].sum(min_count=1)
    diff=tot-b[cols]
    save(diff.reset_index(),Q/'v2_diferencas_brasil.csv')
    assert (diff==0).all().all()
    p=p.merge(v[k+cols],on=k,how='left',validate='1:1')
    p.to_parquet(D/'painel_transicao.parquet',index=False)
    print(p.shape,tot)
    print(p.groupby('competencia')[['aux','familias_beneficiarias','cadunico_familias']].count().tail(16))

