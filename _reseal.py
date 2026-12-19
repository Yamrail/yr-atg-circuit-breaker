import hashlib, pathlib, subprocess, yaml

root = pathlib.Path(".")
subprocess.run(["git", "add", "-A"], check=True)
subprocess.run(["git", "commit", "-m", "R007 prerelease: fix G-08 and add HUMAN_ONLY release notes"], check=True)
commit_sha = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()

manifest = root / "R007_EVIDENCE_MANIFEST.yaml"
lines = manifest.read_text(encoding="utf-8").splitlines()
lines = [f"source_commit_sha: {commit_sha}" if l.startswith("source_commit_sha:") else l for l in lines]
manifest.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
yaml.safe_load(manifest.read_text(encoding="utf-8"))

entries = []
for p in sorted(root.iterdir()):
    if p.is_file() and p.name not in ("SHA256SUMS", "_reseal.py"):
        entries.append((hashlib.sha256(p.read_bytes()).hexdigest(), p.name))
(root / "SHA256SUMS").write_text("\n".join(f"{h}  {n}" for h, n in entries) + "\n", encoding="utf-8", newline="\n")
for h, n in entries:
    assert hashlib.sha256((root / n).read_bytes()).hexdigest() == h

subprocess.run(["git", "add", "R007_EVIDENCE_MANIFEST.yaml", "SHA256SUMS"], check=True)
subprocess.run(["git", "commit", "-m", f"R007 prerelease: seal SHA256SUMS for {commit_sha[:12]}"], check=True)
final_sha = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
print(f"FINAL_SHA={final_sha}")