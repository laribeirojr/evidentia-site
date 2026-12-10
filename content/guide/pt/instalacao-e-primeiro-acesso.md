# Instalação e primeiro acesso

## Requisitos

- Windows 10/11, macOS 12 ou mais novo, ou Linux com ambiente gráfico;
- Python 3.10 ou mais novo (até a chegada dos instaladores, prevista no roteiro);
- 200 MB livres em disco, mais o espaço das evidências que você guardar.

## Instalar

Na pasta do programa, abra um terminal e digite:

```
pip install -e ".[gui]"
```

Depois abra a janela com `evidentia-gui`. A linha de comando (capítulo [Linha de comando](../linha-de-comando/#linha-de-comando)) é o
comando `evidentia`.

## A página inicial

![A página inicial: abrir, criar ou explorar o exemplo.](../../assets/guide/pt/inicio.webp){width="1500" height="920" loading="lazy" decoding="async"}

A página **Início** aparece quando nenhum espaço de trabalho está aberto. Ela oferece:

- **Novo espaço de trabalho** (Ctrl+N): cria um arquivo `.pdi` vazio;
- **Abrir espaço de trabalho…** (Ctrl+O): abre um arquivo existente;
- **Abrir o exemplo ilustrativo**: cria uma cópia do exemplo para você explorar sem medo;
- **Recentes**: os últimos arquivos abertos;
- um resumo das cinco etapas do ciclo de PD&I.

## O primeiro usuário

![Ao criar um espaço novo, o primeiro usuário é o administrador.](../../assets/guide/pt/login-primeiro.webp){width="380" height="291" loading="lazy" decoding="async"}

Quando você cria um espaço de trabalho novo, o programa pede o **primeiro usuário**, que será o **administrador**.
Escolha um nome de usuário e uma senha (guarde-a: ela não pode ser recuperada, só redefinida por outro
administrador). Depois, o administrador cria os demais usuários (capítulo [Usuários e acessos](../governanca/#usuarios-e-acessos)).

![A tela de entrada de um espaço que já tem usuários.](../../assets/guide/pt/login.webp){width="380" height="296" loading="lazy" decoding="async"}

Nos acessos seguintes, a tela de entrada pede usuário e senha. No exemplo ilustrativo, os usuários são `admin`,
`especialista`, `consultor` e `empresa`, todos com a senha `demo1234`.
