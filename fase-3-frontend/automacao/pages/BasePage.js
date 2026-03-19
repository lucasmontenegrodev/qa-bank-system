class BasePage {
  constructor(page) {
    this.page = page;
    this.baseURL = 'http://localhost:3000';
  }

  async navigate(path = '') {
    await this.page.goto(`${this.baseURL}${path}`);
  }

  async getTitle() {
    return await this.page.title();
  }

  async waitForLoad() {
    await this.page.waitForLoadState('networkidle');
  }
}

module.exports = BasePage;