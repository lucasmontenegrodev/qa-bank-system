const { test, expect } = require('@playwright/test');
const LoginPage = require('../pages/LoginPage');
const DashboardPage = require('../pages/DashboardPage');

const CREDENTIALS = { email: 'qa@banco.com', password: 'Teste@1234' };

test.describe('Login', () => {
  test('login com credenciais validas redireciona para dashboard', async ({ page }) => {
    const login = new LoginPage(page);
    await login.goto();
    await login.login(CREDENTIALS.email, CREDENTIALS.password);
    await expect(page).toHaveURL(/dashboard/);
  });

  test('login com senha incorreta exibe mensagem de erro', async ({ page }) => {
    const login = new LoginPage(page);
    await login.goto();
    await login.login(CREDENTIALS.email, 'senhaerrada');
    const error = await login.getErrorMessage();
    expect(error).toBeTruthy();
  });

  test('login com campos vazios exibe validacao', async ({ page }) => {
    const login = new LoginPage(page);
    await login.goto();
    await page.locator('button[type="submit"]').click();
    await expect(page.locator('input[type="email"]:invalid, .error-message')).toBeVisible();
  });

  test('logout encerra sessao e redireciona para login', async ({ page }) => {
    const login = new LoginPage(page);
    const dashboard = new DashboardPage(page);

    await login.goto();
    await login.login(CREDENTIALS.email, CREDENTIALS.password);
    await expect(page).toHaveURL(/dashboard/);

    await dashboard.logout();
    await expect(page).toHaveURL(/login/);
  });
});