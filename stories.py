# stories.py — final-edition story set for Saturday
# 5 December 2026. Wires re-swept Sunday 6 Dec morning;
# every Saturday outcome verified against two wire
# sources (Reuters/AP/AFP/BBC/CNN/UKMTO/IAEA/F1).
# Dating: Plateau attacks ran Thu-Fri (toll given Sat);
# Nauru order took effect 1 Dec (reported Sat); El Nino
# warning was Thursday; F-16 was lost Friday (Iran's
# friendly-fire claim is the Saturday item, brief 30);
# Gambia's result and the F1 race fall on Sunday and
# are excluded as outcomes. No FORECAST items remain.

KICKER = ("12 killed in Ukraine - Fort Hood gunman executed - "
          "Reko Diq siege ends - Gambia counts its marbles")

STATS = [
    ("12", "killed in Russian\nstrikes on Ukraine", 1),
    ("8", "hostages killed at\nReko Diq mine", 2),
    ("1961", "last US military\nexecution before Sat", 3),
    ("1.15m", "Gambians registered\nto vote by marble", 4),
    ("570", "suspected meningitis\ncases in Gaza: WHO", 5),
    ("5", "tankers Iran says\nexploded in Gulf", 7),
    ("148", "drones + cruise missiles\nlaunched at Ukraine", 1),
]

TIMELINE = [
    ("00:29", "Riyadh missile\ndowned"),
    ("03:59", "Tianwen-2\nsamples asteroid"),
    ("08:00", "Gambia\npolls open"),
    ("12:30", "Chelsea 3-0\nLiverpool"),
    ("14:00", "Hadjar\ntakes pole"),
    ("17:00", "Gambia\npolls close"),
    ("19:17", "Hasan\nexecuted"),
    ("21:00", "Falcon 9\nlifts off"),
]

HEROES = [
    dict(n=1, place="UKRAINE - WAR", region="EUROPE",
         field="War", cert="CONFIRMED", scene="ukraine",
         tag="12 KILLED",
         headline="Russian strikes kill at least 12; "
                  "power cut all day",
         dek="123 drones and 25 cruise missiles overnight; "
             "ballistic hits on Kyiv and the Kaniv dam. "
             "Hourly cuts in most regions Saturday.",
         why="WHY IT MATTERS: winter strikes leave "
             "millions facing blackouts.",
         src="Reuters / Ukrenergo"),
    dict(n=2, place="PAKISTAN - SIEGE", region="SOUTH ASIA",
         field="Unrest", cert="CONFIRMED", scene="reko",
         tag="8 HOSTAGES DEAD",
         headline="Reko Diq siege ends: 8 hostages "
                  "killed, gunmen dead",
         dek="Troops retook Barrick's camp Saturday; "
             "captors killed 8 hostages (one Australian, "
             "two South Africans). All 7 gunmen dead; "
             "1,000+ out, mine suspended.",
         why="WHY IT MATTERS: a flagship copper-gold "
             "project is shut.",
         src="AP / Reuters"),
    dict(n=3, place="UNITED STATES - JUSTICE",
         region="N. AMERICA", field="Courts",
         cert="CONFIRMED", scene="forthood",
         tag="1ST SINCE 1961",
         headline="Firing squad executes Fort Hood "
                  "gunman",
         dek="Nidal Hasan, who killed 13 in 2009, was "
             "shot by a 14-soldier squad at 19:17 GMT, "
             "minutes after the Supreme Court rejected "
             "his last plea.",
         why="WHY IT MATTERS: first US military "
             "execution since 1961.",
         src="AP / CNN"),
]

