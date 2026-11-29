#!/usr/bin/env python3
"""QA gates for make.fun news-image-20261128 rev.2 (run after draw.py).

Gate 1: render clean — entry.png 1024x1024, < 1 MiB, no draw.py warnings.
Gate 2: 300px downscale legibility file exists.
Gate 3: region counts — per-story region map sums to 38 and matches
        REGION_COLORS in draw.py.
Gate 4: badge counts — OFFICIAL 3 / CONFIRMED 21 / REPORTED 14.
Gate 5: footer sources reconcile against actually-cited story sources
        (no ghosts, nothing missing).
Gate 6: map pin geometry — pairwise centres >= 17px, no pin covers any
        anchor dot, all pins inside the map frame.
Gate 7: timeline labels — no collisions, inside the content span.
Gate 8: brief widths — every brief fits its column at 10pt.
Gate 9: ghost scan — no carryover / stale / leaked strings in draw.py.

Exit 0 only if every gate passes.
"""
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import draw as D
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
FAILURES = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ((" — " + detail) if detail else ""))
    if not ok:
        FAILURES.append(name)


# ---------------------------------------------------------------- Gate 1
img = Image.open(os.path.join(HERE, "entry.png"))
size = os.path.getsize(os.path.join(HERE, "entry.png"))
check("G1 render 1024x1024", img.size == (1024, 1024), str(img.size))
check("G1 size < 1 MiB", size < 1048576, "%d bytes" % size)
check("G1 no draw warnings", not D.WARNINGS, "; ".join(D.WARNINGS))

# ---------------------------------------------------------------- Gate 2
small = img.resize((300, 300), Image.LANCZOS)
small.save(os.path.join(HERE, "entry-300.png"))
check("G2 entry-300.png written", os.path.exists(os.path.join(HERE, "entry-300.png")))

# ---------------------------------------------------------------- Gate 3
REGIONS = {  # story number -> region (hand-derived; must match the file)
    1: "OCEANIA", 2: "LATIN AM", 3: "S. ASIA",
    4: "E. ASIA", 5: "EUROPE", 6: "MID EAST", 7: "N. AMERICA",
    8: "EUROPE", 9: "E. ASIA", 10: "EUROPE", 11: "EUROPE", 12: "AFRICA",
    13: "EUROPE", 14: "MID EAST", 15: "EUROPE", 16: "EUROPE",
    17: "N. AMERICA", 18: "N. AMERICA", 19: "N. AMERICA",
    20: "LATIN AM", 21: "LATIN AM", 22: "LATIN AM",
    23: "EUROPE", 24: "EUROPE", 25: "E. ASIA",
    26: "SE ASIA", 27: "SE ASIA", 28: "S. ASIA", 29: "S. ASIA",
    30: "MID EAST", 31: "EUROPE", 32: "OCEANIA", 33: "OCEANIA",
    34: "AFRICA", 35: "AFRICA", 36: "AFRICA", 37: "GLOBAL", 38: "S. ASIA",
}
counts = {}
for n, r in REGIONS.items():
    counts[r] = counts.get(r, 0) + 1
check("G3 38 stories mapped", len(REGIONS) == 38, "%d" % len(REGIONS))
check("G3 region sum 38", sum(counts.values()) == 38,
      "sum=%d %s" % (sum(counts.values()), counts))
bar = {name: c for name, c, _ in D.REGION_COLORS}
check("G3 bar matches story map", bar == counts,
      "bar=%s map=%s" % (bar, counts))
check("G3 every region >= 2 except Global 1",
      all(v >= 2 for k, v in counts.items() if k != "GLOBAL")
      and counts.get("GLOBAL") == 1,
      str(counts))

# ---------------------------------------------------------------- Gate 4
badges = {}
for lead in D.LEADS:
    badges[lead["badge"]] = badges.get(lead["badge"], 0) + 1
