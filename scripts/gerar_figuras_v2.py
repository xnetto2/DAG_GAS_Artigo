from construir_painel_transicao import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def read(n):return pd.read_csv(T/f'v2_{n}.csv',sep=';',decimal=',')
def plot(title):
    fig,ax=plt.subplots(figsize=(8,3.1),layout='constrained')
    ax.set_title(title,loc='left',pad=14,fontweight='bold',color='#173953')
    ax.spines[['top','right','left']].set_visible(False)
    ax.grid(axis='y',alpha=.18)
    ax.set_axisbelow(True)
    return ax
def end(n):
    plt.savefig(F/f'v2_{n}.png',dpi=220)
    plt.close()
a,b='#546780','#00776d'
h=read('historico')
h.competencia=pd.to_datetime(h.competencia)
ax=plot('Famílias registradas por programa, em milhões')
for col,label,c in [('aux','Auxílio Gás',a),('familias_beneficiarias','Gás do Povo',b)]:
    z=h.dropna(subset=[col])
    ax.plot(z.competencia,z[col]/1e6,'o-',ms=4,color=c,label=label)
ax.axvspan(pd.Timestamp('2025-11-01'),pd.Timestamp('2026-03-31'),alpha=.13,color='orange',label='Transição')
ax.set_ylim(0,17)
ax.legend(frameon=False,loc='upper left')
end('historico')
r=read('regioes').sort_values('variacao')
ax=plot('Variação das médias regionais de famílias (%)')
bars=ax.barh(r.regiao,r.variacao,color=b,height=.56)
ax.bar_label(bars,labels=[f'{v:.2f}'.replace('.',',') for v in r.variacao],padding=5)
ax.set_xlim(0,350)
ax.grid(False)
end('regioes')
ax=plot('Famílias beneficiárias por 100 famílias do Cadastro Único')
for i,row in read('dispersao').query("base=='mensal'").reset_index(drop=True).iterrows():
    ax.plot([row.p10,row.p90],[i,i],'o-',lw=3,color=[a,b][i])
    for v,k in [(row.p10,'P10'),(row.p90,'P90')]:
        ax.text(v,i+.17,f'{k}: {v:.2f}'.replace('.',','),ha='center')
ax.set(ylim=(-.45,1.55),xlim=(-3,55),yticks=[0,1],yticklabels=['2025','2026'])
end('dispersao')
