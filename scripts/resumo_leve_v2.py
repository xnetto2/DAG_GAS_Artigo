from pathlib import Path
f=Path('scripts/atualizar_resumo_v2_20261228.py')
code=f.read_text('utf-8-sig')
s="""Como a desigualdade entre municípios pode cair enquanto a distância entre eles aumenta? A transição do Auxílio Gás para o Gás do Povo revela por que a escolha da métrica importa. Na comparação de quatro meses equivalentes de 2025 e 2026, a média nacional de famílias beneficiárias passou de 5,22 milhões para 14,81 milhões. O alcance cresceu em 99,57% dos municípios comparáveis. Nos três meses com dados do Cadastro Único em ambos os anos, a desigualdade relativa das taxas municipais de atendimento, medida pelo índice de Gini, caiu de 0,453 para 0,212. Já a distância entre dois pontos da distribuição, os percentis 90 e 10, aumentou de 29,46 para 31,24 pontos percentuais. Para investigar o que se pode atribuir à implantação antecipada nas capitais, o estudo recorreu à inferência causal. Para mapear possíveis causas comuns, utilizou um grafo acíclico direcionado (DAG). Para estimar a probabilidade de ingresso na primeira onda, calculou o escore de propensão. A busca por capitais semelhantes, por meio do pareamento por escore de propensão (PSM), preservou apenas dois pares. A comparação das mudanças entre as ondas, pelo método de diferenças-em-diferenças (DiD), apontou 157,6 retiradas a mais por mil famílias cadastradas nas capitais da primeira onda. Esse contraste mostra o início da operação, mas não comprova aumento do consumo doméstico de gás."""
assert len(s.split())<=250
print(len(s.split()))
i=code.index('new="""')
j=code.index('"""',i+7)+3
exec(code[:i]+'new='+repr(s)+code[j:])
