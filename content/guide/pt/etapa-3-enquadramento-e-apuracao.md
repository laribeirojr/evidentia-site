# Etapa 3 · Enquadramento e apuração

Objetivo: decidir quais projetos são PD&I e calcular o benefício.

<div class="callout callout-learn" markdown="1">

<p class="callout-title">Neste capítulo você vai aprender a</p>

- conferir se a empresa cumpre os requisitos do ano;
- usar a análise preliminar e decidir a elegibilidade de cada projeto;
- ler a memória de cálculo do benefício;
- medir o risco de glosa e simular o parecer do MCTI antes do envio;
- fortalecer o argumento de novidade e ver a rede de conhecimento da empresa;
- simular os cenários do ano e escolher as ações que mais aumentam o benefício.

</div>
## Elegibilidade da empresa

O Painel e o relatório do ano mostram o **checklist da empresa**: regime de lucro real, regularidade fiscal, lucro
positivo no ano-base e projetos validados como PD&I. Cada item aparece como atendido, pendente ou não atendido.

## Análise preliminar dos projetos

![A aba Elegibilidade, com a análise preliminar e a decisão do especialista.](../../assets/guide/pt/projeto-elegibilidade.webp){width="1500" height="920" loading="lazy" decoding="async"}

**Projetos ▸ Análise preliminar** examina a caracterização do projeto e devolve:

- uma **nota de 0 a 100**;
- para cada critério de Frascati, os **indícios** encontrados no texto e a força deles;
- **sinais de alerta**, como "implantação de sistema", "manutenção" ou "controle de qualidade";
- **lacunas**, como campos vazios ou curtos demais.

A análise é uma **proposta**: ela ajuda o especialista a enxergar fraquezas, mas não decide nada.

## A decisão do especialista

Na aba **Elegibilidade**, o especialista clica em **Validar como PD&I** ou em **Não elegível** e escreve a
justificativa. Enquanto ninguém decide, o projeto fica **pendente**. A decisão fica registrada com nome, data e hora. Projetos **não elegíveis** saem do cálculo do benefício
(os seus dispêndios aparecem separados no relatório).

## Apuração e memória de cálculo

![A página Apuração.](../../assets/guide/pt/apuracao.webp){width="1576" height="920" loading="lazy" decoding="async"}

A página **Apuração** (Ctrl+5) mostra os dados do ano-base, os dispêndios por categoria e a **memória de cálculo**:
cada passo do motor fiscal, com o valor e a regra aplicada. Por exemplo, no ano-base 2025 do exemplo:

| Passo | Valor |
|---|--:|
| Dispêndios de PD&I lançados | R$ 1.192.320,00 |
| Dispêndios elegíveis à exclusão adicional (custeio) | R$ 1.006.320,00 |
| Bens de capital | R$ 186.000,00 |
| Percentual de exclusão (pesquisadores: aumento acima de 5 %) | 80 % |
| Exclusão adicional calculada | R$ 805.056,00 |
| Economia de IRPJ (15 %) | R$ 120.758,40 |
| Economia do adicional de IRPJ (10 %) | R$ 80.505,60 |
| Economia de CSLL (9 %) | R$ 72.455,04 |
| **Benefício fiscal estimado** | **R$ 273.719,04** |

