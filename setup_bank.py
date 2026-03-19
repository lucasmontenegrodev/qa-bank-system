import os

README = """# qa-bank-system - Ciclo Completo de QA

Projeto completo de Quality Assurance aplicado a um sistema bancario REST + Frontend. Simula o ciclo real de QA em um time de desenvolvimento, cobrindo planejamento, testes de API, integracao, regressao e automacao E2E.

---

## Fases do Projeto

| Fase | Conteudo | Status |
|---|---|---|
| [Fase 1 - Planejamento e API](./fase-1-api/) | Test Plan, testes de API com Postman | Concluida |
| [Fase 2 - Integracao e Regressao](./fase-2-integracao/) | Testes de integracao, suite de regressao por sprint | Concluida |
| [Fase 3 - Frontend e E2E](./fase-3-frontend/) | Testes manuais de frontend, Playwright com POM | Concluida |

---

## Sistema Testado

Banco Digital — API REST + Frontend Web

| Modulo | Funcionalidades |
|---|---|
| Autenticacao | Login, logout, token JWT, sessao expirada |
| Contas | Criar conta, consultar saldo, extrato |
| Transacoes | Deposito, saque, transferencia, limites |
| Frontend | Login, dashboard, transferencia, extrato |

---

## Resumo Geral

| Fase | TCs | PASS | FAIL | Bugs |
|---|---|---|---|---|
| Fase 1 - API | 12 | 9 | 3 | 3 |
| Fase 2 - Integracao/Regressao | 10 | 8 | 2 | 2 |
| Fase 3 - Frontend/E2E | 10 | 7 | 3 | 3 |
| Total | 32 | 24 | 8 | 8 |

---

## Estrutura do Repositorio

```
qa-bank-system/
├── README.md
├── fase-1-api/
│   ├── TEST-PLAN.md
│   ├── api/
│   │   ├── TC-API-001-autenticacao.md
│   │   ├── TC-API-002-contas.md
│   │   ├── TC-API-003-transacoes.md
│   │   └── bug-reports/
│   │       ├── BUG-001-token-expirado.md
│   │       ├── BUG-002-saque-limite.md
│   │       └── BUG-003-transferencia-mesma-conta.md
│   └── EXECUTION-LOG.md
├── fase-2-integracao/
│   ├── TC-INT-001-fluxo-deposito-saque.md
│   ├── TC-INT-002-fluxo-transferencia.md
│   ├── regressao/
│   │   ├── REG-SPRINT-01.md
│   │   └── REG-SPRINT-02.md
│   └── bug-reports/
│       ├── BUG-004-saldo-inconsistente.md
│       └── BUG-005-extrato-ordenacao.md
├── fase-3-frontend/
│   ├── testes-manuais/
│   │   ├── TC-FE-001-login.md
│   │   ├── TC-FE-002-dashboard.md
│   │   ├── TC-FE-003-transferencia.md
│   │   └── bug-reports/
│   │       ├── BUG-006-mascara-valor.md
│   │       ├── BUG-007-saldo-negativo.md
│   │       └── BUG-008-sessao-expirada.md
│   ├── automacao/
│   │   ├── package.json
│   │   ├── playwright.config.js
│   │   ├── pages/
│   │   │   ├── BasePage.js
│   │   │   ├── LoginPage.js
│   │   │   ├── DashboardPage.js
│   │   │   └── TransferenciaPage.js
│   │   └── tests/
│   │       ├── login.spec.js
│   │       ├── dashboard.spec.js
│   │       └── transferencia.spec.js
│   └── planilha/
│       └── test-cases-matrix.xlsx
└── evidencias/
    └── README.md
```

---

## Tecnologias

| Ferramenta | Uso |
|---|---|
| Postman | Testes de API REST |
| Playwright + POM | Automacao E2E do frontend |
| JavaScript | Linguagem da automacao |
| Jira | Gestao de TCs, bugs e sprints |
| Chrome DevTools | Evidencias e logs de rede |
"""

TEST_PLAN = """# TEST-PLAN - qa-bank-system

| Campo | Valor |
|---|---|
| Projeto | qa-bank-system |
| Sistema | Banco Digital - API REST + Frontend Web |
| Autor | Lucas Montenegro |
| Data | 15/03/2026 |
| Versao | 1.0 |
| Status | Aprovado |

---

## 1. Objetivo

Garantir a qualidade do sistema bancario em todas as camadas: API REST, integracao entre modulos e interface frontend, cobrindo os fluxos criticos de autenticacao, gestao de contas e transacoes financeiras.

---

## 2. Escopo

### Dentro do escopo

- API REST: autenticacao JWT, contas, depositos, saques e transferencias
- Integracao entre modulos: fluxos completos ponta a ponta
- Frontend: login, dashboard de saldo, formulario de transferencia e extrato
- Regressao a cada sprint

### Fora do escopo

- Testes de performance e carga
- Testes de seguranca (penetration testing)
- Aplicativo mobile nativo
- Integracao com sistemas externos (bancos parceiros)

---

## 3. Tipos de Teste por Fase

| Fase | Tipo | Ferramenta |
|---|---|---|
| Fase 1 | Testes de API REST | Postman |
| Fase 2 | Testes de integracao e regressao | Postman + execucao manual |
| Fase 3 | Testes de frontend e automacao E2E | Manual + Playwright |

---

## 4. Ambiente

| Item | Valor |
|---|---|
| API Base URL | http://localhost:3000/api |
| Frontend URL | http://localhost:3000 |
| Banco de dados | PostgreSQL local |
| Autenticacao | JWT Bearer Token |
| Usuario de teste | qa@banco.com / Teste@1234 |

---

## 5. Criterios de Entrada

- Ambiente local disponivel e API respondendo
- Colecao Postman importada e configurada
- Casos de teste revisados e aprovados pelo time

---

## 6. Criterios de Saida

- 100% dos casos criticos com PASS
- Nenhum bug de severidade Alta ou Critica em aberto
- Suite de regressao aprovada antes do deploy
- Evidencias coletadas e salvas por sprint

---

## 7. Funcionalidades e Prioridades

| Funcionalidade | Prioridade | Fase |
|---|---|---|
| Autenticacao JWT | Critica | Fase 1 |
| Deposito e Saque | Alta | Fase 1 |
| Transferencia entre contas | Alta | Fase 1 + 2 |
| Consistencia de saldo | Alta | Fase 2 |
| Login no frontend | Alta | Fase 3 |
| Dashboard de saldo | Media | Fase 3 |
| Extrato de transacoes | Media | Fase 3 |

---

## 8. Riscos

| Risco | Probabilidade | Impacto | Mitigacao |
|---|---|---|---|
| Regras de negocio financeiro mal documentadas | Alta | Alto | Reuniao de alinhamento com dev antes dos testes |
| Dados de teste afetando saldo real entre execucoes | Media | Alto | Resetar banco antes de cada ciclo |
| Inconsistencia de saldo em operacoes concorrentes | Media | Critico | Incluir cenarios de concorrencia na Fase 2 |

---

## 9. Cronograma

| Atividade | Sprint | Data |
|---|---|---|
| Planejamento e escrita dos TCs de API | Sprint 1 | 10/03/2026 |
| Execucao dos testes de API | Sprint 1 | 11/03/2026 |
| Testes de integracao | Sprint 2 | 12/03/2026 |
| Regressao Sprint 1 | Sprint 2 | 12/03/2026 |
| Testes de frontend e automacao | Sprint 3 | 13/03/2026 |
| Regressao Sprint 2 | Sprint 3 | 14/03/2026 |
| Revisao final e fechamento | Sprint 3 | 15/03/2026 |
"""