MEDIUMS = [
    dict(n=4, place="THE GAMBIA - ELECTION",
         region="AFRICA", field="Politics",
         cert="CONFIRMED", scene="gambia",
         tag="COUNTING",
         headline="Polls close; Gambia counts "
                  "marble votes",
         dek="Barrow seeks a third term against six "
             "challengers; counting began at 17:00 GMT. "
             "Result due Sunday.",
         src="Reuters / AP"),
    dict(n=5, place="GAZA - HUMANITARIAN",
         region="MIDDLE EAST", field="Disaster",
         cert="REPORTED", scene="gaza",
         tag="12 CAMPS",
         headline="Storms flood 12 Gaza camps",
         dek="Rain swamped 12 camps, hitting 4,000+ "
             "people; WHO warns of 570 meningitis "
             "cases (warned Fri).",
         src="Al Jazeera / WHO"),
    dict(n=6, place="SAUDI ARABIA - WAR",
         region="MIDDLE EAST", field="War",
         cert="REPORTED", scene="houthi",
         tag="MISSILE DOWNED",
         headline="Saudis say Houthi missile "
                  "downed over Riyadh",
         dek="Coalition destroyed a ballistic missile "
             "aimed at Riyadh; a second hit Farasan "
             "pier, no injuries.",
         src="Reuters / SPA"),
    dict(n=7, place="IRAN - GULF", region="MIDDLE EAST",
         field="War", cert="CLAIM", scene="tankers",
         tag="5 TANKERS?",
         headline="IRGC says 5 tankers exploded "
                  "in the Gulf",
         dek="Iran says illicit crude-transfer ships "
             "caught fire; AP could not verify. "
             "UKMTO logged a tanker hit 04:56.",
         src="IRGC / AP"),
    dict(n=8, place="QATAR - DIPLOMACY",
         region="MIDDLE EAST", field="Politics",
         cert="CONFIRMED", scene="doha",
         tag="24TH FORUM",
         headline="Doha Forum opens on "
                  "'global trust'",
         dek="6,750 delegates from 126 countries; "
             "Guterres honoured. MI6 puts Russian "
             "casualties at 1.6m.",
         src="QNA / Reuters"),
    dict(n=9, place="VENEZUELA - POLITICS",
         region="LATIN AM.", field="Politics",
         cert="CONFIRMED", scene="convoy",
         tag="LEADER UNHURT",
         headline="Stones thrown at Machado's "
                  "convoy",
         dek="Stones hit the opposition leader's convoy "
             "en route to Guanare; no injuries. "
             "Gonzalez joined her.",
         src="Reuters / AFP"),
    dict(n=10, place="NIGERIA - ATTACKS",
         region="AFRICA", field="Unrest",
         cert="REPORTED", scene="village",
         tag="30+ KILLED",
         headline="Plateau raids: at least 30 "
                  "killed, villages burnt",
         dek="Gunmen hit Barkin Ladi villages Thu-Fri; "
             "Sat tolls run 30 to 62, with 1,000+ "
             "houses burnt.",
         when="Thu-Fri attacks - Sat toll",
         src="Reuters / AFP"),
    dict(n=11, place="UAE - FORMULA 1",
         region="MIDDLE EAST", field="Sport",
         cert="CONFIRMED", scene="f1",
         tag="MAIDEN POLE",
         headline="Hadjar takes first F1 pole "
                  "in Abu Dhabi",
         dek="Hadjar laps 1:23.956 to beat Antonelli "
             "and Russell for Sunday's finale grid.",
         src="F1 / Reuters"),
    dict(n=12, place="ENGLAND - FOOTBALL",
         region="EUROPE", field="Sport",
         cert="CONFIRMED", scene="football",
         tag="CHE 3-0 LIV",
         headline="Chelsea beat 10-man "
                  "Liverpool 3-0",
         dek="Caicedo, Emegha and Estevao score after "
             "Barcola's red card on the hour.",
         src="Reuters / Sky"),
    dict(n=13, place="AUSTRALIA - CRICKET",
         region="OCEANIA", field="Sport",
         cert="CONFIRMED", scene="cricket",
         tag="1 WICKET",
         headline="Sixers win WBBL final off "
                  "the last over",
         dek="Sixers 124/9 chase Perth's 123/9 with "
             "a ball to spare; Gardner stars.",
         src="ESPNcricinfo"),
]

