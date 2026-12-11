"""Add (or replace) one tournament in season.json from a "summary by player" CSV export.

Usage: python3 add_csv.py season.json export.csv "5.31 Columbus"
       (label = M.D or M.D-M.D, then the tournament name)
"""
import csv, json, re, sys

# CSV header -> site key. Anything not listed (and not ignored) is reported so it can be added.
MAP = {
    "Serve Attempts": "sa", "Serve Rating": "srv_r", "Aces": "ace", "Serve Errors": "se",
    "Point Scoring %": "ps_pct", "Serve %": "s_pct", "Serve Error %": "se_pct", "Ace %": "ace_pct",
    "Pass Attempts": "pa", "3-pass": "p3", "Total Pass Errors": "pe", "Got Aced": "gaced",
    "Pass Rating": "pr", "3-pass Percent": "p3_pct", "Total Pass Error %": "pe_pct",
    "First Ball Side Out %": "fbso",
    "FB Pass Attempts": "fba", "3-FB Pass": "fb3", "Total FBPass Errors": "fbe", "FB Pass Rating": "fbr",
    "3-FB Pass Percent": "fb3_pct", "Total FBPass Error %": "fbe_pct",
    "Earned/Game": "earn_g", "Errors/Game": "err_g", "Faults/Game": "flt_g", "Total/Game": "tot_g",
    "Hitting Efficiency": "eff", "Kill %": "k_pct", "Attack Error %": "ae_pct",
    "Attack Attempts": "ta", "Attack Errors": "ae", "Kills": "k", "In Play": "aip", "Errors": "aerr2",
    "Digs": "dig", "Dig Errors": "dige", "Dig Error %": "dige_pct", "Dig %": "dig_pct",
    "Kill to Dig %": "k2d", "Attack Attempt to Dig %": "a2d",
    "Block Errors": "be", "Blocks Still in Play": "bip", "Blocks": "blk", "Block %": "blk_pct",
    "Block Error %": "be_pct", "Assists": "ast", "Setting Errors": "ste", "Attempt (From Setter)": "sat",
    "Games Played": "gp",  # used only to weight per-set stats, never shown
}
IGNORE = {"Player Number", "Player Name", "Points Played", "", "Got Aced", "Attack Attempt to Dig %", "Attempt (From Setter)"}
SKIP_ROWS = {"undefined", "Total", ""}


def val(v):
    v = v.strip()
    if v in ("", "-"):
        return None
    if v.endswith("%"):
        return round(float(v[:-1]) / 100, 4)
    return float(v) if "." in v else int(v)


def parse_csv(path):
    players, unknown, header = {}, set(), None
    with open(path, newline="", encoding="utf-8-sig") as f:
        for raw in csv.reader(f):
            r = [c.strip() for c in raw]
            if not any(r):
                header = None
                continue
            if r[0] == "Player Number":
                header = r
                continue
            if header is None or r[0] in SKIP_ROWS or r[1].startswith("("):
                continue
            num = str(int(r[0]))
            p = players.setdefault(num, {"num": int(num), "name": r[1]})
            for h, v in zip(header, r):
                if h in IGNORE:
                    continue
                if h not in MAP:
                    unknown.add(h)
                    continue
                p[MAP[h]] = val(v)
    return players, sorted(unknown)


def parse_label(label):
    m = re.match(r"^\s*(\d{1,2})\.(\d{1,2})(?:\s*-\s*(\d{1,2})\.(\d{1,2}))?\s+(.+)$", label)
    if not m:
        sys.exit(f'Label must look like "5.31 Columbus", got: {label}')
    mo, day, mo2, day2, name = m.groups()
    dates = f"{int(mo)}/{int(day)}" + (f"–{int(mo2)}/{int(day2)}" if mo2 else "")
    return {"month": int(mo), "day": int(day), "dates": dates, "name": name.strip()}


def season_order(t):  # club seasons run late fall -> summer
    m = t["month"]
    return (m - 12 if m >= 8 else m, t["day"])


def main(season_path, csv_path, label):
    season = json.load(open(season_path))
    players, unknown = parse_csv(csv_path)
    meta = parse_label(label)
    meta["players"] = players
    meta["source"] = "csv"
    T = [t for t in season["tournaments"] if not (t["name"] == meta["name"] and t["dates"] == meta["dates"])]
    replaced = len(T) != len(season["tournaments"])
    T.append(meta)
    T.sort(key=season_order)
    for i, t in enumerate(T):
        t["id"] = f"t{i+1}"
    season["tournaments"] = T
    roster = {r["num"]: r["name"] for r in season.get("roster", [])}
    for p in players.values():
        roster[p["num"]] = p["name"]
    season["roster"] = [{"num": n, "name": roster[n]} for n in sorted(roster)]
    json.dump(season, open(season_path, "w"), separators=(",", ":"))
    print(f"{'Replaced' if replaced else 'Added'} {meta['dates']} {meta['name']}: {len(players)} players. "
          f"Season now has {len(T)} tournaments.")
    if unknown:
        print("NEW COLUMNS NOT ON THE SITE YET:", ", ".join(unknown))


if __name__ == "__main__":
    main(*sys.argv[1:4])
