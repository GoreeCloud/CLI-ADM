# Planned features

These are unimplemented or incomplete, not release promises.

| Priority | Capability | Acceptance |
| --- | --- | --- |
| P0 | Scoped local API and stdio MCP | No remote listener; exact owner-approved roots and operations; cancellation, bounds, private logs, protocol and negative tests. |
| P0 | Resource and recovery hardening | Aggregate disk reservations, bounded streams, abrupt-kill and low-disk tests, durable queue receipts. |
| P1 | Active scheduling | Per-job pause/cancel, reorder, scheduled starts and bounded retry policies; no lost or duplicated jobs after restart. |
| P1 | Authenticated HTTP and mirrors | Scoped credential source, no secret logging/redirect leakage; trusted expected digest for mirror substitution. |
| P1 | Protocol adapters | FTP/FTPS, SFTP, WebDAV, Metalink; protocol-specific integrity and authentication tests. |
| P2 | P2P and authorized media | Explicit consent for BitTorrent/magnet; licensed/authorized HLS/DASH with bounded manifests, no access-control bypass. |
| P2 | Distribution | Signed builds, SBOM and provenance, verified native hardware and install/rollback. |
