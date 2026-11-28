# data.py — story data for news-image-20261128 (Saturday 28 November 2026)
# Written fresh in this session. Every number asserted before drawing.
# Regions: Europe, East Asia, Middle East, Latin America, Oceania,
# North America, South Asia, Africa, SE Asia, Global.

DATE_LINE = "SATURDAY 28 NOVEMBER 2026"
SUBHEAD = ("VICTORIA LANDSLIDE  ·  TAIWAN VOTES NUCLEAR YES  ·  "
           "KUNAR SCHOOL BLAST")

LEADS = [
    {
        "n": 1, "region": "Oceania", "art": "ballot",
        "kicker": "AUSTRALIA — VICTORIA VOTES",
        "headline": "Labor out after 12 years in Victoria landslide",
        "deck": "Wilson, 36, first woman to win the premiership at "
                "the polls; Carroll loses his own seat.",
        "banner": "COALITION 49+ OF 88 · LABOR 54 → 5",
        "source": "Reuters · ABC",
        "pin": (144.9, -37.8),  # Melbourne
    },
    {
        "n": 2, "region": "East Asia", "art": "ballot",
        "kicker": "TAIWAN — LOCAL ELECTIONS",
        "headline": "Taiwan votes: KMT holds the cities, nuclear wins",
        "deck": "Referendum passes, 7.43m yes; China sends 33 "
                "warplanes around the island.",
        "banner": "KMT 11 · DPP 10 · NUCLEAR YES 62%",
        "source": "Central Election Commission · Guardian",
        "pin": (121.6, 25.0),  # Taipei
    },
    {
        "n": 3, "region": "South Asia", "art": "blast",
        "kicker": "AFGHANISTAN — KUNAR",
        "headline": "Blast beside Afghan school kills 10 children",
        "deck": "Mining explosives depot beside the school; officials "
                "blame negligence.",
        "banner": "10 KILLED · 110 HURT — MOSTLY CHILDREN",
        "source": "AP · Reuters",
        "pin": (71.2, 34.4),  # Asadabad
    },
]

