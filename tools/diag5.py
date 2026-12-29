"""Diagnostic : billet multi-destinations Paris → Bali, Singapour → Paris, comparé à l'aller simple."""
from checker.fx import FX
from checker.markets import MARKETS
from checker.sources.google import GoogleFlights

fx = FX.load()
g = GoogleFlights(max_requests=12, delay=(3, 5))
for args in [("CDG", "DPS", "2027-08-03", None, None), ("CDG", "DPS", "2027-08-03", "2027-08-21", "SIN"),
             ("CDG", "DPS", "2027-08-03", "2027-08-21", None)]:
    try:
        q = g.search_leg(args[0], args[1], args[2], MARKETS["fr"], False, None, fx, 2, ret_day=args[3], ret_from=args[4])
        print("RÉSULTAT", args, "→", q and (q.price, q.airline, q.time, q.stops, q.duration), "vide" if g.last_empty else "")
    except Exception as e:
        print("RÉSULTAT", args, "→", type(e).__name__, e)
        g.status = "ok"; g.empty_streak = 0
