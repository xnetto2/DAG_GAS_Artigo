import duckdb

DB = r"C:\Users\xnett\Documents\Mestrado IDP inteligência Artificial\Avaliação em Políticas Públicas\DAG_GAS_Artigo\data\processed\gas_povo_analitico.duckdb"
c = duckdb.connect(DB, read_only=True)

def q(title, sql):
    print(f"\n## {title}\n")
    print(c.sql(sql).df().to_string(index=False))

q("Cobertura temporal das fontes", """
select strftime(competencia,'%Y-%m') mes,
 sum(fonte_aux_disponivel::int) n_aux, sum(fonte_gas_disponivel::int) n_gas,
 sum(gas_retiradas_obs::int) municipios_com_retirada,
 sum(coalesce(gas_retiradas,0)) retiradas
from painel_municipio_mes
where fonte_aux_disponivel or fonte_gas_disponivel
group by 1 order by 1
""")

q("Coortes e geografia", """
select coalesce(strftime(primeira_retirada_competencia,'%Y-%m'),'Nunca') coorte,
 count(distinct codigo_ibge) municipios,
 count(distinct uf) ufs,
 string_agg(distinct regiao_sigla, ', ' order by regiao_sigla) regioes
from painel_municipio_mes group by 1 order by 1
""")

q("Controles ainda não tratados nas competências Gás", """
with m as (select distinct competencia from painel_municipio_mes where fonte_gas_disponivel)
select strftime(m.competencia,'%Y-%m') mes,
 sum((p.primeira_retirada_competencia is null or p.primeira_retirada_competencia>m.competencia)::int) ainda_nao_tratados,
 sum((p.primeira_retirada_competencia=m.competencia)::int) novos,
 sum((p.primeira_retirada_competencia<=m.competencia)::int) ja_tratados
from m cross join (select distinct codigo_ibge, primeira_retirada_competencia from painel_municipio_mes) p
group by m.competencia order by m.competencia
""")

q("Coortes fora de fevereiro: municípios", """
select distinct strftime(primeira_retirada_competencia,'%Y-%m') coorte, uf, municipio, codigo_ibge
from painel_municipio_mes
where primeira_retirada_competencia is null or primeira_retirada_competencia <> date '2026-02-01'
order by 1,2,3
""")

q("Pré-covariáveis em janeiro de 2026 por coorte", """
select coalesce(strftime(primeira_retirada_competencia,'%Y-%m'),'Nunca') coorte, count(*) n,
 sum((cadunico_familias is null)::int) miss_cad,
 sum((aux_familias_beneficiarias is null)::int) miss_aux,
 sum((populacao is null)::int) miss_pop,
 sum((pib_per_capita is null)::int) miss_pib,
 median(cadunico_familias) med_cad, median(aux_familias_por_mil_cadunico) med_aux_taxa,
 median(populacao) med_pop, median(pib_per_capita) med_pib_pc
from painel_municipio_mes where competencia=date '2026-01-01'
group by 1 order by 1
""")

q("Disponibilidade anual de covariáveis", """
select ano, count(*) linhas,
 round(100*avg((cadunico_familias is null)::int),2) pct_miss_cad,
 round(100*avg((aux_familias_beneficiarias is null)::int),2) pct_miss_aux,
 round(100*avg((populacao is null)::int),2) pct_miss_pop,
 round(100*avg((pib_per_capita is null)::int),2) pct_miss_pib
from painel_municipio_mes group by 1 order by 1
""")

q("Sobreposição univariada: precoce versus fevereiro", """
with x as (
 select *, case when primeira_retirada_competencia<date '2026-02-01' then 'precoce' else 'fevereiro' end grupo
 from painel_municipio_mes where competencia=date '2026-01-01'
 and primeira_retirada_competencia is not null and primeira_retirada_competencia<=date '2026-02-01'
)
select grupo,count(*) n,
 min(cadunico_familias) cad_min, quantile_cont(cadunico_familias,.25) cad_q1, median(cadunico_familias) cad_med, quantile_cont(cadunico_familias,.75) cad_q3,max(cadunico_familias) cad_max,
 min(aux_familias_por_mil_cadunico) aux_min, median(aux_familias_por_mil_cadunico) aux_med,max(aux_familias_por_mil_cadunico) aux_max,
 min(populacao) pop_min, median(populacao) pop_med,max(populacao) pop_max,
 min(pib_per_capita) pib_min, median(pib_per_capita) pib_med,max(pib_per_capita) pib_max
from x group by 1
""")

