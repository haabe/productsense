"""Read changed paths on stdin; print the eval cases they can affect, space-separated."""
import sys

ALL = ["capture-hunch", "no-trigger-debugging", "solution-shaped", "dam-parks", "read-quick", "export-refused"]
BY_SKILL = {
    "sense": ["capture-hunch", "no-trigger-debugging", "solution-shaped", "dam-parks"],
    "read": ["read-quick"],
    "export": ["export-refused"],
    "probe": [], "review": [], "setup": [],
}

cases = []
for path in (line.strip() for line in sys.stdin):
    parts = path.split("/")
    if not path or parts[-1].endswith(".md") and parts[0] not in ("skills", "agents", "shared", "evals"):
        continue  # README, CHANGELOG, AGENTS.md and other docs
    if parts[0] in ("shared", "agents", "hooks") or path == ".claude-plugin/plugin.json":
        cases += ALL
    elif parts[0] == "skills" and len(parts) > 1:
        cases += BY_SKILL.get(parts[1], ALL)
    elif parts[0] == "evals" and len(parts) > 2:
        cases.append(parts[1])
print(" ".join(dict.fromkeys(c for c in cases if c in ALL)))
