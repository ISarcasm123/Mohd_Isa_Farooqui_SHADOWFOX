"""T20 fielding analysis.

  python fielding_analysis.py analyse events.csv -o report.xlsx
  python fielding_analysis.py template 1415755.json events.csv -o template.csv
"""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from openpyxl.styles import Alignment, Font, PatternFill

COLUMNS = ["Match No.", "Innings", "Teams", "Player Name", "BallCount", "Position",
           "Short Description", "Pick", "Throw", "Runs", "Overcount", "Venue", "Stadium"]

# metric -> (column, code, weight). Codes and weights come from the sample file.
METRICS = {
    "Clean Picks": ("Pick", "Y", 1),
    "Good Throws": ("Throw", "Y", 1),
    "Catches": ("Pick", "C", 3),
    "Dropped Catches": ("Pick", "DC", -3),
    "Stumpings": ("Pick", "S", 3),
    "Run Outs": ("Throw", "RO", 3),
    "Missed Run Outs": ("Throw", "MR", -2),
    "Direct Hits": ("Throw", "DH", 2),
}
CODES = {"Pick": {"", "Y", "N", "C", "DC", "S"}, "Throw": {"", "Y", "N", "DH", "RO", "MR"}}


def load_events(path):
    """Read the event log and reject bad codes instead of silently ignoring them."""
    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    missing = [c for c in COLUMNS if c not in df.columns]
    if missing:
        raise SystemExit(f"{path}: missing columns {missing}")
    for col in ("Player Name", "Pick", "Throw"):
        df[col] = df[col].str.strip()
    for col, allowed in CODES.items():
        df[col] = df[col].str.upper()
        bad = df[~df[col].isin(allowed)]
        if not bad.empty:
            raise SystemExit(f"{path}: bad {col} code on CSV line(s) {list(bad.index + 2)}")
    runs = pd.to_numeric(df["Runs"].replace("", "0"), errors="coerce")
    if runs.isna().any():
        raise SystemExit(f"{path}: Runs must be a number, CSV line(s) {list(df.index[runs.isna()] + 2)}")
    df["Runs"] = runs.astype(int)
    return df


def performance_matrix(df, players):
    rows = []
    for player in players:
        mine = df[df["Player Name"] == player]
        row = {"Player Name": player}
        score = 0
        for name, (col, code, weight) in METRICS.items():
            count = int((mine[col] == code).sum())
            row[name] = count
            score += count * weight
        row["Runs Saved"] = int(mine["Runs"].sum())
        row["Performance Score"] = score + row["Runs Saved"]
        rows.append(row)
    return pd.DataFrame(rows).sort_values("Performance Score", ascending=False)


def findings(matrix):
    out = []
    for _, r in matrix.iterrows():
        good = [f"{r[m]} {m.lower()}" for m, (_, _, w) in METRICS.items() if w > 0 and r[m]]
        bad = [f"{r[m]} {m.lower()}" for m, (_, _, w) in METRICS.items() if w < 0 and r[m]]
        out.append({"Player Name": r["Player Name"],
                    "Strengths": ", ".join(good) or "none logged",
                    "Areas to improve": ", ".join(bad) or "no drops or missed run outs logged"})
    return pd.DataFrame(out)


def write_report(df, matrix, out):
    weights = pd.DataFrame([(m, c, code, w) for m, (c, code, w) in METRICS.items()],
                           columns=["Metric", "Column", "Code", "Weight"])
    by_position = (df[df["Player Name"] != ""].groupby(["Player Name", "Position"])
                   .size().reset_index(name="Events"))
    sheets = {"Fielding_Data": df, "Performance_Matrix": matrix,
              "Findings": findings(matrix), "Positions": by_position, "Weights": weights}
    with pd.ExcelWriter(out, engine="openpyxl") as writer:
        for name, data in sheets.items():
            data.to_excel(writer, sheet_name=name, index=False)
            ws = writer.sheets[name]
            ws.freeze_panes = "A2"
            for column in ws.columns:
                width = max(len(str(c.value or "")) for c in column)
                ws.column_dimensions[column[0].column_letter].width = min(width + 3, 70)
                for cell in column:
                    cell.alignment = Alignment(wrap_text=True, vertical="top")
                    cell.font = Font(name="Arial")
            for cell in ws[1]:
                cell.font = Font(name="Arial", bold=True, color="FFFFFF")
                cell.fill = PatternFill("solid", fgColor="1F3864")


