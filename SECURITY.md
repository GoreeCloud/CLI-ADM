# Security and privacy

The downloader operates under the invoking Linux user, with no daemon, elevated permissions, remote control or telemetry. A user-supplied URL authorizes a network request; the tool is not a server-side proxy and must not be exposed to untrusted remote callers.

Treat network content, filenames and response headers as untrusted. HTTPS certificate validation is mandatory for HTTPS. Redirect count is limited and HTTPS downgrade denied. No implicit environment proxy, URL credentials or persistent cookies. Signed URLs may still appear in shell history and process arguments; use an owner-only URL list or stdin.

Only use trusted destination directories. Linux flock serializes cooperative callers. Output publishing fails if a destination already exists. Completed chunks are staged with hashes and reused only under identical source/ETag/size/chunk identity. Hashes detect accidental local corruption, not a malicious process with the same OS privileges. A trusted expected SHA-256 is needed for independent origin integrity. A crash may leave recovery files; never remove an active directory. Review retained data before cleanup.

No automatic extraction, execution, malware scanning, DRM bypass or credential delegation. Wardveil integration is planned, not verified. Report vulnerabilities privately via GitHub's security reporting mechanism if enabled; avoid publishing private data.

Queue operations require an explicit owner-only directory and atomically persisted metadata. URLs with query strings are rejected for persistence; paths and URLs are omitted from ordinary queue listings. State is private plaintext, not an encrypted vault. The queue is locked throughout foreground execution. Crash recovery treats existing outputs as uncertain; it never infers verified completion from file existence. Recovery cleanup refuses unknown entries and never recursively deletes a directory. Per-file disk checks do not reserve space across concurrent transfers.
