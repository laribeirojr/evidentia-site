# Risco de glosa e calibração

Como ler o risco de glosa de cada projeto, os fatores que pesam nele e como calibrar o modelo com uma base de casos. Estimativa para apoiar a equipe, e não parecer do MCTI.

Duração: 2 min 26 s. Narração com voz sintética feminina, gerada no próprio computador (Kokoro, voz pf_dora). Todos os dados mostrados são ILUSTRATIVOS.

Neste tutorial, você vai ler o risco de glosa de cada projeto e calibrar o modelo com uma base de casos.

## A tabela de risco

A aba Lab: Risco lista os projetos do ano-base, com o risco de glosa, o nível, o valor elegível e o valor em jogo. O risco é uma estimativa. Abaixo de 25 %, o nível é baixo. Abaixo de 50 %, é médio. O resto é alto. Os números desta tela são do exemplo ilustrativo.

## O aviso

O aviso no alto lembra: é uma estimativa para apoiar a equipe. Não é parecer do MCTI e não prevê a decisão dele.

## Os dez fatores

Abra um projeto para ver o que pesa no risco. São dez fatores explicáveis, cada um de zero a um: textos curtos, critérios de Frascati pouco demonstrados, falta de evidência e de comprovante, entre outros. O gráfico mostra a contribuição de cada fator. E a tabela traz o valor, o peso e a contribuição, com uma lista do que fazer para baixar o risco.

## Dispêndios questionáveis

Mais abaixo, a lista de dispêndios que um avaliador costuma questionar. Cada um traz os motivos, como falta de comprovante ligado, falta de número de documento fiscal ou fornecedor sem CNPJ.

## Calibrar o modelo

Os pesos iniciais são juízo de especialista, e não foram ajustados a dados. A calibração ajusta os pesos à experiência da própria empresa. Só a consultoria, o especialista e o administrador calibram. Envie uma base de casos em CSV: uma coluna por fator, de zero a um, e a coluna glosa, com zero ou um. Aqui, uma base inventada, de quarenta casos. Depois, clique em Calibrar o modelo. A calibração roda em segundo plano, com limite de tempo e de processamento, e uma por empresa.

## O resultado

Concluída. O painel mostra os pesos em uso, a acurácia na amostra e os casos na calibração: quarenta da base enviada, mais dois projetos de anos com parecer da própria empresa. Atenção: essa acurácia é a da própria amostra de calibração, sem validação cruzada. Com uma base inventada, como esta, ela não significa nada. Ao reabrir a aba, o risco de cada projeto usa os pesos novos.

## Resumo

Recapitulando: o risco é uma estimativa, e não um parecer do MCTI, vem de dez fatores explicáveis, e pode ser calibrado com uma base de casos em CSV. Lembre que a acurácia mostrada é a da própria amostra. No próximo tutorial: os cenários de Monte Carlo.