q("Comparabilidade dos desfechos por fonte", """
select
 min(competencia) filter(where fonte_aux_disponivel) aux_inicio,
 max(competencia) filter(where fonte_aux_disponivel) aux_fim,
 min(competencia) filter(where fonte_gas_disponivel) gas_inicio,
 max(competencia) filter(where fonte_gas_disponivel) gas_fim,
 count(distinct competencia) filter(where fonte_aux_disponivel) meses_aux,
 count(distinct competencia) filter(where fonte_gas_disponivel) meses_gas,
 count(distinct competencia) filter(where fonte_aux_disponivel and fonte_gas_disponivel) meses_sobrepostos
from painel_municipio_mes
""")

q("Meses completos por fonte", """
select 'aux' fonte, count(*) meses, sum((n=5571)::int) meses_completos, min(n) min_mun, max(n) max_mun from
(select competencia,sum(fonte_aux_disponivel::int)n from painel_municipio_mes group by 1 having n>0)
union all
select 'gas', count(*),sum((n=5571)::int),min(n),max(n) from
(select competencia,sum(fonte_gas_disponivel::int)n from painel_municipio_mes group by 1 having n>0)
""")

q("Baseline dezembro de 2025 por coorte", """
select coalesce(strftime(primeira_retirada_competencia,'%Y-%m'),'Nunca') coorte, count(*) n,
 sum((cadunico_familias is null)::int) miss_cad,
 sum((aux_familias_beneficiarias is null)::int) miss_aux,
 sum((populacao is null)::int) miss_pop,
 sum((pib_per_capita is null)::int) miss_pib,
 median(cadunico_familias) med_cad, median(aux_familias_por_mil_cadunico) med_aux_taxa,
 median(populacao) med_pop, median(pib_per_capita) med_pib_pc
from painel_municipio_mes where competencia=date '2025-12-01'
group by 1 order by 1
""")

q("Suporte comum por porte: precoce versus fevereiro", """
with x as (
 select *, case when primeira_retirada_competencia<date '2026-02-01' then 'precoce' else 'fevereiro' end grupo
 from painel_municipio_mes where competencia=date '2025-12-01'
 and primeira_retirada_competencia is not null and primeira_retirada_competencia<=date '2026-02-01'
), lim as (select min(cadunico_familias) lo,max(cadunico_familias) hi from x where grupo='precoce')
select grupo,count(*) n,
 sum((cadunico_familias between lo and hi)::int) dentro_faixa_cad_precoce,
 sum((populacao between (select min(populacao) from x where grupo='precoce') and
                         (select max(populacao) from x where grupo='precoce'))::int) dentro_faixa_pop_precoce,
 sum((aux_familias_por_mil_cadunico between (select min(aux_familias_por_mil_cadunico) from x where grupo='precoce') and
 (select max(aux_familias_por_mil_cadunico) from x where grupo='precoce'))::int) dentro_faixa_aux_precoce
from x cross join lim group by grupo order by grupo
""")

q("Caracterização de capitais e coortes precoces", """
with x as (select distinct codigo_ibge, primeira_retirada_competencia from painel_municipio_mes)
select
 sum((primeira_retirada_competencia<date '2026-02-01')::int) precoces,
 sum((primeira_retirada_competencia<date '2026-02-01' and substr(codigo_ibge,1,2) is not null)::int) precoces_validos,
 count(distinct uf) filter(where primeira_retirada_competencia<date '2026-02-01') ufs_precoces
from (select x.*,d.uf from x join dim_municipio d using(codigo_ibge))
""")

q("Retiradas e periodicidade após fevereiro", """
select strftime(competencia,'%Y-%m') mes,
 sum(gas_retiradas) retiradas, sum(gas_valor_total) valor,
 count(*) filter(where gas_retiradas_obs) municipios_positivos,
 median(gas_retiradas) filter(where gas_retiradas_obs) mediana_retiradas_positivas,
 median(gas_dias_retirada_mediana) filter(where gas_retiradas_obs) mediana_dias
from painel_municipio_mes where fonte_gas_disponivel group by 1 order by 1
""")
