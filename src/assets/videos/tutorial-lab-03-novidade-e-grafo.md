# Novidade e grafo de conhecimento

Como o Lab compara o texto de cada projeto com o estado da técnica importado, e como ler o grafo de conhecimento da empresa. Índices de similaridade de texto, e não parecer de patenteabilidade.

Duração: 2 min 25 s. Narração com voz sintética feminina, gerada no próprio computador (Kokoro, voz pf_dora). Todos os dados mostrados são ILUSTRATIVOS.

Neste tutorial, você vai ver a novidade de cada projeto frente ao estado da técnica, e o grafo de conhecimento.

## Novidade

A aba Lab: Novidade compara o texto de cada projeto com os documentos do estado da técnica importados e com os outros projetos da empresa. O cálculo usa vetores TF-IDF e cosseno, feitos neste servidor. Nenhum texto sai do computador. A novidade é cem menos a maior similaridade, em pontos. Setenta ou mais é alta, quarenta ou mais é média, e abaixo disso é baixa.

## O que o índice não é

É um índice de similaridade de texto, e não capta sinônimos. Não substitui a busca de anterioridade, nem opina sobre patenteabilidade. Novidade alta pode só significar que o estado da técnica importado é pequeno ou de outro assunto.

## Os documentos mais próximos

Para cada projeto, a tabela lista os documentos mais próximos, com a similaridade e os termos em comum. Os termos em comum mostram por que dois textos se parecem. Similaridade alta com um documento não é veredito: é um ponto para conferir.

## Importar estado da técnica

O estado da técnica entra por importação: arquivos CSV, RIS ou BibTeX. O arquivo entra inteiro ou não entra, e há um limite de documentos por empresa. Os nomes Lens, Espacenet e Scopus só indicam de onde se exportam os arquivos. O Evidentia não consulta essas bases.

## O grafo

Agora, a aba Lab: Grafo. Ela desenha a rede do P&D da empresa: projetos, pessoas, tecnologias, fornecedores e documentos do estado da técnica parecidos com cada projeto. A posição é só uma disposição por forças, de Fruchterman e Reingold: vale a vizinhança, e não a coordenada. A legenda conta os nós de cada tipo.

## Observações e GraphML

As observações apontam padrões para conferir, como uma tecnologia que aparece em dois projetos, uma pessoa em vários projetos ou um fornecedor compartilhado. São pontos para conferir, e não conclusões. Marque Todos os anos para ver todos os anos, e Incluir o estado da técnica para ligar os documentos. E o botão Baixar GraphML salva o grafo para abrir em outros programas.

## Resumo

Recapitulando: a novidade é cem menos a maior similaridade, calculada neste servidor, e não substitui a busca de anterioridade. No grafo, vale a vizinhança, e não a posição. No próximo tutorial: TRL e MRL.
