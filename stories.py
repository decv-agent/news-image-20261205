# stories.py — verified story set for Saturday 5 December 2026.
# Wires cut-off 15:30 UTC Sat 5 Dec. Every contested figure
# checked against two wire sources (Reuters/AP/AFP/CNN/UKMTO).
# Dating: F-16 loss, Fujian fire (23:50 local), Syria six,
# markets, SA ODI and chess Game 9 are Friday, dated in-line;
# El Nino and Ethiopia are Thursday; Fort Hood, NROL-132, UFC
# and evening football had not happened at cut-off.

KICKER = ("Gambia votes by marble · Kyiv barrage, all-day cuts · "
          "hostages at Reko Diq · Bitcoin at $41,400")

STATS = [
    ("1,146,474", "Gambia voters\nmarble ballot", 1),
    ("4", "killed Kyiv + Kaniv\nall-day power cuts", 2),
    ("950", "rescued at Reko Diq\n~24 still held", 3),
    ("65 yrs", "since last US military\nexecution - tonight", 4),
    ("$41,400", "Bitcoin 13:05 GMT\n-13.8% on the day", 6),
    ("26", "dead in Fujian\ntunnel fire, Fri night", 10),
]

TIMELINE = ("00:29 Riyadh missile  ·  04:56 tanker hit  ·  "
            "08:00 Gambia polls  ·  12:30 Chelsea-Liverpool  ·  "
            "14:00 F1 quali  ·  17:00 polls close  ·  "
            "19:00 Fort Hood  ·  19:48 Falcon 9")

HEROES = [
    dict(n=1, place="GAMBIA · ELECTION", region="AFRICA",
         field="Politics", cert="CONFIRMED", scene="ballot",
         banner="MARBLE BALLOT - POLLS CLOSE 17:00",
         headline="Gambia votes; Barrow seeks third term",
         dek="1,146,474 voters drop marbles into steel drums; "
             "Barrow favoured. Result due Sunday night.",
         why="WHY IT MATTERS: a third term would test the "
             "democracy that ended Jammeh's 22-year rule.",
         src="Reuters / AP"),
    dict(n=2, place="UKRAINE · WAR", region="EUROPE",
         field="War", cert="CONFIRMED", scene="dam",
         banner="4 KILLED - DAM ROAD SHUT",
         headline="Barrage kills 4; all-day power cuts",
         dek="Ballistic missiles hit Kyiv and the Kaniv dam "
             "overnight; Ukrenergo orders round-the-clock "
             "cuts in most regions Saturday.",
         why="WHY IT MATTERS: winter grid strikes leave "
             "millions facing hours without heat or light.",
         src="Reuters / Ukrenergo"),
    dict(n=3, place="PAKISTAN · SIEGE", region="SOUTH ASIA",
         field="Unrest", cert="CONFIRMED", scene="mine",
         banner="950 OUT - HOSTAGES HELD",
         headline="Hostages held at Reko Diq mine",
         dek="Militants rammed Barrick's copper-gold camp "
             "Friday night; about 950 evacuated, some two "
             "dozen hostages held, 8 dead in all.",
         why="WHY IT MATTERS: the siege threatens one of "
             "the world's largest copper-gold projects.",
         src="Reuters / AFP"),
]

