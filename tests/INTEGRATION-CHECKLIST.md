# Integration verification checklist

The frontend `integration.test.ts` exercises the synchronous report pipeline from classification through priority, validation, duplicate matching and summary aggregation. Run it with `cd frontend && npm test`.

Additional browser-level acceptance checks for a provisioned environment:

- [ ] Create a report and verify it appears in Issue Explorer.
- [ ] Refresh and verify IndexedDB persistence.
- [ ] Block IndexedDB and verify the in-memory fallback remains usable.
- [ ] Submit a normalized duplicate and verify the duplicate warning.
- [ ] Filter by status, priority and search text.
- [ ] Progress a report through Submitted → Acknowledged → In Progress → Resolved.
- [ ] Open the issue detail from the explorer.
- [ ] Attach a valid image and verify it is resized before storage.
- [ ] Reject non-image and oversized uploads.
- [ ] Export CSV and inspect quoting of commas and quotes.
- [ ] Reset the dataset and verify the seed records return.
- [ ] Initialize Rust WASM and verify the report form uses its classification and priority exports.
- [ ] Remove Rust WASM and verify the JavaScript fallback still works.
- [ ] Load the self-hosted Pyodide runtime and confirm initialization failure does not block the UI.

These manual browser checks have not been run in the current environment.
