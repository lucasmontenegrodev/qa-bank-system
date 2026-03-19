# TEST-PLAN - qa-bank-system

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