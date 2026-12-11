# Etapa 2 · Execução e gestão contínua

Objetivo: registrar, de janeiro a dezembro, quem trabalhou, quanto se gastou e as provas do trabalho.

<div class="callout callout-learn" markdown="1">

<p class="callout-title">Neste capítulo você vai aprender a</p>

- lançar dispêndios e saber quais entram na exclusão adicional;
- cadastrar a equipe e as alocações em cada projeto;
- registrar evidências com prova de integridade e manter o caderno de laboratório;
- dar data certificada a documentos com o carimbo do tempo;
- trazer dados de outros sistemas (ERP, folha, git, tickets, NF-e) sem digitar;
- registrar a maturidade tecnológica dos projetos.

</div>
Esta é a etapa mais longa e a que mais pesa no parecer: um projeto bem documentado ao longo do ano dificilmente é
glosado. A regra de ouro é **registrar no dia**, não em julho do ano seguinte.

## Dispêndios

![A página Dispêndios.](../../assets/guide/pt/dispendios.webp){width="1576" height="920" loading="lazy" decoding="async"}

A página **Dispêndios** (Ctrl+3) lista os gastos do ano-base com data, projeto, categoria, descrição, fornecedor,
documento, valor, situação e origem. Para lançar: **Projetos ▸ Novo dispêndio**.

![Novo dispêndio.](../../assets/guide/pt/dlg-dispendio.webp){width="701" height="382" loading="lazy" decoding="async"}

Escolha o **projeto** e a **categoria**; o diálogo diz na hora se a categoria **entra ou não na exclusão adicional** e
mostra os avisos da base normativa (por exemplo, "vincular cada viagem a uma atividade do projeto"). As categorias:

| Categoria | Exclusão adicional |
|---|---|
| Pessoal (pesquisadores — salários e encargos) | sim |
| Serviços de ICT / universidade | sim |
| Serviços de micro e pequena empresa / inventor independente | sim |
| Serviços de terceiros (outros) | sim, com a gestão técnica mantida pela empresa |
| Materiais de consumo | sim |
| Viagens e diárias da equipe do projeto | sim |
| Registro e manutenção de patentes e cultivares | sim |
| Treinamento e capacitação | em regra, não |
| Máquinas e equipamentos (capital) | não: depreciação integral e redução do IPI |
| Bens intangíveis (capital) | não: amortização acelerada |
| Outros | não, até ser classificado |

Cada dispêndio tem uma **situação**: **lançado** (registrado), **validado** (conferido pelo especialista) ou
**glosado** (recusado pelo MCTI). Dispêndios glosados saem do cálculo.

## Pessoas e alocações

![Pessoas e alocações.](../../assets/guide/pt/pessoas.webp){width="1576" height="920" loading="lazy" decoding="async"}

A página **Pessoas** guarda a equipe de PD&I e quanto do seu tempo foi para cada projeto.

![Pessoa da equipe de PD&I.](../../assets/guide/pt/dlg-pessoa.webp){width="400" height="264" loading="lazy" decoding="async"}

Para cada pessoa: nome, CPF (guardado **mascarado**, conforme a LGPD), titulação, função, **custo mensal** (salário e
encargos) e se tem **dedicação exclusiva à PD&I**.

![Alocação em projeto.](../../assets/guide/pt/dlg-alocacao.webp){width="652" height="244" loading="lazy" decoding="async"}

A **alocação** diz em que projeto, em que ano, por quantos meses e com que dedicação (fração do tempo) a pessoa
trabalhou. O custo de pessoal de cada projeto é **custo mensal × meses × dedicação**, calculado pelo programa; você
não precisa lançá-lo como dispêndio.

## Evidências

![A página Evidências.](../../assets/guide/pt/evidencias.webp){width="1576" height="920" loading="lazy" decoding="async"}

**Projetos ▸ Registrar evidência** guarda um arquivo como prova do trabalho.

![Registrar evidência.](../../assets/guide/pt/dlg-evidencia.webp){width="681" height="258" loading="lazy" decoding="async"}

Escolha o arquivo, dê um título, o **tipo** (registro técnico, resultado, comprovante financeiro, propriedade
intelectual, parecer ou comunicação do MCTI, outro), o projeto e, se for o caso, o **dispêndio que ele comprova**.

Ao registrar, o Evidentia copia o arquivo para a pasta `<espaço>.evidencias/` e calcula o seu **SHA-256**, uma
impressão digital única. A coluna **Integridade** mostra se o arquivo continua igual ao registrado: qualquer alteração,
por menor que seja, aparece como divergente. O botão **Abrir arquivo** abre a cópia guardada.

A cópia é guardada pelo próprio SHA-256 (`empresa-1/objetos/ab/abcd…pdf`): se o mesmo arquivo for registrado duas
vezes, ele ocupa espaço uma vez só.

### Versões de um documento

Quando um documento muda (a ata corrigida, o relatório revisado), selecione a evidência e use **Nova versão…**. Escolha
o novo arquivo e diga o que mudou. O Evidentia registra a versão 2, 3… ligada ao mesmo documento e **guarda as
anteriores**: nada se perde, e cada versão tem o seu SHA-256. A coluna **Versão** mostra o número; **Versões…** lista
o histórico com data, autor, nota e impressão digital.

