# TC-INT-002 - Fluxo Completo: Transferencia entre Contas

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