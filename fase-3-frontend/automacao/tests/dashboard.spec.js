const { test, expect } = require('@playwright/test');
const LoginPage = require('../pages/LoginPage');
const DashboardPage = require('../pages/DashboardPage');

const CREDENTIALS = { email: 'qa@banco.com', password: 'Teste@1234' };

test.describe('Dashboard', () => {
  test.beforeEach(async ({ page }) => {
    const login = new LoginPage(page);
    await login.goto();
    await login.login(CREDENTIALS.email, CREDENTIALS.password);
    await page.waitForURL(/dashboard/);
  });

  test('saldo exibido na tela', async ({ page }) => {
    const dashboard = new DashboardPage(page);
    const balance = await dashboard.getBalance();
    expect(balance).toContain('R$');
  });

  test('lista de transacoes exibida', async ({ page }) => {
    const dashboard = new DashboardPage(page);
    const count = await dashboard.getTransactionCount();
    expect(count).toBeGreaterThan(0);
  });

  test('link para transferencia disponivel', async ({ page }) => {
    const dashboard = new DashboardPage(page);
    await dashboard.goToTransfer();
    await expect(page).toHaveURL(/transfer/);
  });
});