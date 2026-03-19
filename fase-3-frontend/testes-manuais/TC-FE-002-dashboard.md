# TC-FE-002 - Dashboard de Saldo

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