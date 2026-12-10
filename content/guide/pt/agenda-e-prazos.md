# Agenda e prazos

A página **Agenda** (Ctrl+8, ou **Início ▸ Agenda**) reúne, num calendário, tudo o que tem data no ciclo de PD&I.

![A agenda do ciclo, com o mês e a lista de eventos.](../../assets/guide/pt/agenda.webp){width="1576" height="920" loading="lazy" decoding="async"}

## O que entra sozinho

Os **prazos do ciclo** são calculados a partir dos dados do espaço de trabalho e se atualizam quando esses dados mudam:

| Prazo | De onde vem |
|---|---|
| Prazo do FORMP&D | 31/07 do ano seguinte, ou o prazo prorrogado informado no ano-base; fica concluído quando o envio é registrado |
| Prazo da contestação | a data de recebimento do parecer mais o prazo da base normativa (30 dias); some quando a contestação é enviada |
| Encerramento do ano-base | 31/12, para conferir dispêndios, alocações e evidências antes do fechamento contábil |
| Revisões trimestrais de evidências | 31/03, 30/06, 30/09 e 31/12, para registrar atas, relatórios e comprovantes do trimestre |
| Marcos dos projetos | início e término previsto de cada projeto |

Um prazo do ciclo não pode ser editado nem excluído na agenda: ele muda na página de origem (ano-base, parecer ou
projeto). Na agenda, você só marca o prazo como **concluído** ou muda o **lembrete**.

## Os seus eventos

**Novo evento…** cria uma reunião, uma entrega, um marco de projeto ou outro compromisso.

![Um evento da agenda.](../../assets/guide/pt/dlg-evento.webp){width="662" height="405" loading="lazy" decoding="async"}

Informe o título, o tipo, se é de dia inteiro ou com horário, o início e o término, o projeto, o local, o
**lembrete** (quantos dias antes ele aparece no Painel) e as observações. **Concluído** tira o evento das pendências.

No calendário, as cores indicam o tipo: vermelho para os prazos legais, amarelo para o encerramento, azul para os
projetos e verde para os seus eventos. Em **Mostrar**, escolha o mês exibido, o dia selecionado, os próximos 90 dias,
o ano-base inteiro ou todos os eventos.

## Lembretes no Painel

Quando um evento entra na janela do seu lembrete, ele aparece em **Pendências e alertas** no Painel. Um evento seu que
passou da data sem ser marcado como concluído também aparece, por 30 dias.

## Exportar e importar (.ics)

**Exportar .ics…** grava todos os eventos da empresa num arquivo iCalendar, o formato que o Outlook, o Google Agenda,
o Calendário da Apple e o Thunderbird abrem. Os lembretes vão junto. **Importar .ics…** faz o caminho inverso: lê os
eventos de um arquivo e os adiciona. Importar o mesmo arquivo de novo atualiza os eventos em vez de duplicá-los.

## Sincronizar com o Google Agenda

A sincronização é de mão dupla: o que você cria ou muda no Evidentia vai para o Google, e o que muda no Google volta
para o Evidentia.

![Configurar o Google Agenda.](../../assets/guide/pt/dlg-google.webp){width="620" height="273" loading="lazy" decoding="async"}

**Configurar, uma única vez:**

1. No Google Cloud Console da sua organização, crie um projeto (ou use um existente) e ative a **Google Calendar
   API**.
2. Em **APIs e serviços ▸ Credenciais**, crie um **ID do cliente OAuth** do tipo **App para computador**.
3. No Evidentia, abra **Google Agenda…**, cole o **ID do cliente** e a **chave secreta** e confira o fuso horário.
4. Clique em **Conectar conta do Google…**. O navegador abre a tela de consentimento do Google; autorize o acesso
   à agenda.

O ID, a chave e a autorização ficam no arquivo de configuração do seu usuário, nunca no espaço de trabalho.

**Sincronizar:** clique em **Sincronizar Google Agenda**. Na primeira vez, o Evidentia cria uma agenda própria para a
empresa, chamada "Evidentia — nome da empresa", para que os seus outros compromissos não entrem no programa. As regras:

- os prazos do ciclo vão para o Google e continuam como o Evidentia diz: uma alteração feita no Google é desfeita na
  sincronização seguinte;
- os seus eventos vão e voltam; quando o mesmo evento mudou dos dois lados, vale a alteração mais recente;
- um evento excluído de um lado é excluído do outro;
- eventos criados no Google, nessa agenda, entram no Evidentia com a origem "Google Agenda".

Na coluna **Origem**, o sinal ↻ indica os eventos que já estão no Google.

<div class="callout callout-tip" markdown="1">

**Dica.** Compartilhe a agenda "Evidentia — empresa" no Google com a equipe do projeto: todos recebem os prazos do ciclo no
próprio celular, sem precisar abrir o Evidentia.

</div>
