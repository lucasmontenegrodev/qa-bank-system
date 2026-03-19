# TC-FE-003 - Formulario de Transferencia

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