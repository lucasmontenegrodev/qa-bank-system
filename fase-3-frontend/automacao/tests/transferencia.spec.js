const { test, expect } = require('@playwright/test');
const LoginPage = require('../pages/LoginPage');
const TransferenciaPage = require('../pages/TransferenciaPage');

const CREDENTIALS = { email: 'qa@banco.com', password: 'Teste@1234' };
const CONTA_DESTINO = '12345-6';

test.describe('Transferencia', () => {
  test.beforeEach(async ({ page }) => {
    const login = new LoginPage(page);
    await login.goto();
    await login.login(CREDENTIALS.email, CREDENTIALS.password);
    await page.waitForURL(/dashboard/);
  });

  test('transferencia valida exibe mensagem de sucesso', async ({ page }) => {
    const transfer = new TransferenciaPage(page);
    await transfer.goto();
    await transfer.fillForm(CONTA_DESTINO, 100);
    await transfer.submit();
    await transfer.confirm();
    const msg = await transfer.getSuccessMessage();
    expect(msg).toBeTruthy();
  });

  test('transferencia com saldo insuficiente exibe erro', async ({ page }) => {
    const transfer = new TransferenciaPage(page);
    await transfer.goto();
    await transfer.fillForm(CONTA_DESTINO, 999999);
    await transfer.submit();
    const error = await transfer.getErrorMessage();
    expect(error).toContain('Saldo insuficiente');
  });

  test('confirmacao exibida antes de executar', async ({ page }) => {
    const transfer = new TransferenciaPage(page);
    await transfer.goto();
    await transfer.fillForm(CONTA_DESTINO, 50);
    await transfer.submit();
    await expect(page.locator('button:has-text("Confirmar")')).toBeVisible();
  });
});