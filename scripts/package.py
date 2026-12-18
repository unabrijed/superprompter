"""Build a local plugin from the same files as the standalone skill."""
import json
from pathlib import Path
from shutil import copyfile

ROOT = Path(__file__).resolve().parents[1]


def build(target):
    target.mkdir(parents=True, exist_ok=False)
    manifest = json.loads((ROOT / "packaging/plugin.json").read_text())
    for path in ("plugin.json", ".claude-plugin/plugin.json"):
        out = target / path
        out.parent.mkdir(exist_ok=True)
        out.write_text(json.dumps(manifest, indent=2) + "\n")
    skill = target / "skills" / manifest["name"]
    for src in [ROOT / "SKILL.md", ROOT / "agents/openai.yaml",
                *sorted((ROOT / "references").glob("*.md"))]:
        dest = skill / src.relative_to(ROOT)
        dest.parent.mkdir(parents=True, exist_ok=True)
        copyfile(src, dest)
    return skill


if __name__ == "__main__":
    print(build(ROOT / "dist/super-prompter"))