<div class="callout callout-tip" markdown="1">

**Dica.** Registre a evidência quando ela nasce: a ata da reunião técnica no dia, o relatório de ensaio na semana, a nota
fiscal no mês. Em julho do ano seguinte tudo já estará no lugar.

</div>
## Caderno de laboratório

![O caderno de laboratório.](../../assets/guide/pt/caderno.webp){width="1576" height="920" loading="lazy" decoding="async"}

O **caderno de laboratório** (página **Caderno**, Ctrl+9, ou **Projetos ▸ Nova entrada no caderno**) é o registro do
dia a dia da pesquisa: o que foi feito, como, com que materiais e parâmetros, o que se observou e o próximo passo.
É a prova mais forte de que havia uma **incerteza técnica** e um **método** para resolvê-la, dois critérios do Manual
de Frascati que o MCTI examina. Registre também o que **não deu certo**: o resultado negativo mostra a incerteza.

![Uma entrada do caderno.](../../assets/guide/pt/dlg-entrada.webp){width="658" height="406" loading="lazy" decoding="async"}

Cada entrada tem título, tipo (experimento, resultado, resultado negativo, reunião técnica, hipótese, decisão), data,
projeto, o texto e as evidências ligadas a ela. O caderno segue as regras de um caderno de papel:

- enquanto é **rascunho**, só o autor altera ou exclui a entrada;
- **Assinar** fecha a entrada: ela recebe um **número** e um **SHA-256 encadeado** à entrada anterior. Daí em diante
  não se altera mais; se algo estiver errado, registre uma **Errata**, que aponta para a entrada corrigida;
- **Testemunhar**: outra pessoa (especialista ou administrador) declara que leu e entendeu a entrada;
- o rodapé da página confere a cadeia: se alguém alterar, apagar ou reordenar uma entrada assinada por fora do
  programa, a entrada aparece como *alterada* ou *cadeia quebrada*;
- **Exportar PDF…** gera o caderno do ano (ou do projeto) com os hashes, as testemunhas e os carimbos; o dossiê do
  projeto também lista as entradas.

## Carimbo do tempo

Um **carimbo do tempo** (RFC 3161) é a assinatura de uma autoridade independente dizendo: "este resumo SHA-256
existia neste instante". Ele prova a data de um documento para terceiros, inclusive numa contestação ou numa
disputa de propriedade intelectual. O Evidentia envia **só o resumo**, nunca o arquivo.

![Escolher a autoridade de carimbo do tempo.](../../assets/guide/pt/dlg-carimbo.webp){width="620" height="265" loading="lazy" decoding="async"}

Em **Governança ▸ Carimbo do tempo…**, escolha a autoridade:

- **DigiCert**, **Sectigo** ou **FreeTSA**: gratuitas, sem cadastro; provam a data para terceiros;
- uma **ACT credenciada na ICP-Brasil** (contratada pela empresa): o carimbo tem presunção legal de validade
  (MP 2.200-2/2001). Informe o endereço, o usuário e a senha que a ACT forneceu.

**Testar a autoridade** pede um carimbo de teste e confere a assinatura. Com a opção **Carimbar cada entrada do
caderno ao assinar**, cada entrada assinada recebe o seu carimbo na hora.

O que pode ser carimbado:

| O quê | Onde |
|---|---|
| uma evidência | página Evidências ▸ **Carimbo do tempo** (coluna **Carimbo**) |
| uma entrada do caderno | página Caderno ▸ **Carimbo do tempo** (ou automático ao assinar) |
| a trilha de auditoria inteira | **Governança ▸ Carimbar a trilha** ou página Auditoria |

Carimbar a trilha usa o hash do último registro: como cada registro guarda o hash do anterior, **um único carimbo
prova a trilha inteira** até aquele ponto. Uma boa rotina é carimbar a trilha no fim de cada mês e no envio do
FORMP&D.

Ao receber o carimbo, o Evidentia confere: o resumo é o enviado, o número de controle confere, a assinatura da
autoridade é válida, o certificado é de carimbo do tempo e era válido na data, e cada certificado da cadeia foi
emitido pelo seguinte. A cada vez que a página é aberta, ele confere de novo e avisa se o arquivo, a entrada ou a
trilha mudaram depois do carimbo. Para uma conferência independente, a linha de comando exporta o carimbo (`.tsr`)
com as instruções para o `openssl ts -verify`.

## Importar do ERP, da folha e da gestão de projetos

