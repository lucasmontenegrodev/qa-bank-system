# BUG-007 - Saldo negativo exibido sem indicacao visual diferenciada

| Campo | Valor |
|---|---|
| ID | BUG-007 |
| TC | TC-FE-002 - Caso 3 |
| Sprint | Sprint 3 |
| Data | 13/03/2026 |
| Severidade | Baixa |
| Prioridade | Media |
| Status | Aberto |

---

## Descricao

Quando a conta possui saldo negativo, o valor e exibido no dashboard sem nenhuma diferenciacao visual. O saldo negativo deveria ser exibido em vermelho ou com algum indicador de alerta para facilitar a identificacao pelo usuario.

---

## Passos para Reproduzir

1. Logar com conta que possui saldo negativo
2. Verificar o componente de saldo no dashboard

---

## Resultado Esperado

Saldo negativo exibido em vermelho com sinal negativo explicito: -R$ 200,00

---

## Resultado Obtido

Saldo exibido na cor padrao sem diferenciacao: R$ -200,00 (mesma cor do saldo positivo)

---

## Impacto

Baixo em funcionalidade, medio em usabilidade. Usuario pode nao perceber facilmente que a conta esta negativa.

---

## Hipotese

O componente de saldo nao possui logica condicional para aplicar classe CSS de alerta quando o valor e negativo. Adicionar condicional: if (balance < 0) apply class text-danger.