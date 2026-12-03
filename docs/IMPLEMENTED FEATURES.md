# Implemented features

0.2.0-dev candidate: Go standard-library Linux binary, no external Go module dependencies. See README and source for flags.

| Capability | Evidence and limits |
| --- | --- |
| Parallel ranges | Exact Content-Range, strong ETag and final URL validation; maximum 32 workers; concurrent synthetic origin requests observed. |
| Transfer recovery | SHA-256 sidecars for completed pieces, exact identity on restart; corrupted chunks redownloaded; unmarked legacy segmented state migrated only with exact identity. |
| Queue | Atomic owner-only JSON, IDs, priority dispatch, bounded concurrency, offline pause/resume/remove, failed and uncertain states. HTTPS URLs without query only. Foreground runner; no active mutation. |
| Progress | Staged bytes or stream received bytes; recent rate and estimated time; optional stderr output. |
| Safety | HTTPS default, TLS certificate verification, no downgrade, no overwrite, recovery cleanup refuses unknown entries, conservative known-size disk admission and optional size cap. |
| Automation | Direct-download JSON results and CLI commands; API/MCP not implemented. |

Local 19-case regression suite, race detection and vet passed; Linux AMD64 build executed, ARM64 cross-build only. See exact GitHub CI checks for hosted evidence. Neither production deployment nor Stable designation is established.
