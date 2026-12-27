# AI Project Template

Um template de repositório, independente de fornecedor, para engenharia de software disciplinada com apoio de IA.

O protocolo faz os agentes de IA seguirem um caminho controlado, em vez de pularem do pedido direto para o código:

`Plano (critérios de aceite + arquitetura + modelagem de ameaças) -> Revisão independente -> Plan Gate -> Implementação -> Testes afetados -> Revisão de código/segurança -> PR -> CI -> Merge humano`

Segurança não é uma checklist no final. Ela faz parte da descoberta, dos requisitos, da arquitetura, do planejamento, da implementação, da verificação, do CI e da revisão.

## Começar um projeto novo

1. Crie um repositório a partir deste template.
2. Proteja a `main` seguindo a configuração do GitHub em `docs/github-repository-setup.md`.
3. Abra o repositório na sua ferramenta de programação com IA.
4. Diga:

```text
INIT PROJECT

<descreva o produto, os usuários, as integrações, as restrições e a stack preferida>
```

O agente deve ler `AGENTS.md` e `.ai/workflows/init-project.md`. É proibido escrever código da aplicação até que os gates humanos exigidos sejam aprovados.

## Adotar em um projeto existente

Diga:

```text
INIT EXISTING PROJECT

Analise este repositório e adote o AI Engineering Protocol.
```

O agente deve inventariar o sistema existente, os limites de segurança, os testes, o CI/CD, as dependências e a dívida técnica antes de mudar o comportamento do produto.

## Trabalho do dia a dia

Você pode descrever o trabalho em linguagem natural. O orquestrador o classifica como `HOTFIX`, `BUGFIX`, `TASK`, `FEATURE` ou `EPIC` e escolhe o workflow correspondente.

Trabalho sensível à segurança não pode usar o caminho rápido normal. Qualquer mudança que envolva autenticação, autorização, isolamento entre tenants, segredos, criptografia, dados sensíveis, leitura/upload de arquivos, acesso a URLs externas, operações privilegiadas, CI/CD, infraestrutura, webhooks, pagamentos ou outros limites de confiança exige também o workflow de mudanças sensíveis à segurança.

## Estrutura do repositório

- `AGENTS.md` — constituição que vale para todo agente de IA.
- `CLAUDE.md` — ponto de entrada do Claude, que importa a constituição compartilhada.
- `.github/copilot-instructions.md` — ponto de entrada do Copilot, que aponta para as mesmas regras.
- `.ai/` — metodologia, papéis, workflows, governança de plugins/ferramentas, políticas e orientações de segurança.
- `.tasks/` — estado de execução, handoffs, checkpoints e artefatos de cada mudança.
- `.memory-bank/` — conhecimento duradouro do projeto, que sobrevive a tarefas e sessões de chat individuais.
- `tools/aip.py` — utilitário do protocolo, sem dependências, para estado das tarefas, registro dos gates humanos e validação no CI.
- `.github/workflows/ai-governance.yml` — verificação automática do estado das tarefas, do escopo de escrita e de padrões de segredos com alta confiança.

## CLI do protocolo

```bash
python tools/aip.py new-task --track FEATURE --title "Importar funcionários"
python tools/aip.py status --task FEAT-001
python tools/aip.py approve --task FEAT-001 --gate definition --by "Bruno"
python tools/aip.py approve --task FEAT-001 --gate plan --by "Bruno"
python tools/aip.py allow-action --task FEAT-001 --plugin GitHub --action create_pr --effect EXTERNAL_WRITE --target repository --purpose "Abrir o PR aprovado"
python tools/aip.py validate --task FEAT-001 --base origin/main
python tools/aip.py checkpoint --task FEAT-001 --agent "Codex" --current-unit "Tarefa 3" --next-action "Continuar os testes"
python tools/aip.py handoff --task FEAT-001 --agent "Codex" --next-action "Continuar a implementação"
python tools/aip.py resume --task FEAT-001
```

Agentes de IA são proibidos de executar `approve` em nome de um humano. O comando existe para registrar uma decisão humana, não para fabricar uma.

## Base de segurança

O template usa o OWASP ASVS 5.0.0 como referência de verificação para a segurança de aplicações web, com requisitos específicos do projeto escolhidos na inicialização. Também exige modelagem de ameaças e invariantes de segurança explícitos em mudanças sensíveis. Ferramentas automatizadas são tratadas como evidência, não como prova de segurança.

## O que o template não escolhe, de propósito

O template não impõe .NET, Node, Python, React, PostgreSQL, SQL Server, Docker, Kubernetes nem qualquer outra stack. Durante o `INIT PROJECT`, a arquitetura é escolhida e, após a aprovação humana, são gerados o CI, o SAST, a análise de dependências e os comandos de teste específicos da stack.

## Plugins e ferramentas externas

Plugins e skills são especialistas dentro do protocolo, não orquestradores concorrentes. Recursos somente leitura podem apoiar qualquer fase relevante. Escritas externas, mudanças em produção e ações destrutivas devem ser declaradas no plano aprovado; a lista de ações permitidas é congelada no Plan Gate. A execução em produção ou destrutiva exige ainda o Production Gate.

O que um plugin afirma é evidência, não autoridade. Registre as evidências relevantes com `python tools/aip.py record-evidence ...` e verifique-as de forma independente.

## Trocar de modelo de IA

O projeto é independente de modelo por decisão de design. Se um agente ficar sem tokens, abra o mesmo repositório/branch em outro e use `RESUME`. Os gates humanos, a arquitetura aprovada, o escopo de escrita e as permissões de ações externas permanecem iguais. O novo agente reconstrói o contexto a partir de `state.json`, `session-handoff.md`, checkpoints, artefatos aprovados e evidências atuais do Git, em vez de depender do chat anterior.
