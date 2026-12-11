"""Check this record's bytes and optionally replay the archived r7 certificate."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import urlencode
import zipfile


ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / "evidence"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def git_blob_sha1(data):
    header = f"blob {len(data)}\0".encode("ascii")
    return hashlib.sha1(header + data, usedforsecurity=False).hexdigest()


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
        require_match(git_blob_sha1(data), digests["git_blob_sha1"], name)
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


def verify_hosted_archive_parts(history):
    archive = history["october"]["packed_archive"]
    archive_path = EVIDENCE / archive["released_path"]
    with archive_path.open("rb") as stream:
        for part in archive["parts_in_concatenation_order"]:
            data = stream.read(part["byte_count"])
            require_match(len(data), part["byte_count"], part["source_path"])
            require_match(git_blob_sha1(data), part["git_blob_sha1"], part["source_path"])
        require_match(stream.read(1), b"", "whole archived ZIP accounted for")
    print("Hosted archive binding: all five ZIP parts match their recorded Git blobs")


def github_json(endpoint, *, paginate=False):
    flags = ["--paginate", "--slurp"] if paginate else []
    response = subprocess.run(
        ["gh", "api", endpoint, *flags], stdout=subprocess.PIPE, check=True
    )
    return json.loads(response.stdout)


def verify_hosted_activity(history):
    repository = f"repos/{history['original_repository']}"
    october = history["october"]
    november = history["november"]
    for row in (october, november):
        activity = row["activity"]
        query = urlencode({"ref": activity["ref"], "per_page": 100, "direction": "asc"})
        pages = github_json(f"{repository}/activity?{query}", paginate=True)
        activities = {item["id"]: item for page in pages for item in page}
        expected_rows = [activity]
        if "following_activity" in row:
            expected_rows.append(row["following_activity"])
        for expected in expected_rows:
            actual = activities.get(expected["id"])
            if actual is None:
                raise ValueError(f"GitHub activity {expected['id']} was not returned")
            require_match({key: actual[key] for key in expected}, expected, "GitHub push record")
        head = activity["after"]
        commit = github_json(f"{repository}/git/commits/{head}")
        require_match(commit["sha"], head, "GitHub commit")
        require_match(commit["tree"]["sha"], row["commit_tree_sha1"], "GitHub commit tree")
        print(f"GitHub push confirmed: {activity['timestamp']} / {head}")

    lean_parts = october["packed_archive"]["parts_in_concatenation_order"]
    log = october["retained_windows_log"]
    expectations = [
        (october, "lean/frozen/parts", lean_parts),
        (october, "lean/frozen", [log]),
    ]
    origin = json.loads((EVIDENCE / november["archived_files_manifest"]).read_bytes())
    require_match(november["activity"]["after"], origin["commit"], "r7 stage commitment")
    r7_files = [
        {"source_path": file["original_path"], "git_blob_sha1": file["git_blob_sha1"]}
        for file in origin["files"].values()
    ]
    r7_directory = str(Path(r7_files[0]["source_path"]).parent.as_posix())
    expectations.append((november, r7_directory, r7_files))
    for row, directory, files in expectations:
        ref = row["activity"]["after"]
        contents = github_json(f"{repository}/contents/{directory}?ref={ref}")
        by_path = {entry["path"]: entry for entry in contents}
        for file in files:
            path = file["source_path"]
            require_match(by_path[path]["sha"], file["git_blob_sha1"], path)
            if "byte_count" in file:
                require_match(by_path[path]["size"], file["byte_count"], path)
    print("Original GitHub tree entries verified: five archive parts, one retained log and five r7 files")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay-r7", action="store_true", help="run the archived numerical certificate")
    parser.add_argument(
        "--review-hosted-history",
        action="store_true",
        help="query GitHub's original private activity and file records using the authenticated gh CLI",
    )
    args = parser.parse_args()
    verify_release_manifest()
    provenance = json.loads((EVIDENCE / "provenance.json").read_bytes())
    verify_october(provenance["october"])
    verify_november(provenance["november"], args.replay_r7)
    history = json.loads((EVIDENCE / "github-hosted-history.json").read_bytes())
    verify_hosted_archive_parts(history)
    if args.review_hosted_history:
        verify_hosted_activity(history)


if __name__ == "__main__":
    main()