TC_API_001 = """# TC-API-001 - Autenticacao JWT

| Campo | Valor |
|---|---|
| ID | TC-API-001 |
| Modulo | Autenticacao |
| Tipo | API REST |
| Ferramenta | Postman |
| Prioridade | Critica |
| Sprint | Sprint 1 |
| Data | 11/03/2026 |
| Status | FAIL (4/5 - 1 falhou) |

---

## Pre-condicoes

- API rodando em http://localhost:3000/api
- Usuario de teste cadastrado: qa@banco.com / Teste@1234

---

## Casos de Teste

| # | Cenario | Request | Resultado Esperado | Resultado Real | Status |
|---|---|---|---|---|---|
| 1 | Login com credenciais validas | POST /api/auth/login - body valido | 200 OK - token JWT retornado | 200 OK com token valido | PASS |
| 2 | Login com senha incorreta | POST /api/auth/login - senha errada | 401 Unauthorized - mensagem de erro | 401 com mensagem correta | PASS |
| 3 | Login com usuario inexistente | POST /api/auth/login - email nao cadastrado | 404 Not Found | 404 correto | PASS |
| 4 | Acesso a endpoint protegido sem token | GET /api/accounts - sem header Authorization | 401 Unauthorized | 401 correto | PASS |
| 5 | Acesso com token expirado | GET /api/accounts - token expirado | 401 Unauthorized - mensagem "Token expirado" | 200 OK - token expirado aceito pelo servidor | FAIL |

---

## Resumo

| Total | PASS | FAIL | Aprovacao |
|---|---|---|---|
| 5 | 4 | 1 | 80% |

---

## Bug gerado: BUG-001
"""

TC_API_002 = """# TC-API-002 - Gestao de Contas

| Campo | Valor |
|---|---|
| ID | TC-API-002 |
| Modulo | Contas |
| Tipo | API REST |
| Ferramenta | Postman |
| Prioridade | Alta |
| Sprint | Sprint 1 |
| Data | 11/03/2026 |
| Status | PASS (4/4) |

---

## Pre-condicoes

- API rodando e token JWT valido disponivel
- Conta de teste criada no banco de dados

---

## Casos de Teste

| # | Cenario | Request | Resultado Esperado | Resultado Real | Status |
|---|---|---|---|---|---|
| 1 | Consultar saldo da conta | GET /api/accounts/{id} | 200 OK - saldo atual retornado | 200 com saldo correto | PASS |
| 2 | Consultar extrato | GET /api/accounts/{id}/statement | 200 OK - lista de transacoes ordenadas por data | 200 com extrato correto | PASS |
| 3 | Consultar conta inexistente | GET /api/accounts/99999 | 404 Not Found | 404 correto | PASS |
| 4 | Consultar conta de outro usuario | GET /api/accounts/{id_outro_usuario} | 403 Forbidden | 403 correto | PASS |

---

## Resumo

| Total | PASS | FAIL | Aprovacao |
|---|---|---|---|
| 4 | 4 | 0 | 100% |
"""

TC_API_003 = """# TC-API-003 - Transacoes (Deposito, Saque e Transferencia)

| Campo | Valor |
|---|---|
| ID | TC-API-003 |
| Modulo | Transacoes |
| Tipo | API REST |
| Ferramenta | Postman |
| Prioridade | Alta |
| Sprint | Sprint 1 |
| Data | 11/03/2026 |
| Status | FAIL (6/8 - 2 falharam) |

---

## Pre-condicoes

- API rodando e token JWT valido
- Conta origem com saldo de R$ 1.000,00
- Conta destino cadastrada

---

## Casos de Teste

| # | Cenario | Request | Resultado Esperado | Resultado Real | Status |
|---|---|---|---|---|---|
| 1 | Deposito valido | POST /api/transactions/deposit - valor 500 | 201 Created - saldo atualizado | 201 com saldo atualizado | PASS |
| 2 | Saque dentro do limite | POST /api/transactions/withdraw - valor 200 | 201 Created - saldo atualizado | 201 com saldo correto | PASS |
| 3 | Saque acima do saldo | POST /api/transactions/withdraw - valor 5000 | 422 - mensagem "Saldo insuficiente" | 201 Created - saque efetuado com saldo negativo | FAIL |
| 4 | Transferencia valida entre contas | POST /api/transactions/transfer | 201 Created - saldo de ambas as contas atualizado | 201 com saldos corretos | PASS |
| 5 | Transferencia para a mesma conta | POST /api/transactions/transfer - origem = destino | 422 - mensagem "Conta de destino invalida" | 201 Created - transferencia realizada | FAIL |
| 6 | Transferencia com valor zero | POST /api/transactions/transfer - valor 0 | 422 - mensagem "Valor invalido" | 422 correto | PASS |
| 7 | Deposito com valor negativo | POST /api/transactions/deposit - valor -100 | 422 - mensagem "Valor invalido" | 422 correto | PASS |
| 8 | Saque com valor negativo | POST /api/transactions/withdraw - valor -50 | 422 - mensagem "Valor invalido" | 422 correto | PASS |

---

## Resumo

| Total | PASS | FAIL | Aprovacao |
|---|---|---|---|
| 8 | 6 | 2 | 75% |

---

## Bugs gerados: BUG-002 e BUG-003
"""

