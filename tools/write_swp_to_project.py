"""Writes the reviewed SWP (tools/swp-final.json, from the sun-estimate report) and estimated hours to the Project.

The sun-estimate skill is read-only by design, so this write-back is a separate, explicit step run by the lead agent.
Hours rule (see estimate.md): hours = SWP × HOURS_PER_SWP for leaf issues; containers get the sum of their children.
Usage: python tools/write_swp_to_project.py
"""
import json
import os
import subprocess

HERE = os.path.dirname(__file__)
HOURS_PER_SWP = 3
SWP = json.load(open(os.path.join(HERE, "swp-final.json"), encoding="utf-8"))
ISSUES = json.load(open(os.path.join(HERE, "issue-map.json"), encoding="utf-8"))
PMAP = json.load(open(os.path.join(HERE, "project-map.json"), encoding="utf-8"))
MUTATION = ("mutation($p:ID!,$i:ID!,$f:ID!,$v:Float!){updateProjectV2ItemFieldValue(input:{projectId:$p,itemId:$i,"
            "fieldId:$f,value:{number:$v}}){projectV2Item{id}}}")


def set_number(item_id, field_id, value):
    out = subprocess.run(["gh", "api", "graphql", "-f", f"query={MUTATION}", "-f", f"p={PMAP['id']}", "-f", f"i={item_id}",
                          "-f", f"f={field_id}", "-F", f"v={value}"], capture_output=True, text=True, encoding="utf-8")
    if out.returncode != 0:
        raise SystemExit(out.stderr.strip())


total_swp = total_hours = 0
for key, item_id in PMAP["items"].items():
    rec = ISSUES[key]
    swp = SWP[str(rec["number"])]
    hours = swp * HOURS_PER_SWP
    set_number(item_id, PMAP["fields"]["SWP"]["id"], swp)
    set_number(item_id, PMAP["fields"]["Giờ ước lượng"]["id"], hours)
    if rec["parent"] is None:  # epics: sum of the whole tree
        total_swp += swp
        total_hours += hours
print(f"written {len(PMAP['items'])} items; epics total {total_swp} SWP / {total_hours} h")
