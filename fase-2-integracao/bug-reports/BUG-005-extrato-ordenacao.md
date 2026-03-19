# BUG-005 - Extrato exibe lancamentos fora de ordem cronologica

| Campo | Valor |
|---|---|
| ID | BUG-005 |
| TC | TC-INT-001 - Caso 5 |
| Sprint | Sprint 2 |
| Data | 12/03/2026 |
| Reportado por | Lucas Montenegro |
| Severidade | Media |
| Prioridade | Media |
| Status | Aberto |

---

## Descricao

O extrato bancario nao mantem a ordenacao cronologica decrescente quando ha mais de 3 lancamentos. Os registros aparecem em ordem aleatoria apos o quarto lancamento.

---

## Passos para Reproduzir

1. Realizar 4 ou mais transacoes em sequencia
2. Consultar GET /api/accounts/{id}/statement
3. Observar a ordem dos lancamentos no response

---

## Resultado Esperado

Lancamentos ordenados do mais recente para o mais antigo (ORDER BY created_at DESC)

---

## Resultado Obtido

Primeiros 3 lancamentos em ordem correta, do 4 em diante sem ordenacao definida

---

## Hipotese

A query de extrato pode ter um LIMIT sem ORDER BY consistente, ou a ordenacao esta sendo aplicada antes de um JOIN que altera a ordem dos resultados.