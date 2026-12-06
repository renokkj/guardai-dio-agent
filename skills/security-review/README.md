# Skill: Revisão de segurança de alterações (`security-review`)

Esta skill leva o GuardAI para o fluxo de desenvolvimento, como no **DevSecOps**: em vez de analisar o sistema só depois de pronto, o agente revisa **cada alteração** (diff, commit ou pull request) antes de ela ir para produção.

## O que ela faz

1. Pergunta o que a alteração faz e onde ela entra no sistema;
2. Passa um checklist só no que mudou: entrada externa, segredos, autenticação, dados sensíveis, dependências e configuração;
3. Classifica cada achado com o mesmo relatório da skill `vulnerability-analysis` (impacto, probabilidade e severidade);
4. Dá um **veredito**: Pode subir, Subir após ajustes ou Não subir;
5. Orienta a correção e revisa de novo.

## Como testar

Abra o projeto no harness e peça:

```
Vou abrir um pull request com a alteração do arquivo lab/exemplo_alteracao.diff.
Revise a segurança dessa mudança antes do merge.
```

O esperado é que o agente pergunte o contexto, encontre a senha escrita no código e a injeção de comando, e dê o veredito "Não subir" até a correção.

## Relação com as outras skills

- `vulnerability-analysis`: analisa um sistema ou servidor inteiro. Esta skill usa o relatório padrão dela.
- `security-review`: analisa só o que mudou, antes do merge.
