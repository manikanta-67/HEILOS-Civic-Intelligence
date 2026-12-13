# Engine integration

## Rust to WebAssembly

Build the Rust crate with `wasm-pack build --target web --features wasm --out-dir ../frontend/public/wasm`. The generated wasm-bindgen JavaScript module is discovered at `/wasm/heilos_civic_engine.js`. Its exports currently include classification, priority and normalized duplicate comparison. The bridge initializes the generated module and records `ready` only when expected exports exist.

## Python to Pyodide

The Python analytics package intentionally uses only the standard library. Pyodide is optional and must be self-hosted at `frontend/public/pyodide/`; place a browser-compatible package distribution under `frontend/public/python/`. The current bridge checks whether the local Pyodide runtime can initialize. The Python runtime is initialized independently as an optional analytics capability. The current dashboard still renders from the TypeScript summary path; direct Pyodide-backed chart/summary dispatch is a remaining integration item.

## Failure behavior

Missing generated artifacts, incompatible runtimes, or initialization errors leave the TypeScript fallback active. No remote runtime download is attempted.
