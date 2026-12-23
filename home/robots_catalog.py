"""Robots page catalog (v3, live-safe draft; NOT live until Isaac says go).

Every price and "what's included" line is a Muse proposal awaiting Isaac's okay.
Route (chosen 2026-12-13): robots are bought from a US dealer / reseller program, not
imported direct. Three ways to buy: buy set up, rent for an event (with our operator),
monthly plan (robot plus support). Cost figures live in robots-draft/SUMMARY.md, not here.
Specs come from the maker's and dealers' public pages (read 2026-12-13) and can change.
"""

ROBOTS = [
    {
        "slug": "r1",
        "rent": [("1 hour", 1199), ("Up to 4 hours", 1799), ("Full day, up to 8 hours", 2299)],
        "monthly": 399,
        "name": "Unitree R1",
        "type": "Humanoid",
        "tagline": "The head-turner.",
        "desc": "A walking, talking humanoid people stop and film. Built for showrooms, content and demos.",
        "price": 10490,
        "price_prefix": "",
        "visual": {"kind": "holo", "model": "humanoid", "code": "R1",
                   "note": "Illustration, not a photo. See the real R1 in the maker's film below."},
        "video": "v1Q4Su54iho",
        "video_title": "Unitree R1, official film",
        "stats": [("123 cm", "Height"), ("29 kg", "Weight"), ("20-26", "Moving joints"), ("~1 hr", "Battery")],
        "points": ['Built-in speech and vision AI', 'Sourced through a US dealer, delivered and set up at your business', 'Team training and 90 days of support included'],
        "t_height": "About 123 cm", "t_weight": "About 29 kg", "t_joints": "20 to 26",
        "t_battery": "About 1 hour", "t_program": "Ready-made moves", "t_best": "Showrooms, content, demos",
    },
    {
        "slug": "g1",
        "rent": [("1 hour", 1499), ("Up to 4 hours", 2199), ("Full day, up to 8 hours", 2799)],
        "monthly": 749,
        "name": "Unitree G1",
        "type": "Humanoid",
        "tagline": "The step up.",
        "desc": "Taller, stronger and steadier, with longer run time. For businesses that want the more capable humanoid.",
        "price": 21500,
        "price_prefix": "",
        "visual": {"kind": "photo", "code": "G1", "src": "robots/g1-stage.webp", "w": 880, "h": 1100,
                   "alt": "A real Unitree G1 humanoid robot standing in a spotlight on a show stage",
                   "note": "A real G1 on stage at Japan Mobility Show 2025.",
                   "title": "Japan-Mobility-Show-2025-RuinDig 0564",
                   "credit": "RuinDig/Yuki Uchida", "licence": "CC BY 4.0",
                   "licence_url": "https://creativecommons.org/licenses/by/4.0",
                   "source_url": "https://commons.wikimedia.org/wiki/File:Japan-Mobility-Show-2025-RuinDig_0564.jpg",
                   "changes": "cropped"},
        "video": "GzX1qOIO1bE",
        "video_title": "Unitree G1, official film",
        "stats": [("132 cm", "Height"), ("35 kg", "Weight"), ("23", "Moving joints"), ("~2 hr", "Battery")],
        "points": ['Arms carry about 2 kg each', 'Sourced through a US dealer, delivered and set up at your business', 'Team training and 90 days of support included'],
        "t_height": "About 132 cm", "t_weight": "About 35 kg", "t_joints": "23",
        "t_battery": "About 2 hours", "t_program": "Ready-made moves", "t_best": "Lobbies, booths, bigger demos",
    },
    {
        "slug": "go2-pro",
        "rent": [("1 hour", 799), ("Up to 4 hours", 1199), ("Full day, up to 8 hours", 1499)],
        "monthly": 199,
        "name": "Unitree Go2 Pro",
        "type": "Robot dog",
        "tagline": "The easy first robot.",
        "desc": "A four-legged robot that walks beside you, maps its surroundings and steals the show for a fraction of the cost.",
        "price": 4190,
        "price_prefix": "",
        "visual": {"kind": "photo", "code": "GO2", "src": "robots/go2-street.webp", "w": 800, "h": 800,
                   "alt": "A real Unitree Go2 robot dog walking on a city street",
                   "note": "A real Go2 out in public, Cluj-Napoca, 2025. The exact Go2 version shown may differ from the Go2 Pro.",
                   "title": "Zilele Clujului 2025 - parade (54557876074)",
                   "credit": "Nu\u021b\u0103 Lucian", "licence": "CC BY-SA 2.0",
                   "licence_url": "https://creativecommons.org/licenses/by-sa/2.0",
                   "source_url": "https://commons.wikimedia.org/wiki/File:Zilele_Clujului_2025_-_parade_(54557876074).jpg",
                   "changes": "cropped; this cropped version is shared under the same licence"},
        "video": "6zPvT0ig1VM",
        "video_title": "Unitree Go2, official film",
        "stats": [("4 legs", "Walks, runs, climbs"), ("360\u00b0", "4D LiDAR"), ("8,000 mAh", "Battery"), ("Follow", "Walks beside you")],
        "points": ['Side-follow mode and LiDAR mapping', 'Sourced through a US dealer, delivered and set up at your business', 'Team training and 90 days of support included'],
        "t_height": "Knee-high, four legs", "t_weight": "Light enough to lift", "t_joints": "12 leg motors",
        "t_battery": "8,000 mAh pack", "t_program": "App and remote", "t_best": "First robot, content, education",
    },
    {
        "slug": "r1-edu-custom",
        "rent": [],
        "monthly": None,
        "name": "Custom-Programmed R1 EDU",
        "type": "Humanoid, built for you",
        "tagline": "Programmed by a software team.",
        "desc": "The developer version of the R1, plus one custom routine written by us: your script, your moves, your brand.",
        "price": 22900,
        "price_prefix": "From ",
        "visual": {"kind": "holo", "model": "humanoid", "code": "EDU",
                   "note": "Illustration, not a photo."},
        "video": "v1Q4Su54iho",
        "video_title": "Unitree R1, official film",
        "stats": [("EDU", "Developer model"), ("1", "Custom routine included"), ("123 cm", "Height"), ("~1 hr", "Battery")],
        "points": ['Open for programming', 'One custom routine included, more by quote', 'Sourced through a US dealer, delivered, set up and supported'],
        "t_height": "About 123 cm", "t_weight": "About 29 kg", "t_joints": "Up to 26",
        "t_battery": "About 1 hour", "t_program": "Custom, by TopSoftware", "t_best": "Branded shows, schools, labs",
    },
]