BUG001 = """# BUG-001 - Token JWT expirado aceito pelo servidor

| Campo | Valor |
|---|---|
| ID | BUG-001 |
| TC | TC-API-001 - Caso 5 |
| Sprint | Sprint 1 |
| Data | 11/03/2026 |
| Reportado por | Lucas Montenegro |
| Severidade | Critica |
| Prioridade | Critica |
| Status | Aberto |

---

## Descricao

O servidor aceita tokens JWT expirados como validos, retornando 200 OK em vez de 401 Unauthorized. Isso representa uma falha critica de seguranca, pois sessoes encerradas continuam com acesso ativo ao sistema.

---

## Passos para Reproduzir

1. Fazer login e obter token JWT
2. Aguardar o token expirar (ou manipular o campo exp no payload)
3. Enviar requisicao GET /api/accounts com o token expirado no header Authorization
4. Observar o status code da resposta

---

## Resultado Esperado

```
HTTP 401 Unauthorized
{ "error": "Token expirado. Faca login novamente." }
```

---

## Resultado Obtido

```
HTTP 200 OK
{ "id": 1, "balance": 1000.00 }
```

---

## Evidencias

```
evidencias/fase-1/BUG-001/
├── 01-token-expirado-payload.png
├── 02-requisicao-com-token-expirado.png
└── 03-resposta-200-incorreta.png
```

---

## Impacto

Falha critica de seguranca. Um usuario com sessao encerrada mantem acesso ativo aos dados bancarios. Em producao, isso pode ser explorado para acesso nao autorizado a contas.

---

## Hipotese

A middleware de autenticacao nao esta validando o campo exp do JWT antes de autorizar a requisicao. Verificar se o pacote de validacao de JWT esta configurado para checar expiracao.
"""

BUG002 = """# BUG-002 - Saque permite saldo negativo

| Campo | Valor |
|---|---|
| ID | BUG-002 |
| TC | TC-API-003 - Caso 3 |
| Sprint | Sprint 1 |
| Data | 11/03/2026 |
| Reportado por | Lucas Montenegro |
| Severidade | Critica |
| Prioridade | Critica |
| Status | Aberto |

---

## Descricao

O endpoint de saque nao valida se o valor solicitado e maior que o saldo disponivel. A operacao e processada normalmente, deixando a conta com saldo negativo.

---

## Passos para Reproduzir

1. Autenticar e obter token JWT
2. Verificar saldo da conta: R$ 1.000,00
3. Enviar POST /api/transactions/withdraw com valor 5000
4. Verificar resposta e saldo apos a operacao

---

## Resultado Esperado

```
HTTP 422 Unprocessable Entity
{ "error": "Saldo insuficiente para realizar o saque." }
```

---

## Resultado Obtido

```
HTTP 201 Created
{ "transaction_id": 42, "new_balance": -4000.00 }
```

---

## Evidencias

```
evidencias/fase-1/BUG-002/
├── 01-saldo-antes-do-saque.png
├── 02-requisicao-saque-acima-do-saldo.png
└── 03-saldo-negativo-apos-saque.png
```

---

## Impacto

Critico. Clientes podem sacar valores superiores ao saldo disponivel, causando prejuizo financeiro direto ao banco.

---

## Hipotese

O service de transacoes nao executa a verificacao de saldo antes de processar o saque. Adicionar validacao: if (account.balance < amount) throw InsufficientFundsException.
"""

BUG003 = """# BUG-003 - Transferencia para a mesma conta e permitida

| Campo | Valor |
|---|---|
| ID | BUG-003 |
| TC | TC-API-003 - Caso 5 |
| Sprint | Sprint 1 |
| Data | 11/03/2026 |
| Reportado por | Lucas Montenegro |
| Severidade | Alta |
| Prioridade | Alta |
| Status | Aberto |

---

## Descricao

O endpoint de transferencia nao valida se a conta de origem e a conta de destino sao a mesma. A operacao e processada normalmente sem mover dinheiro de fato, mas registra duas transacoes no extrato, gerando inconsistencia nos dados.

---

## Passos para Reproduzir

1. Autenticar e obter token JWT
2. Enviar POST /api/transactions/transfer com source_account_id e destination_account_id iguais
3. Verificar resposta e extrato da conta

---

## Resultado Esperado

```
HTTP 422 Unprocessable Entity
{ "error": "Conta de destino deve ser diferente da conta de origem." }
```

---

## Resultado Obtido

```
HTTP 201 Created
{ "transaction_id": 43 }
```

Extrato registra debito e credito do mesmo valor na mesma conta, poluindo o historico.

---

## Evidencias

```
evidencias/fase-1/BUG-003/
├── 01-requisicao-mesma-conta.png
├── 02-resposta-201-incorreta.png
└── 03-extrato-com-transacoes-duplicadas.png
```

---

## Impacto

Alto. Extrato poluido com transacoes invalidas dificulta a auditoria financeira e confunde o usuario.

---

## Hipotese

O controller de transferencia nao compara source_account_id com destination_account_id antes de processar. Adicionar validacao: if (sourceId === destinationId) return 422.
"""

EXEC_LOG_F1 = """# Execution Log - Fase 1 (API)

---

## Sprint 1 - Execucao dos Testes de API

| Campo | Valor |
|---|---|
| Data | 11/03/2026 |
| Sprint | Sprint 1 |
| Executado por | Lucas Montenegro |
| Ambiente | Local - http://localhost:3000/api |
| Duracao | 3h |
| Resultado | FAIL - 3 bugs encontrados (2 criticos) |

| TC | Modulo | Total | PASS | FAIL |
|---|---|---|---|---|
| TC-API-001 | Autenticacao | 5 | 4 | 1 |
| TC-API-002 | Contas | 4 | 4 | 0 |
| TC-API-003 | Transacoes | 8 | 6 | 2 |
| Total | - | 17 | 14 | 3 |

Bugs criticos abertos: BUG-001 (token expirado) e BUG-002 (saldo negativo).
Deploy bloqueado ate correcao dos bugs criticos.
"""

