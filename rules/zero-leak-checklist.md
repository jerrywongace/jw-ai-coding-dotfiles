# Zero-Leak Pre-Commit Checklist

- [ ] No `sk-...`, `ghp_...`, `xoxb-...`, or raw `Bearer` tokens in source or config files.
- [ ] No local workstation paths or personal contact details outside designated public fields.
- [ ] `.env` and credential files are listed in `.gitignore`.
- [ ] CI test suite passes cleanly on a fresh checkout.
