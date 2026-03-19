# TC-API-001 - Autenticacao JWT

| Campo | Valor |
|---|---|
| ID | TC-API-001 |
| Modulo | Autenticacao |
| Tipo | API REST |
| Ferramenta | Postman |
| Prioridade | Critica |
| Sprint | Sprint 1 |
| Data | 11/03/2026 |
| Status | FAIL (4/5 - 1 falhou) |

---

## Pre-condicoes

- API rodando em http://localhost:3000/api
- Usuario de teste cadastrado: qa@banco.com / Teste@1234

---

## Casos de Teste

| # | Cenario | Request | Resultado Esperado | Resultado Real | Status |
|---|---|---|---|---|---|
| 1 | Login com credenciais validas | POST /api/auth/login - body valido | 200 OK - token JWT retornado | 200 OK com token valido | PASS |
| 2 | Login com senha incorreta | POST /api/auth/login - senha errada | 401 Unauthorized - mensagem de erro | 401 com mensagem correta | PASS |
| 3 | Login com usuario inexistente | POST /api/auth/login - email nao cadastrado | 404 Not Found | 404 correto | PASS |
| 4 | Acesso a endpoint protegido sem token | GET /api/accounts - sem header Authorization | 401 Unauthorized | 401 correto | PASS |
| 5 | Acesso com token expirado | GET /api/accounts - token expirado | 401 Unauthorized - mensagem "Token expirado" | 200 OK - token expirado aceito pelo servidor | FAIL |

---

## Resumo

| Total | PASS | FAIL | Aprovacao |
|---|---|---|---|
| 5 | 4 | 1 | 80% |

---

## Bug gerado: BUG-001