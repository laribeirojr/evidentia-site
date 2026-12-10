# Governança

## Usuários e acessos

**Governança ▸ Usuários e acessos** (administrador).

![Usuários e acessos.](../../assets/guide/pt/dlg-usuarios.webp){width="760" height="460" loading="lazy" decoding="async"}

Crie usuários com **Novo usuário…** (nome, nome de usuário, papel, senha inicial), marque as **empresas que o usuário
vê**, use **Redefinir senha…** e **Ativar/desativar**. Um usuário desativado não entra, mas o seu histórico fica.
**Governança ▸ Trocar usuário** volta à tela de entrada.

As senhas são guardadas com PBKDF2-HMAC-SHA256 (200 000 iterações e um sal por usuário); ninguém, nem o
administrador, consegue lê-las.

## Base normativa

**Governança ▸ Base normativa** (administrador).

![A base normativa.](../../assets/guide/pt/dlg-base-normativa.webp){width="413" height="522" loading="lazy" decoding="async"}

A base normativa guarda os parâmetros do cálculo: percentuais de exclusão (60 %, acréscimos de 10 % e 20 % por
pesquisadores, 20 % por patente), alíquotas do IRPJ e da CSLL, limite mensal do adicional, redução da LC 224/2025,
prazo da contestação e as fontes legais. Cada alteração é registrada na auditoria; **Restaurar** volta aos valores
padrão desta versão (botão **Restaurar padrões**).

## Trilha de auditoria

![A trilha de auditoria.](../../assets/guide/pt/auditoria.webp){width="1576" height="920" loading="lazy" decoding="async"}

A página **Auditoria** lista cada ação (quem, quando, o quê e o conteúdo), com filtro por usuário, ação ou conteúdo.
Cada registro guarda o hash SHA-256 do anterior, formando uma **cadeia**: se alguém alterar o arquivo por fora do
programa, a verificação aponta o primeiro registro quebrado. O mesmo vale para as evidências, verificadas pelo seu
SHA-256.
