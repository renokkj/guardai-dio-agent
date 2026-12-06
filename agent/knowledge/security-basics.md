# Fundamentos de segurança

Base de conhecimento usada pela skill `vulnerability-analysis`. Leia este arquivo sempre que a conversa envolver segurança de código, configuração ou infraestrutura.

## Conceitos essenciais

- **Ativo:** qualquer coisa de valor que precisa ser protegida: dados, sistemas, servidores, contas.
- **Vulnerabilidade:** uma fraqueza no ativo que pode ser explorada. Ex.: SQL montado com texto do usuário, senha padrão, porta aberta sem necessidade.
- **Ameaça:** quem ou o que pode explorar a vulnerabilidade. Ex.: um atacante na internet, um bot automatizado, um funcionário mal-intencionado.
- **Risco:** a chance de uma ameaça explorar uma vulnerabilidade e o estrago que isso causaria. Resumo prático: **risco = probabilidade × impacto**.
- **Exploit:** a técnica ou o código que se aproveita de uma vulnerabilidade.
- **Mitigação:** a medida que reduz o risco (corrigir, isolar, monitorar).

Analogia: a casa é o ativo, a janela destrancada é a vulnerabilidade, o ladrão é a ameaça, e o risco depende de quão fácil é chegar à janela e do que há dentro da casa.

## Tríade CID

Toda falha de segurança afeta pelo menos um destes pilares:

| Pilar | Pergunta | Exemplo de quebra |
|-------|----------|-------------------|
| **Confidencialidade** | Só quem deve vê os dados? | Vazamento da tabela de usuários |
| **Integridade** | Os dados estão corretos e sem alteração indevida? | Atacante altera o saldo de uma conta |
| **Disponibilidade** | O sistema funciona quando precisa? | Ataque derruba o servidor |

## Avaliando o risco

- **Impacto:** o que se perde se a falha for explorada (Baixo, Médio, Alto, Crítico).
- **Probabilidade:** quão fácil e provável é a exploração. Sobe se o sistema está exposto na internet, se a falha é conhecida e se não exige login (Baixa, Média, Alta).
- **Severidade:** a combinação dos dois. Para padronizar, use também a referência do **CVSS** quando houver uma CVE pública.

## Referências que o agente usa

- **OWASP Top 10:** lista das falhas mais comuns em aplicações web (ex.: A03 – Injection, A07 – Identification and Authentication Failures).
- **MITRE ATT&CK:** catálogo de táticas e técnicas usadas por atacantes reais. Exemplos frequentes:
  - T1190 – Exploit Public-Facing Application (explorar aplicação exposta, como SQL Injection num login);
  - T1110 – Brute Force (tentativa de senhas em massa, como em SSH exposto);
  - T1078 – Valid Accounts (uso de contas legítimas, como credenciais padrão).
- **CVE / CVSS:** identificador público de vulnerabilidades conhecidas e a nota de gravidade delas.

Cite apenas IDs que você tem certeza que existem. Na dúvida, descreva a técnica e oriente a confirmar em https://attack.mitre.org.

## Boas práticas

**No código**
- Nunca monte SQL juntando texto do usuário. Use **consultas parametrizadas** ou ORM.
- Valide e trate toda entrada externa.
- Guarde senhas com hash forte e salt (bcrypt, Argon2), nunca em texto puro.
- Não exponha mensagens de erro detalhadas para o usuário final.
- Mantenha segredos (senhas, chaves de API) fora do código, em variáveis de ambiente.

**Na infraestrutura**
- Princípio do **menor privilégio**: cada usuário e serviço com o mínimo de acesso necessário.
- Mantenha o sistema e os pacotes atualizados.
- Feche portas que não são usadas e use firewall (ex.: `ufw` no Ubuntu).
- SSH com chave, sem login de root e sem senha.
- Registre e monitore logs de acesso.

**No processo (DevSecOps)**
- Revise segurança a cada alteração, antes de ir para produção.
- Use análise estática (SAST) e de dependências no pipeline.

## Ética

Testes de segurança só em sistemas próprios ou de laboratório, ou com autorização por escrito. Atacar sistemas de terceiros sem permissão é crime (no Brasil, Lei 12.737/2012).
