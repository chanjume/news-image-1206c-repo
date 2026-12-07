#!/usr/bin/env python3
"""Render news-image-20261206 v2 entry.png (1024x1024, <=1 MiB).
Data-driven: story list + layout functions. No credentials needed.
Source of facts: ~/workspace/makefun/news-image-1206c-research.md (50 items;
#11 ECO Tehran dropped - event was 4 Dec, not 6 Dec). F1 race result could
NOT be verified (race started 20:00 +07, sources conflict / recycle 2025),
so #47 keeps the verified pole result.
"""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
W = H = 1024

PAPER = (248, 243, 230)
INK = (22, 22, 22)
RED = (178, 30, 30)
BLUE = (27, 79, 114)
OCEAN = (214, 228, 226)
LAND = (238, 229, 200)
LAND_EDGE = (90, 80, 55)
GREY = (90, 85, 75)
LIGHT_RULE = (180, 170, 145)

# ---------------- fonts ----------------
def find_font(names):
    for n in names:
        if os.path.exists(n):
            return n
    raise FileNotFoundError(names[0])

SERIF_B = find_font(["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
                     "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"])
SERIF = find_font(["/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
                   "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"])
SANS_B = find_font(["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"])
SANS = find_font(["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                  "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"])

def F(path, size):
    return ImageFont.truetype(path, size)

# ---------------- data ----------------
# n, section, headline, summary, lon, lat, (dx, dy) map offset px
STORIES = [
 (1, "LEAD", "U.S. EXECUTES FORT HOOD GUNMAN BY FIRING SQUAD",
  "Nidal Hasan, 56, who killed 13 in the 2009 Fort Hood shooting, is put to death by a volunteer firing squad - the first U.S. military execution since 1961, and the first by firing squad since World War II.",
  -97.8, 31.1, (0, 0)),
 (2, "MIDDLE EAST", "U.S. PROBES F-16 CRASH NEAR HORMUZ",
  "Probe into possible friendly fire; pilot saved by uncrewed boat.", 56.5, 26.5, (-16, -12)),
 (3, "MIDDLE EAST", "HOUTHI DRONE TO RIYADH SHOT DOWN",
  "Coalition destroys drone bound for Riyadh; a second hours later.", 46.7, 24.6, (-18, 2)),
 (4, "MIDDLE EAST", "HOUTHIS THREATEN RIYADH TOWERS",
  "Saree threatens Al Faisaliah Tower and Aramco HQ; staff told to flee.", 46.7, 24.6, (18, -4)),
 (5, "MIDDLE EAST", "COALITION STRIKES SANAA FUEL DEPOT",
  "Strike on Al-Sabaha depot after warning; 8 dead, incl. 4 children.", 44.2, 15.3, (-4, 10)),
 (6, "MIDDLE EAST", "HOUTHI MISSILE HITS FARASAN PIER",
  "Missile hits Red Sea island pier; limited damage, no injuries.", 41.8, 16.7, (-16, -6)),
 (7, "MIDDLE EAST", "IRAN CLAIMS 5 TANKERS ABLAZE IN STRAIT",
  "IRGC says five 'smuggling' tankers exploded; not verified.", 58.0, 25.5, (16, -12)),
 (8, "MIDDLE EAST", "TANKER HITS NAVAL MINE IN STRAIT",
  "Vessel 'switched off tracking, hit a mine and caught fire,' Iran says.", 56.0, 26.8, (0, -16)),
 (9, "MIDDLE EAST", "ISRAEL KILLS HAMAS COMMANDER",
  "Nafiz Sobaih killed in Gaza City strike; six dead in total.", 34.5, 31.5, (-12, -8)),
 (10, "MIDDLE EAST", "FLOODS SWAMP GAZA TENTS",
  "Storm wrecks 11,130 more tents; 103,630 damaged since November.", 34.4, 31.4, (12, 8)),
 (12, "MIDDLE EAST", "IRAN NUCLEAR DOCTRINE 'DEBATED'",
  "Araghchi: fatwa stands, but nuclear doctrine is under debate.", 51.5, 25.3, (-16, 10)),
 (13, "MIDDLE EAST", "UN CHIEF PROPOSES HORMUZ DEAL",
  "Guterres proposes: open Hormuz for 3.75% enrichment under IAEA watch.", 51.6, 25.4, (2, 14)),
 (14, "MIDDLE EAST", "U.S. SINKS IRAN MINE-LAYING DRONE",
  "CENTCOM destroys Iranian sea drone laying mines - second this week.", 57.0, 26.2, (16, 10)),
 (15, "MIDDLE EAST", "ISRAEL GOVT DEADLINE EXPIRES",
  "Midnight deadline passes with no 61-seat majority; extension possible.", 35.2, 31.8, (0, -14)),
 (16, "EUROPE", "RUSSIA HITS KYIV AND KANIV DAM",
  "Missiles hit Kyiv and Kaniv hydro plant; 12 killed, dam road shut.", 30.5, 50.4, (0, 0)),
 (17, "EUROPE", "MI6: 600,000 RUSSIANS KILLED",
  "Spy chief: Russian casualties top 1.6m, at 50,000 a month.", -0.1, 51.5, (-12, -10)),
 (18, "EUROPE", "FRANCE HALVES TOURIST VISAS FOR RUSSIANS",
  "Paris to cut visas 50% by 2027; tighter checks on diplomats.", 28.2, 59.4, (0, 0)),
 (19, "ASIA-PACIFIC", "REKO DIQ RAID: 8 HOSTAGES KILLED",
  "Baloch gunmen kill 8 of ~24 hostages, incl. an Australian; mine halted.", 62.5, 29.0, (0, 0)),
 (20, "ASIA-PACIFIC", "TUNNEL FIRE KILLS 26 IN CHINA",
  "Truck fire in Fujian tunnel kills 26 bus passengers; 10 hurt.", 119.6, 26.7, (0, 0)),
 (21, "ASIA-PACIFIC", "PAPUA RIOTS LEAVE 62 DEAD",
  "39 killed in Wamena; 11,111 flee homes after days of unrest.", 138.9, -4.1, (0, 0)),
 (22, "ASIA-PACIFIC", "SHARK KILLS SURFER, 22, IN NSW",
  "Phillip Davies, 22, killed by great white at Narooma; 30 km shut.", 150.1, -36.2, (0, 0)),
 (23, "ASIA-PACIFIC", "META REMOVES 1.5M KIDS' ACCOUNTS",
  "1,536,000 under-16 accounts blocked a year into Australia's ban.", 149.1, -35.3, (10, 8)),
 (24, "ASIA-PACIFIC", "U.S.: CHINA FIRED WEAPON FROM SATELLITE",
  "Adm. Paparo: China tested a satellite-fired round in late October.", -157.8, 21.3, (0, 0)),
 (25, "ASIA-PACIFIC", "DUTERTE TRIAL RESUMES AT ICC",
  "Witness: Duterte controlled Davao police; third witness due Monday.", 4.3, 52.1, (0, 0)),
 (26, "AFRICA", "BARROW LEADS GAMBIA VOTE",
  "64% counted: Barrow 49.9%, Darboe 27.9%; official result awaited.", -16.6, 13.45, (0, 0)),
 (27, "AFRICA", "SENEGAL MOURNS 224 LOST AT SEA",
  "President visits Bargny after boat sinking off Mauritania.", -17.2, 14.7, (-8, 8)),
 (28, "AFRICA", "EBOLA DEATHS IN CONGO PASS 6,000",
  "6,025 deaths of 12,254 cases as of 29 Nov, AP reports in 6 Dec update.", 15.3, -4.3, (0, 0)),
 (29, "EUROPE", "THREE DIE CROSSING CHANNEL",
  "Girl, 11, among three dead in two days; 800+ crossed on Saturday.", 1.3, 51.1, (14, 8)),
 (30, "AMERICAS", "LULA, 81, HAS SKIN SURGERY",
  "Lula, 81, has basal-cell tumour removed; back at work Monday.", -46.6, -23.5, (0, 0)),
 (31, "AMERICAS", "U.S. LOSES 6,000 JOBS IN NOV.",
  "Payrolls fall vs +90,000 forecast; jobless 4.0% as Fed meets 8-9 Dec.", -77.0, 38.9, (-12, -12)),
 (32, "AMERICAS", "TRUMP SIGNS ENERGY PERMIT LAW",
  "Reviews cut to ~2 years, suits capped at 150 days; $1.5tn cited.", -77.1, 38.8, (12, -12)),
 (33, "AMERICAS", "NVIDIA DELAYS FILING, SHARES -7.8%",
  "Chip giant cites 'material weakness'; shares fall 7.8%.", -121.9, 37.35, (0, 0)),
 (34, "AMERICAS", "TSMC ADDS $100BN U.S. INVESTMENT",
  "Fifth Arizona fab breaks ground; total U.S. spend now $365bn.", -112.0, 33.4, (0, 0)),
 (35, "AMERICAS", "BITCOIN SLUMPS BELOW $42,000",
  "Lowest since Jan 2024 (~$41,700); over $2bn in positions liquidated.", -74.0, 40.7, (-12, -10)),
 (36, "AMERICAS", "U.S. STOCKS GO 23 HOURS A DAY",
  "Shares trade 23 hours a day, five days a week, from tonight ET.", -74.0, 40.7, (12, -10)),
 (37, "AMERICAS", "TRUMP THREATENS 300% TARIFFS",
  "Threat aimed at firms refusing to build factories in the U.S.", -77.0, 38.9, (-14, 10)),
 (38, "AMERICAS", "SECOND EPSTEIN BILL REACHES TRUMP",
  "Second Epstein-files bill lands on the president's desk.", -77.1, 38.8, (12, 10)),
 (39, "AMERICAS", "CONGRESS RACES TO AVOID SHUTDOWN",
  "Federal funding expires Friday 11 Dec; talks continue.", -77.0, 38.9, (0, 14)),
 (40, "AMERICAS", "CHEF DIES AFTER NYC SUBWAY ATTACK",
  "Chinese immigrant chef dies; a 12-year-old is charged.", -74.0, 40.7, (0, 10)),
 (41, "SPORT", "CHELSEA THUMP LIVERPOOL 3-0",
  "Caicedo scores in 17th minute; Liverpool down to 10 men.", -0.1, 51.5, (12, -10)),
 (42, "SPORT", "MAN UTD WIN 3-1 AT COVENTRY",
  "First win under Pochettino; fans block bus, delaying kick-off 95 min.", -1.5, 52.4, (-14, 4)),
 (43, "SPORT", "BRENTFORD HOLD MAN CITY 1-1",
  "Thiago's 88th-minute leveller cancels Haaland's penalty.", -2.2, 53.5, (-6, -12)),
 (44, "SPORT", "HULL END BOURNEMOUTH'S RUN",
  "2-0 win ends Bournemouth's 12-match unbeaten run.", -0.3, 53.7, (8, -12)),
 (45, "SPORT", "VILLA RALLY FROM 3-0 TO DRAW 3-3",
  "Palace led 3-0 at half-time; Villa level in 90+5.", -1.9, 52.5, (0, 10)),
 (46, "SPORT", "KOPYLOV BEATS ADESANYA IN RIYADH",
  "Ex-champion's fifth straight loss; Kopylov took fight on 2 days' notice.", 46.7, 24.6, (-2, -14)),
 (47, "SPORT", "HADJAR ON POLE IN ABU DHABI",
  "Hadjar, 22, takes first pole, 0.117s ahead of champion Antonelli.", 54.4, 24.4, (0, 0)),
 (48, "SPORT", "INDIANA WIN BIG TEN AGAIN",
  "Hoosiers beat UCLA 31-21 for second straight title, playoff spot.", -86.2, 39.8, (0, 0)),
 (49, "SPORT", "CELTICS, GRIZZLIES REACH NBA CUP SEMIS",
  "Boston beat Pistons 117-103 (Tatum 27); Memphis beat Blazers 102-88.", -71.0, 42.3, (0, 0)),
 (50, "SPORT", "RAPHINHA HITS 100 FOR BARCA",
  "Brazilian's century in 4-1 win over Celta; Ronaldo nets in 1-0 win.", 2.17, 41.4, (0, 0)),
]
# story 11 (ECO Tehran, 4 Dec) deliberately excluded
assert len(STORIES) == 49, len(STORIES)
BY_N = {s[0]: s for s in STORIES}

COLUMNS = [
    [("MIDDLE EAST", [2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15]),
     ("EUROPE", [16, 17, 18])],
    [("EUROPE", [29]),
     ("ASIA-PACIFIC", [19, 20, 21, 22, 23, 24, 25]),
     ("AFRICA", [26, 27, 28]),
     ("AMERICAS", [30, 31, 32, 33, 34])],
    [("AMERICAS", [35, 36, 37, 38, 39, 40]),
     ("SPORT", [41, 42, 43, 44, 45, 46, 47, 48, 49, 50])],
]

# ---------------- map polygons (lon, lat), simplified hand-drawn continents ----------------
CONTINENTS = [
 [(-168,66),(-140,70),(-125,72),(-110,73),(-95,80),(-85,76),(-75,72),(-65,60),(-55,52),(-60,45),(-70,42),(-75,35),(-80,26),(-85,30),(-90,21),(-95,18),(-105,20),(-115,28),(-125,40),(-125,49),(-140,60),(-155,58),(-165,60)],  # N America
 [(-45,60),(-30,68),(-20,70),(-30,76),(-55,76),(-60,70)],  # Greenland
 [(-80,10),(-75,5),(-70,10),(-60,5),(-50,0),(-35,-5),(-40,-20),(-48,-28),(-58,-38),(-65,-45),(-70,-52),(-73,-40),(-72,-20),(-80,-5),(-80,5)],  # S America
 [(-17,15),(-10,30),(0,36),(10,37),(20,32),(32,31),(35,28),(43,12),(51,11),(48,0),(40,-10),(35,-20),(32,-28),(20,-35),(12,-18),(12,-5),(9,4),(-8,5),(-17,15)],  # Africa
 [(-10,36),(-9,43),(-2,48),(0,50),(5,53),(8,57),(10,59),(18,56),(21,55),(24,59),(30,60),(28,65),(20,70),(12,70),(5,60),(-5,50),(-10,43)],  # Europe
 [(30,36),(35,36),(43,40),(50,40),(55,45),(60,45),(65,50),(70,55),(75,60),(80,70),(90,75),(100,77),(110,74),(120,73),(130,72),(140,72),(150,70),(160,66),(170,66),(178,65),(170,60),(162,56),(158,52),(150,60),(142,55),(140,45),(135,43),(130,38),(127,35),(122,32),(120,25),(115,22),(108,18),(105,10),(100,8),(98,12),(95,16),(92,20),(88,22),(85,18),(80,13),(77,8),(75,15),(72,20),(66,25),(60,25),(57,26),(52,28),(48,30),(44,29),(40,32),(35,36)],  # Asia
 [(113,-22),(114,-30),(115,-35),(124,-33),(129,-32),(132,-32),(137,-35),(140,-38),(145,-38),(150,-37),(153,-27),(153,-22),(146,-19),(142,-11),(137,-12),(132,-11),(130,-13),(126,-14),(122,-17),(118,-20),(113,-22)],  # Australia
 [(95,5),(100,0),(105,-5),(110,-7),(115,-8),(120,-10),(125,-9),(130,-3),(135,-4),(140,-8),(140,-2),(135,0),(130,2),(125,5),(120,8),(115,10),(110,8),(105,6),(100,8),(95,5)],  # SE Asia islands
 [(130,31),(132,34),(135,34),(137,36),(139,38),(141,41),(143,43),(145,44),(142,45),(140,42),(138,39),(136,36),(133,33),(130,32)],  # Japan (stylised)
]

TIMELINE = [
    ("5 DEC 19:17 UTC", "Hasan executed at Fort Hood (02:17 +07, 6 Dec)"),
    ("03:46 UTC", "Coalition downs Houthi drone bound for Riyadh"),
    ("06:52 UTC", "Second drone bound for Riyadh destroyed"),
    ("MORNING", "Gaza: Hamas commander killed; floods swamp tents"),
    ("13:00 UTC", "Lights out: Abu Dhabi GP - Hadjar on pole"),
    ("20:00 ET", "U.S. stocks begin 23-hour trading day"),
]

# ---------------- helpers ----------------
def wrap(d, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_center(d, x, y, text, font, fill):
    d.text((x, y), text, font=font, fill=fill, anchor="ma")

def rule(d, x0, x1, y, fill=INK, w=2):
    d.line([(x0, y), (x1, y)], fill=fill, width=w)

# ---------------- render ----------------
def render(head_sz=12, summ_sz=10, lead_head_sz=30):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 24
    X0, X1 = M, W - M

    # --- masthead ---
    y = 14
    d.text((X0, y), "THE WORLD IN ONE DAY", font=F(SERIF_B, 46), fill=INK)
    d.text((X1, y + 8), "No. 340", font=F(SERIF, 13), fill=GREY, anchor="ra")
    y = 66
    rule(d, X0, X1, y, w=3)
    y = 72
    d.text((X0, y), "SUNDAY, 6 DECEMBER 2026", font=F(SANS_B, 16), fill=RED)
    draw_center(d, (X0 + X1) // 2, y, "49 STORIES  \u2022  SIX CONTINENTS  \u2022  ONE PAGE",
                F(SANS_B, 13), INK)
    d.text((X1, y), "ALL THE NEWS OF THE DAY", font=F(SANS_B, 13), fill=INK, anchor="ra")
    y = 94
    rule(d, X0, X1, y, w=1)

    # --- lead story ---
    ly = 104
    d.text((X0, ly), "LEAD STORY  \u2014  FORT HOOD, TEXAS", font=F(SANS_B, 13), fill=RED)
    lead = BY_N[1]
    head_lines = wrap(d, lead[2], F(SERIF_B, lead_head_sz), 760)
    hy = ly + 20
    for ln in head_lines:
        d.text((X0, hy), ln, font=F(SERIF_B, lead_head_sz), fill=INK)
        hy += lead_head_sz + 4
    summ_lines = wrap(d, lead[3], F(SERIF, 14), 760)
    sy = hy + 2
    for ln in summ_lines:
        d.text((X0, sy), ln, font=F(SERIF, 14), fill=(40, 40, 40))
        sy += 18
    # hand-drawn firing-squad doodle, right of lead
    ix0, iy0 = 820, ly + 6
    d.rectangle([ix0, iy0, ix0 + 156, iy0 + 96], outline=INK, width=2)
    d.line([(ix0, iy0 + 62), (ix0 + 156, iy0 + 62)], fill=INK, width=2)  # ground
    # wall
    for wy in (iy0 + 22, iy0 + 42):
        d.line([(ix0 + 8, wy), (ix0 + 60, wy)], fill=GREY, width=1)
    for bx in range(ix0 + 14, ix0 + 60, 12):
        d.line([(bx, iy0 + 8), (bx, iy0 + 22)], fill=GREY, width=1)
    for bx in range(ix0 + 8, ix0 + 60, 12):
        d.line([(bx, iy0 + 22), (bx, iy0 + 42)], fill=GREY, width=1)
    for bx in range(ix0 + 14, ix0 + 60, 12):
        d.line([(bx, iy0 + 42), (bx, iy0 + 62)], fill=GREY, width=1)
    # 5 riflemen silhouettes
    for i in range(5):
        fx = ix0 + 78 + i * 15
        d.ellipse([fx - 3, iy0 + 18, fx + 3, iy0 + 24], fill=INK)          # head
        d.polygon([(fx - 4, iy0 + 26), (fx + 4, iy0 + 26), (fx + 5, iy0 + 46),
                   (fx - 5, iy0 + 46)], fill=INK)                          # body
        d.line([(fx + 2, iy0 + 30), (fx - 8, iy0 + 22)], fill=INK, width=2)  # rifle
        d.line([(fx - 3, iy0 + 46), (fx - 3, iy0 + 60)], fill=INK, width=2)  # legs
        d.line([(fx + 3, iy0 + 46), (fx + 3, iy0 + 60)], fill=INK, width=2)
    d.text((ix0 + 78, iy0 + 66), "THE FIRING SQUAD", font=F(SANS_B, 9), fill=GREY, anchor="ma")
    d.text((ix0 + 78, iy0 + 80), "first since WWII", font=F(SANS, 9), fill=GREY, anchor="ma")
    lead_bottom = max(sy, iy0 + 100) + 4
    rule(d, X0, X1, lead_bottom, w=1)

    # --- world map ---
    my = lead_bottom + 8
    d.text((X0, my), "THE WORLD TODAY", font=F(SANS_B, 14), fill=INK)
    d.text((X1, my), "NUMBERS ON THE MAP MATCH THE STORIES BELOW",
           font=F(SANS, 11), fill=GREY, anchor="ra")
    map_y0, map_y1 = my + 20, my + 132
    d.rectangle([X0, map_y0, X1, map_y1], fill=OCEAN, outline=INK, width=2)
    lon0, lon1, lat0, lat1 = -170, 190, 74, -42

    def proj(lon, lat):
        x = X0 + (lon - lon0) / (lon1 - lon0) * (X1 - X0)
        yy = map_y0 + (lat0 - lat) / (lat0 - lat1) * (map_y1 - map_y0)
        return x, yy

    # graticule
    for lon in range(-150, 181, 30):
        x, _ = proj(lon, 0)
        d.line([(x, map_y0), (x, map_y1)], fill=(190, 200, 198), width=1)
    for lat in [60, 30, 0, -30]:
        _, yy = proj(0, lat)
        d.line([(X0, yy), (X1, yy)], fill=(190, 200, 198), width=1)
    # continents
    for poly in CONTINENTS:
        pts = [proj(lo, la) for lo, la in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE, width=2)
    # labels
    for txt, lon, lat in [("N. AMERICA", -100, 55), ("S. AMERICA", -60, -18),
                          ("EUROPE", 32, 66), ("AFRICA", 18, 8),
                          ("ASIA", 95, 55), ("AUSTRALIA", 134, -25),
                          ("PACIFIC", -150, -20)]:
        x, yy = proj(lon, lat)
        d.text((x, yy), txt, font=F(SANS_B, 9), fill=(110, 100, 70), anchor="mm")
    # markers: plain chips, except dense clusters drawn as leader-line callouts
    import math
    CLUSTERS = {  # (centre lon, centre lat, members, ring radius px)
        "GULF": (51.0, 25.5, [2, 3, 4, 7, 8, 12, 13, 14, 46, 47], 21),
        "UK": (-1.0, 52.3, [17, 29, 41, 42, 43, 44, 45], 17),
        "DC": (-77.0, 38.9, [31, 32, 37, 38, 39], 15),
        "NYC": (-74.0, 40.7, [35, 36, 40], 13),
        "GAZA": (34.8, 31.5, [9, 10, 15], 12),
    }
    clustered = {}
    for _name, (clon, clat, members, R) in CLUSTERS.items():
        cx, cy = proj(clon, clat)
        for i, n in enumerate(sorted(members)):
            ang = -math.pi / 2 + i * 2 * math.pi / len(members)
            clustered[n] = (cx + R * math.cos(ang), cy + R * math.sin(ang))
    for s in STORIES:
        n, _, _, _, lon, lat, (dx, dy) = s
        x, yy = proj(lon, lat)
        if n in clustered:
            cx, cy = clustered[n]
            d.line([(x, yy), (cx, cy)], fill=GREY, width=1)
            d.ellipse([x - 2, yy - 2, x + 2, yy + 2], fill=INK)
            x, yy = cx, cy
        else:
            x += dx
            yy += dy
        r = 6
        d.ellipse([x - r, yy - r, x + r, yy + r], fill=RED, outline=(255, 255, 255), width=1)
        d.text((x, yy), str(n), font=F(SANS_B, 7), fill=(255, 255, 255), anchor="mm")
    map_bottom = map_y1

    # --- timeline ---
    ty = map_bottom + 10
    tline_y = ty + 26
    rule(d, X0 + 168, X1, tline_y, w=2)
    d.text((X0, tline_y), "THE DAY\nIN TIME (UTC)", font=F(SANS_B, 11), fill=RED, anchor="lm")
    n_t = len(TIMELINE)
    for i, (t, label) in enumerate(TIMELINE):
        cx = X0 + 168 + (i + 0.5) * (X1 - X0 - 168) / n_t
        d.ellipse([cx - 4, tline_y - 4, cx + 4, tline_y + 4], fill=RED)
        d.text((cx, tline_y - 20), t, font=F(SANS_B, 10), fill=INK, anchor="mb")
        lines = wrap(d, label, F(SANS, 8.5), (X1 - X0 - 168) / n_t - 8)
        ly2 = tline_y + 8
        for ln in lines[:2]:
            d.text((cx, ly2), ln, font=F(SANS, 8.5), fill=(40, 40, 40), anchor="ma")
            ly2 += 10
    tl_bottom = tline_y + 8 + 2 * 10 + 4
    rule(d, X0, X1, tl_bottom, w=1)

    # --- story columns ---
    col_top = tl_bottom + 10
    col_bottom = H - 26
    col_w = (X1 - X0 - 2 * 14) // 3
    col_x = [X0, X0 + col_w + 14, X0 + 2 * (col_w + 14)]
    heights = []
    for ci, sections in enumerate(COLUMNS):
        x = col_x[ci]
        y = col_top
        for sec, nums in sections:
            d.text((x, y), sec, font=F(SANS_B, 13), fill=RED)
            rule(d, x, x + col_w, y + 17, fill=RED, w=1)
            y += 20
            for n in nums:
                s = BY_N[n]
                head = f"{n}. {s[2]}"
                hl = wrap(d, head, F(SANS_B, head_sz), col_w)
                sl = wrap(d, s[3], F(SANS, summ_sz), col_w)
                for ln in hl:
                    d.text((x, y), ln, font=F(SANS_B, head_sz), fill=INK)
                    y += head_sz + 2
                for ln in sl:
                    d.text((x, y), ln, font=F(SANS, summ_sz), fill=(45, 45, 45))
                    y += summ_sz + 2
                y += 2
        heights.append(y - col_top)
        if ci < 2:
            d.line([(x + col_w + 7, col_top), (x + col_w + 7, col_bottom)],
                   fill=LIGHT_RULE, width=1)

    # --- footer ---
    rule(d, X0, X1, H - 22, w=1)
    d.text((X0, H - 18),
           "Sources: Reuters, AP, WSJ, CNN, AFP, BBC, Formula1.com & others. "
           "Iran tanker claim (7) unverified; Guterres item (13) is a proposal.",
           font=F(SANS, 9), fill=GREY)
    d.text((X1, H - 18), "SUNDAY, 6 DECEMBER 2026", font=F(SANS_B, 9),
           fill=GREY, anchor="ra")

    img.save(OUT, optimize=True)
    return heights, col_top, col_bottom

if __name__ == "__main__":
    for head_sz, summ_sz in [(12, 10), (11.5, 9.5), (11, 9)]:
        heights, top, bottom = render(head_sz, summ_sz)
        avail = bottom - top
        print(f"head={head_sz} summ={summ_sz} -> col heights {heights} avail {avail}")
        if all(h <= avail for h in heights):
            break
    size = os.path.getsize(OUT)
    print(f"saved {OUT}  {size} bytes  (limit 1048576)")
    print(f"stories on page: {len(STORIES)} (lead 1 + columns "
          f"{sum(len(n) for c in COLUMNS for _, n in c)})")
