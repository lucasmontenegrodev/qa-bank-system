# Execution Log - Fase 1 (API)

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