Ao mudar um dado do ano-base, clique em **Salvar e recalcular**. O capítulo
[A memória de cálculo explicada](../a-memoria-de-calculo-explicada/#a-memoria-de-calculo-explicada) detalha cada passo.

## Risco de glosa

![O risco de glosa de cada projeto.](../../assets/guide/pt/risco.webp){width="1576" height="920" loading="lazy" decoding="async"}

A página **Risco de glosa** (**Projetos ▸ Risco de glosa**) estima, para cada projeto do ano-base, a **chance de o
parecer do MCTI glosar** o projeto (em parte ou no todo) e o **valor em risco**: o dispêndio elegível do projeto
multiplicado por essa chance. Projetos com risco alto também aparecem nos alertas do Painel.

O risco vem de dez fatores que o Evidentia lê no espaço de trabalho, cada um de 0 a 1:

| Fator | O que mede |
|---|---|
| Textos do FORMP&D curtos demais | parte dos textos abaixo do tamanho mínimo da análise preliminar |
| Critérios de Frascati pouco demonstrados | quanto faltam indícios de novidade, incerteza, criatividade, sistematicidade e transferibilidade |
| Atividades de rotina no texto | manutenção, implantação de ERP, treinamento e outras atividades que não são PD&I |
| Resultados do ano não descritos | o campo de resultados vazio ou muito curto |
| Poucas evidências técnicas no ano | nenhuma (1) ou uma (0,5) evidência técnica, de resultado ou de propriedade intelectual |
| Sem caderno de laboratório no ano | nenhuma entrada assinada do projeto no ano |
| Dispêndios sem comprovante ligado | parte do valor sem uma evidência ligada ao dispêndio |
| Serviços de terceiros genéricos | parte do valor em "serviços de terceiros (outros)" e "outros" |
| Alocações sem a atividade descrita | parte do custo de pessoal sem a atividade da pessoa no projeto |
| Glosa em ano anterior | o projeto (1) ou a empresa (0,5) já teve glosa |

O painel da direita mostra o peso de cada fator no risco do projeto selecionado e o que fazer para reduzi-lo. A
tabela de baixo lista os **dispêndios que um avaliador questionaria** (sem projeto, sem comprovante, sem número de
documento fiscal, fornecedor sem CNPJ, categoria sem exclusão, descrição genérica).

**Como o modelo aprende.** Os pesos iniciais são um julgamento de especialista, a partir dos motivos de glosa que o
MCTI costuma apontar; não vêm de dados. **Calibrar com o histórico** ajusta os pesos aos resultados conhecidos: os
pareceres registrados no espaço de trabalho e, se a consultoria mantiver uma, uma **base de casos** importada de
CSV (uma coluna por fator, com valores de 0 a 1, e a coluna `glosa` com 0 ou 1). São precisos pelo menos oito casos,
com projetos glosados e não glosados. A página mostra de onde vêm os pesos e o acerto nos casos conhecidos.

<div class="callout callout-warn" markdown="1">

**Atenção.** Use na base de casos apenas dados anonimizados ou ILUSTRATIVOS. O risco é uma estimativa para priorizar o trabalho;
ele não prevê a decisão do MCTI.

</div>
## Revisor do MCTI (parecer simulado)

![Um parecer simulado.](../../assets/guide/pt/dlg-revisor.webp){width="820" height="720" loading="lazy" decoding="async"}

**Simular parecer do MCTI…** (ou **Projetos ▸ Revisor do MCTI**) põe um avaliador exigente para ler o projeto
selecionado como o MCTI leria, **antes do envio**. Ele escreve um parecer simulado com:

- o **resultado provável** (recomendado, parcialmente recomendado ou não recomendado);
- os **pontos fracos** de cada texto e a **pergunta que o avaliador faria** (as diligências prováveis);
- os pontos fortes;
- os **dispêndios que ele provavelmente questionaria**;
- o que fazer antes do envio.

O revisor usa o modo escolhido no copiloto. No modo local ele é determinístico (análise preliminar, risco e
conferência dos dispêndios). Com o Qwen local, um servidor local ou o Claude, o modelo faz o papel do avaliador, e
as constatações determinísticas são sempre acrescentadas. O parecer simulado é um documento interno: **não altera o
projeto nem o FORMP&D**. Salve-o em PDF para discutir com a equipe.

## Escore de novidade

O MCTI pergunta o que o projeto tem de novo. A página **Novidade** (**Projetos ▸ Escore de novidade**) compara o texto
de cada projeto (título, descrição, elemento novo, barreira tecnológica, metodologia e palavras-chave) com as
**patentes e os artigos** que a empresa importou e com os **demais projetos** da empresa, inclusive os de anos
anteriores:

![O escore de novidade e o estado da técnica importado.](../../assets/guide/pt/novidade.webp){width="1576" height="920" loading="lazy" decoding="async"}

- **Novidade** = 100 × (1 − a maior similaridade). **Alta** de 70 para cima, **média** de 40 a 69, **baixa** abaixo
  de 40;
- para cada projeto, os documentos **mais próximos**, com a similaridade e os **termos em comum**: é deles que o
  FORMP&D precisa distinguir o projeto;
- um projeto muito parecido com outro da empresa recebe um aviso: o MCTI pode ver continuidade sem novidade.

**Importar patentes e artigos…** aceita CSV exportado do Lens, Espacenet, INPI, Scopus ou Web of Science (colunas de
título, resumo, número ou DOI, ano e autores), RIS e BibTeX. O cálculo é feito no computador (similaridade de texto
TF-IDF, sem acentos nem palavras vazias): nada é enviado para fora. Importe documentos no idioma do projeto, porque
textos em línguas diferentes têm poucos termos em comum. O escore é um indício para a redação, não um parecer de
patenteabilidade.

## Grafo de conhecimento

A página **Grafo** (**Projetos ▸ Grafo de conhecimento**) desenha a rede de PD&I da empresa: **projetos** (azul),
**pessoas** (verde), **tecnologias** (palavras-chave e área, laranja), **fornecedores e parceiros** (roxo) e o **estado
da técnica** próximo (cinza, ligado por linha tracejada):

![O grafo de conhecimento do ano-base.](../../assets/guide/pt/grafo.webp){width="1576" height="920" loading="lazy" decoding="async"}

Ao lado, o que o grafo mostra:

- **pessoa-chave**: alguém que trabalha em três ou mais projetos; confira se a soma das dedicações não passa de 100 %
  e planeje a sucessão do conhecimento;
- **tecnologia compartilhada**: explique no FORMP&D o que cada projeto traz de novo, para não parecer o mesmo projeto;
- **fornecedor comum**: confira o rateio dos dispêndios entre os projetos;
- **projeto isolado**: sem pessoas, tecnologias ou fornecedores ligados.

Use a roda do mouse para aproximar e arraste para mover. **Todos os anos** junta os projetos de todos os anos-base.
**GraphML…** e **JSON…** exportam o grafo para o Gephi, o yEd ou o Cytoscape.

## Cenários do benefício (Monte Carlo)

Enquanto o ano corre, o benefício é incerto: o lucro real ainda é uma previsão, os projetos podem gastar mais ou menos
e o MCTI pode glosar um projeto. A página **Cenários** (**Projetos ▸ Cenários**) simula milhares de anos possíveis e
calcula, em cada um, o benefício com a mesma regra da Apuração:

![Os cenários do benefício de 2026.](../../assets/guide/pt/cenarios.webp){width="1576" height="920" loading="lazy" decoding="async"}

- **lucro real (previsão)**: o do ano-base ou, se ainda não informado, o do ano anterior; altere à vontade;
- **incerteza do lucro** e **da execução**: o desvio, em porcentagem, em torno do valor previsto;
- **chance de glosa**: a de cada projeto, da página Risco de glosa; projetos com parecer já registrado não têm risco;
- **cenários** e **semente**: a mesma semente repete os mesmos resultados.

O resultado traz o benefício calculado e o **esperado**, a faixa de 90 % (P5 a P95), a chance de ficar abaixo de 80 %
do calculado, a chance de o lucro limitar a exclusão, a **distribuição** e a **perda esperada** de cada projeto. Por
fim, as **alavancas**, da que mais aumenta o benefício esperado para a que menos: reduzir o risco de glosa de um
projeto (completar textos, ligar comprovantes, assinar o caderno) ou contratar os pesquisadores que faltam para a
exclusão de 80 %. Nada aqui altera o espaço de trabalho; o benefício oficial é o da Apuração.

<div class="callout callout-recap" markdown="1">

<p class="callout-title">Confira antes de seguir</p>

- ☐ O checklist da empresa está todo **atendido**.
- ☐ Cada projeto tem a decisão do especialista (**validado** ou **não elegível**), com justificativa.
- ☐ O lucro real e a base da CSLL do ano foram informados, e a memória de cálculo foi conferida.
- ☐ Os projetos de risco alto foram corrigidos ou têm o motivo registrado.
- ☐ O revisor do MCTI foi rodado nos projetos mais importantes.

</div>
