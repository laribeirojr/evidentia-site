# Conceitos básicos

**Espaço de trabalho.** Um arquivo `.pdi` guarda tudo: empresas, anos-base, projetos, pessoas, dispêndios, pareceres,
usuários e a trilha de auditoria. As evidências ficam numa pasta ao lado, `<nome>.evidencias/`. Para fazer cópia de
segurança, copie os dois juntos. Uma consultoria pode atender várias empresas num só espaço.

**Empresa.** Razão social, nome fantasia, CNPJ, regime de tributação, setor e contato de PD&I. O setor de TIC ou
semicondutores é marcado à parte, porque tem regras próprias.

**Ano-base.** O exercício fiscal de uma empresa: lucro real e base da CSLL antes da exclusão, número de pesquisadores
no ano anterior e no ano-base, regularidade fiscal, prazo do FORMP&D, envio e protocolo. Cada ano-base anda pelas
cinco etapas do ciclo.

**Projeto.** Uma atividade de PD&I com código, título, período, natureza, área, coordenação, caracterização técnica e
critérios. Projetos plurianuais aparecem em todos os anos-base que o seu período cobre.

**Papéis.** Cada usuário tem um papel, que define o que ele pode fazer:

| Papel | Ler | Editar | Validar | Exportar | Usuários, empresas e regras |
|---|:-:|:-:|:-:|:-:|:-:|
| Administrador | ✓ | ✓ | ✓ | ✓ | ✓ |
| Especialista em PD&I | ✓ | ✓ | ✓ | ✓ | |
| Consultoria | ✓ | ✓ | | ✓ | |
| Empresa | ✓ | ✓ | | | |

Além do papel, cada usuário vê só as **empresas que lhe foram atribuídas** (o administrador vê todas). Assim, a
equipe de uma empresa nunca vê os dados de outra.
