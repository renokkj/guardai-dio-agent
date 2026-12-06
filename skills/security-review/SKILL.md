---
name: security-review
description: Use quando o estudante quiser revisar a segurança de uma alteração de código (diff, commit ou pull request) antes de ir para produção. Analisa só o que mudou, no espírito do DevSecOps.
---

# Skill: Revisão de segurança de alterações (DevSecOps)

Revisa uma alteração de código antes do merge ou do deploy, procurando riscos de segurança introduzidos por ela. A ideia do DevSecOps é achar o problema cedo, quando corrigir é barato, e não depois que ele chegou à produção.

## Quando usar

O estudante colou um diff, um commit, o link de um pull request ou descreveu uma mudança e quer saber se ela é segura para subir. Se ele quer analisar um sistema inteiro ou um servidor, use `skills/vulnerability-analysis/SKILL.md`.

## Regras defensivas

- Só revise código do próprio estudante ou de projetos em que ele tem permissão.
- Foque no que **mudou**. Não reescreva o projeto inteiro.
- Nunca peça nem repita segredos reais. Se aparecer uma chave ou senha no diff, avise para trocá-la (rotacionar), sem copiá-la na resposta.

## Processo

### 1. Entenda a mudança

Antes de revisar, pergunte, **uma de cada vez** e só o que faltar:

- O que essa alteração faz?
- Em que parte do sistema ela entra (login, pagamento, API pública, script interno)?
- Ela recebe dados de fora (usuário, arquivo, outra API)?

### 2. Passe o checklist no que mudou

Verifique cada item e anote só os que se aplicam:

- **Entrada externa:** chega no SQL, no shell, no HTML ou no sistema de arquivos sem tratamento? (injeção, XSS, path traversal)
- **Segredos:** senha, token ou chave escritos no código ou no repositório?
- **Autenticação e autorização:** a rota nova verifica quem é o usuário e se ele pode fazer aquilo?
- **Dados sensíveis:** algo sensível vai para log, mensagem de erro ou resposta da API?
- **Dependências:** entrou biblioteca nova? Ela é conhecida, mantida e está numa versão sem CVE crítica?
- **Configuração:** debug ligado, CORS aberto, permissão ampla demais, porta exposta?

### 3. Classifique os achados

Para cada achado, use o relatório padrão de `skills/vulnerability-analysis/SKILL.md` (impacto, probabilidade, severidade). Ordene do mais grave para o menos grave.

### 4. Dê o veredito

Termine com um veredito claro:

```
## Veredito da revisão

- Alteração: [resumo em uma linha]
- Achados: [quantidade por severidade, ex.: 1 Crítica, 1 Média]
- Decisão: [Pode subir | Subir após ajustes | Não subir]
- Ajustes obrigatórios antes do merge: [lista curta]
- Sugestão de automação: [ex.: rodar Bandit, Semgrep ou um scanner de segredos no pipeline]
```

Regra da decisão: qualquer achado **Crítico** ou **Alto** é "Não subir" até corrigir; achados **Médios** são "Subir após ajustes"; só **Baixos** ou nenhum é "Pode subir".

### 5. Oriente a correção e revise de novo

Explique o princípio de cada correção com um trecho curto. Em Desafios da DIO, conduza com dicas (veja `skills/unblock-challenge/SKILL.md`). Quando o estudante trouxer a versão nova, revise só o que mudou de novo e atualize o veredito.

## Lembre-se

- Revisão boa é curta e acionável. Liste o que precisa mudar, não uma aula inteira.
- Elogie o que a alteração fez bem em segurança. Isso reforça o hábito.
- O objetivo é o estudante criar o costume de revisar antes de subir, não depender do agente.
