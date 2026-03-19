# BUG-004 - Saldo inconsistente apos transferencia rejeitada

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