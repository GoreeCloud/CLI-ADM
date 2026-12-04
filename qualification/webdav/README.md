# Independent WebDAV acceptance (disposable)
December 4, 2026: locally installed rclone 1.76.0 snap revision 611
(third-party snap publisher; not a release dependency) ran as a read-only
server in Bubblewrap with no host home, external network or existing
rclone configuration. Only its binary, reviewed CLI-ADM binary, standard
system files and fixture code were visible. Temporary TLS certificate
was trusted only in the fixture process and child environment. Two direct
children (file and folder), one nested file, fictional Basic credentials.
Verified unauthenticated denial, Depth 1 direct children, file metadata,
exact credential URL mismatch refusal, exact file SHA-256, no-clobber
and preserved server bytes. Scratch data and process removed.
Initial certificate generation failed because the isolated filesystem
had no default OpenSSL configuration; explicit empty config corrected it.
Run fixture.py only in the documented isolated environment, with
/rclone pointing to a reviewed independent server binary, /work/gc-adm
the exact candidate, Python/OpenSSL and a disposable writable /tmp.
No actual OpenCloud account or production service tested. Do not use
real credentials or expose the listener. No rclone code is redistributed.

## Independent live authenticated discovery — December 4, 2026

Exact unsigned candidate d1b712706b72d3013269a4913ce936782a27113e,
Linux AMD64 binary matched to its native package and manifest
SHA-256 af941cb581967b7de236a2b1f1ff4ac1f571b7df0f65af2f1f0a5bc8753ade67.
Public provider documents fictional test credentials and HTTPS access:
https://www.dlp-test.com/WebDAV_pub/ . Independent TLS Depth:0 PROPFIND
returned 401 anonymously and 207 with the published test credentials.
Native Depth:1 listing then exited zero and parsed three direct children.
Only the count was retained; no third-party file was retrieved, no writes
performed, and the disposable credential file was removed. This qualifies
live authenticated discovery, not live authenticated file retrieval,
OpenCloud interoperability or all WebDAV providers.

OpenCloud-specific preflight verified an isolated synthetic collection
and independent authenticated adapter readback. A scoped password-protected
temporary share request was refused HTTP 403; post-attempt permission
inventory showed no new link. No production credential export, account
creation or security-policy change. Keep this provider limitation open.