MEDIUMS = [
    dict(n=4, place="USA · JUSTICE", region="N. AMERICA",
         field="Courts", cert="FORECAST", scene="prison",
         banner="TONIGHT 19:00 GMT",
         headline="Fort Hood firing squad set for tonight",
         dek="Nidal Hasan, who killed 13 in 2009, faces the "
             "first US military execution since 1961.",
         src="Reuters / AP"),
    dict(n=5, place="SAUDI ARABIA · WAR", region="MIDDLE EAST",
         field="War", cert="REPORTED", scene="missile",
         banner="MISSILE DOWNED - PIER HIT",
         headline="Houthi missile downed over Riyadh",
         dek="Coalition says it destroyed a missile aimed "
             "at Riyadh; a second hit Farasan pier.",
         src="Reuters / SPA"),
    dict(n=6, place="CRYPTO · MARKETS", region="GLOBAL",
         field="Markets", cert="DATA", scene="btc",
         banner="$41,400 AT 13:05 GMT",
         headline="Bitcoin crash deepens to $41,400",
         dek="Down 13.8% by 13:05 GMT after an overnight "
             "flash low near $41,500, lowest since 2024.",
         src="Reuters"),
    dict(n=7, place="UAE · HORMUZ", region="MIDDLE EAST",
         field="War", cert="CONFIRMED", scene="ship",
         banner="33 CREW SAFE",
         headline="Tanker hit off Fujairah",
         dek="Projectile struck Desh Viraat at 04:56 GMT; "
             "fire out, 33 crew safe, attacker unnamed.",
         src="Reuters / UKMTO"),
    dict(n=8, place="IRAN · CLAIM", region="MIDDLE EAST",
         field="War", cert="CLAIM", scene="plane",
         banner="CAUSE UNVERIFIED",
         headline="Iran: friendly fire downed F-16",
         dek="Tehran says another US jet shot down the "
             "F-16 lost Friday; pilot rescued, cause open.",
         when="Fri loss · Sat claim", src="CNN / AP"),
    dict(n=9, place="GAZA · STORMS", region="MIDDLE EAST",
         field="Disaster", cert="CONFIRMED", scene="tents",
         banner="12 CAMPS FLOODED",
         headline="Storms flood 12 Gaza camps",
         dek="Rain flooded camps housing 4,000+ people; "
             "WHO warns of 570 meningitis cases.",
         src="Al Jazeera / WHO"),
    dict(n=10, place="CHINA · FIRE", region="EAST ASIA",
         field="Disaster", cert="CONFIRMED", scene="tunnel",
         banner="26 DEAD",
         headline="Fujian tunnel fire kills 26",
         dek="Truck blaze at 23:50 Friday smoked out the "
             "Jikeng tunnel, trapping a bus.",
         when="Fri night · reported Sat", src="Reuters / CCTV"),
    dict(n=11, place="INDIA · AVIATION", region="SOUTH ASIA",
         field="Business", cert="CONFIRMED", scene="plane",
         banner="GROUNDED 5-10 DEC",
         headline="SpiceJet halts scheduled flights",
         dek="All scheduled services suspended six days "
             "from today; charters fly, restart 11 Dec.",
         src="PTI / Reuters"),
    dict(n=12, place="ENGLAND · FOOTBALL", region="EUROPE",
         field="Sport", cert="CONFIRMED", scene="football",
         banner="CHELSEA 3-0 LIVERPOOL",
         headline="Chelsea thump ten-man Liverpool",
         dek="Caicedo, Emegha, Estevao score; Barcola sent "
             "off. Arsenal stay top on 30 points.",
         src="NBC / wires"),
    dict(n=13, place="QATAR · DOHA FORUM", region="MIDDLE EAST",
         field="Politics", cert="CONFIRMED", scene="doha",
         banner="1.6M CASUALTIES - MI6",
         headline="MI6 chief: Russia losing slowly",
         dek="Metreweli puts Russian casualties at 1.6m "
             "since 2022, warns AI could speed weapons.",
         src="Reuters / CNN"),
    dict(n=14, place="VENEZUELA · RALLY", region="LATIN AM.",
         field="Politics", cert="REPORTED", scene="rally",
         banner="COROMOTO PILGRIMAGE",
         headline="Gonzalez joins Machado at Guanare",
         dek="Back from exile, Gonzalez joins Machado's "
             "Saturday 'pilgrimage of hope'.",
         src="AP / AFP"),
    dict(n=15, place="INDONESIA · PAPUA", region="SE ASIA",
         field="Unrest", cert="REPORTED", scene="village",
         banner="62 DEAD - 11,111 FLED",
         headline="Papua toll put at 62",
         dek="Police said Friday 62 dead, 11,111 displaced; "
             "some counts run higher.",
         when="Fri toll · Sat reports", src="AP / Polri"),
]

