from html.parser import HTMLParser
from pathlib import Path
import xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
class Scan(HTMLParser):
 def __init__(self,p):
  super().__init__(); self.h1=0; self.links=[]; self.ids=set(); self.labels=[]; self.feed(p.read_text(encoding='utf8'))
 def handle_starttag(self,tag,raw):
  a=dict(raw)
  if tag=='h1':self.h1+=1
  if 'id' in a: assert a['id'] not in self.ids; self.ids.add(a['id'])
  if tag=='label' and 'for' in a:self.labels.append(a['for'])
  if 'href' in a:self.links.append(a['href'])
  if 'src' in a:self.links.append(a['src'])
  if tag=='form':assert a['method']=='dialog'
pages=list(root.rglob('index.html')); assert len(pages)==9
for p in pages:
 s=Scan(p); assert s.h1==1; assert set(s.labels)<=s.ids
 for href in s.links:
  if href.startswith('#'):assert href[1:] in s.ids
  elif not href.startswith('https:'):assert (p.parent/href).exists(),(p,href)
if (root/'sitemap.xml').exists():
 tree=ET.parse(root/'sitemap.xml'); ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
 locations=[a.text for a in tree.findall('.//s:loc',ns)]
 assert len(set(locations))==9 and all(a.startswith('https://') and a.endswith('/') for a in locations)
 assert all(a in (root/'robots.txt').read_text() for a in [locations[0]+'sitemap.xml'])
print('OK: 9 pages, headings, input labels, relative paths and configured sitemap.')
