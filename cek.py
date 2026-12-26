import json, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from urllib.parse import urljoin

URL = "https://kariyerkapisi.gov.tr/RSS"
req = urllib.request.Request(URL, headers={"User-Agent": "kpss-atama-takip/1.0"})
with urllib.request.urlopen(req, timeout=30) as r:
    raw = r.read().strip()
try:
    root = ET.fromstring(raw)
except ET.ParseError:
    root = ET.Element("bos")

def date(s):
    try:
        return parsedate_to_datetime(s).date().isoformat()
    except (TypeError, ValueError):
        return s

items = []
for i in root.iter("item"):
    get = lambda tag: (i.findtext(tag) or "").strip()
    items.append({"title": get("title"), "type": get("category"),
                  "link": urljoin(URL, get("link")), "date": date(get("pubDate"))})

if not items:  # boş yanıt gelirse yayındaki eski site korunur
    open("rss_ornek.xml", "wb").write(raw)
    raise SystemExit("RSS'te ilan bulunamadı: rss_ornek.xml dosyasını gönderin")

with open("ilanlar.json", "w", encoding="utf-8") as f:
    json.dump({"updated": datetime.now(timezone.utc).isoformat(), "items": items}, f, ensure_ascii=False)
print(len(items), "ilan yazıldı")
