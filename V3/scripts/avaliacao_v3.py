"""Gás do Povo V3: análises reproduzíveis sem Parquet. Python 3.11+.
Uso: python scripts/avaliacao_v3.py --project /caminho/DAG_GAS_Artigo --out /caminho/V3
Ou: --inputs /pasta/com/arquivos_csv_e_xlsx, incluindo municipios/.
Não altera fontes. Data de corte: novembro de 2026 (CGU/CadÚnico).
"""
from pathlib import Path
import argparse, hashlib, json, platform
import numpy as np
import pandas as pd
import scipy
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
from scipy import stats
import sklearn
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
import statsmodels
import statsmodels.formula.api as smf
from statsmodels.stats.multitest import multipletests
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

COV=['log_populacao','cadunico_por_mil_hab','aux_cobertura_media','aux_pct_feminino_pre','log_pib_per_capita']
LABELS=['Log população','CadÚnico / mil habitantes','Cobertura prévia Auxílio Gás','Responsáveis femininas (%)','Log PIB per capita']
SEED=20261230

def gini(v):
    v=np.sort(np.asarray(v,dtype=float)); assert len(v)>0 and np.isfinite(v).all() and (v>=0).all() and v.sum()>0
    n=len(v); return float(2*np.dot(np.arange(1,n+1),v)/(n*v.sum())-(n+1)/n)

def ess(w):
    w=np.asarray(w); return w.sum()**2/(w@w) if w@w else 0

def model_ps(s,C=1):
    m=make_pipeline(StandardScaler(),LogisticRegression(C=C,solver='lbfgs',max_iter=10000))
    m.fit(s[COV],s.early); return m.predict_proba(s[COV])[:,1]

def balance(s,w,denom):
    a=s.early.eq(1).to_numpy(); x=s[COV].to_numpy(); w=np.asarray(w)
    if w[a].sum()==0 or w[~a].sum()==0: return np.full(len(COV),np.nan)
    return (np.average(x[a],axis=0,weights=w[a])-np.average(x[~a],axis=0,weights=w[~a]))/denom

def pair_weights(s,caliper,replacement=False,mahal=False):
    # Maximize cardinality before minimizing distance; dummy controls allow unmatched treated.
    t=np.flatnonzero(s.early==1); c=np.flatnonzero(s.early==0)
    logit=s.logit.to_numpy(); psdist=abs(logit[t,None]-logit[c][None,:]); valid=psdist<=caliper
    if mahal:
        z=StandardScaler().fit_transform(s[COV]); inv=np.linalg.pinv(np.cov(z,rowvar=False)); cost=cdist(z[t],z[c],metric='mahalanobis',VI=inv)
    else: cost=psdist.copy()
    pairs=[]
    if replacement:
        for i in range(len(t)):
            ok=np.flatnonzero(valid[i]);
            if len(ok): pairs.append((i,ok[np.argmin(cost[i,ok])]))
    else:
        maxcost=max(1,float(cost.max())); penalty=(len(t)+1)*maxcost; mat=np.column_stack([np.where(valid,cost,penalty*2),np.full((len(t),len(t)),penalty)])
        rows,cols=linear_sum_assignment(mat); pairs=[(i,j) for i,j in zip(rows,cols) if j<len(c) and valid[i,j]]
    w=np.zeros(len(s)); result=[]
    for i,j in pairs:
        w[t[i]]+=1; w[c[j]]+=1
        result.append({'tratada':s.iloc[t[i]].municipio,'controle':s.iloc[c[j]].municipio,'dist_logit':psdist[i,j],'dist_objetivo':cost[i,j]})
    return w,result

def did(panel,outcome,dates,weights=None):
    q=panel[panel.competencia.isin(pd.to_datetime(dates))].copy();q['post']=(q.competencia==pd.Timestamp(dates[1])).astype(int)
    q=q.dropna(subset=[outcome]); keep=q.groupby('codigo_ibge')[outcome].size(); q=q[q.codigo_ibge.isin(keep[keep==2].index)]
    q['w']=1. if weights is None else q.codigo_ibge.map(weights); q=q[q.w>0]; assert q.early.nunique()==2
    mod=smf.wls(f'{outcome} ~ early + post + early:post',q,weights=q.w).fit(cov_type='cluster',cov_kwds={'groups':q.codigo_ibge})
    term='early:post'; lo,hi=mod.conf_int().loc[term]
    return dict(inicio=dates[0],fim=dates[1],estimativa=mod.params[term],ic95_inf=lo,ic95_sup=hi,p=mod.pvalues[term],n_capitais=q.codigo_ibge.nunique())

