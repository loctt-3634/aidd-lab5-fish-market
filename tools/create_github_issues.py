"""Creates labels, issues and sub-issue links on GitHub from tools/backlog.py.

Idempotent: issues already recorded in tools/issue-map.json are skipped.
Usage: python tools/create_github_issues.py <owner/repo>
"""
import json
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(__file__))
from backlog import BACKLOG  # noqa: E402

REPO = sys.argv[1]
MAP_PATH = os.path.join(os.path.dirname(__file__), "issue-map.json")
LABELS = {
    "epic": ("5319e7", "Epic: nhóm chức năng lớn"),
    "story": ("1d76db", "Story: gom các sub-issue"),
    "task": ("0e8a16", "Task: đơn vị làm việc được chấm SWP"),
    "clarification": ("fbca04", "Câu hỏi cần khách hoặc PL làm rõ"),
    "constraint-incentive": ("d93f0b", "Ràng buộc đặc thù: 完納奨励金"),
    "main-flow-aitai": ("0052cc", "Luồng chính 相対取引"),
}


def gh(*args, input_text=None):
    out = subprocess.run(["gh", *args], input=input_text, capture_output=True, text=True, encoding="utf-8")
    if out.returncode != 0:
        raise SystemExit(f"gh {' '.join(args[:3])} failed: {out.stderr.strip()}")
    return out.stdout.strip()


def body_of(node):
    lines = [f"**Spec LAB-4:** {node['spec']}", "", f"**Việc cần làm:** {node['todo']}"]
    if node.get("done"):
        lines += ["", f"**Xong khi:** {node['done']}"]
    if node.get("role"):
        lines += ["", f"**Phụ trách (giả định):** {node['role']} · **Iteration:** {node.get('sprint') or 'chưa xếp'}"]
    if node["kind"] in ("epic", "story"):
        lines += ["", "_Các việc con xem ở mục Sub-issues._"]
    lines += ["", f"<sub>Mã backlog: {node['key']} · nguồn: tools/backlog.py</sub>"]
    return "\n".join(lines)


def labels_of(node, epic_key):
    labels = [node["kind"]]
    if epic_key == "E7":
        labels.append("constraint-incentive")
    if epic_key == "E3":
        labels.append("main-flow-aitai")
    return ",".join(labels)


def walk(nodes, epic_key=None, parent=None):
    for node in nodes:
        ek = epic_key or node["key"]
        yield node, ek, parent
        yield from walk(node.get("children", []), ek, node["key"])


def main():
    issue_map = json.load(open(MAP_PATH, encoding="utf-8")) if os.path.exists(MAP_PATH) else {}
    for name, (color, desc) in LABELS.items():
        subprocess.run(["gh", "label", "create", name, "--repo", REPO, "--color", color,
                        "--description", desc, "--force"], capture_output=True)
    for node, epic_key, parent in walk(BACKLOG):
        if node["key"] in issue_map:
            continue
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
            f.write(body_of(node))
        url = gh("issue", "create", "--repo", REPO, "--title", node["title"],
                 "--body-file", f.name, "--label", labels_of(node, epic_key))
        os.unlink(f.name)
        number = int(url.rsplit("/", 1)[1])
        db_id = json.loads(gh("api", f"repos/{REPO}/issues/{number}"))["id"]
        issue_map[node["key"]] = {"number": number, "id": db_id, "parent": parent, "epic": epic_key}
        json.dump(issue_map, open(MAP_PATH, "w", encoding="utf-8"), indent=1)
        print(f"#{number} {node['key']}")
    for key, rec in issue_map.items():
        if rec["parent"] and not rec.get("linked"):
            parent_no = issue_map[rec["parent"]]["number"]
            gh("api", "-X", "POST", f"repos/{REPO}/issues/{parent_no}/sub_issues", "-F", f"sub_issue_id={rec['id']}")
            rec["linked"] = True
            json.dump(issue_map, open(MAP_PATH, "w", encoding="utf-8"), indent=1)
    print(f"done: {len(issue_map)} issues")


if __name__ == "__main__":
    main()