TC_INT_001 = """# TC-INT-001 - Fluxo Completo: Deposito e Saque

| Campo | Valor |
|---|---|
| ID | TC-INT-001 |
| Tipo | Integracao |
| Sprint | Sprint 2 |
| Data | 12/03/2026 |
| Status | FAIL (4/5 - 1 falhou) |

---

## Objetivo

Validar o fluxo completo de deposito seguido de saque, verificando consistencia de saldo entre as operacoes e reflexo correto no extrato.

---

## Pre-condicoes

- BUG-001 e BUG-002 corrigidos e deployados no ambiente
- Conta com saldo zerado para garantir rastreabilidade

---

## Casos de Teste

| # | Cenario | Passos | Resultado Esperado | Resultado Real | Status |
|---|---|---|---|---|---|
| 1 | Depositar e verificar saldo | 1. Depositar R$ 500. 2. Consultar saldo. | Saldo = R$ 500,00 | Saldo atualizado corretamente | PASS |
| 2 | Sacar parte do saldo | 1. Sacar R$ 200. 2. Consultar saldo. | Saldo = R$ 300,00 | Saldo correto | PASS |
| 3 | Verificar extrato apos operacoes | 1. Consultar extrato. | 2 lancamentos: deposito e saque, ordenados por data desc | Extrato com 2 lancamentos corretos | PASS |
| 4 | Sacar valor exato do saldo restante | 1. Sacar R$ 300. 2. Consultar saldo. | Saldo = R$ 0,00 | Saldo zerado corretamente | PASS |
| 5 | Extrato reflete saldo zerado | 1. Realizar novo deposito. 2. Consultar extrato completo. | Todos os lancamentos listados em ordem cronologica | Extrato exibe lancamentos fora de ordem cronologica | FAIL |

---

## Resumo

| Total | PASS | FAIL | Aprovacao |
|---|---|---|---|
| 5 | 4 | 1 | 80% |

---

## Bug gerado: BUG-005
"""

TC_INT_002 = """# TC-INT-002 - Fluxo Completo: Transferencia entre Contas

| Campo | Valor |
|---|---|
| ID | TC-INT-002 |
| Tipo | Integracao |
| Sprint | Sprint 2 |
| Data | 12/03/2026 |
| Status | FAIL (4/5 - 1 falhou) |

---

## Objetivo

Validar o fluxo completo de transferencia entre duas contas, verificando consistencia de saldo em ambas as contas e registro correto no extrato de cada uma.

---

## Pre-condicoes

- BUG-003 corrigido e deployado
- Conta A com saldo R$ 1.000,00
- Conta B com saldo R$ 0,00

---

## Casos de Teste

| # | Cenario | Passos | Resultado Esperado | Resultado Real | Status |
|---|---|---|---|---|---|
| 1 | Transferencia valida | 1. Transferir R$ 400 da conta A para B. 2. Consultar saldos. | Conta A: R$ 600 / Conta B: R$ 400 | Saldos corretos em ambas as contas | PASS |
| 2 | Extrato da conta origem | 1. Consultar extrato da conta A. | Debito de R$ 400 registrado | Debito registrado corretamente | PASS |
| 3 | Extrato da conta destino | 1. Consultar extrato da conta B. | Credito de R$ 400 registrado | Credito registrado corretamente | PASS |
| 4 | Transferencia com saldo insuficiente | 1. Tentar transferir R$ 2.000 da conta A (saldo R$ 600). | 422 - Saldo insuficiente | 422 com mensagem correta | PASS |
| 5 | Consistencia apos transferencia rejeitada | 1. Apos rejeicao, consultar saldos de ambas as contas. | Saldos inalterados: A R$ 600 / B R$ 400 | Conta A com saldo R$ 599,99 - perda de R$ 0,01 | FAIL |

---

## Resumo

| Total | PASS | FAIL | Aprovacao |
|---|---|---|---|
| 5 | 4 | 1 | 80% |

---

## Bug gerado: BUG-004
"""

BUG004 = """# BUG-004 - Saldo inconsistente apos transferencia rejeitada

| Campo | Valor |
|---|---|
| ID | BUG-004 |
| TC | TC-INT-002 - Caso 5 |
| Sprint | Sprint 2 |
| Data | 12/03/2026 |
| Reportado por | Lucas Montenegro |
| Severidade | Critica |
| Prioridade | Critica |
| Status | Aberto |

---

## Descricao

Apos uma tentativa de transferencia rejeitada por saldo insuficiente, o saldo da conta de origem e reduzido em R$ 0,01. A transacao nao e concluida, mas o saldo nao e totalmente revertido.

---

## Passos para Reproduzir

1. Conta A com saldo R$ 600,00
2. Tentar transferir R$ 2.000 para conta B
3. Receber resposta 422 Saldo insuficiente
4. Consultar saldo da conta A

---

## Resultado Esperado

Saldo da conta A permanece R$ 600,00

---

## Resultado Obtido

Saldo da conta A retorna R$ 599,99 — perda de R$ 0,01

---

## Impacto

Critico. Perda financeira acumulada a cada tentativa rejeitada. Em escala, pode gerar prejuizo significativo e inconsistencia contabil.

---

## Hipotese

Possivel problema de arredondamento de ponto flutuante durante o calculo da validacao do saldo antes do rollback da transacao. Verificar se a operacao usa transacao atomica com rollback completo em caso de erro.
"""

BUG005 = """# BUG-005 - Extrato exibe lancamentos fora de ordem cronologica

| Campo | Valor |
|---|---|
| ID | BUG-005 |
| TC | TC-INT-001 - Caso 5 |
| Sprint | Sprint 2 |
| Data | 12/03/2026 |
| Reportado por | Lucas Montenegro |
| Severidade | Media |
| Prioridade | Media |
| Status | Aberto |

---

## Descricao

O extrato bancario nao mantem a ordenacao cronologica decrescente quando ha mais de 3 lancamentos. Os registros aparecem em ordem aleatoria apos o quarto lancamento.

---

## Passos para Reproduzir

1. Realizar 4 ou mais transacoes em sequencia
2. Consultar GET /api/accounts/{id}/statement
3. Observar a ordem dos lancamentos no response

---

## Resultado Esperado

Lancamentos ordenados do mais recente para o mais antigo (ORDER BY created_at DESC)

---

## Resultado Obtido

Primeiros 3 lancamentos em ordem correta, do 4 em diante sem ordenacao definida

---

## Hipotese

A query de extrato pode ter um LIMIT sem ORDER BY consistente, ou a ordenacao esta sendo aplicada antes de um JOIN que altera a ordem dos resultados.
"""

