# Implemented features

0.6.3-dev local candidate: Go standard-library Linux binary, no external Go module dependencies. See README and source for flags.

| Capability | Evidence and limits |
| --- | --- |
| Parallel ranges | Exact Content-Range, strong ETag and final URL validation; maximum 32 workers; concurrent synthetic origin requests observed. |
| Transfer recovery | SHA-256 sidecars for completed pieces, exact identity on restart; corrupted chunks redownloaded; unmarked legacy segmented state migrated only with exact identity. |
| Queue | Atomic owner-only JSON, IDs, priority dispatch, bounded concurrency, offline pause/resume/remove, failed and uncertain states. HTTPS URLs without query only. Foreground runner; no active mutation. |
| Progress | Staged bytes or stream received bytes; recent rate and estimated time; optional stderr output. |
| Safety | HTTPS default, TLS certificate verification, no downgrade, no overwrite, recovery cleanup refuses unknown entries, conservative known-size disk admission and optional size cap. |
| Automation | Direct-download JSON results and CLI commands; Scoped stdio JSON-RPC API and legacy MCP subset tested locally; no remote access. |

Local 53-entry regression suite, race detection and vet passed; Linux AMD64 build executed, ARM64 cross-build only. See exact GitHub CI checks for hosted evidence. Neither production deployment nor Stable designation is established.

Scoped control permits only owner-approved IDs and destination root; writes require expected checksum and explicit size cap. Live pause waits for settled state, resume reuses safe chunks, and shutdown joins jobs. Session-local disk reservations are conservative. No hosted CI for this candidate yet.

Authenticated HTTPS Basic/bearer and ordered mirror failover passed synthetic TLS tests. Both require an independently trusted checksum and size cap. Credentials are never enrolled in queue/RPC, and mirrors never share segments. No public service qualification, vault integration, authenticated FTP/SFTP or live WebDAV interoperability yet.

Metalink v4 selected-file inspection and HTTPS downloads with independent digest, exact declared size and approved origins; WebDAV read-only direct-child discovery with Basic/bearer option and bounded XML. Synthetic TLS fixtures and manifest failover tested.

Cross-process cooperative disk budget verified with a real child process and abrupt termination. Native anonymous FTP and explicit FTPS stream download verified against local protocol fixtures. No global physical allocation, implicit FTPS, FTP resume or live provider qualification.

Android ARM64 ADB-shell execution and 55-test hardware qualification passed with the atomic no-overwrite publication fallback. Android application packaging and shared-storage acceptance remain unqualified.

0.6.2-dev local: strict JSON ambiguity/complexity checks, bounded legacy MCP metadata, and opt-in restricted stateless modern read-only MCP profile. 59 top-level test entries passed with Linux race detection.

0.6.2-dev: physical Android 59-entry regression pass confirmed. 0.6.3-dev removes modern ping and validates non-authoritative logLevel.
