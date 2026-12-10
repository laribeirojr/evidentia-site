# Copiloto de IA e propostas

## O copiloto

![O copiloto ao lado do painel.](../../assets/guide/pt/copiloto.webp){width="1600" height="771" loading="lazy" decoding="async"}

Abra o copiloto com **Início ▸ Copiloto** ou Ctrl+Alt+K. Escreva perguntas ou pedidos, como:

- "quais são as pendências deste ano-base?"
- "analise a elegibilidade do projeto ILL-P02"
- "rascunhe o FORMP&D do projeto ILL-P01"
- "quanto falta para o prazo do FORMP&D?"

A caixa no alto do copiloto escolhe quem responde:

| Modo | Onde roda | Para quê |
|---|---|---|
| **Copiloto local (regras, offline)** | no programa | respostas sobre o ano-base, análise preliminar, rascunhos estruturados a partir do cadastro |
| **Qwen local (Ollama)** | neste computador ou num servidor da rede da empresa | textos redigidos por um modelo de linguagem **sem que os dados saiam da empresa** |
| **Servidor local compatível com OpenAI** | LM Studio, llama.cpp, vLLM, LocalAI | o mesmo, com outro programa servidor |
| **Claude (Anthropic)** | na nuvem, com a chave da API da empresa | os textos mais ricos |

O modo escolhido vale também para o botão **Rascunho do copiloto** da página FORMP&D. Em qualquer modo, o que a IA
escreve entra como **proposta pendente** (seção seguinte), e os números do benefício vêm sempre do motor de regras.

## IA local com o Qwen

![Configurar o copiloto: Qwen local.](../../assets/guide/pt/dlg-copiloto.webp){width="730" height="389" loading="lazy" decoding="async"}

O Qwen é uma família de modelos de linguagem abertos (licença Apache 2.0) que roda no próprio computador. Com ele, o
copiloto redige e conversa **sem internet e sem enviar nada para fora**: um argumento forte para a LGPD e para o
sigilo dos projetos.

1. Instale o **Ollama** (ollama.com), disponível para Windows, macOS e Linux, e deixe-o aberto.
2. No copiloto, clique na engrenagem (**Configurar**). A aba **Qwen local (Ollama)** mostra o que o Evidentia
   encontrou neste computador (processador, memória, placa de vídeo) e **o modelo indicado** para ele.
3. Clique em **Testar conexão** e depois em **Baixar o modelo** (o download é feito uma vez; a barra mostra o
   progresso). Clique em **Salvar**.
4. Escolha **Qwen local (Ollama)** na caixa do copiloto.

Como o Evidentia escolhe o modelo:

| Este computador | Modelo indicado |
|---|---|
| até 8 GB de RAM, sem placa de vídeo | qwen3.5:4b (rascunhos simples; revise com atenção) |
| 16 GB de RAM ou placa de vídeo com 12 GB | qwen3.5:9b (o mínimo recomendado para o FORMP&D) |
| placa de vídeo com 24 GB, ou Mac com 32 GB | qwen3.6:27b (textos técnicos de alta qualidade) |
| 48 GB de RAM ou mais, mesmo sem placa de vídeo | qwen3.6:35b (mistura de especialistas: rápido no processador) |
| Mac com 192 GB ou servidor | qwen3.5:122b |

A memória considerada é a da placa de vídeo (NVIDIA ou AMD), a memória unificada do Mac com Apple Silicon ou, sem
placa de vídeo, parte da RAM. Você pode escolher outro modelo na lista ou digitar o nome de qualquer modelo do Ollama.

<div class="callout callout-tip" markdown="1">

**Dica.** Um servidor com placa de vídeo na rede da empresa pode atender todos: instale o Ollama nele e informe o endereço
(por exemplo `http://192.168.0.20:11434`) em **Endereço do Ollama**. Endereços da rede local não pedem confirmação;
um endereço fora dela é tratado como nuvem, e o Evidentia pede a sua concordância antes de enviar dados.

</div>
A aba **Servidor compatível com OpenAI** serve para quem já usa o LM Studio (porta 1234), o `llama-server` do
llama.cpp (porta 8080), o vLLM ou o LocalAI: informe o endereço terminado em `/v1`, clique em **Listar modelos do
servidor** e escolha o modelo carregado.

## Claude

Na aba **Claude (Anthropic)**, cole a chave da API e escolha o modelo. A chave fica no arquivo de configuração do
usuário, fora do espaço de trabalho. O programa pede a sua concordância uma vez por sessão e envia ao Claude só um
resumo do ano-base: **CPF e salários individuais nunca saem do computador**.

## Propostas da IA

![Propostas aguardando decisão.](../../assets/guide/pt/propostas.webp){width="1600" height="771" loading="lazy" decoding="async"}

Tudo o que a IA produz (notas de elegibilidade, textos do FORMP&D, contestações) entra na página **Propostas da IA**
como uma linha **pendente**, com o campo, o valor proposto, a justificativa e a origem (copiloto local, o modelo do
Ollama ou do servidor local, ou o Claude, sempre com o nome do modelo). Um usuário
com permissão de validar marca as propostas na primeira coluna e clica em **Aceitar marcadas** ou **Rejeitar
marcadas**. Só então o texto entra no projeto ou no FORMP&D, e a decisão vai para a auditoria.
