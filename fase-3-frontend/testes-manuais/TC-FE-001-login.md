# TC-FE-001 - Login no Frontend

| Campo | Valor |
|---|---|
| ID | TC-FE-001 |
| Modulo | Autenticacao - Frontend |
| Tipo | Funcional |
| Sprint | Sprint 3 |
| Data | 13/03/2026 |
| Status | FAIL (4/5 - 1 falhou) |

---

## Pre-condicoes

- Frontend rodando em http://localhost:3000
- Usuario de teste cadastrado: qa@banco.com / Teste@1234

---

## Casos de Teste

| # | Cenario | Passos | Resultado Esperado | Resultado Real | Status |
|---|---|---|---|---|---|
| 1 | Login com credenciais validas | 1. Acessar http://localhost:3000. 2. Informar e-mail e senha. 3. Clicar em Entrar. | Redirecionamento para dashboard com nome do usuario | Redirecionamento correto | PASS |
| 2 | Login com senha incorreta | 1. Informar senha errada. 2. Clicar em Entrar. | Mensagem de erro exibida abaixo do formulario | Mensagem exibida corretamente | PASS |
| 3 | Login com campos vazios | 1. Clicar em Entrar sem preencher. | Validacao nos dois campos | Validacao exibida corretamente | PASS |
| 4 | Logout | 1. Logar. 2. Clicar em Sair. | Sessao encerrada, redirecionamento para login | Logout correto | PASS |
| 5 | Sessao expirada redireciona para login | 1. Logar. 2. Aguardar expiracao do token. 3. Tentar navegar. | Redirecionamento automatico para login com mensagem | Pagina trava sem redirecionar — tela em branco | FAIL |

---

## Resumo

| Total | PASS | FAIL | Aprovacao |
|---|---|---|---|
| 5 | 4 | 1 | 80% |

---

## Bug gerado: BUG-008