def plot(matrix, path, title):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.bar(matrix["Player Name"], matrix["Performance Score"], color="#1F3864")
    ax.bar_label(bars)
    ax.axhline(0, color="black", linewidth=0.8)
    ax.set_title(title)
    ax.set_ylabel("Performance Score")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def make_template(match_json, events_csv, out):
    """One row per delivery from a Cricsheet JSON, merged with already logged events."""
    match = json.loads(Path(match_json).read_text(encoding="utf-8"))
    logged = load_events(events_csv)
    info = match["info"]
    innings = match["innings"][1]  # second innings
    fielding = next(t for t in info["teams"] if t != innings["team"])
    used, rows = set(), []
    for over in innings["overs"]:
        legal = 0
        for d in over["deliveries"]:
            extras = d.get("extras", {})
            is_legal = "wides" not in extras and "noballs" not in extras
            ball = legal + 1
            legal += is_legal
            label = f"{over['over']}.{ball}"
            desc = f"{d['bowler']} to {d['batter']}, {d['runs']['total']} run(s)"
            if extras:
                desc += f" ({', '.join(extras)})"
            for w in d.get("wickets", []):
                names = ", ".join(f.get("name", "substitute") for f in w.get("fielders", []))
                desc += f"; {w['player_out']} {w['kind']}" + (f" [{names}]" if names else "")
            base = {"Match No.": Path(match_json).stem, "Innings": 2, "Teams": fielding,
                    "BallCount": label, "Overcount": over["over"] + 1,
                    "Venue": info.get("city", ""), "Stadium": info.get("venue", ""),
                    "Short Description": desc}
            hits = logged[(logged["BallCount"] == label) & ~logged.index.isin(used)]
            if hits.empty or not is_legal:
                rows.append(base)
                continue
            for i, hit in hits.iterrows():
                used.add(i)
                row = dict(base)
                for col in ("Player Name", "Position", "Pick", "Throw", "Runs"):
                    row[col] = hit[col]
                row["Short Description"] = f"{desc} | {hit['Short Description']}"
                rows.append(row)
    left = logged.drop(index=list(used))
    if not left.empty:
        print(f"Warning: {len(left)} logged event(s) matched no delivery: {list(left['BallCount'])}")
    pd.DataFrame(rows, columns=COLUMNS).to_csv(out, index=False)
    print(f"Wrote {len(rows)} rows to {out}")


def main():
    parser = argparse.ArgumentParser(description="T20 fielding analysis")
    sub = parser.add_subparsers(dest="command", required=True)
    a = sub.add_parser("analyse")
    a.add_argument("events")
    a.add_argument("-o", "--out", default="report.xlsx")
    a.add_argument("--players", nargs="+", help="default: every player in the log")
    t = sub.add_parser("template")
    t.add_argument("match_json")
    t.add_argument("events")
    t.add_argument("-o", "--out", default="template.csv")
    args = parser.parse_args()

    if args.command == "template":
        make_template(args.match_json, args.events, args.out)
        return
    df = load_events(args.events)
    players = args.players or [p for p in df["Player Name"].unique() if p]
    matrix = performance_matrix(df, players)
    write_report(df, matrix, args.out)
    match_no = df["Match No."].iloc[0]
    plot(matrix, Path(args.out).with_suffix(".png"), f"Fielding performance: {match_no}")
    print(matrix.to_string(index=False))


if __name__ == "__main__":
    main()
