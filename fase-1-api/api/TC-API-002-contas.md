# TC-API-002 - Gestao de Contas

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