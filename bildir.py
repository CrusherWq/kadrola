# Yeni ilanları Telegram kanalına gönderir (GitHub Actions içinde çalışır).
import json, os, time, urllib.request, urllib.parse

SITE = "https://crusherwq.github.io/kadrola/"
token, kanal = os.environ.get("TG_TOKEN"), os.environ.get("TG_KANAL")
if not (token and kanal):
    raise SystemExit(0)
try:
    with urllib.request.urlopen(SITE + "ilanlar.json", timeout=30) as r:
        eski = {x["link"] for x in json.load(r)["items"]}
except (OSError, ValueError, KeyError):
    raise SystemExit(0)  # yayında liste yoksa toplu mesaj atma
with open("ilanlar.json", encoding="utf-8") as f:
    yeni = [x for x in json.load(f)["items"] if x["link"] not in eski]
for x in yeni[:15]:
    metin = f"Yeni ilan: {x['title']}\n{x['link']}\n\nSana uygun mu bak: {SITE}"
    veri = urllib.parse.urlencode({"chat_id": kanal, "text": metin}).encode()
    try:
        urllib.request.urlopen(f"https://api.telegram.org/bot{token}/sendMessage", veri, timeout=30)
        time.sleep(3)
    except OSError as e:
        print("Telegram hatasi:", e)
