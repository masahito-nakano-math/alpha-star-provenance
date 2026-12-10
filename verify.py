"""Check this record's bytes and optionally replay the archived r7 certificate."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile


ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / "evidence"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def require_match(actual, expected, label):
    if actual != expected:
        raise ValueError(f"{label} does not match the recorded value")


def verify_release_manifest():
    rows = (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    for row in rows:
        digest, name = row.split("  ", maxsplit=1)
        require_match(sha256((ROOT / name).read_bytes()), digest, name)
    print(f"Release manifest: {len(rows)} files verified")


def verify_october(october):
    frozen = october["later_private_chat_record"]["attachments"][0]
    frozen_path = EVIDENCE / frozen["included_path"]
    require_match(frozen_path.stat().st_size, frozen["byte_count"], frozen_path.name)
    require_match(sha256(frozen_path.read_bytes()), frozen["sha256"], frozen_path.name)
    manifest = october["source_manifest"]
    with zipfile.ZipFile(frozen_path) as archive:
        manifest_bytes = archive.read(manifest["archive_member"])
        require_match(sha256(manifest_bytes), manifest["sha256"], "Lean source manifest")
        sources = json.loads(manifest_bytes)
        require_match(len(sources), manifest["entries"], "Lean manifest entry count")
        for name, digest in sources.items():
            require_match(sha256(archive.read(manifest["source_root"] + name)), digest, name)
    excerpts = frozen_path.parent / "source-excerpts"
    for path in sorted(excerpts.rglob("*.lean")):
        name = path.relative_to(excerpts).as_posix()
        require_match(sha256(path.read_bytes()), sources[name], name)
    stdout = october["windows_stdout"]
    stdout_path = EVIDENCE / stdout["included_path"]
    require_match(sha256(stdout_path.read_bytes()), stdout["sha256"], stdout_path.name)
    print(f"October: frozen archive, {len(sources)} Lean sources, excerpts and stdout verified")


def verify_november(november, replay):
    origin_path = EVIDENCE / november["origin_record"]
    origin = json.loads(origin_path.read_bytes())
    require_match(origin["commit"], november["commit"], "r7 commit identifier")
    for name, digests in origin["files"].items():
        data = (origin_path.parent / name).read_bytes()
        require_match(sha256(data), digests["sha256"], name)
        git_header = f"blob {len(data)}\0".encode("ascii")
        git_digest = hashlib.sha1(git_header + data, usedforsecurity=False).hexdigest()
        require_match(git_digest, digests["git_blob_sha1"], name)
    print(f"November: {len(origin['files'])} r7 Git blobs verified")
    if replay:
        replay_r7(origin_path.parent)


def replay_r7(r7):
    with tempfile.TemporaryDirectory(prefix="alpha-star-r7-") as directory:
        script = Path(directory) / "numeric_certificate.py"
        shutil.copyfile(r7 / script.name, script)
        subprocess.run([sys.executable, "-I", str(script)], check=True, cwd=directory)
        # The historical script writes text using the platform's line endings.
        expected = (r7 / "results.json").read_text(encoding="utf-8")
        actual = script.with_name("results.json").read_text(encoding="utf-8")
        require_match(actual, expected, "r7 numerical results")
    print("r7 numerical certificate reproduced")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay-r7", action="store_true", help="run the archived numerical certificate")
    args = parser.parse_args()
    verify_release_manifest()
    provenance = json.loads((EVIDENCE / "provenance.json").read_bytes())
    verify_october(provenance["october"])
    verify_november(provenance["november"], args.replay_r7)


if __name__ == "__main__":
    main()
