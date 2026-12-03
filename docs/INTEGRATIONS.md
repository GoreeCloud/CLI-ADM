# Integrations

The native Go engine uses the standard library, Linux filesystem primitives and HTTP(S). No external Go modules, server daemon or external download manager are required. GitHub Actions uses a pinned checkout action; hosted CI is evidence for the exact candidate only.

| Integration | Qualification and boundary |
| --- | --- |
| GoreeCloud UI | Plain text terminal interface with no color dependency; centralized terminal design qualification pending. |
| GoreeCloud Mesh | Scoped owner-local integration planned; no live API/MCP integration claimed. |
| GoreeCloud Identity | Local OS principal controls current CLI; Identity authorization required before remote access, not implemented. |
| GoreeShield | Private state directory, redacted queue listing, no telemetry, no URL queries in persistent queues; encryption/retention integration pending. |
| Wardveil | Transport/identity/checksum controls and recovery safeguards; no live malware scanner or Wardveil policy integration claimed. |
| OpenCloud | Retained files and operational documentation remain governed by OpenCloud; no automatic upload or synchronization from CLI-ADM. |
| Third-party sources | Only directly authorized HTTP(S) origin access qualified; no DRM/access-control bypass. |

Keep credentials out of source, documentation, logs and queue metadata. Do not expose the downloader to untrusted remote callers.
