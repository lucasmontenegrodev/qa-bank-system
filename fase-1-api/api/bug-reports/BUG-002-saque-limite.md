# BUG-002 - Saque permite saldo negativo

| Campo | Valor |
|---|---|
| ID | BUG-002 |
| TC | TC-API-003 - Caso 3 |
| Sprint | Sprint 1 |
| Data | 11/03/2026 |
| Reportado por | Lucas Montenegro |
| Severidade | Critica |
| Prioridade | Critica |
| Status | Aberto |

---

## Descricao

O endpoint de saque nao valida se o valor solicitado e maior que o saldo disponivel. A operacao e processada normalmente, deixando a conta com saldo negativo.

---

## Passos para Reproduzir

1. Autenticar e obter token JWT
2. Verificar saldo da conta: R$ 1.000,00
3. Enviar POST /api/transactions/withdraw com valor 5000
4. Verificar resposta e saldo apos a operacao

---

## Resultado Esperado

```
HTTP 422 Unprocessable Entity
{ "error": "Saldo insuficiente para realizar o saque." }
```

---

## Resultado Obtido

```
HTTP 201 Created
{ "transaction_id": 42, "new_balance": -4000.00 }
```

---

## Evidencias

```
evidencias/fase-1/BUG-002/
├── 01-saldo-antes-do-saque.png
├── 02-requisicao-saque-acima-do-saldo.png
└── 03-saldo-negativo-apos-saque.png
```

---

## Impacto

Critico. Clientes podem sacar valores superiores ao saldo disponivel, causando prejuizo financeiro direto ao banco.

---

## Hipotese

O service de transacoes nao executa a verificacao de saldo antes de processar o saque. Adicionar validacao: if (account.balance < amount) throw InsufficientFundsException.