# TC-INT-001 - Fluxo Completo: Deposito e Saque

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