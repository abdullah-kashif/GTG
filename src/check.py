from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
from collections import Counter
import json
class Page(HTMLParser):
    def __init__(self): super().__init__(); self.ids=Counter();self.refs=[];self.controls=[];self.h1=0
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if d.get('id'): self.ids[d['id']]+=1
        if d.get('aria-controls'): self.controls.append(d['aria-controls'])
        if tag=='h1': self.h1+=1
        self.refs.extend(d[a] for a in ('href','src') if d.get(a))
root=Path(__file__).resolve().parents[1];pages={}
for f in root.rglob('*.html'):
    page=Page();page.feed(f.read_text(encoding='utf-8'))
    assert page.h1==1 and max(page.ids.values())==1 and all(page.ids[i] for i in page.controls), f
    pages[f]=page
refs=0
for f,page in pages.items():
    for ref in page.refs:
        u=urlsplit(ref)
        if u.scheme: continue
        if not u.path: dst=f
        else:
            dst=root/u.path.strip('/') if u.path.startswith('/') else f.parent/u.path
            if dst.is_dir(): dst=dst/'index.html'
        assert dst.exists(),(f,ref,dst)
        if u.fragment: assert pages[dst].ids[u.fragment]==1,(f,ref)
        refs+=1
index=json.loads((root/'assets/data/search-index.json').read_text(encoding='utf-8'))
assert all(root/e['url'].strip('/')/'index.html' in pages for e in index)
print(f'Checked {len(pages)} pages, {refs} local references, {len(index)} search entries, unique headings, and menu control targets.')