PINS = [
    (1, 30.5, 50.4), (2, 61.7, 29.2), (3, -97.7, 31.1),
    (4, -15.5, 13.4), (5, 34.4, 31.4), (6, 46.7, 24.6),
    (7, 56.5, 26.5), (8, 51.5, 25.3), (9, -69.7, 9.0),
    (10, 8.9, 9.5), (11, 54.6, 24.5), (12, -0.2, 51.5),
    (13, 151.2, -33.9),
]

# (number, place, text, source)
BRIEFS = [
    (14, "PREMIER LEAGUE",
     "Brentford 1-1 Man City, Thiago 88'; Villa 3-3 Palace",
     "PL"),
    (15, "PREMIER LEAGUE",
     "Man Utd 3-1 Coventry after protest delay; Leeds 2-1",
     "PL"),
    (16, "EUROPE FOOTBALL",
     "Barca 4-1 Celta; Frosinone 4-4 Inter; Lecce stun Napoli",
     "Reuters"),
    (17, "UFC RIYADH",
     "Kopylov outpoints Adesanya; Garry TKOs Amosov R4",
     "UFC"),
    (18, "SPACE",
     "Falcon 9 launches NROL-132 at 21:00; booster lands",
     "SpaceX"),
    (19, "CHINA - SPACE",
     "Tianwen-2 grabs first asteroid sample 03:59 GMT",
     "CNSA"),
    (20, "CRYPTO",
     "Bitcoin low $40,833 at 13:09 GMT; closes near $43k",
     "CoinGlass"),
    (21, "GREECE - CYBER",
     "Tax portal offline ~3h Sat after cyberattack",
     "BBC"),
    (22, "INDIA - AVIATION",
     "SpiceJet 6-day halt to scheduled flights begins",
     "PTI"),
    (23, "UKRAINE - NUCLEAR",
     "Zaporizhzhia power restored Sat; 9th IAEA truce",
     "IAEA"),
    (24, "NAURU - HEALTH",
     "HIV test required for Fiji arrivals (order 1 Dec)",
     "AFP"),
    (25, "US WEATHER",
     "Tornado damages homes at Nacogdoches, Texas Sat eve",
     "Fox Wx"),
    (26, "BIATHLON",
     "French pursuit double at Hochfilzen: Simon, Perrot",
     "IBU"),
    (27, "GENEVA CHESS",
     "Rest day Sat; Sindarov leads Gukesh 5.5-3.5 (G9 Fri)",
     "FIDE"),
    (28, "LEBANON",
     "Hezbollah chief vows protest campaign vs government",
     "Reuters"),
    (29, "SYDNEY",
     "Cools Sat after Friday's 40C peak and fire bans",
     "BoM"),
    (30, "IRAN - CLAIM",
     "Tehran: friendly fire downed F-16 lost Friday",
     "CNN"),
    (31, "BOLIVIA",
     "Diesel strike enters day six; talks stall in La Paz",
     "Reuters"),
    (32, "ROME - ITALY",
     "Meloni opens Atreju; pledges 2.5bn euro energy help",
     "LaPresse"),
    (33, "UGANDA",
     "Bus-taxi crash in Kassanda kills 10, six critical",
     "police"),
]

DATE_CHECK = (
    "DATE CHECK - a record, not a forecast: compiled Sun "
    "6 Dec from Saturday reports. LEFT OUT, NOT 5 DEC: "
    "Fujian tunnel fire Fri 23:50 local (26 dead) - "
    "F-16 loss Fri (Iran claim Sat, brief 30) - Sydney "
    "40C peak Fri - US payrolls -6,000 Fri - chess Game 9 "
    "Fri - Buffett death Tue 1 Dec - Gambia result and "
    "F1 race Sun 6 Dec - El Nino warning Thu. Dated in "
    "their lines: Plateau attacks Thu-Fri, Nauru order 1 Dec."
)

LEGEND = ("CONFIRMED 2+ outlets - REPORTED one outlet or "
          "local count - CLAIM one side, unverified - "
          "Every card dated 5 Dec unless its line says "
          "otherwise - Drawings are illustrations")