REG_SPRINT01 = """# Regressao Sprint 1 - Verificacao pos-correcao de bugs criticos

| Campo | Valor |
|---|---|
| Sprint | Sprint 2 |
| Data | 12/03/2026 |
| Motivo | Correcao dos BUG-001 (token expirado) e BUG-002 (saldo negativo) |
| Executado por | Lucas Montenegro |
| Resultado | PASS - Bugs corrigidos, sem regressao |

---

## Casos Verificados

| TC | Cenario | Status Anterior | Status Atual |
|---|---|---|---|
| TC-API-001 caso 5 | Token expirado rejeitado | FAIL (BUG-001) | PASS |
| TC-API-003 caso 3 | Saque acima do saldo bloqueado | FAIL (BUG-002) | PASS |
| TC-API-001 caso 1 | Login valido ainda funciona | PASS | PASS |
| TC-API-002 caso 1 | Consulta de saldo ainda funciona | PASS | PASS |
| TC-API-003 caso 1 | Deposito valido ainda funciona | PASS | PASS |
| TC-API-003 caso 4 | Transferencia valida ainda funciona | PASS | PASS |

---

## Conclusao

BUG-001 e BUG-002 corrigidos e validados. Nenhuma regressao identificada nos fluxos anteriormente aprovados. Sprint 1 encerrada com aprovacao para avanco ao Sprint 2.
"""

REG_SPRINT02 = """# Regressao Sprint 2 - Verificacao pos-correcao BUG-003

| Campo | Valor |
|---|---|
| Sprint | Sprint 3 |
| Data | 13/03/2026 |
| Motivo | Correcao do BUG-003 (transferencia mesma conta) |
| Executado por | Lucas Montenegro |
| Resultado | PASS - Bug corrigido, sem regressao |

---

## Casos Verificados

| TC | Cenario | Status Anterior | Status Atual |
|---|---|---|---|
| TC-API-003 caso 5 | Transferencia mesma conta bloqueada | FAIL (BUG-003) | PASS |
| TC-API-003 caso 4 | Transferencia valida ainda funciona | PASS | PASS |
| TC-INT-002 caso 1 | Fluxo completo de transferencia | PASS | PASS |
| TC-INT-002 caso 4 | Transferencia com saldo insuficiente | PASS | PASS |

---

## Conclusao

BUG-003 corrigido e validado. BUG-004 e BUG-005 permanecem abertos e serao tratados no proximo sprint. Nenhuma regressao identificada nos fluxos aprovados.
"""

TC_FE_001 = """# TC-FE-001 - Login no Frontend

| Campo | Valor |
|---|---|
| ID | TC-FE-001 |
| Modulo | Autenticacao - Frontend |
| Tipo | Funcional |
| Sprint | Sprint 3 |
| Data | 13/03/2026 |
| Status | FAIL (4/5 - 1 falhou) |

---

## Pre-condicoes

- Frontend rodando em http://localhost:3000
- Usuario de teste cadastrado: qa@banco.com / Teste@1234

---

## Casos de Teste

| # | Cenario | Passos | Resultado Esperado | Resultado Real | Status |
|---|---|---|---|---|---|
| 1 | Login com credenciais validas | 1. Acessar http://localhost:3000. 2. Informar e-mail e senha. 3. Clicar em Entrar. | Redirecionamento para dashboard com nome do usuario | Redirecionamento correto | PASS |
| 2 | Login com senha incorreta | 1. Informar senha errada. 2. Clicar em Entrar. | Mensagem de erro exibida abaixo do formulario | Mensagem exibida corretamente | PASS |
| 3 | Login com campos vazios | 1. Clicar em Entrar sem preencher. | Validacao nos dois campos | Validacao exibida corretamente | PASS |
| 4 | Logout | 1. Logar. 2. Clicar em Sair. | Sessao encerrada, redirecionamento para login | Logout correto | PASS |
| 5 | Sessao expirada redireciona para login | 1. Logar. 2. Aguardar expiracao do token. 3. Tentar navegar. | Redirecionamento automatico para login com mensagem | Pagina trava sem redirecionar — tela em branco | FAIL |

---

## Resumo

| Total | PASS | FAIL | Aprovacao |
|---|---|---|---|
| 5 | 4 | 1 | 80% |

---

## Bug gerado: BUG-008
"""

TC_FE_002 = """# TC-FE-002 - Dashboard de Saldo

| Campo | Valor |
|---|---|
| ID | TC-FE-002 |
| Modulo | Dashboard |
| Tipo | Funcional |
| Sprint | Sprint 3 |
| Data | 13/03/2026 |
| Status | FAIL (3/4 - 1 falhou) |

---

## Pre-condicoes

- Usuario logado no frontend
- Conta com saldo de R$ 1.500,00 e pelo menos 3 transacoes no extrato

---

## Casos de Teste

| # | Cenario | Passos | Resultado Esperado | Resultado Real | Status |
|---|---|---|---|---|---|
| 1 | Saldo exibido corretamente | 1. Acessar dashboard. 2. Verificar saldo exibido. | Saldo formatado como R$ 1.500,00 | Saldo exibido corretamente | PASS |
| 2 | Ultimas transacoes exibidas | 1. Verificar lista de transacoes no dashboard. | Ultimas 5 transacoes exibidas com tipo, valor e data | Transacoes exibidas corretamente | PASS |
| 3 | Saldo negativo exibido com indicacao visual | 1. Simular conta com saldo negativo. 2. Verificar dashboard. | Saldo exibido em vermelho com sinal negativo | Saldo negativo exibido sem indicacao visual diferenciada | FAIL |
| 4 | Atualizar saldo sem recarregar pagina | 1. Realizar deposito via API. 2. Verificar se dashboard atualiza automaticamente. | Saldo atualizado em tempo real ou com botao de atualizar | Saldo so atualiza apos reload manual da pagina | PASS |

---

## Resumo

| Total | PASS | FAIL | Aprovacao |
|---|---|---|---|
| 4 | 3 | 1 | 75% |

---

## Bug gerado: BUG-007
"""

