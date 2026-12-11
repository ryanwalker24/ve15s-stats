"""Add or replace one tournament result in season.json: python3 add_result.py season.json result.json
result.json: {"name","month","day","dates","division","bracket","finish","of","match":[W,L],"sets":[W,L],
              "games":[{"opp","result":"W"|"L","scores":[[us,them],...]}]}"""
import json, sys
season, r = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
gw = sum(g["result"] == "W" for g in r.get("games", []))
sw = sum(a > b for g in r.get("games", []) for a, b in g["scores"]); sl = sum(a < b for g in r.get("games", []) for a, b in g["scores"])
if r.get("games") and ([gw, len(r["games"]) - gw] != r["match"] or [sw, sl] != r["sets"]):
    print(f"CHECK: games add up to matches {gw}-{len(r['games'])-gw}, sets {sw}-{sl}; given {r['match']} / {r['sets']}")
for g in r.get("games", []):
    won = sum(a > b for a, b in g["scores"]) > sum(a < b for a, b in g["scores"])
    if (g["result"] == "W") != won: print("CHECK: set scores don't match result vs", g["opp"])
old = season.get("results", [])
res = [x for x in old if not (x["name"] == r["name"] and x["dates"] == r["dates"])]
res.append(r)
replaced = len(res) == len(old); season["results"] = res
json.dump(season, open(sys.argv[1], "w"), separators=(",", ":"))
print(("Replaced" if replaced else "Added"), r["dates"], r["name"], "-", len(res), "results this season")
