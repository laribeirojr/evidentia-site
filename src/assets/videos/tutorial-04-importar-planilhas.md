# Importar planilhas CSV e notas fiscais

Como importar dispêndios de uma planilha CSV e onde entram pessoas, alocações e notas fiscais em XML.

Duração: 2 min 06 s. Narração com voz sintética feminina, gerada no próprio computador (Kokoro, voz pf_dora). Todos os dados mostrados são ILUSTRATIVOS.

Neste tutorial, você vai importar dispêndios de uma planilha CSV.

## A planilha

Comece pela planilha exportada do sistema da empresa, salva em CSV. A primeira linha traz os nomes das colunas: data, descrição, valor, categoria, projeto e fornecedor. O separador pode ser ponto e vírgula ou vírgula. Escreva os valores com vírgula nos centavos, como 12.480,00, e as datas com dia, mês e ano, como 15/09/2025. Os nomes das colunas não precisam de acento nem de maiúsculas. Na coluna do projeto, use o código do projeto. E, se faltar a categoria, o Evidentia sugere uma pela descrição e pelo fornecedor.

## Importar

Na aba Dispêndios, desça até Importar arquivo. Escolha o tipo Dispêndios e o arquivo. E clique em Importar.

## Conferir o total

Pronto: quatro registros importados. Se uma linha tiver erro, como um valor inválido, o arquivo todo é recusado e nada é gravado. Mas linhas sem valor ou sem data são puladas, e uma linha com um projeto que não existe entra sem projeto. Por isso, confira o total importado. Aqui, as quatro linhas da planilha entraram.

## Na tabela

Ao abrir a aba de novo, os dispêndios importados estão na tabela do ano-base, com a categoria e o fornecedor da planilha.

## Pessoas, alocações e NF-e

Do mesmo jeito entram as pessoas e as alocações das pessoas nos projetos, também em CSV. Nas alocações, a pessoa e o projeto precisam já estar cadastrados; senão, a linha é pulada. E as notas fiscais eletrônicas entram pelo XML. Para elas, escolha também a categoria e o projeto. Uma nota fiscal já importada não entra duas vezes. Já um CSV importado duas vezes duplica os registros: importe cada arquivo uma vez só.

## Resumo

Recapitulando: salve a planilha em CSV, com os nomes das colunas na primeira linha, escolha o tipo e o arquivo, e importe. Confira o total importado. E importe cada arquivo uma vez só. No próximo tutorial: a busca.
