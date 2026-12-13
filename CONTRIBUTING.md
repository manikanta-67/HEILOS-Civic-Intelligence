# Contributing

Thanks for helping improve HEILOS Civic Intelligence.

## Development setup

- Node.js 20+ and npm for `frontend/`.
- Python 3.10+ for `python-engine/`.
- Rust stable for `rust-engine/`.

Install and run each component using the commands in the root README. Keep changes scoped and add tests for behavior changes.

## Contribution expectations

- Use clear, descriptive commits and focused pull requests.
- Do not add API keys, credentials, personal data, screenshots containing private information or local IndexedDB exports.
- Do not introduce remote analytics, tracking or network dependencies without documenting the privacy impact.
- Keep Rust algorithms deterministic and Python analytics descriptive; avoid unsupported causal or predictive claims.
- Maintain accessible labels, keyboard operation, visible focus and responsive layouts.
- Never represent a suggestion as an authoritative civic decision. Human review remains necessary.

## Before opening a pull request

```bash
cd frontend && npm test && npm run build
cd ../python-engine && python -m pytest
cd ../rust-engine && cargo test
```

Include actual command output or explain any unavailable toolchain. Do not mark skipped checks as passed.