**Projetos ▸ Importar CSV** lê arquivos exportados por outros sistemas: **dispêndios** (ERP ou contabilidade),
**pessoas** (RH) e **alocações** (gestão de projetos). Veja os formatos no capítulo
[Formatos de importação](../formatos-de-importacao/#formatos-de-importacao). Quando o arquivo não traz a categoria, o programa sugere uma pelo
histórico (por exemplo, "reagente" → materiais de consumo); confira antes da apuração.

## Entrada automática (commits, tickets, horas e NF-e)

O trabalho de PD&I já deixa rastros nos sistemas da empresa. A página **Entrada automática** (**Projetos ▸ Entrada
automática**) lê esses rastros para uma **caixa de entrada**, liga cada item a um projeto e a uma pessoa e o classifica
pelo Manual de Frascati, com o motivo:

![A caixa de entrada com tickets, apontamentos e uma NF-e.](../../assets/guide/pt/entrada.webp){width="1576" height="920" loading="lazy" decoding="async"}

| Fonte | De onde | Ao aceitar, vira |
|---|---|---|
| **Repositório git** | a pasta de um repositório (commits do ano, sem *merges*) | rascunho no caderno, um por projeto e mês |
| **Tickets (CSV)** | exportação do Jira, GitHub, GitLab ou Redmine | rascunho no caderno, um por projeto e mês |
| **Apontamentos (CSV)** | horas por pessoa, data e projeto | alocação (meses e dedicação) |
| **NF-e (XML)** | notas fiscais eletrônicas, layout 4.00 | dispêndio, com o XML como evidência |

Como o programa decide:

- **projeto**: pelo código do projeto no texto (por exemplo, `ILL-P01` no épico, no commit ou nas informações
  complementares da nota) ou, sem o código, pelas palavras-chave do projeto;
- **pessoa**: pelo nome cadastrado em **Pessoas**;
- **PD&I ou rotina**: pelos sinais do texto (experimento, protótipo, prova de conceito, ensaio, modelo… contra
  suporte, manutenção, *hotfix*, *deploy*, layout…), pelo tipo do ticket (*Spike* e *Research* são PD&I, *Bug* e
  *Suporte* são rotina) e pelos prefixos de commit (`exp:`, `research:` contra `chore:`, `ci:`, `build:`); sem sinal,
  fica **A classificar**;
- **NF-e**: a categoria sugerida é **equipamentos** quando a maior parte do valor está em máquinas, aparelhos ou
  instrumentos (NCM 84, 85, 90) de valor unitário alto, e **materiais** nos demais casos. Se o destinatário da nota não
  for a empresa, o motivo avisa.

**Nada entra no espaço de trabalho sozinho.** Selecione um ou mais itens (Ctrl e Shift selecionam vários) e use
**Projeto…**, **PD&I**, **Rotina**, **Aceitar** ou **Descartar** (também no menu do botão direito). Só são aceitos
commits e tickets classificados como PD&I e com projeto; o resultado é um **rascunho** no caderno, com a lista das
atividades do mês, para a equipe completar com o que se aprendeu e assinar. Ler a mesma fonte de novo não duplica nada.
Cada leitura fica na trilha de auditoria.

## Maturidade tecnológica (TRL/MRL)

A página **Maturidade** (**Projetos ▸ Maturidade TRL/MRL**) registra o nível de prontidão de cada projeto no
**início** e no **fim** do ano-base:

![A maturidade dos projetos no ano-base.](../../assets/guide/pt/maturidade.webp){width="1576" height="920" loading="lazy" decoding="async"}

- **TRL** (*Technology Readiness Level*, 1 a 9, ISO 16290): de princípios básicos observados (1) a sistema comprovado
  em operação (9);
- **MRL** (*Manufacturing Readiness Level*, 1 a 10): de implicações de fabricação identificadas (1) a produção plena (10).

Selecione o projeto e use **Avaliar início do ano…** ou **Avaliar fim do ano…**. Marque os critérios já atingidos; o
nível é o mais alto cujo critério e todos os anteriores foram atingidos. Escreva na observação o que comprova o nível.

![A lista de verificação do TRL.](../../assets/guide/pt/dlg-maturidade.webp){width="766" height="520" loading="lazy" decoding="async"}

O programa confere a avaliação:

- **TRL 9 no fim do ano**: a tecnologia já está em operação; o trabalho pode ser implantação, não PD&I;
- **TRL fora da faixa da natureza** do projeto (pesquisa básica 1–3, aplicada 2–6, desenvolvimento experimental 3–8);
- **maturidade que caiu** ou **sem avanço** no ano: explique a incerteza enfrentada (um resultado negativo também é PD&I);
- **MRL bem acima do TRL**: a fabricação raramente amadurece antes da tecnologia.

A coluna **Mediana dos pares** compara o avanço do projeto no ano com o dos projetos da mesma natureza do espaço de
trabalho. Os avisos de maturidade também aparecem no **revisor do MCTI**.

<div class="callout callout-recap" markdown="1">

<p class="callout-title">Confira antes de seguir</p>

- ☐ Todo dispêndio tem **projeto**, **categoria** e, acima de R$ 10.000, um **comprovante** ligado.
- ☐ Nenhum dispêndio ficou em "Outros".
- ☐ Cada pessoa tem custo mensal e alocações com a **atividade** descrita.
- ☐ Cada projeto tem evidências técnicas do ano e entradas **assinadas** no caderno.
- ☐ A trilha de auditoria foi carimbada no fim de cada mês.
- ☐ A maturidade (TRL/MRL) de início e de fim de ano foi registrada.

</div>
