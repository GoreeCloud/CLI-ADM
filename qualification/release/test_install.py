"""Private installation/rotation fixture; called by test_package.py."""
import os
import io
import json
import tarfile
from pathlib import Path
import subprocess

import install as installer
import package as pkg


def branded_fixture(d, label, source_ref):
    """Build actual synthetic committed source with approved identity.

    Never rewrite or relabel historical signed archives. Fixture refs and
    signing keys are disposable and are not release provenance.
    """
    source = d / (label + "-source")
    source.mkdir(mode=0o700)
    with tarfile.open(fileobj=io.BytesIO(pkg.command("git", "archive", "--format=tar", source_ref)), mode="r:") as t:
        assert all(m.isfile() or m.isdir() for m in t)
        t.extractall(source, filter="data")
    tool = source / "qualification/release/package.py"
    tool.parent.mkdir(parents=True, exist_ok=True)
    tool.write_bytes((pkg.ROOT / "qualification/release/package.py").read_bytes())
    (source / "identity").mkdir(exist_ok=True)
    for name in pkg.IDENTITY_HASHES:
        (source / name).write_bytes((pkg.ROOT / name).read_bytes())
    # Label the source explicitly; never present a fixture as protected source.
    (source / "QUALIFICATION-FIXTURE.txt").write_text("Disposable " + label + " from " + source_ref + "\n")
    env = dict(os.environ, GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL="/dev/null",
               GIT_CONFIG_COUNT="0", GIT_AUTHOR_NAME="Fixture", GIT_AUTHOR_EMAIL="fixture@example.invalid",
               GIT_COMMITTER_NAME="Fixture", GIT_COMMITTER_EMAIL="fixture@example.invalid")
    def git(*args):
        return subprocess.check_output(["git", "-c", "core.hooksPath=/dev/null", "-c", "commit.gpgsign=false", *args], cwd=source, env=env)
    git("init", "-q"); git("add", "."); git("commit", "-qm", "Synthetic branded installation qualification only")
    ref = git("rev-parse", "HEAD").decode().strip()
    bundle = d / (label + "-package")
    subprocess.run(["python3", "-B", str(tool), "build", "--source-ref", ref, "--output", str(bundle)],
                   check=True, timeout=240)
    return bundle, ref


