# TC-API-003 - Transacoes (Deposito, Saque e Transferencia)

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