PANELS = [
    {"n": 4, "region": "Europe", "art": "drone", "tag": "CLAIM",
     "headline": "Russia claims record drone night",
     "line": "1,246 downed, Moscow says; Ukraine: 162 fired, 141 "
             "downed; 9 killed.",
     "source": "Reuters · Ukrinform", "pin": (37.6, 55.8)},
    {"n": 5, "region": "SE Asia", "art": "blast", "tag": "REPORTED",
     "headline": "Myanmar wedding strike kills about 20",
     "line": "Witnesses: children among the dead; rights group puts "
             "toll at 21+.",
     "source": "Al Jazeera · SCMP", "pin": (96.1, 21.9)},
    {"n": 6, "region": "Middle East", "art": "missile", "tag": "REPORTED",
     "headline": "Houthis and Saudis trade attacks on capitals",
     "line": "Missile at Riyadh shot down; Sanaa strikes wound 15+; "
             "ship boarded.",
     "source": "Africanews · MEE", "pin": (46.7, 24.7)},
    {"n": 7, "region": "Latin America", "art": "gavel", "tag": "OFFICIAL",
     "headline": "Tribunal rejects Argentina's Falklands bid",
     "line": "ITLOS 18–3: no jurisdiction; Sea Lion oil project goes "
             "ahead.",
     "source": "BBC · CBS", "pin": (-58.9, -51.7)},
    {"n": 8, "region": "Middle East", "art": "handshake", "tag": "REPORTED",
     "headline": "Netanyahu offers Eisenkot rotating premiership",
     "line": "Two years each, Eisenkot first; he has not accepted "
             "the offer.",
     "source": "France 24 · ANSA", "pin": (35.2, 31.8)},
    {"n": 9, "region": "Middle East", "art": "drone", "tag": "REPORTED",
     "headline": "Italy: Iranian-made drone killed 2 in Kuwait",
     "line": "Rome and Kuwait blame Tehran for Thursday's attack; "
             "UN chief condemns.",
     "source": "Al Jazeera · ANSA", "pin": (47.9, 29.4)},
    {"n": 10, "region": "Europe", "art": "quote", "tag": "REPORTED",
     "headline": "Zelenskyy: Trump–Putin friendship 'strange'",
     "line": "BBC interview: Putin is an aggressor; urges US to press "
             "Russia harder.",
     "source": "BBC · CBS", "pin": (30.5, 50.4)},
    {"n": 11, "region": "Latin America", "art": "flood", "tag": "OFFICIAL",
     "headline": "El Niño floods hit Peru and Ecuador",
     "line": "Ecuador: 34 dead, 47,000 affected; 2,000 families hit "
             "in Piura.",
     "source": "Al Jazeera · SCMP", "pin": (-78.5, -1.5)},
    {"n": 12, "region": "Middle East", "art": "cross", "tag": "OFFICIAL",
     "headline": "IDF confirms Gaza clinic strike, 2 dead",
     "line": "Army says the two MSF guards were Hamas; MSF rejects "
             "it; WHO condemns.",
     "source": "France 24 · BBC", "pin": (34.5, 31.5)},
    {"n": 13, "region": "Europe", "art": "fence", "tag": "OFFICIAL",
     "headline": "Estonia to close Russia border on 1 December",
     "line": "All five road crossings shut; NATO jets scrambled over "
             "Latvian drone.",
     "source": "Euronews", "pin": (24.7, 59.4)},
    {"n": 14, "region": "East Asia", "art": "coin", "tag": "REPORTED",
     "headline": "North Korea hackers launder $6.3bn crypto haul",
     "line": "Largest known crypto theft, 29 Oct; launderers use "
             "little-known services.",
     "source": "Japan Times · The National", "pin": (125.8, 39.0)},
    {"n": 15, "region": "North America", "art": "ball", "tag": "OFFICIAL",
     "headline": "US women reach 2027 World Cup with 8–0 win",
     "line": "El Salvador beaten 8–0; Sanchez scores a first-half "
             "hat-trick.",
     "source": "CBC · Guardian", "pin": (-77.0, 38.9)},
]

DIGEST = [
    ("Zelenskyy: Libya strike not coordinated", "Reuters", "Europe"),
    ("UK energy bills to rise 26% in January", "BBC Business", "Europe"),
    ("Oil near $91 as Houthi attacks tighten supply", "OilPrice", "Global"),
    ("Baghdad moves to control Kurdish oil and borders", "France 24", "Middle East"),
    ("Tirana student protests turn violent", "CBC", "Europe"),
    ("North Korea and Russia agree to boost joint projects", "Yonhap", "East Asia"),
    ("US blockade pushes Chinese refiners off Iranian oil", "BBC Chinese", "East Asia"),
    ("Chinese radar seen at Cambodia's Ream naval base", "SCMP", "SE Asia"),
    ("Thousands protest power rates in Puerto Rico", "Al Jazeera", "North America"),
    ("Matildas beat Colombia 3–1, Catley's 150th", "ABC Australia", "Oceania"),
    ("Bezzecchi wins Valencia MotoGP sprint", "Asharq Al-Awsat", "Europe"),
    ("Japan's births rise for first time in 11 years", "Japan Times", "East Asia"),
    ("Argentina bans gambling ads, 72 votes", "MercoPress", "Latin America"),
    ("India revives delimitation bill", "Al Jazeera", "South Asia"),
    ("Venezuela to repeal opposition ban", "Al Jazeera", "Latin America"),
    ("Guinea-Bissau junta delays elections to 2028", "Africanews", "Africa"),
    ("South Korea breaks ground on AI data centre", "Yonhap", "East Asia"),
    ("Storms flood Australia's east coast", "Guardian", "Oceania"),
    ("Putin unveils new nuclear submarine", "Al Jazeera", "Europe"),
    ("Brazil: Lula picks Trabuco as finance minister", "La Nación", "Latin America"),
    ("Uganda pulls troops from Lubero, DR Congo", "France 24", "Africa"),
    ("Macy's parade held Saturday after first postponement", "BBC", "North America"),
]