for card in D.SECONDARIES:
    badges[card["badge"]] = badges.get(card["badge"], 0) + 1
for _lead, _text, bdg in D.BRIEFS:
    badges[bdg] = badges.get(bdg, 0) + 1
check("G4 badge split OFFICIAL 3 / CONFIRMED 21 / REPORTED 14",
      badges == {"OFFICIAL": 3, "CONFIRMED": 21, "REPORTED": 14},
      str(badges))
check("G4 no CLAIM/ONGOING badges",
      not (set(badges) - {"OFFICIAL", "CONFIRMED", "REPORTED"}), str(badges))

# ---------------------------------------------------------------- Gate 5
def parse_sources(s):
    out = set()
    for part in s.split("\u00b7"):
        part = part.strip()
        for sub in part.split(" via "):
            sub = sub.strip()
            if sub:
                out.add(sub)
    return out


cited = set()
for lead in D.LEADS:
    cited |= parse_sources(lead["source"])
for card in D.SECONDARIES:
    cited |= parse_sources(card["source"])
for _lead, text, _bdg in D.BRIEFS:
    m = re.search(r"\(([^)]+)\)", text)
    if m:
        cited |= parse_sources(m.group(1))

with open(os.path.join(HERE, "draw.py")) as f:
    src_text = f.read()
# Ghost scan runs on code, not comments: strip # comments first
# (draw.py has no '#' inside string literals).
code_text = "\n".join(re.sub(r"#.*$", "", ln) for ln in src_text.split("\n"))
m = re.search(r"src = \((.*?)\)\s*\n\s*sw = ", src_text, re.S)
footer = set()
if m:
    joined = "".join(re.findall(r'"([^"]*)"', m.group(1)))
    joined = joined.replace("Sources: ", "")
    for s in joined.split(","):
        s = s.strip().rstrip(".")
        if s:
            footer.add(s)
check("G5 footer has no ghosts", footer <= cited,
      "ghosts: %s" % sorted(footer - cited))
check("G5 footer misses nothing cited", cited <= footer,
      "missing: %s" % sorted(cited - footer))
check("G5 cited==footer", cited == footer,
      "cited=%s" % sorted(cited))

# ---------------------------------------------------------------- Gate 6
MX0, MY0, MW, MH = 24 + 4, 884 + 18 + 4, 306 - 8, 96 - 8


def proj(lon, lat):
    return (MX0 + (lon + 180.0) * MW / 360.0,
            MY0 + (90.0 - lat) * MH / 180.0)


centres, anchors = {}, {}
for n, lon, lat, dx, dy in D.PINS:
    ax, ay = proj(lon, lat)
    anchors[n] = (ax, ay)
    centres[n] = (ax + dx, ay + dy)
min_pair = 999.0
worst = None
for a in centres:
    for b in centres:
        if a < b:
            d = math.dist(centres[a], centres[b])
            if d < min_pair:
                min_pair, worst = d, (a, b)
check("G6 pin centres >= 17px apart", min_pair >= 17,
      "min %.1fpx pins %s" % (min_pair, worst))
min_dot = 999.0
worst_dot = None
offsets = {n: (dx, dy) for n, _lon, _lat, dx, dy in D.PINS}
for n, (cx, cy) in centres.items():
    # a zero-offset pin IS its own dot (by design); only check it
    # against other pins' dots, and check offset pins against all dots
    dx, dy = offsets[n]
    for m, (ax, ay) in anchors.items():
        if m == n and not (dx or dy):
            continue
        d = math.dist((cx, cy), (ax, ay))
        if d < min_dot:
            min_dot, worst_dot = d, (n, m)
check("G6 no pin covers any anchor dot (>= 9px)", min_dot >= 9,
      "min %.1fpx pin %s vs dot %s" % (min_dot, worst_dot[0], worst_dot[1]))
inside = all(24 + 8 <= cx <= 24 + 306 - 8 and 902 + 8 <= cy <= 998 - 8
             for cx, cy in centres.values())
