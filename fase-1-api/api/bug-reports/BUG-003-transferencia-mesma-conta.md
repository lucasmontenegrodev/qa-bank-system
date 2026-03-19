# BUG-003 - Transferencia para a mesma conta e permitida

| Campo | Valor |
|---|---|
| ID | BUG-003 |
| TC | TC-API-003 - Caso 5 |
| Sprint | Sprint 1 |
| Data | 11/03/2026 |
| Reportado por | Lucas Montenegro |
| Severidade | Alta |
| Prioridade | Alta |
| Status | Aberto |

---

## Descricao

O endpoint de transferencia nao valida se a conta de origem e a conta de destino sao a mesma. A operacao e processada normalmente sem mover dinheiro de fato, mas registra duas transacoes no extrato, gerando inconsistencia nos dados.

---

## Passos para Reproduzir

1. Autenticar e obter token JWT
2. Enviar POST /api/transactions/transfer com source_account_id e destination_account_id iguais
3. Verificar resposta e extrato da conta

---

## Resultado Esperado

```
HTTP 422 Unprocessable Entity
{ "error": "Conta de destino deve ser diferente da conta de origem." }
```

---

## Resultado Obtido

```
HTTP 201 Created
{ "transaction_id": 43 }
```

Extrato registra debito e credito do mesmo valor na mesma conta, poluindo o historico.

---

## Evidencias

```
evidencias/fase-1/BUG-003/
├── 01-requisicao-mesma-conta.png
├── 02-resposta-201-incorreta.png
└── 03-extrato-com-transacoes-duplicadas.png
```

---

## Impacto

Alto. Extrato poluido com transacoes invalidas dificulta a auditoria financeira e confunde o usuario.

---

## Hipotese

O controller de transferencia nao compara source_account_id com destination_account_id antes de processar. Adicionar validacao: if (sourceId === destinationId) return 422.