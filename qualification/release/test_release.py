"""Exact-source channel dispatch, disposable test signers only."""
import os
import json
import tarfile
from pathlib import Path
import re
import subprocess
import sys
import tempfile

import install as installer
import package as pkg
from test_package import main as development_fixture, rejected, sign

# Preserve an immutable qualified development source for regression when the
# product moves to a numeric version. Never promote these historical bytes.
DEVELOPMENT_REF = "dace0fb0945b30dc3c690ce38a17a0ca183f81fc"


def exact_version(ref):
    if not re.fullmatch(r"[0-9a-f]{40}", ref):
        raise ValueError("exact full source commit required")
    content = pkg.command("git", "show", ref + ":main.go").decode()
    versions = re.findall(r'^const version = "([^"]+)"$', content, re.M)
    if len(versions) != 1:
        raise ValueError("expected exactly one source version")
    return versions[0]


def stable_candidate(ref, version):
    pkg.version_names(version, "stable")
    with tempfile.TemporaryDirectory(prefix="gcadm-exact-stable-fixture-") as tmp:
        d = Path(tmp)
        a, b = d / "first", d / "repeat"
        pkg.build(ref, a, "stable", version)
        pkg.build(ref, b, "stable", version)
        names = sorted(p.name for p in a.iterdir())
        assert len(names) == 5 and names == sorted(p.name for p in b.iterdir())
        for n in names:
            assert pkg.bounded(a / n) == pkg.bounded(b / n)
        for name in pkg.version_names(version, "stable")[:-1]:
            data = pkg.bounded(a / name)
            pkg.verify_archive_identity(data, "stable")
            with tarfile.open(a / name, "r:gz") as t:
                for path, expected in pkg.IDENTITY_HASHES.items():
                    assert pkg.digest(t.extractfile(path).read()) == expected
        print("PASS exact numeric-version candidate reproducible, all platforms and approved identity")
        key = d / "fixture-key"
        subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(key)],
                       check=True, capture_output=True, timeout=10)
        trust = d / "fixture-trust"
        trust.write_text('fixture namespaces="' + pkg.STABLE_NAMESPACE + '" ' + key.with_suffix(".pub").read_text())
        def verify():
            return pkg.verify(a, trust, "fixture", ref, channel="stable", expected_version=version)
        rejected(verify)
        sign(a, key, pkg.NAMESPACE); rejected(verify)
        sign(a, key, pkg.STABLE_NAMESPACE); verify()
        rejected(pkg.verify, a, trust, "fixture", ref)
        rejected(pkg.verify, a, trust, "fixture", "0" * 40, None, "stable", version)
        target = pkg.version_names(version, "stable")[0]
        artifact = a / target
        orig = artifact.read_bytes(); artifact.write_bytes(orig + b"tampered")
        rejected(verify); artifact.write_bytes(orig)
        # Even a fixture-signed archive with updated manifest hashes must
        # fail if the approved identity is missing or replaced.
        mf = a / pkg.MANIFEST
        manifest = mf.read_bytes()
        for mode in ("missing", "tampered", "unexpected"):
            with tarfile.open(artifact, "r:gz") as t:
                members = {m.name: (t.extractfile(m).read(), m.mode) for m in t}
            if mode == "missing":
                del members["identity/app-icon.svg"]
            elif mode == "tampered":
                members["identity/app-icon.svg"] = (b"<svg/>", 0o644)
            else:
                members["identity/other.svg"] = (b"<svg/>", 0o644)
            changed = pkg.archive(members); artifact.write_bytes(changed)
            obj = json.loads(manifest)
            obj["files"][target] = {"sha256": pkg.digest(changed), "bytes": len(changed)}
            mf.write_bytes(pkg.canonical(obj)); sign(a, key, pkg.STABLE_NAMESPACE)
            rejected(verify)
            artifact.write_bytes(orig)
        mf.write_bytes(manifest); sign(a, key, pkg.STABLE_NAMESPACE); verify()
        print("PASS fixture-signed missing, modified and unexpected identity refused")
        prefix = d / "stable-install"
        installer.initialize(prefix, "stable")
        def activate(current):
            return installer.activate(prefix, a, trust, "fixture", ref, current, "stable", version)
        release = activate("none")
        assert installer.status(prefix, "stable") == release
        assert subprocess.check_output([str(prefix / "current/gc-adm"), "version"], text=True, timeout=5).strip() == version
        for path, expected in pkg.IDENTITY_HASHES.items():
            assert pkg.digest((prefix / "current" / path).read_bytes()) == expected
        rejected(activate, "none")
        installer.deactivate(prefix, release, "stable")
        retained = prefix / release / "identity/app-icon.svg"
        icon = retained.read_bytes(); retained.write_bytes(b"modified")
        rejected(activate, "none")
        assert installer.status(prefix, "stable") == "none"
        retained.write_bytes(icon)
        assert activate("none") == release
        installer.deactivate(prefix, release, "stable")
        assert installer.status(prefix, "stable") == "none"
    assert not d.exists()
    print("EXACT_STABLE_CANDIDATE_FIXTURE_PASS; no owner signature, release, or default installation")


def main(ref):
    os.umask(0o077)
    version = exact_version(ref)
    if version.endswith("-dev"):
        pkg.version_names(version, "development")
        development_fixture(ref)
    else:
        pkg.version_names(version, "stable")
        development_fixture(DEVELOPMENT_REF)
        stable_candidate(ref, version)


if __name__ == "__main__":
    assert len(sys.argv) == 2
    main(sys.argv[1])
