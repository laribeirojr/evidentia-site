# Site do Evidentia

O site público do Evidentia (Fase 4): a linha **Evidentia Plus**, **Evidentia Pro** e **Evidentia Lab** (os três no mesmo patamar),
em português do Brasil, estático, sem cookies e sem recurso de terceiros.

| Pasta ou arquivo | O que guarda |
|---|---|
| `src/` | Os modelos das páginas (`index.html`, `plus.html`, `pro.html`, `lab.html`, `guias.html`, `guias-produto.html`, `404.html`), os trechos comuns (`_partials/`), estilos, script e imagens |
| `src/assets/guias/` | Os guias do Evidentia Plus, Pro e Lab em PDF (publicados em `guias/`; páginas e tamanho lidos do arquivo na montagem). Os do Pro e do Lab, ainda sem as figuras com a resposta do modelo de IA, são copiados de `guias/_pro/` e `guias/_lab/`; a montagem falha com qualquer PDF fora de `PDFS_ACEITOS` (nome e SHA-256) |
| `src/assets/videos/` | Os vídeos narrados (`.mp4`, legenda `.vtt`, pôster `.jpg` de 1280×720, transcrição `.md`) e `videos.json`, de onde a montagem gera os cartões das páginas `guias/<plano>/` na mesma ordem (campo `plano`: `plus`, `pro` ou `lab`). `posters/` tem os pôsteres reduzidos (640×360, WebP), que contam no orçamento da página |
| `guias/`, `videos/` | As fontes do guia e dos vídeos (roteiros, capturas, narração). Não são publicadas |
| `src/assets/telas/` | Capturas reais da interface web, com dados ILUSTRATIVOS (`tests/web/test_site_screens.py`) |
| `brand/` | Arquivos de marca que não são publicados (`logo-512.png`, lido pela captura do `og.png`) |
| `scripts/build_site.py` | Monta `_site/` e confere (a 404 também): links (inclui `poster`, `<source>` e `<track>`), imagens (tamanho e `alt`), JSON-LD, recursos de terceiros (HTML e CSS), orçamento de tamanho, lista de confidencialidade, e os vídeos (`videos.json` igual à pasta, `.mp4` até 25 MB, `.vtt` WebVTT) |
| `scripts/make_posters.py` | Refaz `src/assets/videos/posters/` a partir dos `.jpg` (rode depois de trocar um vídeo) |
| `scripts/pack_publish.py` | Monta `_publish/`, a árvore do repositório público (sem `guias/`, `videos/`, `banned.txt` e scripts privados) |
| `scripts/banned.txt` | Lista de confidencialidade (uma expressão regular por linha). Fica fora do git; sem ela a conferência é pulada (aparece como SKIP) |
| `site.toml` | Endereço de publicação e o canal comercial (`contact_url`). Vazio, os botões de contato viram "Comparar as versões" (tabela comparativa); definido, "Agendar uma demonstração" |

    python site/scripts/build_site.py              # monta e confere
    python site/scripts/build_site.py --serve      # ... e serve em http://localhost:8000/
    .venv/bin/python -m pytest -q tests/site       # testes: texto, CPF, preços, Chrome em 375 e 1280 px, links

Para refazer as telas depois de mudar a interface web:

    EVIDENTIA_SITE_SHOTS=1 .venv/bin/python -m pytest -q tests/web/test_site_screens.py

Origem: gerador e logo do site anterior (`laribeirojr/evidentia-site` @ `4bc1f4b`), sem o guia, as telas e os PDFs do
programa de desktop; os estilos foram refeitos e não há mais arquivos de fonte. Para publicar no lugar do site anterior,
copie `site/` para a raiz daquele repositório (o fluxo de publicação do GitHub Pages de lá monta `_site/`; ajuste o
caminho do script no workflow).

Visual: reprodução do modelo "AI Agency Website" (Figma Make, publicado em `uneven-minus-58741385.figma.site`), com as
mesmas medidas (raiz de 14 px, contêiner de 1120 px, seções de 70 px) e as cores azuis do Evidentia no lugar do
verde-água: ciano `#0bbaf4` no destaque e azul-marinho `#002050` na profundidade. Tema escuro por padrão (qualquer que
seja o tema do sistema; só quem escolhe o claro no botão do cabeçalho o vê), fonte do sistema e nenhuma animação de
entrada. Os ícones são `<svg>` inline gerados pela montagem (`ICONS` em `scripts/build_site.py`, usados nos modelos como
`{{ICON_NOME}}`), com cor e traço como atributos. A ampliação das telas e as perguntas frequentes vêm do
[MDraft](https://bgeneto.github.io/MDraft/) (MIT, `LICENSE-MDraft.txt`).

## Guias e vídeos
A página `guias/` é o índice: o guia do usuário do Evidentia Plus (PDF) e a lista dos 19 vídeos, agrupados por versão,
sem players. Os players ficam em `guias/plus/`, `guias/pro/` e `guias/lab/` (um modelo, `guias-produto.html`, para os
três), com legendas em português e a transcrição completa em cada cartão (funciona sem JS). A divisão existe por causa
do orçamento de 450 kB por página: o pôster de um `<video>` sempre baixa, e os 19 pôsteres juntos estouravam o limite. Os vídeos usam `preload="none"`: só o pôster reduzido baixa ao
abrir a página; o vídeo baixa quando a pessoa clica em reproduzir. A narração é uma voz sintetizada, gerada localmente
(Kokoro), e o site diz isso. Os guias do Pro e do Lab em PDF ainda não têm as figuras com a resposta do modelo de IA instalado no servidor, e o site diz que elas serão acrescentadas. As telas do Lab para o site saem de
`guias/make_telas_lab.py`; as do Plus e do Pro, de `EVIDENTIA_SITE_SHOTS=1 pytest tests/web/test_site_screens.py`.

## Lighthouse (20/12/2026)
Rodado com `lighthouse@12` contra `_site/` servido localmente: 100 em acessibilidade, boas práticas e SEO em todas as
8 páginas, celular e computador; desempenho de 97 a 100. Refazer depois de mudar página, imagem ou vídeo.

## Versão piloto: campos XXX
Todo campo sem dado real aparece no site como um selo amarelo **XXX**, para os colegas verem o que falta. Hoje:
o canal de contato (seção "Contato" do início; defina `contact_url` em `site.toml`) e o responsável pelo produto
(rodapé de todas as páginas; defina `owner` em `site.toml`). A montagem lista os XXX que sobram
(`AVISO ...: n campo(s) XXX`). Um XXX novo entra por `XXX` em `scripts/build_site.py`. Não invente dado para tirar o selo.

## Publicar no lugar do site anterior (GitHub Pages)
O endereço é o mesmo do site anterior (`https://laribeirojr.github.io/evidentia-site/`, `site.toml`). No clone de
`laribeirojr/evidentia-site`: substitua o conteúdo pela pasta `site/` deste repositório, ajuste o caminho do script no
workflow de publicação, confira com `python scripts/build_site.py` e envie. O modo autônomo não escreve naquele
repositório: o envio é manual.
