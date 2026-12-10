# Busca, armazenamento e backup

## Buscar em tudo

![A busca no espaço de trabalho.](../../assets/guide/pt/busca.webp){width="1576" height="920" loading="lazy" decoding="async"}

**Início ▸ Buscar** (ou **Ctrl+F**) procura nos projetos, nos textos do FORMP&D, nas evidências, nos dispêndios, nos
pareceres, nas contestações e na agenda. Nas evidências, a busca lê **o texto de dentro dos arquivos**: PDF, Word
(.docx), Excel (.xlsx), PowerPoint (.pptx), OpenDocument, texto e HTML.

- Acentos e maiúsculas não importam: `corrosao` encontra *Corrosão*.
- Palavras incompletas valem: `calibra` encontra *calibração*.
- Aspas procuram a expressão exata: `"fibra óptica"`.
- A caixa **Onde** limita a um tipo de registro; **Todas as minhas empresas** amplia a busca.

Clique duas vezes num resultado para ir até ele. O índice acompanha o espaço de trabalho sozinho; a página
Armazenamento tem o botão **Reconstruir índice de busca**, caso precise.

## Armazenamento

![A página Armazenamento.](../../assets/guide/pt/armazenamento.webp){width="1576" height="920" loading="lazy" decoding="async"}

**Governança ▸ Armazenamento** mostra o tamanho do espaço de trabalho e da pasta de evidências, as evidências e
versões de cada empresa, o **espaço economizado** com as duplicatas e a saúde da pasta: **arquivos órfãos** (que
nenhuma evidência usa mais, por exemplo depois de remover uma evidência) e **evidências sem arquivo**. O administrador
pode remover os órfãos.

## Backup criptografado

![Fazer backup.](../../assets/guide/pt/dlg-backup.webp){width="560" height="219" loading="lazy" decoding="async"}

**Fazer backup…** grava um arquivo `.evbk` com o espaço de trabalho e, se quiser, a pasta de evidências, **protegido
por senha**. O conteúdo é cifrado com AES-256-GCM, com a chave derivada da senha (scrypt): sem a senha ninguém lê o
arquivo, e qualquer alteração nele é detectada.

<div class="callout callout-warning" markdown="1">

**Atenção.** Guarde a senha do backup em lugar seguro. Sem ela não há como recuperar o conteúdo, nem pelo suporte.

</div>
**Restaurar backup…** pede o arquivo, a senha e uma pasta **vazia**: o Evidentia nunca sobrescreve um espaço de
trabalho. Antes de abrir, ele confere o SHA-256 de cada arquivo, a cadeia da auditoria e a integridade das evidências,
e então oferece abrir o espaço restaurado. Cada backup fica registrado na auditoria, e a página mostra a data do
último.

<div class="callout callout-tip" markdown="1">

**Dica.** Uma boa rotina: um backup por semana em um disco externo ou numa pasta sincronizada com a nuvem. Como o arquivo é
cifrado, ele pode ficar num serviço de nuvem sem expor os dados da empresa (LGPD).

</div>
