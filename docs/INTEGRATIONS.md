# Integrations

The native Go engine uses the standard library, Linux filesystem primitives and HTTP(S). No external Go modules, server daemon or external download manager are required. GitHub Actions uses a pinned checkout action; hosted CI is evidence for the exact candidate only.

| Integration | Qualification and boundary |
| --- | --- |
| GoreeCloud UI | Plain text terminal interface with no color dependency; centralized terminal design qualification pending. |
| GoreeCloud Mesh | Owner-local JSON-RPC API, legacy MCP and opt-in stateless 2026-07-28 read-only MCP subsets tested locally; source-pinned Mesh, external SDK and live host acceptance pending. |
| GoreeCloud Identity | Local OS principal plus launch-approved exact queue IDs and root control current candidate; Identity authorization required before remote access, not implemented. |
| GoreeShield | Private state directory, redacted queue listing, no telemetry, no URL queries in persistent queues; encryption/retention integration pending. |
| Wardveil | Transport/identity/checksum controls and recovery safeguards; no live malware scanner or Wardveil policy integration claimed. |
| OpenCloud | Retained files and operational documentation remain governed by OpenCloud; no automatic upload or synchronization from CLI-ADM. |
| Third-party sources | Synthetic direct HTTP(S), Basic/bearer and mirror fixtures qualified locally; live service interoperability and vault integration pending. No DRM/access-control bypass. |

Keep credentials out of source, documentation, logs and queue metadata. Do not expose the downloader to untrusted remote callers.

Protocol references: [RFC 5854 Metalink v4](https://www.rfc-editor.org/rfc/rfc5854), [RFC 4918 WebDAV](https://www.rfc-editor.org/rfc/rfc4918). Restricted subsets locally tested against synthetic fixtures; no production provider integration claimed.

Native anonymous FTP and explicit FTPS (RFC 4217 TLS protection and RFC 2428 EPSV) implemented and locally fixture-tested; other FTP modes and SFTP remain open. Cooperative disk budget uses Linux flock/statfs, not a remote service or physical quota.

Android-specific ARM64 CLI execution: verified on physical Android 17 in a non-root ADB shell, using standard Go and Linux kernel no-replace rename fallback. This is not an Android app or an installed service.

Modern protocol reference: [2026-07-28 base](https://modelcontextprotocol.io/specification/2026-07-28/basic), [discovery](https://modelcontextprotocol.io/specification/2026-07-28/server/discover) and [version negotiation](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning). Restricted owner-local profile only; no production integration or Identity assurance.

Source review: Mesh synthetic stateless dispatcher is restricted to mesh__*__status_read synthetic names and canonical fictional status results. Do not feed real CLI queue rows into that synthetic bridge; a separate owner-approved, pinned adapter and privacy projection are required. The July 2026 base specification defines logLevel as optional; CLI-ADM validates its enumeration without logging, and rejects removed modern ping. Legacy ping remains available.