def main(project=None, inputs=None, out='V3'):
    out=Path(out); tbl=out/'tabelas'; fig=out/'figuras'; diag=out/'diagnosticos'
    for d in [tbl,fig,diag]:d.mkdir(parents=True,exist_ok=True)
    if inputs:
        p=Path(inputs); panel_path=p/'painel_municipio_mes.csv.gz'; sample_path=p/'viabilidade_psm_did_capitais.xlsx'; state_dir=p/'municipios'; municipal_path=p/'v2_municipios.csv'
    else:
        p=Path(project); panel_path=p/'data/processed/painel_municipio_mes.csv.gz'; sample_path=p/'outputs/diagnosticos/viabilidade_psm_did_capitais.xlsx'; state_dir=p/'data/raw/mds_visdata/municipios'; municipal_path=p/'outputs/tabelas/v2_municipios.csv'
    state_files=sorted(state_dir.glob('visdata3_municipios_*.csv')); assert len(state_files)==27, len(state_files)
    hashes=[]
    for f in [panel_path,sample_path,municipal_path,*state_files]: hashes.append({'arquivo':f.name,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'bytes':f.stat().st_size})
    pd.DataFrame(hashes).to_csv(diag/'manifesto_fontes_sha256.csv',index=False)
    panel=pd.read_csv(panel_path,parse_dates=['competencia'],low_memory=False); assert not panel.duplicated(['codigo_ibge','competencia']).any()
    sample=pd.read_excel(sample_path,sheet_name='Escores capitais').sort_values('codigo_ibge').reset_index(drop=True); assert len(sample)==27 and sample.early.sum()==10
    cap=panel[panel.codigo_ibge.isin(sample.codigo_ibge)].merge(sample[['codigo_ibge','early']],on='codigo_ibge',validate='many_to_one'); cap['aux_rate']=1000*cap.aux_familias_beneficiarias/cap.cadunico_familias
    # Validate original covariates against panel. PIB per capita actually available in 2021, not 2023.
    oct25=cap[cap.competencia==pd.Timestamp('2025-10-01')].set_index('codigo_ibge'); pre=cap[cap.competencia.between('2024-02-01','2025-10-01') & cap.aux_rate.notna()]
    chk=sample.set_index('codigo_ibge'); assert np.allclose(chk.populacao_2025,oct25.populacao.reindex(chk.index)); assert np.allclose(chk.cadunico_2025,oct25.cadunico_familias.reindex(chk.index)); assert np.allclose(chk.aux_cobertura_media,pre.groupby('codigo_ibge').aux_rate.mean().reindex(chk.index)); assert np.allclose(chk.aux_pct_feminino_pre,pre.groupby('codigo_ibge').aux_pct_responsaveis_femininas.mean().reindex(chk.index)); assert np.allclose(chk.pib_per_capita_pre,cap.groupby('codigo_ibge').pib_per_capita.max().reindex(chk.index))
    pib_years=sorted(cap.loc[cap.pib_per_capita.notna(),'competencia'].dt.year.unique().tolist())
    ps=model_ps(sample); assert np.allclose(ps,sample.pscore,atol=1e-6); sample['ps']=ps; sample['logit']=np.log(ps/(1-ps)); a=sample.early.eq(1).to_numpy(); w=np.where(a,1-ps,ps); sample['overlap']=w
    lo=max(ps[a].min(),ps[~a].min()); hi=min(ps[a].max(),ps[~a].max()); support=(ps>=lo)&(ps<=hi)
    # Fixed denominator for all methods, unlike V2's recomputed within-method variance.
    X=sample[COV].to_numpy(); denom=np.sqrt((X[a].var(axis=0,ddof=0)+X[~a].var(axis=0,ddof=0))/2); assert (denom>0).all()
    records=[]; details=[]; allpairs=[]; weights={}
    def register(name,ww,pp):
        ww=np.asarray(ww); weights[name]=ww; b=balance(sample,ww,denom); finite=np.isfinite(b).all(); records.append(dict(metodo=name,pares=len(pp) if pp is not None else np.nan,n_tratadas=int((ww[a]>0).sum()),n_controles=int((ww[~a]>0).sum()),ess_tratadas=ess(ww[a]),ess_controles=ess(ww[~a]),max_abs_smd=np.max(abs(b)) if finite else np.nan,media_abs_smd=np.mean(abs(b)) if finite else np.nan,n_smd_ate_010=int((abs(b)<=.10).sum()) if finite else 0));details.extend(dict(metodo=name,covariavel=k,smd=v) for k,v in zip(COV,b));
        if pp is not None: allpairs.extend(dict(metodo=name,**q) for q in pp)
    register('Bruto',np.ones(len(sample)),None);register('Overlap C=1',w,None)
    pairs_old=pd.read_excel(sample_path,sheet_name='Pares');oldp=[{'tratada':r.tratado_capital,'controle':r.controle_capital,'dist_logit':r.distancia_logit,'dist_objetivo':r.distancia_logit} for r in pairs_old.itertuples() if r.dentro_caliper];register('PSM V2 (filtragem após otimização)',sample.peso_match,oldp)
    for cval in [.1,10.]:
        p2=model_ps(sample,cval); register(f'Overlap C={cval:g}',np.where(a,1-p2,p2),None)
    for mult in [.1,.2,.25,.3]:
        for replacement in [False,True]:
            ww,pp=pair_weights(sample,mult*sample.logit.std(ddof=1),replacement); register(f'PSM {mult:g} '+('com reposição' if replacement else 'sem reposição'),ww,pp)
    ww,pp=pair_weights(sample,.2*sample.logit.std(ddof=1),mahal=True);register('Mahalanobis + caliper 0.2',ww,pp)
    bal=pd.DataFrame(records); bal.to_csv(tbl/'v3_pareamento_sensibilidade.csv',index=False);pd.DataFrame(details).to_csv(tbl/'v3_balanceamento.csv',index=False);pd.DataFrame(allpairs).to_csv(tbl/'v3_pares.csv',index=False)
    p10score=model_ps(sample,10);sample['ps_C10']=p10score;sample['peso_overlap_C10']=weights['Overlap C=10'];sample.to_csv(tbl/'v3_escores_capitais.csv',index=False)
    # Selection is descriptive: observed standardized mean differences and raw group means.
    selection=pd.DataFrame({'covariavel':COV,'media_antecipadas':X[a].mean(0),'media_posteriores':X[~a].mean(0),'smd_bruto':balance(sample,np.ones(len(sample)),denom)})
    selection.to_csv(tbl/'v3_selecao_descritiva.csv',index=False)
    # Reconstruct VIS DATA from state CSVs. Six-digit municipal codes map to unique 7-digit IBGE IDs.
    v=pd.concat([pd.read_csv(f,encoding='latin1',decimal=',',dtype={'Código':str}) for f in state_files],ignore_index=True)
    colfam='Famílias beneficiárias do Programa Gás do Povo'; colem='Famílias beneficiárias com vale emitido'
    v=v[['Código','Referência',colfam,colem]].rename(columns={'Código':'codigo6','Referência':'competencia',colfam:'beneficiarias',colem:'emissoes'});v['codigo6']=pd.to_numeric(v.codigo6,errors='raise').astype(int);v['competencia']=pd.to_datetime(v.competencia,format='%m/%Y')
    for k in ['beneficiarias','emissoes']:v[k]=pd.to_numeric(v[k],errors='raise')
    mapa=panel[['codigo_ibge']].drop_duplicates().assign(codigo6=lambda x:x.codigo_ibge//10); assert not mapa.codigo6.duplicated().any()
    v=v.merge(mapa,on='codigo6',how='left',validate='many_to_one'); assert v.codigo_ibge.notna().all() and not v.duplicated(['codigo_ibge','competencia']).any(); v.codigo_ibge=v.codigo_ibge.astype(int)
    # Short DiD on the original month pair: zero only when structurally ineligible, not generic missing.
    cap=cap.merge(v[['codigo_ibge','competencia','beneficiarias','emissoes']],on=['codigo_ibge','competencia'],how='left',validate='one_to_one'); short=cap[cap.competencia.isin(pd.to_datetime(['2025-10-01','2025-11-01']))].copy(); zero=(short.competencia==pd.Timestamp('2025-10-01'))|((short.competencia==pd.Timestamp('2025-11-01'))&short.early.eq(0));
    for k in ['emissoes','gas_retiradas']: short.loc[zero,k]=short.loc[zero,k].fillna(0)
    assert short[['emissoes','gas_retiradas']].notna().all().all()
    short['emissoes_rate']=1000*short.emissoes/short.cadunico_familias;short['retiradas_rate']=1000*short.gas_retiradas/short.cadunico_familias
    wmap=pd.Series(w,index=sample.codigo_ibge); ds=[]
    for k in ['emissoes_rate','retiradas_rate']:
        for name in ['Bruto','Overlap C=1','Overlap C=10','PSM V2 (filtragem após otimização)','PSM 0.2 sem reposição']:
            ww=pd.Series(weights[name],index=sample.codigo_ibge);ds.append(dict(desfecho=k,metodo=name,**did(short,k,['2025-10-01','2025-11-01'],ww)))
    ds=pd.DataFrame(ds);ds.to_csv(tbl/'v3_did_curto.csv',index=False)
    olddid=pd.read_excel(sample_path,sheet_name='DiD curto'); expected=dict(emissoes_rate=olddid.loc[(olddid.desfecho=='emitidos_por_mil_cadunico')&olddid.amostra.str.startswith('Overlap'),'estimativa_did'].iloc[0],retiradas_rate=olddid.loc[(olddid.desfecho=='retiradas_por_mil_cadunico')&olddid.amostra.str.startswith('Overlap'),'estimativa_did'].iloc[0]);
    for k,val in expected.items(): assert np.isclose(ds[(ds.desfecho==k)&(ds.metodo=='Overlap C=1')].estimativa.iloc[0],val,atol=.001),(k,val,ds)
    # Historical outcome: same group labels, consecutive bimonthly dates, no covariates from later dates.
    dates=[('2023-04-01','2023-06-01'),('2024-04-01','2024-06-01'),('2025-04-01','2025-06-01'),('2025-02-01','2025-06-01'),('2025-06-01','2025-08-01'),('2025-08-01','2025-10-01')]
    placebo=[]; changes=[]
    for d0,d1 in dates:
        q=cap[cap.competencia.isin(pd.to_datetime([d0,d1]))].pivot(index='codigo_ibge',columns='competencia',values='aux_rate').reindex(sample.codigo_ibge); ch=(q[pd.Timestamp(d1)]-q[pd.Timestamp(d0)]).to_numpy(); changes.append(ch)
        try: res=did(cap,'aux_rate',[d0,d1]);res['metodo']='Bruto, sem covariáveis futuras';placebo.append(res)
        except (AssertionError,ValueError): placebo.append({'inicio':d0,'fim':d1,'estimativa':np.nan,'ic95_inf':np.nan,'ic95_sup':np.nan,'p':np.nan,'n_capitais':int(np.isfinite(ch).sum()),'metodo':'Indisponível: pré-período incompleto'})
    pl=pd.DataFrame(placebo);mask=pl.p.notna();pl.loc[mask,'p_holm']=multipletests(pl.loc[mask,'p'],method='holm')[1]; pl.to_csv(tbl/'v3_placebos_temporais.csv',index=False)
    oldplacebo=did(cap,'aux_rate',['2025-08-01','2025-10-01'],wmap); expected_pl=pd.read_excel(sample_path,sheet_name='Placebo').estimativa_did.iloc[0]; assert np.isclose(oldplacebo['estimativa'],expected_pl,atol=.001)
    # Permutation descriptive benchmark: same labels across dates, last complete placebo; no random-assignment claim.
    complete=[i for i,ch in enumerate(changes) if np.isfinite(ch).all()]; rng=np.random.default_rng(SEED); idx=complete[-1];ch=changes[idx]; actual=ch[a].mean()-ch[~a].mean(); sims=np.empty(10000)
    for j in range(len(sims)):
        fake=np.zeros(len(sample),dtype=bool);fake[rng.choice(len(sample),10,replace=False)]=True;sims[j]=ch[fake].mean()-ch[~fake].mean()
    perm_share=(1+np.sum(abs(sims)>=abs(actual)))/(len(sims)+1);pd.DataFrame({'efeito_placebo':sims}).to_csv(tbl/'v3_permutacoes.csv',index=False)
    pd.DataFrame([{'inicio':dates[idx][0],'fim':dates[idx][1],'observado':actual,'fracao_extrema':perm_share,'n_permutacoes':len(sims),'semente':SEED}]).to_csv(tbl/'v3_permutacao_resumo.csv',index=False)
    # Operational outcomes in common calendar months; both groups already operating.
    op=cap[cap.competencia.between('2026-02-01','2026-11-01')].copy();assert len(op)==270 and op[['beneficiarias','emissoes','gas_retiradas','cadunico_familias']].notna().all().all() and (op[['beneficiarias','cadunico_familias']]>0).all().all()
    op['emissoes_rate']=1000*op.emissoes/op.cadunico_familias;op['retiradas_rate']=1000*op.gas_retiradas/op.cadunico_familias;op['cobertura_pct']=100*op.beneficiarias/op.cadunico_familias
    op['w']=op.codigo_ibge.map(wmap); w10=pd.Series(weights['Overlap C=10'],index=sample.codigo_ibge);op['w10']=op.codigo_ibge.map(w10); monthly=[]
    for (dt,grp),g in op.groupby(['competencia','early']):
        for name,weight in [('Bruto',np.ones(len(g))),('Overlap C=1',g.w),('Overlap C=10',g.w10)]:
            monthly.append(dict(competencia=dt,early=grp,metodo=name,**{k:np.average(g[k],weights=weight) for k in ['emissoes_rate','retiradas_rate','cobertura_pct']}))
    mon=pd.DataFrame(monthly);mon.to_csv(tbl/'v3_operacional_mensal.csv',index=False)
    gaprows=[]
    for name,z in mon.groupby('metodo'):
        wide=z.pivot(index='competencia',columns='early',values=['emissoes_rate','retiradas_rate','cobertura_pct']);dif=wide.xs(1,level=1,axis=1)-wide.xs(0,level=1,axis=1)
        for k in dif.columns:gaprows.append({'metodo':name,'indicador':k,'meses_antecipadas_maior':int((dif[k]>0).sum()),'meses_total':len(dif),'dif_media_fev_jun':dif[k].iloc[:5].mean(),'dif_media_jul_nov':dif[k].iloc[5:].mean()})
    pd.DataFrame(gaprows).to_csv(tbl/'v3_operacional_persistencia.csv',index=False)
    percap=op.groupby(['codigo_ibge','early']).agg(emissoes_rate=('emissoes_rate','mean'),retiradas_rate=('retiradas_rate','mean'),cobertura_pct=('cobertura_pct','mean'),retiradas_total=('gas_retiradas','sum'),benef_media=('beneficiarias','mean'),desvio_retiradas=('retiradas_rate','std')).reset_index();percap['retiradas_acum_por_mil_benef_media']=1000*percap.retiradas_total/percap.benef_media;percap['w']=percap.codigo_ibge.map(wmap);percap['w10']=percap.codigo_ibge.map(w10)
    metrics=['emissoes_rate','retiradas_rate','cobertura_pct','retiradas_acum_por_mil_benef_media','desvio_retiradas']; ops=[]
    for name,weight in [('Bruto',np.ones(len(percap))),('Overlap C=1',percap.w),('Overlap C=10',percap.w10)]:
        for k in metrics:
            z=percap.early.eq(1);t=np.average(percap.loc[z,k],weights=np.asarray(weight)[z]);c=np.average(percap.loc[~z,k],weights=np.asarray(weight)[~z]);ops.append(dict(metodo=name,indicador=k,antecipadas=t,posteriores=c,diferenca=t-c))
    ops=pd.DataFrame(ops);ops.to_csv(tbl/'v3_operacional_resumo.csv',index=False);percap.to_csv(tbl/'v3_operacional_capitais.csv',index=False)
    # Differential change of administrative coverage across regimes (both cohorts treated in 2026).
    # It is a DiD-form contrast of harmonized reach, not an identified effect of the new policy or of anticipation.
    bridge=cap[cap.competencia.dt.month.isin([6,8,10])&cap.competencia.dt.year.isin([2025,2026])].copy();bridge['ano']=bridge.competencia.dt.year;bridge['num']=np.where(bridge.ano.eq(2025),bridge.aux_familias_beneficiarias,bridge.beneficiarias);bridge['taxa']=100*bridge.num/bridge.cadunico_familias; bridge['taxa_fixa']=100*bridge.num/bridge.codigo_ibge.map(oct25.cadunico_familias);assert len(bridge)==162 and bridge[['taxa','taxa_fixa']].notna().all().all()
    bridge=bridge.groupby(['codigo_ibge','early','ano'])[['taxa','taxa_fixa']].mean().reset_index();bridge['competencia']=pd.to_datetime(bridge.ano.astype(str)+'-10-01'); bridge.to_csv(tbl/'v3_cobertura_transicao_capitais.csv',index=False)
    out_bridge=[]
    for k in ['taxa','taxa_fixa']:
        for method in ['Bruto','Overlap C=1','Overlap C=10','PSM 0.2 sem reposição']:
            ww=pd.Series(weights[method],index=sample.codigo_ibge);out_bridge.append(dict(desfecho=k,metodo=method,**did(bridge,k,['2025-10-01','2026-10-01'],ww)))
    pd.DataFrame(out_bridge).to_csv(tbl/'v3_did_cobertura_transicao.csv',index=False)
    # Original pre-trend check, same 10 pre-periods and fixed C=1 weights.
    trends=pre.copy();trends['w']=trends.codigo_ibge.map(wmap);dateindex={d:i for i,d in enumerate(sorted(trends.competencia.unique()))};trends['t']=trends.competencia.map(dateindex).astype(float);mt=smf.wls('aux_rate ~ C(codigo_ibge) + C(competencia) + early:t',trends,weights=trends.w).fit(cov_type='cluster',cov_kwds={'groups':trends.codigo_ibge});oldtrend=pd.read_excel(sample_path,sheet_name='Pré-tendência').estimativa_por_bimestre.iloc[0];assert np.isclose(mt.params['early:t'],oldtrend,atol=.001);pd.DataFrame([{'estimativa_por_bimestre':mt.params['early:t'],'p':mt.pvalues['early:t'],'n_capitais':trends.codigo_ibge.nunique(),'n_periodos':len(dateindex)}]).to_csv(tbl/'v3_pre_tendencia.csv',index=False)
    # GCT: compare exported V2 territorial rates and independently reconstruct on same common municipal sample.
    m=pd.read_csv(municipal_path,sep=';',decimal=','); assert len(m)==5571 and m.codigo_ibge.is_unique; m=m[m.ier.notna()].copy()
    pp=panel[panel.codigo_ibge.isin(m.codigo_ibge)&panel.competencia.dt.month.isin([6,8,10])&panel.competencia.dt.year.isin([2025,2026])][['codigo_ibge','competencia','cadunico_familias','aux_familias_beneficiarias']].merge(v[['codigo_ibge','competencia','beneficiarias']],on=['codigo_ibge','competencia'],how='left');pp['ano']=pp.competencia.dt.year;pp['taxa']=100*np.where(pp.ano.eq(2025),pp.aux_familias_beneficiarias,pp.beneficiarias)/pp.cadunico_familias
    rates=pp.groupby(['codigo_ibge','ano']).taxa.agg(['mean','count']).reset_index(); wide=rates.pivot(index='codigo_ibge',columns='ano',values='mean').reindex(m.codigo_ibge); counts=rates.pivot(index='codigo_ibge',columns='ano',values='count').reindex(m.codigo_ibge)
    # Different source versions may have minor differences; preserve exact exported V2 rates as main and quantify independent check.
    diffs={str(y):float(np.nanmax(abs(wide[y].to_numpy()-m['t'+str(y)].to_numpy()))) for y in [2025,2026]}; gct=[]
    for y in [2025,2026]:
        x=m['t'+str(y)].dropna().to_numpy();p10,p90=np.quantile(x,[.1,.9]);gct.append(dict(ano=y,n=len(x),media=x.mean(),gct=gini(x),cv=x.std()/x.mean(),p10=p10,p90=p90,razao_p90_p10=p90/p10,dif_pp=p90-p10,gct_reconstruido=gini(wide[y].dropna()),n_reconstruido=int(wide[y].notna().sum())))
    
    fixed=panel[panel.competencia==pd.Timestamp('2025-10-01')].set_index('codigo_ibge').cadunico_familias;pp['taxa_fixa']=100*np.where(pp.ano.eq(2025),pp.aux_familias_beneficiarias,pp.beneficiarias)/pp.codigo_ibge.map(fixed); ff=pp.groupby(['codigo_ibge','ano']).taxa_fixa.mean().unstack();
    for row in gct:
        xx=ff[row['ano']].dropna();row['gct_cadastro_fixo']=gini(xx);row['dif_pp_cadastro_fixo']=float(xx.quantile(.9)-xx.quantile(.1))
    gct=pd.DataFrame(gct);gct.to_csv(tbl/'v3_gct.csv',index=False)
    # Reproduce V2 expansion counts and totals using municipal exported means.
    exp={'n':len(m),'crescimento':int((m.ier>1).sum()),'estabilidade':int((m.ier==1).sum()),'retracao':int((m.ier<1).sum()),'cresce4':int(m.cresce4.sum()),'cai4':int(m.cai4.sum()),'duplicou':int((m.ier>=2).sum()),'triplicou':int((m.ier>=3).sum())}
    assert exp['crescimento']==5544 and exp['cresce4']==4482 and exp['retracao']==23
    # Independent national comparison for four matching months, each regime observed separately.
    months=[4,6,8,10]; aa=panel[(panel.competencia.dt.year==2025)&panel.competencia.dt.month.isin(months)].groupby('competencia').aux_familias_beneficiarias.sum(min_count=1); gg=v[(v.competencia.dt.year==2026)&v.competencia.dt.month.isin(months)].groupby('competencia').beneficiarias.sum(min_count=1);nat=pd.DataFrame({'mes':months,'aux_2025':aa.to_numpy(),'gas_2026':gg.to_numpy()});nat.to_csv(tbl/'v3_nacional.csv',index=False)
    # Independently reconstruct four-month municipal expansion and regional aggregates.
    pa=panel[(panel.competencia.dt.year==2025)&panel.competencia.dt.month.isin(months)].pivot(index='codigo_ibge',columns='competencia',values='aux_familias_beneficiarias'); pg=v[(v.competencia.dt.year==2026)&v.competencia.dt.month.isin(months)].pivot(index='codigo_ibge',columns='competencia',values='beneficiarias'); pa.columns=months;pg.columns=months; common=pa.index.intersection(pg.index);pa=pa.reindex(common);pg=pg.reindex(common); valid=pa.notna().all(axis=1)&pg.notna().all(axis=1)&pa.mean(axis=1).gt(0);pa=pa[valid];pg=pg[valid];assert set(pa.index)==set(m.codigo_ibge); mi=m.set_index('codigo_ibge').reindex(pa.index);assert np.allclose(pa.mean(axis=1),mi.n2025) and np.allclose(pg.mean(axis=1),mi.n2026); assert int((pg.mean(axis=1)>pa.mean(axis=1)).sum())==5544;assert int((pg>pa).all(axis=1).sum())==4482
    regions=mi.groupby('regiao').agg(n=('ier','size'),media_2025=('n2025','sum'),media_2026=('n2026','sum')).reset_index();regions['incremento']=regions.media_2026-regions.media_2025;regions['expansao_pct']=100*(regions.media_2026/regions.media_2025-1);regions.to_csv(tbl/'v3_regioes.csv',index=False)
    # Replicate the descriptive interrupted series of V2: 24 pre points, 4 post points.
    hist=panel[(panel.competencia<'2025-11-01')&panel.aux_familias_beneficiarias.notna()].groupby('competencia').aux_familias_beneficiarias.sum().rename('familias').reset_index();hist['novo']=0;new=gg.rename('familias').reset_index();new['novo']=1;ss=pd.concat([hist,new],ignore_index=True).sort_values('competencia');ss['t']=((ss.competencia.dt.year-2026)*12+ss.competencia.dt.month-4)/2;ss['milhoes']=ss.familias/1e6; series=[]
    for start in ['2021-12-01','2023-02-01','2024-02-01']:
        z=ss[ss.competencia>=start]; mod=smf.ols('milhoes ~ t + novo + t:novo',z).fit(cov_type='HAC',cov_kwds={'maxlags':1});ll,hh=mod.conf_int().loc['novo'];series.append({'inicio':start,'n_pre':int((z.novo==0).sum()),'n_pos':int((z.novo==1).sum()),'mudanca_nivel_milhoes':mod.params['novo'],'ic95_inf':ll,'ic95_sup':hh,'mudanca_inclinacao':mod.params['t:novo']})
    pd.DataFrame(series).to_csv(tbl/'v3_serie_segmentada.csv',index=False)
    # Figures, all from data except explicitly conceptual DAG.
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':150}); colors=['#486581','#007d79']
    def save(name):plt.tight_layout();plt.savefig(fig/name,dpi=200,bbox_inches='tight');plt.close()
    plt.figure(figsize=(6.5,4));plt.plot([0,1],[0,1],ls='--',color='gray',label='Igualdade');
    for i,y in enumerate([2025,2026]):
        x=np.sort(m['t'+str(y)].dropna());plt.plot(np.arange(len(x)+1)/len(x),np.r_[0,np.cumsum(x)/x.sum()],label=f'{y} (GCT = {gini(x):.3f})',color=colors[i],lw=2)
    plt.xlabel('Proporção acumulada de municípios');plt.ylabel('Proporção acumulada das taxas');plt.legend();save('v3_lorenz.png')
    p=pl[pl.estimativa.notna()];plt.figure(figsize=(6.5,3.5));xx=np.arange(len(p));plt.errorbar(xx,p.estimativa,yerr=[p.estimativa-p.ic95_inf,p.ic95_sup-p.estimativa],fmt='o',color=colors[0],capsize=4);plt.axhline(0,color='gray',ls='--');plt.xticks(xx,[a[:7]+' / '+b[:7] for a,b in zip(p.inicio,p.fim)],rotation=30,ha='right');plt.ylabel('Diferença em mudanças / mil CadÚnico');plt.xlabel('Fim da janela placebo');save('v3_placebos.png')
    plt.figure(figsize=(6.5,3.5));plt.hist(sims,bins=35,color=colors[0],alpha=.8);plt.axvline(actual,color='#ad4c42',lw=2,label=f'Observado: {actual:.2f}');plt.xlabel('DiD placebo / mil CadÚnico');plt.ylabel('Permutações');plt.legend();save('v3_permutacao.png')
    for k,lab in [('retiradas_rate','Retiradas / mil famílias CadÚnico'),('emissoes_rate','Famílias com emissão / mil CadÚnico'),('cobertura_pct','Beneficiárias / 100 famílias CadÚnico')]:
        plt.figure(figsize=(6.7,3.5));z=mon[mon.metodo=='Overlap C=10'];
        for g in [0,1]:q=z[z.early==g];plt.plot(q.competencia,q[k],marker='o',label=['17 posteriores','10 antecipadas'][g],color=colors[g]);
        plt.ylabel(lab);plt.legend();plt.title('Ponderação por sobreposição (C = 10)',fontsize=10);plt.xticks(rotation=30);save(f'v3_{k}.png')
    plotbal=bal[bal.max_abs_smd.notna()].sort_values('max_abs_smd');plt.figure(figsize=(7,4.6));plt.barh(plotbal.metodo,plotbal.max_abs_smd,color=colors[0]);plt.axvline(.1,ls='--',color='#ad4c42',label='Referência 0,10');plt.xlabel('Maior |SMD| (denominador pré-ajuste fixo)');plt.legend();save('v3_sensibilidade.png')
    # Historical group trends unweighted (gaps remain absent).
    z=cap[(cap.competencia<'2025-11-01')&cap.aux_rate.notna()].groupby(['competencia','early']).aux_rate.mean().reset_index();plt.figure(figsize=(6.7,3.5));
    for g in [0,1]:q=z[z.early==g];plt.plot(q.competencia,q.aux_rate,marker='.',color=colors[g],label=['17 posteriores','10 antecipadas'][g]);
    plt.ylabel('Auxílio Gás / mil CadÚnico');plt.legend();save('v3_pre_trajetorias.png')
    # Conceptual DAG: observed X and unobserved U influence timing and operational outcomes.
    from matplotlib.patches import FancyBboxPatch
    f,ax=plt.subplots(figsize=(7,3.8));ax.set(xlim=(0,10),ylim=(0,6));ax.axis('off')
    nodes={'X':(2,5,'X: população, PIB per capita, CadÚnico,\ncobertura prévia e perfil familiar'),'U':(8,5,'U: logística, capacidade administrativa,\n fatores políticos (não observados)'),'T':(5,3.7,'T: implantação antecipada'),'M':(5,2.25,'M: aprendizado e rede posterior'),'Y':(5,.65,'Y: desempenho operacional')}
    for k,(x,y,txt) in nodes.items():ax.text(x,y,txt,ha='center',va='center',fontsize=9,bbox=dict(boxstyle='round,pad=.5',fc='#e8f2f2' if k in 'TY' else '#f1f3f5',ec='#57717c'))
    for start,end in [((2.6,4.6),(4.2,3.95)),((7.4,4.6),(5.8,3.95)),((5,3.35),(5,2.58)),((5,1.92),(5,.99))]:ax.annotate('',xy=end,xytext=start,arrowprops=dict(arrowstyle='->',color='#486581',lw=1.2,connectionstyle='arc3,rad=0.05'))
    # Curved direct paths avoid crossing the mediator node.
    for start,end,rad in [((1.4,4.62),(3.6,.65),.40),((8.6,4.62),(6.4,.65),-.40),((6.35,3.7),(6.4,.65),-.55)]:ax.annotate('',xy=end,xytext=start,arrowprops=dict(arrowstyle='->',color='#486581',lw=1.2,connectionstyle=f'arc3,rad={rad}'))
    save('v3_dag.png')
    summary={'painel_linhas':len(panel),'municipios':panel.codigo_ibge.nunique(),'vis_linhas':len(v),'vis_arquivos':len(state_files),'capitais':len(sample),'tratadas':int(a.sum()),'pib_anos_observados':pib_years,'suporte_C10':{'tratadas':int(((p10score>=max(p10score[a].min(),p10score[~a].min()))&(p10score<=min(p10score[a].max(),p10score[~a].max()))&a).sum()),'controles':int(((p10score>=max(p10score[a].min(),p10score[~a].min()))&(p10score<=min(p10score[a].max(),p10score[~a].max()))&~a).sum())},'suporte':{'inferior':lo,'superior':hi,'tratadas':int((support&a).sum()),'controles':int((support&~a).sum())},'gct_max_diferenca_taxa_pp':diffs,'expansao_v2':exp,'expansao_reconstruida':True,'nacional_media_2025':float(aa.mean()),'nacional_media_2026':float(gg.mean()),'nacional_expansao_pct':float(100*(gg.mean()/aa.mean()-1)),'placebo_original_reproduzido':oldplacebo,'permutacao':{'observado':actual,'fracao_extrema':perm_share,'n':len(sims)},'versoes':{'python':platform.python_version(),'pandas':pd.__version__,'numpy':np.__version__,'scipy':scipy.__version__,'sklearn':sklearn.__version__,'statsmodels':statsmodels.__version__,'matplotlib':matplotlib.__version__}}
    (diag/'validacao.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False,default=lambda v:v.item() if hasattr(v,'item') else str(v)),encoding='utf8')
    print(json.dumps(summary,indent=2,ensure_ascii=False,default=str));print('\n',bal.to_string(index=False),'\n',pl.to_string(index=False),'\n',ops.to_string(index=False),'\n',gct.to_string(index=False))
    return summary

if __name__=='__main__':
    parser=argparse.ArgumentParser();g=parser.add_mutually_exclusive_group(required=True);g.add_argument('--project');g.add_argument('--inputs');parser.add_argument('--out',default='V3');args=parser.parse_args();main(args.project,args.inputs,args.out)
