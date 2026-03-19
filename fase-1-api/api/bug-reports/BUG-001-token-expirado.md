# BUG-001 - Token JWT expirado aceito pelo servidor

| Campo | Valor |
|---|---|
| ID | BUG-001 |
| TC | TC-API-001 - Caso 5 |
| Sprint | Sprint 1 |
| Data | 11/03/2026 |
| Reportado por | Lucas Montenegro |
| Severidade | Critica |
| Prioridade | Critica |
| Status | Aberto |

---

## Descricao

O servidor aceita tokens JWT expirados como validos, retornando 200 OK em vez de 401 Unauthorized. Isso representa uma falha critica de seguranca, pois sessoes encerradas continuam com acesso ativo ao sistema.

---

## Passos para Reproduzir

1. Fazer login e obter token JWT
2. Aguardar o token expirar (ou manipular o campo exp no payload)
3. Enviar requisicao GET /api/accounts com o token expirado no header Authorization
4. Observar o status code da resposta

---

## Resultado Esperado

```
HTTP 401 Unauthorized
{ "error": "Token expirado. Faca login novamente." }
```

---

## Resultado Obtido

```
HTTP 200 OK
{ "id": 1, "balance": 1000.00 }
```

---

## Evidencias

```
evidencias/fase-1/BUG-001/
├── 01-token-expirado-payload.png
├── 02-requisicao-com-token-expirado.png
└── 03-resposta-200-incorreta.png
```

---

## Impacto

Falha critica de seguranca. Um usuario com sessao encerrada mantem acesso ativo aos dados bancarios. Em producao, isso pode ser explorado para acesso nao autorizado a contas.

---

## Hipotese

A middleware de autenticacao nao esta validando o campo exp do JWT antes de autorizar a requisicao. Verificar se o pacote de validacao de JWT esta configurado para checar expiracao.