TC_FE_003 = """# TC-FE-003 - Formulario de Transferencia

| Campo | Valor |
|---|---|
| ID | TC-FE-003 |
| Modulo | Transferencia |
| Tipo | Funcional |
| Sprint | Sprint 3 |
| Data | 13/03/2026 |
| Status | FAIL (3/4 - 1 falhou) |

---

## Pre-condicoes

- Usuario logado com saldo de R$ 1.000,00
- Conta destino cadastrada

---

## Casos de Teste

| # | Cenario | Passos | Resultado Esperado | Resultado Real | Status |
|---|---|---|---|---|---|
| 1 | Transferencia valida | 1. Acessar Transferencia. 2. Preencher conta destino e valor. 3. Confirmar. | Mensagem de sucesso e saldo atualizado no dashboard | Transferencia realizada com sucesso | PASS |
| 2 | Transferencia com saldo insuficiente | 1. Informar valor maior que o saldo. 2. Confirmar. | Mensagem de erro "Saldo insuficiente" | Mensagem exibida corretamente | PASS |
| 3 | Campo de valor aceita formato incorreto | 1. Digitar valor com virgula: 500,00. 2. Confirmar. | Campo deve aceitar virgula como separador decimal | Campo rejeita virgula — usuario precisa usar ponto | FAIL |
| 4 | Confirmacao antes de executar | 1. Preencher formulario. 2. Clicar em Transferir. | Modal de confirmacao antes de executar | Modal exibido corretamente | PASS |

---

## Resumo

| Total | PASS | FAIL | Aprovacao |
|---|---|---|---|
| 4 | 3 | 1 | 75% |

---

## Bug gerado: BUG-006
"""

BUG006 = """# BUG-006 - Campo de valor no formulario nao aceita virgula como separador decimal

| Campo | Valor |
|---|---|
| ID | BUG-006 |
| TC | TC-FE-003 - Caso 3 |
| Sprint | Sprint 3 |
| Data | 13/03/2026 |
| Severidade | Media |
| Prioridade | Alta |
| Status | Aberto |

---

## Descricao

O campo de valor no formulario de transferencia nao aceita virgula como separador decimal, exigindo que o usuario utilize ponto. No Brasil, o padrao de escrita de valores monetarios usa virgula como separador decimal, o que torna a experiencia confusa e propensa a erros.

---

## Passos para Reproduzir

1. Logar e acessar a pagina de Transferencia
2. No campo Valor, digitar: 500,00
3. Clicar em Transferir

---

## Resultado Esperado

Campo interpreta 500,00 como R$ 500,00 e processa a transferencia

---

## Resultado Obtido

Campo rejeita a entrada ou interpreta como valor invalido. Usuario precisa digitar 500.00 com ponto para que funcione.

---

## Impacto

Alto. Usuarios brasileiros estao acostumados a usar virgula. A ausencia de mascara ou normalizacao do campo pode causar erros de valor ou frustrar o usuario.

---

## Hipotese

O campo nao possui mascara de input monetario nem normalizacao do separador antes de enviar para a API. Adicionar mascara de input ou converter virgula para ponto antes do submit.
"""

BUG007 = """# BUG-007 - Saldo negativo exibido sem indicacao visual diferenciada

| Campo | Valor |
|---|---|
| ID | BUG-007 |
| TC | TC-FE-002 - Caso 3 |
| Sprint | Sprint 3 |
| Data | 13/03/2026 |
| Severidade | Baixa |
| Prioridade | Media |
| Status | Aberto |

---

## Descricao

Quando a conta possui saldo negativo, o valor e exibido no dashboard sem nenhuma diferenciacao visual. O saldo negativo deveria ser exibido em vermelho ou com algum indicador de alerta para facilitar a identificacao pelo usuario.

---

## Passos para Reproduzir

1. Logar com conta que possui saldo negativo
2. Verificar o componente de saldo no dashboard

---

## Resultado Esperado

Saldo negativo exibido em vermelho com sinal negativo explicito: -R$ 200,00

---

## Resultado Obtido

Saldo exibido na cor padrao sem diferenciacao: R$ -200,00 (mesma cor do saldo positivo)

---

## Impacto

Baixo em funcionalidade, medio em usabilidade. Usuario pode nao perceber facilmente que a conta esta negativa.

---

## Hipotese

O componente de saldo nao possui logica condicional para aplicar classe CSS de alerta quando o valor e negativo. Adicionar condicional: if (balance < 0) apply class text-danger.
"""

BUG008 = """# BUG-008 - Sessao expirada deixa tela em branco sem redirecionar para login

| Campo | Valor |
|---|---|
| ID | BUG-008 |
| TC | TC-FE-001 - Caso 5 |
| Sprint | Sprint 3 |
| Data | 13/03/2026 |
| Severidade | Alta |
| Prioridade | Alta |
| Status | Aberto |

---

## Descricao

Quando o token JWT expira durante uma sessao ativa no frontend, o sistema exibe uma tela em branco em vez de redirecionar o usuario para a pagina de login com uma mensagem explicativa.

---

## Passos para Reproduzir

1. Logar no frontend
2. Aguardar a expiracao do token (ou reduzir o tempo de expiracao no ambiente de teste)
3. Tentar navegar para qualquer pagina ou realizar qualquer acao

---

## Resultado Esperado

Redirecionamento automatico para a pagina de login com mensagem: "Sua sessao expirou. Faca login novamente."

---

## Resultado Obtido

Pagina fica em branco. Nenhum redirecionamento, nenhuma mensagem. Usuario precisa recarregar manualmente e perceber que foi deslogado.

---

## Impacto

Alto. Experiencia critica para um sistema bancario. Usuario pode pensar que o sistema travou e perder confianca na plataforma.

---

## Hipotese

O interceptor de requisicoes HTTP no frontend nao esta tratando o erro 401 retornado pela API apos expiracao do token. Adicionar interceptor que, ao receber 401, limpa o token do storage e redireciona para /login.
"""

BASE_PAGE = """class BasePage {
  constructor(page) {
    this.page = page;
    this.baseURL = 'http://localhost:3000';
  }

  async navigate(path = '') {
    await this.page.goto(`${this.baseURL}${path}`);
  }

  async getTitle() {
    return await this.page.title();
  }

  async waitForLoad() {
    await this.page.waitForLoadState('networkidle');
  }
}

module.exports = BasePage;
"""

