# Regressao Sprint 1 - Verificacao pos-correcao de bugs criticos

| Campo | Valor |
|---|---|
| Sprint | Sprint 2 |
| Data | 12/03/2026 |
| Motivo | Correcao dos BUG-001 (token expirado) e BUG-002 (saldo negativo) |
| Executado por | Lucas Montenegro |
| Resultado | PASS - Bugs corrigidos, sem regressao |

---

## Casos Verificados

| TC | Cenario | Status Anterior | Status Atual |
|---|---|---|---|
| TC-API-001 caso 5 | Token expirado rejeitado | FAIL (BUG-001) | PASS |
| TC-API-003 caso 3 | Saque acima do saldo bloqueado | FAIL (BUG-002) | PASS |
| TC-API-001 caso 1 | Login valido ainda funciona | PASS | PASS |
| TC-API-002 caso 1 | Consulta de saldo ainda funciona | PASS | PASS |
| TC-API-003 caso 1 | Deposito valido ainda funciona | PASS | PASS |
| TC-API-003 caso 4 | Transferencia valida ainda funciona | PASS | PASS |

---

## Conclusao

BUG-001 e BUG-002 corrigidos e validados. Nenhuma regressao identificada nos fluxos anteriormente aprovados. Sprint 1 encerrada com aprovacao para avanco ao Sprint 2.