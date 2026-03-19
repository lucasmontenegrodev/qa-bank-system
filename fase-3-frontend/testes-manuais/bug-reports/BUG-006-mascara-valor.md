# BUG-006 - Campo de valor no formulario nao aceita virgula como separador decimal

| Campo | Valor |
|---|---|
| ID | BUG-006 |
| TC | TC-FE-003 - Caso 3 |
| Sprint | Sprint 3 |
| Data | 13/03/2026 |
| Severidade | Media |
| Prioridade | Alta |
| Status | Aberto |

---

## Descricao

O campo de valor no formulario de transferencia nao aceita virgula como separador decimal, exigindo que o usuario utilize ponto. No Brasil, o padrao de escrita de valores monetarios usa virgula como separador decimal, o que torna a experiencia confusa e propensa a erros.

---

## Passos para Reproduzir

1. Logar e acessar a pagina de Transferencia
2. No campo Valor, digitar: 500,00
3. Clicar em Transferir

---

## Resultado Esperado

Campo interpreta 500,00 como R$ 500,00 e processa a transferencia

---

## Resultado Obtido

Campo rejeita a entrada ou interpreta como valor invalido. Usuario precisa digitar 500.00 com ponto para que funcione.

---

## Impacto

Alto. Usuarios brasileiros estao acostumados a usar virgula. A ausencia de mascara ou normalizacao do campo pode causar erros de valor ou frustrar o usuario.

---

## Hipotese

O campo nao possui mascara de input monetario nem normalizacao do separador antes de enviar para a API. Adicionar mascara de input ou converter virgula para ponto antes do submit.