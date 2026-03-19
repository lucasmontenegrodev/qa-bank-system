# Evidencias

Organizado por fase e bug report.

Estrutura:
```
evidencias/
├── fase-1/
│   ├── BUG-001/
│   ├── BUG-002/
│   └── BUG-003/
├── fase-2/
│   ├── BUG-004/
│   └── BUG-005/
└── fase-3/
    ├── BUG-006/
    ├── BUG-007/
    └── BUG-008/
```

Para a automacao Playwright, rode:
  cd fase-3-frontend/automacao
  npm install
  npx playwright install chromium
  npx playwright test
  npx playwright show-report