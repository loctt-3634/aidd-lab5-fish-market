"""Creates the public GitHub Project (v2) for the backlog and fills Status, Iteration and the assumed owner.

Fields: Status (Todo / In Progress / In Review / Blocked / Done), Iteration (Sprint 1, Sprint 2),
SWP (number), Giờ ước lượng (number), Phụ trách (giả định) (single select).
State is kept in tools/project-map.json so the script can be re-run.
Usage: python tools/setup_github_project.py <owner> <owner/repo>
"""
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(__file__))
from backlog import BACKLOG  # noqa: E402

OWNER, REPO = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(__file__)
PMAP_PATH = os.path.join(HERE, "project-map.json")
ISSUES = json.load(open(os.path.join(HERE, "issue-map.json"), encoding="utf-8"))
TITLE = "AIDD LAB-5 — Product A: backlog vận hành chợ thủy sản"
STATUS_OPTIONS = [("Todo", "GRAY"), ("In Progress", "YELLOW"), ("In Review", "BLUE"), ("Blocked", "RED"), ("Done", "GREEN")]
OWNERS = ["PL", "BE-1", "BE-2", "FE-1", "QA-1"]
SPRINT_START, SPRINT_DAYS = "2026-12-07", 14   # Sprint 1: 12/07–12/20, Sprint 2: 12/21–01/03


def gh(*args):
    out = subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8")
    if out.returncode != 0:
        raise SystemExit(f"gh {' '.join(args[:4])} failed: {out.stderr.strip()}")
    return out.stdout.strip()


def gql(query, **variables):
    args = ["api", "graphql", "-f", f"query={query}"]
    for k, v in variables.items():
        args += ["-F" if isinstance(v, (int, float)) else "-f", f"{k}={v}"]
    return json.loads(gh(*args))["data"]


def save(pmap):
    json.dump(pmap, open(PMAP_PATH, "w", encoding="utf-8"), indent=1, ensure_ascii=False)


def flatten(nodes):
    for n in nodes:
        yield n
        yield from flatten(n.get("children", []))


def main():
    pmap = json.load(open(PMAP_PATH, encoding="utf-8")) if os.path.exists(PMAP_PATH) else {}
    if "number" not in pmap:
        proj = json.loads(gh("project", "create", "--owner", OWNER, "--title", TITLE, "--format", "json"))
        pmap.update(number=proj["number"], id=proj["id"], url=proj["url"])
        save(pmap)
    num = str(pmap["number"])
    gh("project", "edit", num, "--owner", OWNER, "--visibility", "PUBLIC",
       "--description", "Backlog LAB-5 break từ thiết kế LAB-4. Sprint giả lập.")
    subprocess.run(["gh", "project", "link", num, "--owner", OWNER, "--repo", REPO], capture_output=True)

    fields = {f["name"]: f for f in json.loads(gh("project", "field-list", num, "--owner", OWNER, "--format", "json"))["fields"]}
    if "SWP" not in fields:
        gh("project", "field-create", num, "--owner", OWNER, "--name", "SWP", "--data-type", "NUMBER")
    if "Giờ ước lượng" not in fields:
        gh("project", "field-create", num, "--owner", OWNER, "--name", "Giờ ước lượng", "--data-type", "NUMBER")
    if "Phụ trách (giả định)" not in fields:
        gh("project", "field-create", num, "--owner", OWNER, "--name", "Phụ trách (giả định)",
           "--data-type", "SINGLE_SELECT", "--single-select-options", ",".join(OWNERS))
    if "Iteration" not in fields:
        gql("""mutation($p:ID!,$s:Date!,$d:Int!){createProjectV2Field(input:{projectId:$p,dataType:ITERATION,name:"Iteration",
              iterationConfiguration:{startDate:$s,duration:$d,iterations:[
                {title:"Sprint 1",startDate:"2026-12-07",duration:14},{title:"Sprint 2",startDate:"2026-12-21",duration:14}]}})
              {projectV2Field{... on ProjectV2IterationField{id}}}}""", p=pmap["id"], s=SPRINT_START, d=SPRINT_DAYS)
    status = fields["Status"]
    opts = ",".join(f'{{name:"{n}",color:{c},description:""}}' for n, c in STATUS_OPTIONS)
    gql(f'mutation($f:ID!){{updateProjectV2Field(input:{{fieldId:$f,singleSelectOptions:[{opts}]}}){{projectV2Field{{... on ProjectV2SingleSelectField{{id}}}}}}}}',
        f=status["id"])

    # Re-read field ids and option ids
    data = gql("""query($p:ID!){node(id:$p){... on ProjectV2{fields(first:30){nodes{
        ... on ProjectV2FieldCommon{id name}
        ... on ProjectV2SingleSelectField{options{id name}}
        ... on ProjectV2IterationField{configuration{iterations{id title}}}}}}}}""", p=pmap["id"])
    fmap = {}
    for f in data["node"]["fields"]["nodes"]:
        entry = {"id": f["id"]}
        if "options" in f:
            entry["options"] = {o["name"]: o["id"] for o in f["options"]}
        if "configuration" in f:
            entry["iterations"] = {i["title"]: i["id"] for i in f["configuration"]["iterations"]}
        fmap[f["name"]] = entry
    pmap["fields"] = fmap
    save(pmap)

    items = pmap.setdefault("items", {})
    existing = json.loads(gh("project", "item-list", num, "--owner", OWNER, "--limit", "200", "--format", "json"))["items"]
    by_number = {it["content"]["number"]: it["id"] for it in existing if it.get("content", {}).get("number")}
    for key, rec in ISSUES.items():
        if key not in items and rec["number"] in by_number:
            items[key] = by_number[rec["number"]]
    save(pmap)
    for key, rec in ISSUES.items():
        if key in items:
            continue
        url = f"https://github.com/{REPO}/issues/{rec['number']}"
        item = json.loads(gh("project", "item-add", num, "--owner", OWNER, "--url", url, "--format", "json"))
        items[key] = item["id"]
        save(pmap)

    def set_option(item_id, field, option_id):
        gql("""mutation($p:ID!,$i:ID!,$f:ID!,$o:String!){updateProjectV2ItemFieldValue(input:{projectId:$p,itemId:$i,
            fieldId:$f,value:{singleSelectOptionId:$o}}){projectV2Item{id}}}""", p=pmap["id"], i=item_id, f=field, o=option_id)

    def set_iteration(item_id, iteration_id):
        gql("""mutation($p:ID!,$i:ID!,$f:ID!,$o:String!){updateProjectV2ItemFieldValue(input:{projectId:$p,itemId:$i,
            fieldId:$f,value:{iterationId:$o}}){projectV2Item{id}}}""", p=pmap["id"], i=item_id, f=fmap["Iteration"]["id"], o=iteration_id)

    nodes = {n["key"]: n for n in flatten(BACKLOG)}
    for key, item_id in items.items():
        node = nodes[key]
        status_name = node.get("status") or ("Todo" if node["kind"] != "epic" else "In Progress")
        set_option(item_id, fmap["Status"]["id"], fmap["Status"]["options"][status_name])
        if node.get("role"):
            set_option(item_id, fmap["Phụ trách (giả định)"]["id"], fmap["Phụ trách (giả định)"]["options"][node["role"]])
        if node.get("sprint"):
            set_iteration(item_id, fmap["Iteration"]["iterations"][node["sprint"]])
    print(f"project #{num} {pmap['url']} items={len(items)}")


if __name__ == "__main__":
    main()
