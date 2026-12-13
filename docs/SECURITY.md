# Security and privacy

## Implemented controls

- Form title, description and location length/required-field validation.
- Image-only MIME validation, 5 MB input cap and browser canvas downscaling.
- React text rendering for user-controlled strings; no user-supplied HTML rendering.
- Browser-local persistence; no API keys, backend credentials, tracking or third-party analytics.
- CSV field quoting and quote escaping during export.
- Optional engines are self-hosted; no automatic CDN fetch is configured.

## Limitations and deployment guidance

- Client-side validation can be bypassed. Any future server must validate all data independently and enforce authorization.
- MIME types and browser image decoding are not a complete malware/content security inspection.
- IndexedDB data is accessible to scripts executing in the same origin. Use a restrictive CSP and review all dependencies.
- No authentication, role-based access control, audit-proof event log, encryption-at-rest guarantee, retention policy or remote backup exists.
- The map is a text-location register, not a geocoding service.
- Configure HTTPS and response headers at the hosting layer: Content-Security-Policy, Strict-Transport-Security, X-Content-Type-Options, Referrer-Policy and Permissions-Policy. Tailor CSP to the actual deployment and avoid unsafe-inline/eval where possible.
- Keep dependencies updated and run `npm audit`, `pip-audit` and `cargo audit` in a controlled release workflow.

Do not store sensitive personal information in this demo workspace. Review exported CSVs and evidence images before sharing.
