# Representative live HTTPS qualification

December 3, 2026 CST. Native CLI-ADM 0.6.3-dev Linux AMD64 executable,
previously qualified from source 186129b, identical native runtime to
protected main eacec2f. Artifact SHA-256 manifest checked before execution.
Two bounded public-provider cases passed on the authorized development laptop.
Neither downloaded object was executed. No account credential, production
queue, remote write, installation or new runtime dependency.

## Public owner object

Public GitHub raw LICENSE at immutable commit
98cfc8798de42e91978e0e48f1bdbf216db26b62.
Expected SHA-256 independently derived from the local Git object:
cf6d03d1d5b1a0bf28ce369c3df4a9386ca5fe1449014a2f540a8d21181a10f6.
Exact bytes matched; repeat refused to overwrite and preserved the output.
Small-file case only, not active four-way segmentation.

## Public source distribution, segmented crash recovery

Publisher checksum: https://go.dev/dl/
Object: https://dl.google.com/go/go1.26.11.src.tar.gz
Size: 34192889 bytes. Expected SHA-256:
d44101b0ff27ed2a4c75ad46c17b9c74359209e2eb2ca7c9df6cb4fdb68e1969.

A one-byte HTTPS range probe returned 206, exact Content-Range and strong
ETag. Four range workers, 1 MiB chunks, 40 MiB maximum, one retry per request,
30-second request timeout, initial shared cap 2048 KiB/s. The private
fixture killed only its own CLI process after observing four 1 MiB staged
segments with matching sidecar SHA-256 values. No final output existed.
The fixture modified one byte of its own first segment without modifying
the sidecar. On restart, with identical chunk size/URL/digest and cap
4096 KiB/s, polling confirmed three intact segments retained their
inode, modification time and digest while the altered segment was replaced
and matched its original digest. The final 34192889-byte archive matched the
official publisher hash. Progress reached 100%, verified publication removed
the recovery directory, repeat download refused the existing output, and
the verified archive was deleted. Only sanitized local test logs retained.
Resumed execution reported 8.08s; this was rate-limited, not a benchmark.

## Reproduction boundary

Use a reviewed executable with independently verified artifact SHA-256,
a fresh owner-only scratch directory, and an explicitly approved source
object with independent checksum and expected size. Recheck the provider's
range and strong validator support. Example (do not use a real download):

```sh
gc-adm get --threads 4 --chunk-mib 1 --max-mib 40 \
  --timeout 30s --retries 1 --rate-kib 2048 --progress \
  --sha256 d44101b0ff27ed2a4c75ad46c17b9c74359209e2eb2ca7c9df6cb4fdb68e1969 \
  --out /absolute/private/scratch/source.tar.gz \
  https://dl.google.com/go/go1.26.11.src.tar.gz
```

For a controlled interruption, supervise only the process launched for this
test; do not kill by executable name or affect unrelated transfers. Check
staged part files and their SHA-256 sidecars independently; status counts
staged data but does not verify it. Resume with the same URL, chunk size,
checksum and destination. Only a disposable fixture may deliberately alter
a staged file. Verify final size and SHA-256 independently; failure blocks
acceptance. Remove only the test's verified scratch files. No CI calls to
the public provider: the live exercise is opt-in and bounded.

This is representative live HTTPS acceptance, not exhaustive real-provider,
authenticated HTTPS, WebDAV, Metalink/mirror, FTP/FTPS, performance, production
MIPS, signing or Stable qualification.