KPI = [
    ("KMT 11 · DPP 10", "TAIWAN VOTE"),
    ("NUCLEAR YES 62%", "REFERENDUM"),
    ("1,246 DRONES", "CLAIMED DOWNED"),
    ("10 KILLED · 110 HURT", "KUNAR BLAST"),
    ("COALITION 49+ / 88", "VICTORIA"),
    ("BRENT $91", "OIL"),
]

TIMELINE = [
    ("02:00", "1,246 drones claimed"),
    ("05:30", "Kunar blast, Asadabad"),
    ("07:00", "Victoria polls close"),
    ("08:00", "Taiwan polls close"),
    ("09:00", "ABC calls Victoria"),
    ("14:00", "Taiwan counts complete"),
    ("16:20", "Nuclear vote passes"),
]

DATE_CHECK = [
    ("Spain votes in snap election (Sun 29 — not yet)", "Sun 29 Nov"),
    ("S&P cuts France outlook", "Fri 27 Nov"),
    ("CENTCOM denies $2.5m Hormuz toll", "Fri 27 Nov"),
    ("Germany passes €556bn budget", "Fri 27 Nov"),
    ("Chinese shares +4.2% · Wall St +1.6%", "Fri 27 Nov"),
    ("EU budget summit fails", "Fri 27 Nov"),
    ("Mackenzie guilty, 123 deaths", "Fri 27 Nov"),
    ("Canada upholds Bill 21", "Fri 27 Nov"),
    ("Uganda Ebola trial begins", "Fri 27 Nov"),
    ("Peru helicopter crash, 8 dead", "Fri 27 Nov"),
    ("OpenAI countersues Apple", "Fri 27 Nov"),
    ("Mexico DEA complaint", "Fri 27 Nov"),
]

REGION_BAR_ORDER = ["Europe", "East Asia", "Middle East", "Latin America",
                    "Oceania", "North America", "South Asia", "Africa",
                    "SE Asia", "Global"]


def all_stories():
    return LEADS + PANELS + [
        {"region": r} for (_, _, r) in DIGEST
    ]


def region_counts():
    from collections import Counter
    c = Counter(s["region"] for s in all_stories())
    return {r: c.get(r, 0) for r in REGION_BAR_ORDER}


def validate():
    assert len(LEADS) == 3, "need 3 leads"
    assert len(PANELS) == 12, "need 12 panels"
    assert len(DIGEST) == 22, "need 22 digest lines"
    assert len(LEADS) + len(PANELS) + len(DIGEST) == 37
    for L in LEADS:
        assert len(L["deck"]) <= 90, f"lead deck too long: {L['deck']}"
        assert len(L["banner"]) <= 40, f"banner too long: {L['banner']}"
        assert L["source"]
    for p in PANELS:
        assert len(p["headline"]) <= 48, f"panel headline too long: {p['headline']}"
        assert len(p["line"]) <= 90, f"panel line too long: {p['line']}"
        assert p["tag"] in ("CLAIM", "REPORTED", "OFFICIAL")
    for (t, s, r) in DIGEST:
        assert len(t) <= 52, f"digest too long: {t}"
        assert s and r
    assert len(KPI) == 6
    assert len(TIMELINE) == 7
    pins = [s["pin"] for s in LEADS + PANELS]
    assert len(pins) == 15
    assert len({s["n"] for s in LEADS + PANELS}) == 15
    counts = region_counts()
    assert sum(counts.values()) == 37
    assert len([r for r, v in counts.items() if v]) == 10
    return counts


if __name__ == "__main__":
    print(validate())
