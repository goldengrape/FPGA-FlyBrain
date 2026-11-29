import hashlib, json, sys
from pathlib import Path

def generate_manifest(root, ordered_paths):
    root = Path(root).resolve()
    if not ordered_paths:
        raise ValueError("edition requires at least one manuscript file")
    seen, items = set(), []
    for order, name in enumerate(ordered_paths, 1):
        path = Path(name)
        if (path.is_absolute() or "\\" in name or ".." in path.parts
                or name.startswith("./") or name in ("", ".")):
            raise ValueError(f"invalid relative path: {name}")
        resolved = (root / path).resolve()
        try:
            canonical = resolved.relative_to(root).as_posix()
        except ValueError:
            raise ValueError("path escapes project root")
        if canonical != name or canonical in seen:
            raise ValueError(f"noncanonical/duplicate path: {name}")
        seen.add(canonical)
        raw = resolved.read_bytes()
        raw.decode("utf-8")
        items.append({"order": order, "path": path.as_posix(),
                      "bytes": len(raw),
                      "file_sha256": hashlib.sha256(raw).hexdigest()})
    doc = {"schema": "edition-content-manifest/v1", "files": items}
    encoded = (json.dumps(doc, ensure_ascii=False, sort_keys=True,
                          separators=(",", ":")) + "\n").encode("utf-8")
    return doc, hashlib.sha256(encoded).hexdigest()

if __name__ == "__main__":
    manifest, root_sha = generate_manifest(sys.argv[1], sys.argv[2:])
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    print("MANUSCRIPT_SHA256=" + root_sha)
