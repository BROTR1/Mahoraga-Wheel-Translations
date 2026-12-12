"""Validate translation-only contributions. No third-party dependencies."""
import argparse
import base64
import collections
import json
import os
import re
import sys
import urllib.request
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_BYTES = 512 * 1024
LOCALE = re.compile(r"[a-z]{2,3}_[a-z]{2,3}\.json\Z")
FORMAT = re.compile(r"%(?:\d+\$)?[sdif]|%%|§[0-9a-fk-or]", re.I)

def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key: " + key)
        result[key] = value
    return result

def parse(raw):
    if len(raw) > MAX_BYTES:
        raise ValueError("File exceeds size limit")
    obj = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_pairs)
    if not isinstance(obj, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in obj.items()):
        raise ValueError("Expected a JSON object of string keys and values")
    return obj

def signature(value):
    return FORMAT.findall(value)

def validate(reference, candidate):
    errors = []
    for key in sorted(reference.keys() - candidate.keys()):
        errors.append("Missing key: " + key)
    for key in sorted(candidate.keys() - reference.keys()):
        errors.append("Unexpected key: " + key)
    for key in sorted(reference.keys() & candidate.keys()):
        source, target = reference[key], candidate[key]
        if source.strip() and not target.strip():
            errors.append("Empty translation: " + key)
        if signature(source) != signature(target):
            errors.append("Formatting placeholders differ: " + key)
        if source.count("\n") != target.count("\n"):
            errors.append("Line break count differs: " + key)
        if any(ord(c) < 32 and c not in "\n\t\r" for c in target):
            errors.append("Unexpected control character: " + key)
    return errors

def api(path):
    request = urllib.request.Request("https://api.github.com" + path, headers={
        "Authorization": "Bearer " + os.environ["GH_TOKEN"],
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "BROTR-translation-validator"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)

def check_pr(reference):
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
    pr = event["pull_request"]
    repo = event["repository"]["full_name"]
    if repo != "BROTR1/Mahoraga-Wheel-Translations":
        raise ValueError("Unexpected repository")
    if pr["changed_files"] < 1 or pr["changed_files"] > 30:
        raise ValueError("Expected 1–30 changed translation files")
    number = int(pr["number"])
    pr_path = "/repos/" + repo + "/pulls/" + str(number)
    def require_same_revision():
        latest = api(pr_path)
        if latest["head"]["sha"] != pr["head"]["sha"] or latest["base"]["sha"] != pr["base"]["sha"] or latest["changed_files"] != pr["changed_files"]:
            raise ValueError("Pull request changed during validation; rerun the check")
    require_same_revision()
    files = api(pr_path + "/files?per_page=100")
    if len(files) != pr["changed_files"]:
        raise ValueError("Changed file list is incomplete or PR changed during check")
    # Reject changes to workflows, scripts, docs, the reference, or non-locale paths.
    for entry in files:
        name = entry["filename"]
        if not LOCALE.fullmatch(name) or name == "en_us.json" or entry["status"] not in ("added", "modified"):
            raise ValueError("Only added/modified locale JSON files are allowed: " + name)
    head_repo = pr["head"]["repo"]["full_name"]
    head_sha = pr["head"]["sha"]
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", head_repo) or not re.fullmatch(r"[a-f0-9]{40}", head_sha):
        raise ValueError("Invalid PR head")
    all_errors = []
    for entry in files:
        name = entry["filename"]
        item = api("/repos/" + head_repo + "/contents/" + urllib.parse.quote(name) + "?ref=" + head_sha)
        if item.get("type") != "file" or item.get("encoding") != "base64" or item.get("size", MAX_BYTES + 1) > MAX_BYTES:
            raise ValueError("Invalid translation file: " + name)
        raw = base64.b64decode(item["content"])
        errors = validate(reference, parse(raw))
        all_errors.extend(name + ": " + e for e in errors)
    require_same_revision()
    return all_errors

def self_test():
    reference = {"a": "Hello %s\n", "b": "§a100%%"}
    assert validate(reference, dict(reference)) == []
    assert validate(reference, {"a": "Hi %d", "b": "100"})
    assert validate(reference, {"a": "Hello %s\n"})
    try:
        parse(b'{"a":"x","a":"y"}')
    except ValueError:
        pass
    else:
        raise AssertionError("duplicate not rejected")
    assert validate(reference, {"a": "Hello %s\n", "b": "§a100%%", "extra": "x"})
    assert validate(reference, {"a": "Hello %s\n", "b": ""})
    real_reference = parse((ROOT / "en_us.json").read_bytes())
    assert len(real_reference) == 950
    assert validate(real_reference, dict(real_reference)) == []
    print("Self-tests passed; English reference keys:", len(real_reference))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("files", nargs="*")
    parser.add_argument("--pull-request", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    reference = parse((ROOT / "en_us.json").read_bytes())
    errors = []
    if args.pull_request:
        errors = check_pr(reference)
    else:
        for file in args.files:
            errors.extend(file + ": " + e for e in validate(reference, parse(Path(file).read_bytes())))
        if not args.files:
            raise ValueError("Supply one or more locale files")
    # Do not interpret candidate text as shell commands or workflow annotations.
    for error in errors[:100]:
        print(repr(error))
    print("Validation:", "FAILED (" + str(len(errors)) + " issues)" if errors else "PASSED", "| reference keys:", len(reference))
    return bool(errors)

if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:
        print("Validation failed:", repr(str(error)))
        sys.exit(1)
