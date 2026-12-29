"""Diagnostic : Bali via Singapour — aller-retour Paris ↔ Singapour + low-cost Singapour ↔ Bali."""
from checker.fx import FX
from checker.markets import MARKETS
from checker.sources.google import GoogleFlights

fx = FX.load()
g = GoogleFlights(max_requests=12, delay=(3, 5))
for args in [("CDG", "SIN", "2027-08-03", "2027-08-21", None, 19), ("CDG", "DPS", "2027-08-03", "2027-08-21", "SIN", 19),
             ("SIN", "DPS", "2027-08-04", None, None, None), ("DPS", "SIN", "2027-08-19", None, None, None),
             ("LYS", "SIN", "2027-08-03", "2027-08-21", None, 19), ("GVA", "SIN", "2027-08-03", "2027-08-21", None, 19)]:
    try:
        q = g.search_leg(args[0], args[1], args[2], MARKETS["fr"], False, None, fx, 2, max_layover=4 if args[5] else None,
                         ret_day=args[3], ret_from=args[4], max_duration=args[5])
        print("RÉSULTAT", args[:5], "→", q and (q.price, q.airline, q.time, q.stops, q.duration), "vide" if g.last_empty else "")
    except Exception as e:
        print("RÉSULTAT", args[:5], "→", type(e).__name__, e)
        g.status = "ok"; g.empty_streak = 0
