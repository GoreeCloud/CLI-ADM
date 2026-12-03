# Planned features

These are unimplemented or incomplete, not release promises.

| Priority | Capability | Acceptance |
| --- | --- | --- |
| P0 | Mesh and MCP interoperability | Local bounded legacy subset candidate exists; verify supported clients, modern MCP discovery, and Mesh integration. |
| P0 | Resource and recovery hardening | Cross-process disk reservations, abrupt-kill and low-disk tests, durable queue receipts. Scoped session admission and size bounds implemented locally. |
| P1 | Active scheduling | Per-job pause/resume is implemented in scoped candidate; add active reorder, scheduled starts and bounded retry policies; no lost or duplicated jobs after restart. |
| P1 | Authenticated HTTPS and mirrors | Local exact-URL Basic/bearer and ordered checksum-bound failover implemented; qualify real services, vault and adaptive ranking. |
| P1 | Protocol adapters | FTP/FTPS, SFTP, WebDAV, Metalink; protocol-specific integrity and authentication tests. |
| P2 | P2P and authorized media | Explicit consent for BitTorrent/magnet; licensed/authorized HLS/DASH with bounded manifests, no access-control bypass. |
| P2 | Distribution | Signed builds, SBOM and provenance, verified native hardware and install/rollback. |

Metalink and WebDAV restricted subsets now exist locally. Remaining: real provider acceptance, broader manifest features and protocols, recursive discovery only if authorized, and safe cross-process disk admission.

0.6.0-dev implements opt-in cooperative cross-process disk admission and anonymous FTP/explicit FTPS locally. Remaining: physical or quota-aware reservation, live-provider qualification, authenticated FTP, FTP resume and SFTP.

Android ARM64 non-root CLI qualification passed in an isolated ADB shell. Remaining: app sandbox and storage integration if Android app packaging is requested, and native Linux ARM64 qualification.
