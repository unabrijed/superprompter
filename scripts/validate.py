"""Offline structural checks. Run with Python 3.10+."""
import json
import re
import tempfile
from pathlib import Path
from xml.etree import ElementTree
from package import build, ROOT


def check(condition, message):
    if not condition:
        raise ValueError(message)


def links(source, root):
    for raw in re.findall(r'\]\(([^)]+)\)', source.read_text()):
        if raw.startswith(("https://", "http://", "mailto:")):
            continue
        path, _, anchor = raw.partition("#")
        dest = (source.parent / path).resolve() if path else source
        check(dest.is_relative_to(root) and dest.exists(), f"{source}: {raw}")
        if anchor:
            titles = re.findall(r'^#+ (.+)$', dest.read_text(), re.M)
            ids = [re.sub(r'[^\w -]', '', t.lower()).replace(" ", "-") for t in titles]
            check(anchor in ids, f"{source}: missing #{anchor}")


for folder in (".", "docs", "evals", "examples", "references", ".github", ".github/ISSUE_TEMPLATE"):
    for md in (ROOT / folder).glob("*.md"):
        links(md, ROOT)
for svg in (ROOT / "assets").glob("*.svg"):
    ElementTree.parse(svg)
with tempfile.TemporaryDirectory() as tmp:
    dest = Path(tmp) / "plugin"
    skill = build(dest)
    manifest = json.loads((dest / "plugin.json").read_text())
    check(manifest == json.loads((dest / ".claude-plugin/plugin.json").read_text()), "manifest mismatch")
    name = manifest["name"]
    check(name == "super-prompter" and re.fullmatch(r'\d+\.\d+\.\d+', manifest["version"]), "identity")
    main = (skill / "SKILL.md").read_text()
    check(main.startswith(f"---\nname: {name}\ndescription: ") and "\n---\n" in main, "front matter")
    check("$" + name in (skill / "agents/openai.yaml").read_text(), "invocation")
    for md in skill.rglob("*.md"):
        links(md, skill)
    for guide in (skill / "references").glob("*.md"):
        check(f"(references/{guide.name})" in main, f"unrouted {guide.name}")
print("OK: links, anchors, SVG syntax, skill identity, routes and local plugin build")
