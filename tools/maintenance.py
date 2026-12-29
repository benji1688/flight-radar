"""Maintenance : état du bot Telegram et des alertes, suppression d'alertes.

Les journaux GitHub de ce dépôt sont publics : on n'y écrit ni destinations ni dates,
seulement les numéros d'alerte et des indicateurs.
"""
import json, os, sys, urllib.request

worker = os.environ["WORKER_URL"].rstrip("/")
key = os.environ["API_KEY"]
bot = os.environ["TELEGRAM_BOT_TOKEN"]
mode = os.environ.get("MODE", "liste")
keep_codes = {x.strip().upper() for x in os.environ.get("KEEP", "").split(",") if x.strip()}


def call(url, data=None, auth=True):
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None,
                                 method="POST" if data is not None else "GET",
                                 headers={"content-type": "application/json", "user-agent": "flight-radar-maintenance",
                                          **({"authorization": f"Bearer {key}"} if auth else {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


info = call(f"https://api.telegram.org/bot{bot}/getWebhookInfo", auth=False)["result"]
print("Webhook Telegram branché :", bool(info.get("url")))
print("Messages en attente :", info.get("pending_update_count"))
print("Dernière erreur :", info.get("last_error_message") or "aucune", info.get("last_error_date") or "")

alerts = call(f"{worker}/api/alerts")
print(f"{len(alerts)} alerte(s)")
for a in alerts:
    codes = set(a.get("origins", [])) | set(a.get("destinations", []))
    print(f"  {a['id']} · {'active' if a.get('active', True) else 'en pause'} · "
          f"{'garder' if codes & keep_codes else 'à supprimer' if keep_codes else ''}")

if mode == "supprimer":
    if not keep_codes:
        sys.exit("KEEP vide : rien supprimé (sécurité)")
    ids = [a["id"] for a in alerts if not ((set(a.get("origins", [])) | set(a.get("destinations", []))) & keep_codes)]
    res = call(f"{worker}/api/alerts/delete", {"ids": ids})
    print("Supprimées :", ids, "· restantes :", res["remaining"])
