# Formatos de importação

Os arquivos CSV podem usar `;` ou `,` como separador e números no formato brasileiro (`1.234,56`). Os nomes das
colunas são reconhecidos sem acento e sem diferença de maiúsculas; a tabela mostra os nomes aceitos.

**Dispêndios (ERP ou contabilidade)**

| Campo | Colunas aceitas |
|---|---|
| data | data, competencia, date |
| descrição | descricao, historico, item |
| valor | valor, valor total, total |
| categoria | categoria, tipo, natureza |
| projeto | projeto, codigo do projeto, centro de custo |
| fornecedor | fornecedor, favorecido |
| CNPJ | cnpj, cnpj fornecedor, cpf/cnpj |
| documento | documento, nf, nota fiscal |

```
data;descricao;valor;categoria;projeto;fornecedor;nf
15/03/2026;Reagentes para ensaio de corrosão;4.850,00;materiais;ILL-P01;Química Exemplo Ltda.;1234
```

**Pessoas (RH)**: nome, cpf, titulacao, cargo (ou funcao), custo mensal (ou salario e encargos), exclusivo.

**Alocações (gestão de projetos)**: nome, projeto, ano, meses, dedicacao (ou fracao, percentual), atividade.

**Tickets (entrada automática)**: chave (ou id, issue key), resumo (ou titulo, summary), tipo (issue type, tracker),
status, responsavel (assignee), resolvido (ou criado, data), rotulos (labels), projeto (ou epico, epic link),
descricao, horas (time spent).

**Apontamentos de horas (entrada automática)**: pessoa (ou nome, colaborador), data, projeto, horas, atividade.

```
pessoa;data;projeto;horas;atividade
Ana Ilustrativa;12/03/2026;ILL-P01;6;formulação do revestimento
```
