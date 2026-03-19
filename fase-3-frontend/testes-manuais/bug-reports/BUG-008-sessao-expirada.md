# BUG-008 - Sessao expirada deixa tela em branco sem redirecionar para login

| Campo | Valor |
|---|---|
| ID | BUG-008 |
| TC | TC-FE-001 - Caso 5 |
| Sprint | Sprint 3 |
| Data | 13/03/2026 |
| Severidade | Alta |
| Prioridade | Alta |
| Status | Aberto |

---

## Descricao

Quando o token JWT expira durante uma sessao ativa no frontend, o sistema exibe uma tela em branco em vez de redirecionar o usuario para a pagina de login com uma mensagem explicativa.

---

## Passos para Reproduzir

1. Logar no frontend
2. Aguardar a expiracao do token (ou reduzir o tempo de expiracao no ambiente de teste)
3. Tentar navegar para qualquer pagina ou realizar qualquer acao

---

## Resultado Esperado

Redirecionamento automatico para a pagina de login com mensagem: "Sua sessao expirou. Faca login novamente."

---

## Resultado Obtido

Pagina fica em branco. Nenhum redirecionamento, nenhuma mensagem. Usuario precisa recarregar manualmente e perceber que foi deslogado.

---

## Impacto

Alto. Experiencia critica para um sistema bancario. Usuario pode pensar que o sistema travou e perder confianca na plataforma.

---

## Hipotese

O interceptor de requisicoes HTTP no frontend nao esta tratando o erro 401 retornado pela API apos expiracao do token. Adicionar interceptor que, ao receber 401, limpa o token do storage e redireciona para /login.