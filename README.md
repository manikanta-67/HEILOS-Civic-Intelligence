# HEILOS Civic Intelligence

A privacy-first civic issue intelligence workspace from **HEILOS.TECH**. The repository combines a React/TypeScript interface, a deterministic Rust core designed for WebAssembly, and a pure-Python analytics package designed to run in ordinary Python or a self-hosted Pyodide runtime.

![HEILOS Civic Intelligence banner](assets/github-banner.svg)

> This repository is a working foundation built from the Civic Intelligence requirements supplied for this implementation. The separate earlier HEILOS Learn brief did not contain the Civic Intelligence product's original ten-page specification; the ten views below are the implemented interpretation of the current prompt, not a claim to reproduce an unavailable document.

## Application views

1. **Overview** — operational totals, resolution rate, recent reports.
2. **Report an issue** — validated intake, category/priority suggestions, duplicate warning, image validation and client-side resizing.
3. **Issue explorer** — text search, status/priority filters and status progression.
4. **Issue detail** — full report record and optional evidence image.
5. **Issue map** — location register; actual geographic plotting requires coordinates/geocoding and is intentionally not fabricated.
6. **Analytics** — descriptive aggregates and category distribution.
7. **Departments** — allocation and open-workload summaries.
8. **Reports** — browser-generated CSV export.
9. **Activity** — creation and latest status events.
10. **Settings** — theme, demo-data reset and privacy information.

## Technology

- Frontend: React, TypeScript, Vite, CSS, IndexedDB.
- Core: Rust, standard library only by default; optional `wasm-bindgen` exports.
- Analytics: Python standard library; pytest test suite.
- Browser fallback: deterministic TypeScript algorithms remain available if optional engines fail.
- No server, account system, API key, external database, telemetry or required third-party service.

## Run the frontend

Requires Node.js 20+ and npm.

```bash
cd frontend
npm install
npm run dev
```

Production build:

```bash
npm run build
npm run preview
```

The dependency manifest uses current compatible package versions. Commit a lockfile from your target Node/npm environment before deploying a reproducible production build.

## Rust engine

Requires Rust stable and Cargo.

```bash
cd rust-engine
cargo test
cargo build --release
```

Optional WebAssembly build (requires `wasm-pack`):

```bash
rustup target add wasm32-unknown-unknown
cargo install wasm-pack
wasm-pack build --target web --features wasm --out-dir ../frontend/public/wasm
```

The frontend bridge looks for the generated wasm-bindgen module at `/wasm/heilos_civic_engine.js`. If it is absent or fails, the TypeScript fallback is used. Rust tooling was not available in the implementation runtime, so Rust tests were not executed here.

## Python analytics

Requires Python 3.10+. The package itself has no runtime dependencies.

```bash
cd python-engine
python -m pip install -e '.[test]'
python -m pytest
```

Pyodide is optional and not bundled. To enable it, self-host a compatible Pyodide distribution at `frontend/public/pyodide/` and make the Python package available under `frontend/public/python/`. The application does not fetch Pyodide from a third-party CDN. If initialization fails, the browser fallback remains active.

## Testing

```bash
# Frontend
cd frontend && npm install && npm test && npm run build

# Python
cd ../python-engine && python -m pip install -e '.[test]' && python -m pytest

# Rust
cd ../rust-engine && cargo test
```

CI is configured to run frontend tests/build, Python tests, Rust tests, and dependency/security checks. Local verification results are listed in `docs/TEST-REPORT.md`.

## Data and privacy

- Issue records and evidence previews are stored in browser IndexedDB.
- If IndexedDB is unavailable, the current browser session falls back to in-memory data; it will not persist after reload.
- Theme preference is stored in local storage.
- CSV exports are generated locally and are not uploaded.
- No login, remote synchronization, analytics or telemetry is included.
- Do not enter sensitive personal data. Location descriptions and uploaded evidence may reveal private information; review before sharing exports.

## Architecture

![Architecture](assets/architecture.svg)

The React app owns interaction and local persistence. Rust supplies deterministic classification, priority scoring, validation and duplicate primitives. Python supplies aggregation, descriptive statistics, trend comparisons and textual insights. Optional engine initialization is isolated from the UI; failure does not prevent core app use.

## Security notes

This is not a complete security certification. The application is client-side and has no server authorization boundary. User-submitted text is rendered as React text, not interpreted HTML. Evidence files are limited to image MIME types and 5 MB, then resized to a maximum 1280 px dimension before storage. The playground-like execution of arbitrary user code is not part of this product. Production hosting should use HTTPS and configure appropriate response headers, including a restrictive Content-Security-Policy, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, and a suitable permissions policy. Review dependency advisories before each release.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md), [architecture notes](docs/ARCHITECTURE.md), and [security guidance](docs/SECURITY.md). Do not commit user data, local database exports, secrets, generated WASM bundles or Pyodide runtime assets unless their licensing and provenance are reviewed.

## License

MIT for source code; see [LICENSE](LICENSE). Third-party assets and optional Pyodide distributions retain their respective licenses.
