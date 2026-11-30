"""Diagnostic : billets aller-retour long-courrier (Paris–Bangkok) — réponses vides ou blocage ?"""
import time
from checker.fx import FX
from checker.markets import MARKETS
from checker.sources.google import GoogleFlights

fx = FX.load()
g = GoogleFlights(max_requests=40, delay=(3, 5))
tests = [("CDG", "BKK", "2027-08-02", "2027-08-20"), ("CDG", "BKK", "2027-08-02", None),
         ("CDG", "LHR", "2026-12-10", None), ("GVA", "BKK", "2027-08-03", "2027-08-20"),
         ("CDG", "BKK", "2027-03-02", "2027-03-20"), ("CDG", "BKK", "2027-08-04", "2027-08-22")]
for o, dst, out, ret in tests:
    t0 = time.time()
    try:
        q = g.search_leg(o, dst, out, MARKETS["fr"], False, None, fx, 2, ret_day=ret)
        print(o, dst, out, ret, "→", q and (q.price, q.airline, q.time, q.stops, q.duration), "vide" if g.last_empty else "", f"{time.time()-t0:.1f}s")
    except Exception as e:
        print(o, dst, out, ret, "→ EXC", type(e).__name__, e)
        g.status = "ok"; g.empty_streak = 0
print("requêtes", g.requests, "vides", g.empty)
