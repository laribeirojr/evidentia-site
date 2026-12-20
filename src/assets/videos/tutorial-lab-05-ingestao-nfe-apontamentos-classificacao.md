# Ingestão: tickets, horas, NF-e e classificação

Como o Lab lê tickets, apontamentos de horas e notas fiscais eletrônicas para uma caixa de entrada, sugere P&D ou rotina com o motivo, e como uma pessoa revisa e aceita cada item.

Duração: 2 min 02 s. Narração com voz sintética feminina, gerada no próprio computador (Kokoro, voz pf_dora). Todos os dados mostrados são ILUSTRATIVOS.

Neste tutorial, você vai ver como o Lab organiza tickets, horas e notas fiscais numa caixa de entrada, e como uma pessoa revisa.

## A ideia

A aba Lab: Ingestão lê os rastros que o trabalho de P&D já deixa. Casa cada item com um projeto e uma pessoa, e sugere P&D ou rotina, com o motivo. Nada entra sozinho: uma pessoa revisa e aceita. A sugestão conta sinais de palavras. As listas foram escolhidas por quem programou, sem referência, e a classificação erra: revise cada item.

## Classificar mensagens

Para mensagens de commit, cole uma por linha e clique em Classificar. O servidor nunca lê um repositório: só o texto que você cola. Cada linha recebe uma classe e o motivo, que são os sinais encontrados. Aqui, o experimento de viabilidade e o protótipo são P&D, e o typo e o hotfix são rotina.

## Tickets, horas e NF-e

Tickets e apontamentos de horas entram por CSV, e as notas fiscais eletrônicas, por XML. Os tickets podem vir do Jira, do GitHub, do GitLab ou do Redmine. No apontamento, o Lab soma as horas de cada pessoa em cada projeto no ano. Na nota fiscal, a categoria é sugerida pelo NCM e pelo valor unitário dos itens.

## A caixa de entrada

Os itens lidos caem na caixa de entrada. Cada linha mostra a origem, a data, o item, a pessoa, o projeto, a classe, a situação e o motivo. Aqui estão tickets, apontamentos de horas e uma nota fiscal do exemplo ilustrativo. Os nomes das pessoas são fictícios.

## Revisar e aceitar

Para revisar, marque os itens pendentes. Você pode mudar a classe ou o projeto, descartar, ou aceitar. Aqui, vamos aceitar o ticket do experimento de calibração. A situação do item passa a Aceito.

## Resumo

Recapitulando: tickets, horas e notas fiscais vão para a caixa de entrada, o Lab sugere P&D ou rotina, com o motivo, a classificação erra, e por isso você revisa cada item, e nada entra sem uma pessoa aceitar. No próximo tutorial: o revisor simulado.
