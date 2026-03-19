const BasePage = require('./BasePage');

class TransferenciaPage extends BasePage {
  constructor(page) {
    super(page);
    this.destinationInput = page.locator('input[name="destination"], input[placeholder*="conta"]');
    this.amountInput = page.locator('input[name="amount"], input[placeholder*="valor"]');
    this.submitButton = page.locator('button[type="submit"]');
    this.confirmButton = page.locator('button:has-text("Confirmar")');
    this.successMessage = page.locator('.success-message, .alert-success');
    this.errorMessage = page.locator('.error-message, .alert-danger');
  }

  async goto() {
    await this.navigate('/transfer');
  }

  async fillForm(destination, amount) {
    await this.destinationInput.fill(destination);
    await this.amountInput.fill(String(amount));
  }

  async submit() {
    await this.submitButton.click();
  }

  async confirm() {
    await this.confirmButton.waitFor({ timeout: 5000 });
    await this.confirmButton.click();
  }

  async getSuccessMessage() {
    await this.successMessage.waitFor({ timeout: 5000 });
    return await this.successMessage.textContent();
  }

  async getErrorMessage() {
    await this.errorMessage.waitFor({ timeout: 5000 });
    return await this.errorMessage.textContent();
  }
}

module.exports = TransferenciaPage;