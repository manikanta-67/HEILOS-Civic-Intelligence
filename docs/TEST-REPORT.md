# Verification report

Verification was performed in the implementation container on 2026-12-13.

## Environment

- Python 3.13.5 available.
- Node.js 22.16.0 and npm 10.9.0 available.
- Global TypeScript compiler available.
- Rust compiler and Cargo unavailable on PATH.
- npm dependency installation was attempted but timed out; no `node_modules` or lockfile was produced.

## Executed checks

| Check | Result | Notes |
|---|---|---|
| Python pytest | **PASS — 6 tests** | `python -m pytest -q` |
| Python bytecode compilation | **PASS** | `python -m compileall -q heilos_civic tests` |
| Secret-pattern scan | **PASS** | No obvious hard-coded key/private-key patterns found |
| TypeScript compiler | **BLOCKED** | Required React/Vite/Lucide type packages unavailable because npm install timed out; compiler reported missing dependencies, not a successful project typecheck |
| Frontend Vitest (unit + integration suites authored) | **NOT RUN** | Dependencies unavailable |
| Vite production build | **NOT RUN** | Dependencies unavailable |
| Rust unit tests | **NOT RUN** | `rustc` and `cargo` unavailable |
| WASM build | **NOT RUN** | Rust toolchain and wasm-pack unavailable |
| Pyodide browser runtime | **NOT RUN** | Optional self-hosted runtime distribution not supplied |

No blocked or unexecuted check is represented as passing. Run `scripts/verify.sh` in an environment with Node, npm registry access, Python/pytest and Rust stable to complete the full verification suite.
