"""Verifica consistência interna dos artefatos produzidos pela avaliação V3.
Não substitui auditoria externa das fontes administrativas.
Uso: python scripts/validar_v3.py --root /caminho/V3
"""
from pathlib import Path
import argparse, json
import numpy as np
import pandas as pd


def validate(root):
    root=Path(root); t=root/'tabelas'; d=root/'diagnosticos'; j=json.loads((d/'validacao.json').read_text()); checks=[]
    def check(name,cond):
        assert bool(cond),name
        checks.append({'verificacao':name,'resultado':'OK'})
    check('Painel 5.571 x 60',j['painel_linhas']==5571*60 and j['municipios']==5571)
    check('27 arquivos estaduais e 61.314 registros VIS',j['vis_arquivos']==27 and j['vis_linhas']==61314)
    check('27 capitais, 10 antecipadas',j['capitais']==27 and j['tratadas']==10)
    check('PIB efetivamente utilizado de 2021',j['pib_anos_observados']==[2021])
    e=j['expansao_v2'];check('Amostra comum e decomposição dos municípios',e['n']==5568 and e['crescimento']+e['estabilidade']+e['retracao']==5568)
    check('Expansão e persistência reconstruídas',j['expansao_reconstruida'] and e['crescimento']==5544 and e['cresce4']==4482)
    n=pd.read_csv(t/'v3_nacional.csv');check('Médias nacionais reconciliadas',np.isclose(n.aux_2025.mean(),j['nacional_media_2025']) and np.isclose(n.gas_2026.mean(),j['nacional_media_2026']))
    check('GCT reproduzido por junção independente',max(j['gct_max_diferenca_taxa_pp'].values())<1e-10)
    g=pd.read_csv(t/'v3_gct.csv');check('GCT e distância P90-P10 reproduzidos',np.allclose(g.gct,g.gct_reconstruido) and np.allclose(g.gct,[.452802019,.212021107]) and g.dif_pp.iloc[1]>g.dif_pp.iloc[0])
    b=pd.read_csv(t/'v3_pareamento_sensibilidade.csv');best=b.loc[b.metodo=='Overlap C=10'].iloc[0];check('SMD máximo menor que 0,10 em C=10',best.max_abs_smd<.1 and best.n_smd_ate_010==5)
    check('Nenhum PSM satisfaz os cinco critérios de balanceamento',b[b.metodo.str.startswith('PSM')].n_smd_ate_010.max()<5)
    check('Suporte restrito nos dois modelos',j['suporte']['tratadas']==6 and j['suporte_C10']['tratadas']==4)
    did=pd.read_csv(t/'v3_did_curto.csv');old=did[did.metodo.eq('Overlap C=1')].set_index('desfecho');check('DiD original reproduzido',np.isclose(old.loc['emissoes_rate','estimativa'],221.9779617428) and np.isclose(old.loc['retiradas_rate','estimativa'],157.6217164811))
    pl=pd.read_csv(t/'v3_placebos_temporais.csv');check('Cinco janelas placebo válidas e uma indisponível',pl.p.notna().sum()==5 and pl.p.isna().sum()==1);check('Nenhum placebo significativo após Holm',pl.p_holm.dropna().min()>.05)
    sim=pd.read_csv(t/'v3_permutacoes.csv');p=j['permutacao'];check('10.000 permutações e fração extrema reconciliada',len(sim)==10000 and np.isclose((1+(sim.efeito_placebo.abs()>=abs(p['observado'])).sum())/10001,p['fracao_extrema']))
    op=pd.read_csv(t/'v3_operacional_mensal.csv');check('Dez competências para cada grupo e método',len(op)==60 and op.groupby(['metodo','early']).size().eq(10).all());s=pd.read_csv(t/'v3_operacional_resumo.csv');check('Diferença operacional é a subtração das médias',np.allclose(s.antecipadas-s.posteriores,s.diferenca))
    r=s[(s.metodo=='Overlap C=10')&(s.indicador=='retiradas_rate')].iloc[0];check('Vantagem média de retiradas em C=10',np.isclose(r.diferenca,6.491405))
    z=pd.read_csv(t/'v3_did_cobertura_transicao.csv');q=z[(z.metodo=='Overlap C=10')&(z.desfecho=='taxa')].iloc[0];check('DiD da cobertura harmonizada: contraste e IC coerentes',np.isclose(q.estimativa,-2.01764895) and q.ic95_inf<0<q.ic95_sup)
    check('Nove figuras produzidas',len(list((root/'figuras').glob('*.png')))==9)
    h=pd.read_csv(d/'manifesto_fontes_sha256.csv');check('30 arquivos identificados por SHA-256',len(h)==30 and h.sha256.str.fullmatch(r'[0-9a-f]{64}').all())
    out=pd.DataFrame(checks);out.to_csv(d/'checklist_validacao.csv',index=False);print(out.to_string(index=False));return out

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--root',default=str(Path(__file__).resolve().parents[1]));validate(a.parse_args().root)
