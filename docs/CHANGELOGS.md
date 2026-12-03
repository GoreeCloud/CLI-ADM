# Changelogs

## 0.2.0-dev — 2026-12-02 (US local date)

Development candidate in PR #2, not a release.
- Added owner-local durable priority queue with foreground concurrent execution and offline pause, resume and remove.
- Added progress, recent transfer rate, estimated completion, size-based segment selection, per-file size caps and conservative disk admission.
- Classified HTTP failures; reject changed range identities without retry.
- Added a recovery marker and exact legacy segmented-state migration; refuse unknown entries, replace recursive cleanup with nonrecursive cleanup.
- Added ten regression tests (19 total); Linux AMD64 and ARM64 cross-builds and race detector passed locally. See PR for exact hosted checks.
- Queue persistence is plaintext owner-only metadata; query-bearing URLs are not accepted. Unmarked older nonempty stream recovery must be inspected manually.

## 0.1.0-dev — 2026-12-02 (US local date)

Initial public development source f7ba3fa; native HTTP(S) segmented downloads, hash-checked resume, batch, rate limit, checksums and no-clobber publication. Nine local tests and hosted CI run 47030290634 passed. No Stable release.