ROBOTS_BY_SLUG = {r["slug"]: r for r in ROBOTS}

# Reserve requests take NO money. They go to a small page on the TopSoftware
# Netlify site (same place as the Zoom booking page), which emails Isaac.
# The main site's own mail is not used. /robots/order/ only redirects there.
RESERVE_URL = "https://topsoftware-sign.netlify.app/reserve/"


def money(n):
    return f"${n:,.0f}"


for _r in ROBOTS:
    _r["price_text"] = money(_r["price"])
    _r["rent_from_text"] = money(_r["rent"][0][1]) if _r["rent"] else ""
    _r["rent_day_text"] = money(_r["rent"][-1][1]) if _r["rent"] else ""
    _r["rent_rows"] = [(str(i), label, money(amount)) for i, (label, amount) in enumerate(_r["rent"])]
    _r["num"] = "%02d" % (ROBOTS.index(_r) + 1)
    _r["monthly_text"] = money(_r["monthly"]) if _r["monthly"] else ""

# Schools and colleges (added 2026-12-13): the programmable R1 EDU, classroom-ready,
# without the custom routine that the "Custom-Programmed R1 EDU" above includes.
SCHOOL_OFFER = {"name": "Unitree R1 EDU for classrooms", "price": 19990, "price_text": "From " + money(19990)}

MONTHLY_TERM = 36       # months (proposal, same term US integrators publish)
