# qa-bank-system - Ciclo Completo de QA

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