LOGIN_PAGE = """const BasePage = require('./BasePage');

class LoginPage extends BasePage {
  constructor(page) {
    super(page);
    this.emailInput = page.locator('input[type="email"]');
    this.passwordInput = page.locator('input[type="password"]');
    this.submitButton = page.locator('button[type="submit"]');
    this.errorMessage = page.locator('.error-message, .alert-danger');
  }

  async goto() {
    await this.navigate('/login');
  }

  async login(email, password) {
    await this.emailInput.fill(email);
    await this.passwordInput.fill(password);
    await this.submitButton.click();
  }

  async getErrorMessage() {
    await this.errorMessage.waitFor({ timeout: 5000 });
    return await this.errorMessage.textContent();
  }
}

module.exports = LoginPage;
"""

DASHBOARD_PAGE = """const BasePage = require('./BasePage');

class DashboardPage extends BasePage {
  constructor(page) {
    super(page);
    this.balanceDisplay = page.locator('.balance, [data-testid="balance"]');
    this.transactionList = page.locator('.transaction-item, [data-testid="transaction"]');
    this.logoutButton = page.locator('button:has-text("Sair"), a:has-text("Sair")');
    this.transferLink = page.locator('a:has-text("Transferencia"), a[href="/transfer"]');
  }

  async goto() {
    await this.navigate('/dashboard');
  }

  async getBalance() {
    await this.balanceDisplay.waitFor({ timeout: 5000 });
    return await this.balanceDisplay.textContent();
  }

  async getTransactionCount() {
    return await this.transactionList.count();
  }

  async logout() {
    await this.logoutButton.click();
  }

  async goToTransfer() {
    await this.transferLink.click();
  }
}

module.exports = DashboardPage;
"""

TRANSFERENCIA_PAGE = """const BasePage = require('./BasePage');

class TransferenciaPage extends BasePage {
  constructor(page) {
    super(page);
    this.destinationInput = page.locator('input[name="destination"], input[placeholder*="conta"]');
    this.amountInput = page.locator('input[name="amount"], input[placeholder*="valor"]');
    this.submitButton = page.locator('button[type="submit"]');
    this.confirmButton = page.locator('button:has-text("Confirmar")');
    this.successMessage = page.locator('.success-message, .alert-success');
    this.errorMessage = page.locator('.error-message, .alert-danger');
  }

  async goto() {
    await this.navigate('/transfer');
  }

  async fillForm(destination, amount) {
    await this.destinationInput.fill(destination);
    await this.amountInput.fill(String(amount));
  }

  async submit() {
    await this.submitButton.click();
  }

  async confirm() {
    await this.confirmButton.waitFor({ timeout: 5000 });
    await this.confirmButton.click();
  }

  async getSuccessMessage() {
    await this.successMessage.waitFor({ timeout: 5000 });
    return await this.successMessage.textContent();
  }

  async getErrorMessage() {
    await this.errorMessage.waitFor({ timeout: 5000 });
    return await this.errorMessage.textContent();
  }
}

module.exports = TransferenciaPage;
"""

SPEC_LOGIN = """const { test, expect } = require('@playwright/test');
const LoginPage = require('../pages/LoginPage');
const DashboardPage = require('../pages/DashboardPage');

const CREDENTIALS = { email: 'qa@banco.com', password: 'Teste@1234' };

test.describe('Login', () => {
  test('login com credenciais validas redireciona para dashboard', async ({ page }) => {
    const login = new LoginPage(page);
    await login.goto();
    await login.login(CREDENTIALS.email, CREDENTIALS.password);
    await expect(page).toHaveURL(/dashboard/);
  });

  test('login com senha incorreta exibe mensagem de erro', async ({ page }) => {
    const login = new LoginPage(page);
    await login.goto();
    await login.login(CREDENTIALS.email, 'senhaerrada');
    const error = await login.getErrorMessage();
    expect(error).toBeTruthy();
  });

  test('login com campos vazios exibe validacao', async ({ page }) => {
    const login = new LoginPage(page);
    await login.goto();
    await page.locator('button[type="submit"]').click();
    await expect(page.locator('input[type="email"]:invalid, .error-message')).toBeVisible();
  });

  test('logout encerra sessao e redireciona para login', async ({ page }) => {
    const login = new LoginPage(page);
    const dashboard = new DashboardPage(page);

    await login.goto();
    await login.login(CREDENTIALS.email, CREDENTIALS.password);
    await expect(page).toHaveURL(/dashboard/);

    await dashboard.logout();
    await expect(page).toHaveURL(/login/);
  });
});
"""

SPEC_DASHBOARD = """const { test, expect } = require('@playwright/test');
const LoginPage = require('../pages/LoginPage');
const DashboardPage = require('../pages/DashboardPage');

const CREDENTIALS = { email: 'qa@banco.com', password: 'Teste@1234' };

test.describe('Dashboard', () => {
  test.beforeEach(async ({ page }) => {
    const login = new LoginPage(page);
    await login.goto();
    await login.login(CREDENTIALS.email, CREDENTIALS.password);
    await page.waitForURL(/dashboard/);
  });

  test('saldo exibido na tela', async ({ page }) => {
    const dashboard = new DashboardPage(page);
    const balance = await dashboard.getBalance();
    expect(balance).toContain('R$');
  });

  test('lista de transacoes exibida', async ({ page }) => {
    const dashboard = new DashboardPage(page);
    const count = await dashboard.getTransactionCount();
    expect(count).toBeGreaterThan(0);
  });

  test('link para transferencia disponivel', async ({ page }) => {
    const dashboard = new DashboardPage(page);
    await dashboard.goToTransfer();
    await expect(page).toHaveURL(/transfer/);
  });
});
"""

