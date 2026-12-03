# Roadmap

- Phase 1: native HTTP(S), safe ranges and resume — initial development implementation on main f7ba3fa.
- Phase 2: durable queue, progress, bounded resources and safe recovery — merged PR #2 on protected main 3ec3179, hosted CI passed.
- Phase 3: scoped local API/MCP, active pause/resume and session-local disk admission — isolated 0.3.0-dev candidate, 26 local tests. Mesh, client interoperability and cross-process reservations open.
- Phase 4: authenticated HTTPS and ordered checksum-bound mirror failover — 0.4.0-dev local candidate; additional protocols, real-service qualification and P2P/media remain open.
- Phase 5: release qualification — independent protocol/failure tests, hardware and filesystem acceptance, signed artifacts, secure installation and rollback, governing documentation and MIPS acceptance.

No official Stable version exists. Do not imply parity with established download managers before comparative qualification. Track current issues and PRs in GitHub; task obligations in Vikunja.

Phase 4 update: 0.5.0-dev local candidate adds bounded Metalink v4 and WebDAV discovery. FTP/FTPS/SFTP, media/P2P and broader live interoperability remain open.

0.6.0-dev local candidate: cooperative cross-process resource admission and anonymous FTP/explicit FTPS implemented. No published release or live provider acceptance.

0.6.1-dev: physical Android ARM64 CLI qualification and no-overwrite publication fix. Protected main and Stable remain unchanged.
