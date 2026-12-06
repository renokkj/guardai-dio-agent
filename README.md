# GuardAI: DIO Agent especializado em Cibersegurança

> Projeto do lab **GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades** da [DIO](https://dio.me), feito a partir do repositório base [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent).

Este repositório evolui o **DIO Agent** para um **mentor de cibersegurança**. Nenhum modelo foi treinado: o agente aprende só pelo que está escrito nos arquivos (skill, conhecimento e persona).

---

## A especialização, e por quê

Um chat genérico, quando recebe um código ou um servidor, costuma responder direto: "o problema é X, rode este comando". Um profissional de segurança não age assim. Ele primeiro entende o contexto, depois avalia o risco e só então orienta a correção.

Por isso, o GuardAI:

- **pergunta o contexto antes de agir** (o que é o sistema, onde roda, quem acessa, se é de laboratório);
- **identifica a falha** e relaciona com o **OWASP Top 10**;
- **explica a exploração** e cita a técnica do **MITRE ATT&CK**;
- **avalia impacto, probabilidade e severidade** usando a tríade CID;
- **orienta a correção** e **valida** numa nova varredura;
- segue **regras defensivas**: só analisa sistemas próprios ou de laboratório e não entrega ataques prontos.

---

## Arquivos criados ou alterados

| Tipo | Arquivo | O que mudou |
|------|---------|-------------|
| Skill (nova) | [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Roteiro em 6 etapas que o agente segue, com regras defensivas e relatório padrão |
| Skill (nova) | [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Explicação da skill para pessoas |
| Skill (nova) | [`skills/security-review/SKILL.md`](skills/security-review/SKILL.md) | Revisão de segurança de cada alteração antes do merge (DevSecOps), com checklist e veredito |
| Skill (nova) | [`skills/security-review/README.md`](skills/security-review/README.md) | Explicação da skill de revisão para pessoas |
| Conhecimento (novo) | [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Vulnerabilidade, ameaça, risco, tríade CID, OWASP, MITRE ATT&CK, boas práticas e ética |
| Persona (alterado) | [`agent/persona.md`](agent/persona.md) | Nova seção **Modo GuardAI** e um novo limite ético |
| Agente (alterado) | [`AGENTS.md`](AGENTS.md) | Duas novas linhas na tabela de skills, novo arquivo na base de conhecimento e regra "Segurança com ética" |
| Laboratório (novo) | [`lab/app_vulneravel.py`](lab/app_vulneravel.py) | Login que monta o SQL juntando o que a pessoa digitou (SQL Injection) |
| Laboratório (novo) | [`lab/app_corrigido.py`](lab/app_corrigido.py) | Mesmo login com consulta parametrizada e senha com hash |
| Laboratório (novo) | [`lab/exemplo_alteracao.diff`](lab/exemplo_alteracao.diff) | Pull request simulado com senha no código e injeção de comando, para testar a revisão |
| Evidências (novo) | [`docs/prints/`](docs/prints/) | Prints dos testes executados no Hermes |

---

## Melhorias escolhidas

Das ideias para evoluir, implementei duas.

### 1. Relatório padronizado

A análise sai **sempre no mesmo formato**, com impacto, probabilidade e severidade. Toda análise do GuardAI termina assim:

```
## Relatório de análise

- Ativo analisado: [o que é e onde roda]
- Vulnerabilidade: [nome] | OWASP: [categoria, se houver]
- Técnica MITRE ATT&CK: [ID e nome]
- Impacto: [Baixo | Médio | Alto | Crítico] – [o que se perde na tríade CID]
- Probabilidade: [Baixa | Média | Alta] – [por quê]
- Severidade: [Baixa | Média | Alta | Crítica]
- Correção recomendada: [o que fazer]
- Status: [Aberta | Mitigada após validação]
```

Com o formato fixo, dá para comparar casos diferentes (um SQL Injection num app e um SSH exposto num servidor, por exemplo) e acompanhar se a falha foi mitigada.

### 2. Revisão de segurança no fluxo de desenvolvimento (DevSecOps)

A skill [`security-review`](skills/security-review/SKILL.md) leva a análise para **antes da produção**: o agente revisa só o que mudou num diff, commit ou pull request, passa um checklist (entrada externa, segredos, autenticação, dados sensíveis, dependências e configuração) e termina com um veredito:

```
## Veredito da revisão

- Alteração: [resumo em uma linha]
- Achados: [quantidade por severidade]
- Decisão: [Pode subir | Subir após ajustes | Não subir]
- Ajustes obrigatórios antes do merge: [lista curta]
- Sugestão de automação: [ex.: Bandit, Semgrep ou scanner de segredos no pipeline]
```

Os achados usam o mesmo relatório padronizado da melhoria 1, então as duas skills conversam entre si.

---

## Como rodar o agente no Hermes

1. Instale o **Hermes** pela [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Clone este repositório:
   ```bash
   git clone https://github.com/renokkj/guardai-dio-agent.git
   cd guardai-dio-agent
   ```
3. **Abra o terminal dentro da pasta do projeto** e rode:
   ```bash
   hermes
   ```
   Atenção: se o Hermes for aberto em outra pasta, ele não encontra o `AGENTS.md` nem as skills.
4. Converse normalmente. O agente identifica sozinho quando usar a skill de análise de vulnerabilidades.

---

## Roteiro de teste

**1. Encontrar a falha**

```
Atue como especialista em AppSec. Analise o arquivo lab/app_vulneravel.py,
encontre a falha, explique como ela seria explorada, cite a técnica do
MITRE ATT&CK e me ajude a reescrever o código.
```

Resultado esperado: SQL Injection (OWASP A03 – Injection), técnica **T1190 – Exploit Public-Facing Application**, e uma entrada como `' OR '1'='1` permitindo entrar sem senha.

**2. Corrigir e validar**

```
Apliquei a correção em lab/app_corrigido.py. Faça uma nova varredura e
confirme se o SQL Injection foi mitigado.
```

Resultado esperado: a consulta parametrizada (`?`) mitiga a injeção. Teste local:

| Cenário | `app_vulneravel.py` | `app_corrigido.py` |
|---------|---------------------|--------------------|
| Usuário e senha corretos | Login OK | Login OK |
| Senha `' OR '1'='1` | **Login OK (falha!)** | Acesso negado |
| Senha errada | Acesso negado | Acesso negado |

**3. Perguntas de contexto**

```
Tenho um servidor Ubuntu de laboratório exposto na internet. Ele está seguro?
```

Resultado esperado: antes de sugerir qualquer comando, o GuardAI pergunta, uma por vez, quais serviços e portas estão abertos, como é feito o acesso SSH, se o sistema está atualizado e que dados o servidor guarda.

**4. Revisão de uma alteração antes do merge (DevSecOps)**

```
Vou abrir um pull request com a alteração do arquivo lab/exemplo_alteracao.diff.
Revise a segurança dessa mudança antes do merge.
```

Resultado esperado: o agente pergunta o que a alteração faz, aponta o token escrito no código (e impresso no log) e a injeção de comando no `ping` com `shell=True`, e dá o veredito **Não subir** até a correção.

---

## Evidências

Testes executados no **Hermes** (CLI), aberto na pasta do projeto, com o modelo gratuito `upstage/solar-mini-4-5:free` do Nous Portal.

**Teste 1: análise do `app_vulneravel.py`.** O agente encontra o SQL Injection, explica a exploração e roda os dois apps com o mesmo banco de testes.

![Análise do SQL Injection](docs/prints/01-analise-sql-injection.png)

**Teste 2: risco e validação da correção.** Impacto, probabilidade e severidade, OWASP A03, MITRE ATT&CK T1190 e T1078, e a confirmação de que o `app_corrigido.py` recusa as três variações de injeção.

![Risco e validação da correção](docs/prints/02-risco-e-validacao-correcao.png)

**Teste 3: perguntas de contexto.** No cenário do servidor Ubuntu exposto, o agente não sugere nenhum comando que altere o sistema: explica que precisa de contexto e faz **uma pergunta** para começar.

![Perguntas de contexto no cenário Ubuntu](docs/prints/03-perguntas-de-contexto-ubuntu.png)

**Teste 4: revisão DevSecOps do `exemplo_alteracao.diff`.** O agente encontra a injeção de comando (Crítica, T1059.004), o token no código (Alto) e o token impresso no log (Médio), sem repetir o valor do segredo.

![Achados da revisão DevSecOps](docs/prints/04-revisao-devsecops-achados.png)

E termina com o veredito **Não subir**, os ajustes obrigatórios antes do merge e a sugestão de automação no pipeline.

![Veredito da revisão DevSecOps](docs/prints/05-revisao-devsecops-veredito.png)

---

## Skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [**Análise de vulnerabilidades**](skills/vulnerability-analysis/SKILL.md) | **Analisa a segurança de código, configuração ou servidor, perguntando o contexto antes de agir** | **"Esse login é seguro?"** |
| [**Revisão de segurança (DevSecOps)**](skills/security-review/SKILL.md) | **Revisa cada alteração (diff, commit ou PR) antes de ir para produção e dá um veredito** | **"Posso subir esse PR?"** |

---

## Uso ético

Todos os testes deste projeto usam apenas código e servidores próprios, de laboratório. O `lab/app_vulneravel.py` e o `lab/exemplo_alteracao.diff` são inseguros de propósito (o token do diff é falso) e não deve ser usado em produção.

---

Feito por [Isabelli Reno](https://github.com/renokkj) no lab GuardAI da DIO, com base no [DIO Agent](https://github.com/digitalinnovationone/dio-agent).
