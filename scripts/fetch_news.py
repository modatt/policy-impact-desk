"""Fetch news per organization via Google News RSS (stdlib only). Run by GitHub Actions."""
import json, re, html, hashlib, datetime as dt, email.utils, urllib.request, urllib.parse
import xml.etree.ElementTree as ET
SRC = json.load(open('data/sources.json', encoding='utf-8'))
try: old = json.load(open('data/news.json', encoding='utf-8')).get('items', [])
except Exception: old = []
old = [o for o in old if not str(o['id']).startswith('s')]  # drop seed samples
seen = {o['id']: o for o in old}
for s in SRC:
    for hl, ceid in (('en', 'JO:en'), ('ar', 'JO:ar')):
        url = 'https://news.google.com/rss/search?q=%s&hl=%s&gl=JO&ceid=%s' % (
            urllib.parse.quote(s['q'] + ' when:30d'), hl, ceid)
        try:
            xml = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=25).read()
            for it in ET.fromstring(xml).iter('item'):
                link = it.findtext('link') or ''
                d = email.utils.parsedate_to_datetime(it.findtext('pubDate')).date().isoformat()
                summ = re.sub('<[^>]+>', ' ', html.unescape(it.findtext('description') or ''))
                i = hashlib.md5(link.encode()).hexdigest()[:10]
                seen[i] = {'id': i, 'src': s['id'], 'title': html.unescape(it.findtext('title') or ''),
                           'link': link, 'date': d, 'summary': re.sub(r'\s+', ' ', summ).strip()[:300], 'lang': hl}
        except Exception as e:
            print('skip', s['id'], hl, e)
cut = (dt.date.today() - dt.timedelta(days=90)).isoformat()
items = sorted([v for v in seen.values() if v['date'] >= cut], key=lambda x: x['date'], reverse=True)
json.dump({'updated': dt.datetime.utcnow().isoformat() + 'Z', 'items': items}, open('data/news.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(items), 'items')