SPEC_TRANSFERENCIA = """const { test, expect } = require('@playwright/test');
const LoginPage = require('../pages/LoginPage');
const TransferenciaPage = require('../pages/TransferenciaPage');

const CREDENTIALS = { email: 'qa@banco.com', password: 'Teste@1234' };
const CONTA_DESTINO = '12345-6';

test.describe('Transferencia', () => {
  test.beforeEach(async ({ page }) => {
    const login = new LoginPage(page);
    await login.goto();
    await login.login(CREDENTIALS.email, CREDENTIALS.password);
    await page.waitForURL(/dashboard/);
  });

  test('transferencia valida exibe mensagem de sucesso', async ({ page }) => {
    const transfer = new TransferenciaPage(page);
    await transfer.goto();
    await transfer.fillForm(CONTA_DESTINO, 100);
    await transfer.submit();
    await transfer.confirm();
    const msg = await transfer.getSuccessMessage();
    expect(msg).toBeTruthy();
  });

  test('transferencia com saldo insuficiente exibe erro', async ({ page }) => {
    const transfer = new TransferenciaPage(page);
    await transfer.goto();
    await transfer.fillForm(CONTA_DESTINO, 999999);
    await transfer.submit();
    const error = await transfer.getErrorMessage();
    expect(error).toContain('Saldo insuficiente');
  });

  test('confirmacao exibida antes de executar', async ({ page }) => {
    const transfer = new TransferenciaPage(page);
    await transfer.goto();
    await transfer.fillForm(CONTA_DESTINO, 50);
    await transfer.submit();
    await expect(page.locator('button:has-text("Confirmar")')).toBeVisible();
  });
});
"""

PACKAGE_JSON = """{
  "name": "qa-bank-system-automacao",
  "version": "1.0.0",
  "description": "Testes E2E com Playwright e POM para sistema bancario",
  "scripts": {
    "test": "npx playwright test",
    "test:ui": "npx playwright test --ui",
    "test:report": "npx playwright show-report"
  },
  "devDependencies": {
    "@playwright/test": "^1.42.0"
  }
}
"""

PLAYWRIGHT_CONFIG = """const { defineConfig } = require('@playwright/test');

module.exports = defineConfig({
  testDir: './tests',
  timeout: 30000,
  retries: 1,
  use: {
    baseURL: 'http://localhost:3000',
    headless: true,
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
  },
  reporter: [['html', { open: 'never' }]],
});
"""

EVIDENCIAS = """# Evidencias

Organizado por fase e bug report.

Estrutura:
```
evidencias/
├── fase-1/
│   ├── BUG-001/
│   ├── BUG-002/
│   └── BUG-003/
├── fase-2/
│   ├── BUG-004/
│   └── BUG-005/
└── fase-3/
    ├── BUG-006/
    ├── BUG-007/
    └── BUG-008/
```

Para a automacao Playwright, rode:
  cd fase-3-frontend/automacao
  npm install
  npx playwright install chromium
  npx playwright test
  npx playwright show-report
"""

arquivos = {
    "README.md":                                                        README,
    "fase-1-api/TEST-PLAN.md":                                          TEST_PLAN,
    "fase-1-api/EXECUTION-LOG.md":                                      EXEC_LOG_F1,
    "fase-1-api/api/TC-API-001-autenticacao.md":                        TC_API_001,
    "fase-1-api/api/TC-API-002-contas.md":                              TC_API_002,
    "fase-1-api/api/TC-API-003-transacoes.md":                          TC_API_003,
    "fase-1-api/api/bug-reports/BUG-001-token-expirado.md":             BUG001,
    "fase-1-api/api/bug-reports/BUG-002-saque-limite.md":               BUG002,
    "fase-1-api/api/bug-reports/BUG-003-transferencia-mesma-conta.md":  BUG003,
    "fase-2-integracao/TC-INT-001-fluxo-deposito-saque.md":             TC_INT_001,
    "fase-2-integracao/TC-INT-002-fluxo-transferencia.md":              TC_INT_002,
    "fase-2-integracao/regressao/REG-SPRINT-01.md":                     REG_SPRINT01,
    "fase-2-integracao/regressao/REG-SPRINT-02.md":                     REG_SPRINT02,
    "fase-2-integracao/bug-reports/BUG-004-saldo-inconsistente.md":     BUG004,
    "fase-2-integracao/bug-reports/BUG-005-extrato-ordenacao.md":       BUG005,
    "fase-3-frontend/testes-manuais/TC-FE-001-login.md":                TC_FE_001,
    "fase-3-frontend/testes-manuais/TC-FE-002-dashboard.md":            TC_FE_002,
    "fase-3-frontend/testes-manuais/TC-FE-003-transferencia.md":        TC_FE_003,
    "fase-3-frontend/testes-manuais/bug-reports/BUG-006-mascara-valor.md":   BUG006,
    "fase-3-frontend/testes-manuais/bug-reports/BUG-007-saldo-negativo.md":  BUG007,
    "fase-3-frontend/testes-manuais/bug-reports/BUG-008-sessao-expirada.md": BUG008,
    "fase-3-frontend/automacao/package.json":                           PACKAGE_JSON,
    "fase-3-frontend/automacao/playwright.config.js":                   PLAYWRIGHT_CONFIG,
    "fase-3-frontend/automacao/pages/BasePage.js":                      BASE_PAGE,
    "fase-3-frontend/automacao/pages/LoginPage.js":                     LOGIN_PAGE,
    "fase-3-frontend/automacao/pages/DashboardPage.js":                 DASHBOARD_PAGE,
    "fase-3-frontend/automacao/pages/TransferenciaPage.js":             TRANSFERENCIA_PAGE,
    "fase-3-frontend/automacao/tests/login.spec.js":                    SPEC_LOGIN,
    "fase-3-frontend/automacao/tests/dashboard.spec.js":                SPEC_DASHBOARD,
    "fase-3-frontend/automacao/tests/transferencia.spec.js":            SPEC_TRANSFERENCIA,
    "evidencias/README.md":                                             EVIDENCIAS,
}

print("Criando repositorio qa-bank-system...")

for caminho, conteudo in arquivos.items():
    pasta = os.path.dirname(caminho)
    if pasta:
        os.makedirs(pasta, exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo.strip())
    print(f"  OK: {caminho}")

print(f"\nPronto. {len(arquivos)} arquivos criados.")
print("\nProximos passos:")
print("  1. Crie o repositorio 'qa-bank-system' no GitHub")
print("  2. git clone https://github.com/lucasmontenegrodev/qa-bank-system.git")
print("  3. cd qa-bank-system")
print("  4. Coloque este script aqui e rode: python setup_bank.py")
print("  5. git add .")
print('  6. git commit -m "feat: projeto completo qa-bank-system ciclo completo de QA"')
print("  7. git push origin main --force")
