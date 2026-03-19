const BasePage = require('./BasePage');

class DashboardPage extends BasePage {
  constructor(page) {
    super(page);
    this.balanceDisplay = page.locator('.balance, [data-testid="balance"]');
    this.transactionList = page.locator('.transaction-item, [data-testid="transaction"]');
    this.logoutButton = page.locator('button:has-text("Sair"), a:has-text("Sair")');
    this.transferLink = page.locator('a:has-text("Transferencia"), a[href="/transfer"]');
  }

  async goto() {
    await this.navigate('/dashboard');
  }

  async getBalance() {
    await this.balanceDisplay.waitFor({ timeout: 5000 });
    return await this.balanceDisplay.textContent();
  }

  async getTransactionCount() {
    return await this.transactionList.count();
  }

  async logout() {
    await this.logoutButton.click();
  }

  async goToTransfer() {
    await this.transferLink.click();
  }
}

module.exports = DashboardPage;