def exercise(d, bundle, old_key, new_key, trust, ref, rejected, sign):
    prior_ref = "6221190abf37a4f1e5e6dddc04c0c350583f07c6"
    if ref == prior_ref:
        prior_ref = "33459e5d03c4371dc5ac906702e23ab80b9d0672"
    # Historical signed bytes remain readable but cannot be activated.
    legacy, legacy_ref = bundle, ref
    sign(legacy, old_key)
    pkg.verify(legacy, trust, "fixture", legacy_ref)
    prior, prior_ref = branded_fixture(d, "prior", prior_ref)
    bundle, ref = branded_fixture(d, "next", ref)
    sign(prior, old_key)
    sign(bundle, new_key)
    old_line = 'fixture namespaces="' + pkg.NAMESPACE + '" ' + old_key.with_suffix(".pub").read_text()
    new_line = 'fixture namespaces="' + pkg.NAMESPACE + '" ' + new_key.with_suffix(".pub").read_text()
    trust.write_text(old_line + new_line)
    prefix = d / "install"
    installer.initialize(prefix)
    rejected(installer.initialize, prefix)
    assert installer.status(prefix) == "none"
    # A separate sentinel represents unrelated user data; never pass it in.
    sentinel = d / "untouched"
    sentinel.write_text("preserve")
    def activate(b, source, current):
        return installer.activate(prefix, b, trust, "fixture", source, current)
    # A correctly signed, iconless legacy archive must be rejected by the
    # real activation API, with no pointer change or staged release.
    legacy_names = pkg.version_names(json.loads((legacy / pkg.MANIFEST).read_bytes())["version"])
    legacy_data = pkg.bounded(legacy / legacy_names[0])
    with tarfile.open(fileobj=io.BytesIO(legacy_data), mode="r:gz") as t:
        legacy_branded = all(n in t.getnames() for n in pkg.IDENTITY_HASHES)
    if not legacy_branded:
        rejected(activate, legacy, legacy_ref, "none")
        assert installer.status(prefix) == "none"
        assert {p.name for p in prefix.iterdir()} == {"marker", "lock"}
        print("PASS archival iconless signature valid; activation denied")
    # Tamper a nonlocal target and sign the revised manifest: all targets
    # must carry the official identity, not just the selected executable.
    manifest_path = bundle / pkg.MANIFEST
    original_manifest = manifest_path.read_bytes()
    manifest = json.loads(original_manifest)
    other = pkg.version_names(manifest["version"])[2]  # Android, never local Linux
    other_path = bundle / other
    original_archive = other_path.read_bytes()
    with tarfile.open(fileobj=io.BytesIO(original_archive), mode="r:gz") as t:
        members = {m.name: (t.extractfile(m).read(), m.mode) for m in t}
    for variant in ("missing", "modified"):
        changed = dict(members)
        if variant == "missing":
            del changed["identity/app-icon.svg"]
        else:
            changed["identity/monochrome.svg"] = (b"<svg/>", 0o644)
        bad_archive = pkg.archive(changed)
        other_path.write_bytes(bad_archive)
        manifest["files"][other] = {"sha256": pkg.digest(bad_archive), "bytes": len(bad_archive)}
        manifest_path.write_bytes(pkg.canonical(manifest))
        sign(bundle, new_key)
        rejected(activate, bundle, ref, "none")
        assert installer.status(prefix) == "none"
        assert {p.name for p in prefix.iterdir()} == {"marker", "lock"}
    other_path.write_bytes(original_archive)
    manifest_path.write_bytes(original_manifest)
    sign(bundle, new_key)
    print("PASS fixture-signed nonlocal missing/modified identity denied without staging")
    old = activate(prior, prior_ref, "none")
    assert installer.status(prefix) == old
    assert subprocess.check_output([str(prefix / "current/gc-adm"), "version"], text=True, timeout=5).strip() == "0.6.3-dev"
    rejected(activate, bundle, ref, "none")
    assert installer.status(prefix) == old
    new = activate(bundle, ref, old)
    assert new != old and installer.status(prefix) == new
    assert (prefix / old / "gc-adm").is_file()
    for path, expected in pkg.IDENTITY_HASHES.items():
        assert pkg.digest((prefix / "current" / path).read_bytes()) == expected
    assert subprocess.check_output([str(prefix / "current/gc-adm"), "version"], text=True, timeout=5).strip() == "0.6.3-dev"
    print("PASS verified initial install, compare-and-swap upgrade and retained previous release")
    assert activate(prior, prior_ref, new) == old
    assert installer.status(prefix) == old
    assert activate(bundle, ref, old) == new
    # Revocation fixture: independent trust file changes, not bundled trust.
    trust.write_text(new_line)
    rejected(activate, prior, prior_ref, new)
    assert installer.status(prefix) == new
    print("PASS explicit signed rollback and revoked-signer rollback refusal")
    # Restore dual trust only within the disposable fixture.
    trust.write_text(old_line + new_line)
    binary = prefix / old / "gc-adm"
    original = binary.read_bytes()
    binary.write_bytes(original + b"tampered")
    rejected(activate, prior, prior_ref, new)
    assert installer.status(prefix) == new
    binary.write_bytes(original)
    icon = prefix / old / "identity/monochrome.svg"
    original_icon = icon.read_bytes()
    icon.write_bytes(b"modified")
    rejected(activate, prior, prior_ref, new)
    assert installer.status(prefix) == new
    icon.write_bytes(original_icon)
    print("PASS retained approved identity tamper denied")
    with installer.locked(prefix):
        rejected(installer.status, prefix)
    rejected(installer.deactivate, prefix, old)
    assert installer.status(prefix) == new
    installer.deactivate(prefix, new)
    assert installer.status(prefix) == "none"
    assert (prefix / old / "gc-adm").is_file() and (prefix / new / "gc-adm").is_file()
    assert sentinel.read_text() == "preserve"
    print("PASS modified retained release, concurrent lock and stale removal refused; safe deactivation preserves retained files")
    # Never write any archive member to a filesystem during these negatives.
    _, data = pkg.verify(bundle, trust, "fixture", ref, selected_target=installer.local_target())
    files = installer.package_files(data, installer.local_target())
    bad = {name:(blob, 0o755 if name=="gc-adm" else 0o644) for name,blob in files.items()}
    bad["../escape"] = (b"bad", 0o644)
    rejected(installer.package_files, pkg.archive(bad), installer.local_target())
    bad.pop("../escape")
    bad["gc-adm"] = (b"not an executable",0o755)
    rejected(installer.package_files, pkg.archive(bad), installer.local_target())
    print("PASS archive path and wrong executable architecture refused")
    print("INSTALL_AND_TRUST_ROTATION_FIXTURE_PASS")