PINS = [
    (1, -15.5, 13.4), (2, 30.5, 50.4), (3, 61.7, 29.2),
    (4, -97.7, 31.1), (5, 46.7, 24.6), (6, -40.0, 15.0),
    (7, 58.5, 23.8), (8, 54.0, 27.8), (9, 34.4, 31.4),
    (10, 120.2, 27.3), (11, 77.0, 28.5), (12, -0.2, 51.5),
    (13, 49.8, 24.2), (14, -69.7, 9.0), (15, 139.0, -4.0),
]

BRIEFS = [
    (16, "ABU DHABI F1", "Hadjar tops Q1 1:24.544; race Sun 13:00",
     "Autosport"),
    (17, "GENEVA CHESS", "Rest day; Sindarov leads Gukesh 5.5-3.5",
     "FIDE"),
    (18, "HOCHFILZEN", "French biathlon double: Perrot, Simon win",
     "ProXC"),
    (19, "PREMIER LEAGUE", "Tonight: Forest-Brighton 17:30, Brentford-Man City 20:00",
     "EPL"),
    (20, "UFC RIYADH", "Adesanya v Kopylov main card 18:00 GMT",
     "UFC"),
    (21, "SPACE", "Falcon 9 NROL-132 due 19:48 GMT tonight",
     "SpaceX"),
    (22, "ZAPORIZHZHIA", "IAEA truce in force to repair power line",
     "IAEA"),
    (23, "LEBANON", "Hezbollah chief vows protest campaign",
     "Reuters"),
    (24, "EL NINO", "Strongest since 1950, WMO warned Thu; peak Dec-Jan",
     "WMO"),
    (25, "US WEATHER", "Tornado threat Sat evening, Texas to Arkansas",
     "SPC"),
    (26, "MARKETS FRI", "S&P -1.47%, payrolls -6,000, Nvidia -8%",
     "Reuters"),
    (27, "MERCOSUR FRI", "Lula breaks joint-deal rule; Milei takes chair",
     "AP"),
    (28, "ETHIOPIA THU", "Executive presidency approved; Abiy president Apr 2027",
     "Reuters"),
    (29, "CRICKET FRI", "South Africa beat Bangladesh by 123 runs, lead series 2-0",
     "wires"),
    (30, "SYDNEY", "Heat eases Sat after Friday's 40C peak, fire bans",
     "Reuters"),
    (31, "PACIFIC", "M6.1 quake 05:49 GMT, remote ridge, no tsunami",
     "USGS"),
    (32, "SYRIA FRI", "Israel says it killed 6 armed suspects in south",
     "Reuters"),
    (33, "ABU DHABI", "Imagine Dragons headline F1 Saturday night",
     "wires"),
]

DATE_CHECK = (
    "DATE CHECK - wires to 15:30 UTC Sat. Dated in their lines: "
    "F-16 loss Fri (Iran claim Sat) - Fujian fire Fri 23:50 local "
    "- Syria six, markets, SA ODI, chess Game 9 Fri - El Nino, "
    "Ethiopia Thu. NOT YET HAPPENED: Fort Hood 19:00, Falcon 9 "
    "19:48, UFC 18:00, evening football, Gambia result Sun, "
    "F1 race Sun 13:00. Left out: Buffett death Tue 1 Dec, "
    "Kim-China visit 1-3 Dec, NZ-India Test ended 1 Dec."
)

LEGEND = ("CONFIRMED 2+ outlets - REPORTED one outlet - CLAIM "
          "one side, unverified - DATA market quote - FORECAST "
          "due later today")
