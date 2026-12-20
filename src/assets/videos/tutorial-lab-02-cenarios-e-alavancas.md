# Cenários de Monte Carlo e alavancas

Como simular o benefício do ano-base milhares de vezes, ler a faixa de resultados e comparar as alavancas que mais mudam o ganho esperado. Estimativa, e não previsão do benefício.

Duração: 2 min 20 s. Narração com voz sintética feminina, gerada no próprio computador (Kokoro, voz pf_dora). Todos os dados mostrados são ILUSTRATIVOS.

Neste tutorial, você vai simular o benefício do ano-base e comparar as alavancas.

## O que a simulação faz

A aba Lab: Cenários simula o benefício do ano-base milhares de vezes, pelo método de Monte Carlo. A cada sorteio, variam o lucro real, a execução de cada projeto e a glosa de cada projeto. O benefício de cada cenário sai do mesmo motor fiscal do núcleo do Evidentia. É uma estimativa: não prevê o benefício que a empresa vai obter.

## Os parâmetros

Os parâmetros são o número de cenários, a semente e as incertezas do lucro e da execução. A mesma semente dá sempre os mesmos números. Os valores padrão das incertezas, 0,2 e 0,1, são escolha de projeto, sem dado histórico por trás. Aqui, vamos pedir dois mil cenários e clicar em Simular.

## Ler o resultado

O resultado mostra o benefício determinístico, sem sorteio, a média e a mediana dos cenários, e a faixa do percentil 5 ao percentil 95. Mostra também a chance de ficar abaixo de 80 % do determinístico, e a chance de o lucro limitar a exclusão. Os valores desta tela são do exemplo ilustrativo.

## A distribuição

O histograma mostra a distribuição do benefício nos cenários. As linhas marcam p5, p50, p95 e o valor determinístico. A distribuição pode ter muitos cenários em valores baixos, quando um projeto é glosado por inteiro. Por isso, ela nem sempre se parece com uma curva normal.

## Perda esperada

A tabela de perda esperada mostra, por projeto, o valor elegível, a chance de glosa e a perda esperada. Um projeto com parecer já registrado não tem risco de glosa.

## As alavancas

Em Alavancas, clique em Calcular alavancas. Cada ação é medida por uma simulação com a mesma semente, e o ganho esperado é a diferença das médias. As ações são baixar o risco de um projeto a 10 %, e contratar mais pesquisadores, até o aumento passar de 5 %. Compare o ganho com o custo da contratação: o Evidentia não conhece esse custo.

## Resumo

Recapitulando: o Monte Carlo sorteia milhares de cenários, a mesma semente repete os números, a faixa de p5 a p95 mostra a incerteza, e as alavancas comparam o ganho esperado de cada ação. No próximo tutorial: novidade e grafo.
