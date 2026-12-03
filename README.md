# GoreeCloud CLI Advanced Download Manager

**Development preview 0.1.0-dev — Linux.** Native, open-source, local-first download manager for general authorized file retrieval. MIT licensed. No hosted control plane, third-party download engine or external Go module dependencies.

## Build

Go 1.23 or later on Linux, using a maintained Go toolchain.

```sh
git clone https://github.com/GoreeCloud/CLI-ADM.git
cd CLI-ADM
go test -race ./...
CGO_ENABLED=0 go build -trimpath -o gc-adm .
./gc-adm version
```

## Use

Options precede URLs. Examples are illustrative, not live test endpoints.

```sh
./gc-adm get --threads 16 --out archive.zip https://example.org/archive.zip
./gc-adm get --jobs 4 --threads 8 --dir ./downloads --list urls.txt
./gc-adm get --rate-kib 2048 --retries 5 --out image.iso https://example.org/image.iso
./gc-adm get --sha256 EXPECTED_64_HEX_DIGEST --out image.iso https://example.org/image.iso
./gc-adm status image.iso
./gc-adm get --json --list - < urls.txt
./gc-adm get --help
```

Create destination directories first. Repeat the same command, same URL and chunk size after interruption to reuse complete, hash-checked segments. Worker count may change. Without a valid strong ETag and correct byte-range behavior, transfers fall back to a full stream and restart from zero; no unsafe partial resume. Changed object identity is refused rather than silently combined. Inspect the owner-only OUTPUT.gcadm work directory before manually removing abandoned recovery state. Do not delete active work or download untrusted executable content without verification. Repeating a completed download will not overwrite it.

## Current capabilities

- Concurrent HTTP byte-range workers (1–32 per file) and multi-file jobs (1–16; product capped at 128).
- Retry with bounded exponential delay, configurable segment size and HTTP request timeout.
- Shared transfer throttling, batch URL input, explicit output names, JSON result records, Ctrl-C cancellation and local recovery status.
- Strong ETag, exact Content-Range, final URL and byte count validation on segmented transfers; hash-checked persisted chunks.
- SHA-256 output and optional expected digest, owner-only temporary storage, Linux per-target flock, atomic no-clobber hard-link publication and directory sync.
- HTTPS and certificate verification by default; explicit opt-in to HTTP, no HTTPS downgrade, no URL userinfo, no telemetry, no implicit proxy or persistent cookie jar. URL query values are not recorded in recovery metadata; URL hashes and server ETags are local. Use stdin list for sensitive signed URLs rather than shell arguments. Avoid logging sensitive destination paths.
- HTTP/HTTPS for arbitrary directly accessible byte content (archives, ISO, documents, media, software, backups, etc.). It cannot retrieve every website, private resource or unsupported protocol.

## Limitations and security

This is not Stable. Native Linux filesystems with hard-link, flock and directory fsync support are required. Work directories occupy roughly twice final file size during assembly; no free-space preflight yet. Interrupted full-stream transfers restart. A server with a dishonest ETag can provide inconsistent bytes; obtain an independently trusted expected SHA-256 for sensitive downloads. Do not run elevated; destination parent must be trusted. No DRM or access-control bypass. No automatic execution or extraction. HTTPS certificate validation uses system roots. No remote API or network listener. Downloads are initiated by the local OS principal; private/internal destinations are intentionally accessible to that principal.

## Planned

1. Live per-job progress, ETA, speed, persistent queue, explicit pause/cancel/reorder, disk budgeting and retry classification.
2. Safe mirror selection with trusted digest, authenticated sources and scoped credentials, FTP/FTPS/SFTP, WebDAV, Metalink, BitTorrent/magnet (explicit P2P consent), authorized HLS/DASH media, verified optional adapters.
3. Signed releases, SBOM/provenance, Linux amd64/arm64 installation qualification, packaging and further filesystem/fault-injection tests.
4. MIPS: GoreeCloud UI terminal accessibility and verified design conventions; Mesh scoped integration; Identity authorization before any remote API; GoreeShield privacy controls and Wardveil verified security scanning hooks. No integration is claimed until tested.

See SECURITY.md for threat boundaries. Report issues without private URLs or credentials.
