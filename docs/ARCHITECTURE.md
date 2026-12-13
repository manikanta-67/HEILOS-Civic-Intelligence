# Architecture

## Boundaries

- `frontend/src/pages`: the ten user-facing views and their UI workflows.
- `frontend/src/lib/engine.ts`: deterministic browser fallback for classification, priority scoring, duplicate checks, validation and summary metrics.
- `frontend/src/lib/engineBridge.ts`: optional self-hosted WASM/Pyodide initialization boundary. The app must not depend on either optional runtime to start.
- `frontend/src/lib/storage.ts`: IndexedDB persistence with a session-only in-memory fallback.
- `rust-engine`: pure Rust core; WASM exports are behind the `wasm` feature.
- `python-engine/heilos_civic`: standard-library analytics package.

## Data contract

A civic issue has `id`, `title`, `description`, `category`, `priority`, `status`, `location`, `createdAt`, `updatedAt`, `department`, `reporter`, and optional `imageData`. Status values are `Submitted`, `Acknowledged`, `In Progress`, `Resolved`, and `Rejected`. Priority values are `Low`, `Medium`, `High`, and `Critical`. Timestamps use ISO 8601 strings.

## Engine fallback strategy

The frontend uses deterministic TypeScript algorithms synchronously for form feedback. Optional Rust WASM and Pyodide runtimes are initialized independently. An absent or failed optional runtime is recorded as fallback; no UI route is blocked. The report form calls the bridge synchronously: when Rust WASM has initialized, classification and priority suggestions use its exports; otherwise they use the TypeScript fallback. Python remains an optional initialized analytics runtime; the dashboard currently uses the TypeScript descriptive summaries.

## Persistence

IndexedDB object store `issues` uses the issue ID as its key. A seeded sample set is written on first load. Reset replaces the local dataset. In-memory fallback is session-only. There is no server synchronization or cross-device persistence.
