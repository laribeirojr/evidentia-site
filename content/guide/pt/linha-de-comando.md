# Linha de comando

O comando `evidentia` faz as tarefas principais sem abrir a janela, útil para rotinas automáticas:

| Comando | O que faz |
|---|---|
| `evidentia exemplo exemplo.pdi` | cria o espaço de trabalho ILUSTRATIVO |
| `evidentia apurar exemplo.pdi --ano 2025` | imprime a memória de cálculo |
| `evidentia pendencias exemplo.pdi --ano 2026` | lista os alertas do ano-base |
| `evidentia relatorio exemplo.pdi --ano 2025 -o relatorio.html` | grava o relatório do ano |
| `evidentia formpd exemplo.pdi --ano 2025 -o formpd.json` | grava o FORMP&D em JSON (ou HTML) |
| `evidentia importar exemplo.pdi dispendios lancamentos.csv --empresa Ilustrativa` | importa um CSV |
| `evidentia auditoria exemplo.pdi` | verifica a trilha de auditoria e as evidências |
| `evidentia agenda exemplo.pdi --empresa Ilustrativa -o agenda.ics` | lista os prazos e eventos e grava o .ics |
| `evidentia agenda exemplo.pdi --dias 30` | só os próximos 30 dias |
| `evidentia agenda exemplo.pdi --importar outro.ics` | importa os eventos de um arquivo .ics |
| `evidentia buscar exemplo.pdi corrosão sensor` | busca no espaço de trabalho (texto dos arquivos incluído) |
| `evidentia backup exemplo.pdi copia.evbk` | grava o backup criptografado (pede a senha) |
| `evidentia restaurar copia.evbk pasta-vazia` | confere e restaura um backup |
| `evidentia carimbar exemplo.pdi --trilha` | carimbo do tempo da trilha de auditoria inteira |
| `evidentia carimbar exemplo.pdi --evidencia 3 -o carimbos` | carimbo do tempo de uma evidência, gravado em `.tsr` para conferência com o OpenSSL |
| `evidentia caderno exemplo.pdi --ano 2026 -o caderno.html` | confere a cadeia do caderno e o exporta |
| `evidentia risco exemplo.pdi --ano 2026 -o risco.html` | risco de glosa dos projetos (`--calibrar`, `--casos base.csv`) |
| `evidentia revisor exemplo.pdi --projeto ILL-P02 --ano 2026` | parecer simulado do MCTI (`--provedor ollama` para o Qwen local) |
| `evidentia ingerir tickets exemplo.pdi tickets.csv --ano 2026` | lê tickets para a caixa de entrada (também `git pasta`, `apontamentos horas.csv`, `nfe *.xml`) |
| `evidentia maturidade exemplo.pdi --ano 2026` | TRL/MRL dos projetos, com as verificações |
| `evidentia novidade exemplo.pdi --ano 2026 --importar patentes.csv` | escore de novidade (importa CSV, RIS ou BibTeX antes) |
| `evidentia grafo exemplo.pdi --ano 2026 -o grafo.graphml` | observações do grafo de conhecimento e exportação (GraphML ou JSON) |
| `evidentia cenarios exemplo.pdi --ano 2026 --lucro 8000000` | Monte Carlo do benefício e as alavancas |
| `evidentia ia hardware` | mostra o computador e o modelo Qwen indicado |
| `evidentia ia modelos` | lista os modelos instalados no Ollama |
| `evidentia ia baixar` | baixa o modelo indicado (ou `--modelo qwen3.5:9b`) |
| `evidentia ia rascunho exemplo.pdi --projeto ILL-P02 --ano 2026` | rascunha o FORMP&D com o Qwen local (propostas pendentes) |
| `evidentia simular --dispendios 1000000 --lucro 5000000 --percentual 0.7` | simula o benefício |

Com mais de uma empresa no espaço, use `--empresa` com o nome fantasia ou o número da empresa.