check("G6 all pins inside map frame", inside)
# Taiwan speck visible: pin 4 centre must be >= 9px from the Taiwan polygon
taiwan = [(120.0, 22.6), (120.8, 23.2), (121.5, 24.0), (121.9, 25.3),
          (121.3, 25.3), (120.6, 24.3), (120.1, 23.3)]
tpts = [proj(lon, lat) for lon, lat in taiwan]
d4 = min(math.dist(centres[4], p) for p in tpts)
check("G6 pin 4 clear of Taiwan (>= 9px)", d4 >= 9, "min %.1fpx" % d4)

# ---------------------------------------------------------------- Gate 7
tmp = Image.new("RGB", (10, 10))
td = ImageDraw.Draw(tmp)
stamps = [
    ("10:34", "MSF CONDEMNS GAZA STRIKE"),
    ("12:27", "ABC CALLS 48 SEATS"),
    ("13:30", "MACY'S PARADE"),
    ("13:51", "MALININ WINS NHK"),
    ("17:00", "FRANCE MARCHES"),
    ("19:00", "ALGERIA POLLS CLOSE"),
]
f_tl = D.sans_b(8)
spans = []
for i, (t, lab) in enumerate(stamps):
    cx = D.X0 + (i + 0.5) * D.CW / 6.0 + (2 if i == 0 else 0)
    tw = td.textlength(t + " " + lab, font=f_tl)
    spans.append((cx - tw / 2, cx + tw / 2))
    check("G7 stamp %d label in span" % (i + 1),
          cx - tw / 2 >= D.X0 and cx + tw / 2 <= D.X1,
          "%.0f..%.0f" % (cx - tw / 2, cx + tw / 2))
    check("G7 stamp %d text in draw.py" % (i + 1),
          (t in src_text and lab in src_text))
ok = all(spans[i][1] < spans[i + 1][0] for i in range(len(spans) - 1))
gaps = ["%.0f" % (spans[i + 1][0] - spans[i][1]) for i in range(len(spans) - 1)]
check("G7 timeline labels do not collide", ok, "gaps px: %s" % gaps)

# ---------------------------------------------------------------- Gate 8
col_w = (D.CW - 24) // 2
f_lead, f_br = D.sans_b(10), D.sans(10)
for i, (lead, text, bdg) in enumerate(D.BRIEFS):
    num = "%d. " % (i + 13)
    w = (td.textlength(num, font=f_lead) + td.textlength(lead + " ", font=f_lead)
         + td.textlength(text, font=f_br))
    check("G8 brief %d fits column" % (i + 13), w <= col_w,
          "%.0fpx > %dpx: %r" % (w, col_w, lead + " " + text))

# ---------------------------------------------------------------- Gate 9
GHOSTS = [
    "Anadolu", "Kyodo", "WSJ", "Full date notes", "research file",
    "58 provinces", "Bronson", "Wall Street", "Nvidia", "Bill 21",
    "DEA tip line", "UNIFIL", "Saudi pact", "GAZA CLINIC STRIKE",
    "VICTORIA CALLED", "18:00 ALGERIA", "1,246 DRONES",
    "Supreme Court to rule on assault-weapons",
    "Hunger to deepen in Middle East",
]
for g in GHOSTS:
    check("G9 no %r in draw.py" % g, g not in code_text)
for m in re.finditer(r"Interior Ministry", code_text):
    ok = code_text[max(0, m.start() - 7):m.start()] == "French "
    check("G9 'Interior Ministry' is French", ok)
check("G9 TPP brief gone", "TPP:" not in code_text and '"TPP"' not in code_text)
check("G9 Brent brief gone", "Brent:" not in code_text)

print()
if FAILURES:
    print("QA FAILED (%d): %s" % (len(FAILURES), FAILURES))
    sys.exit(1)
print("QA ALL GATES PASS")
