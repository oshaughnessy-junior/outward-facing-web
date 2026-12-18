"""Verify primary links in the rendered bibliography, not just identifier text."""
import sys
from html.parser import HTMLParser
from pathlib import Path


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = set()
        self.ids = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get('id'):
            self.ids.append(attrs['id'])
        if tag == 'a':
            self.hrefs.add(attrs.get('href'))


page = Links()
page.feed((Path(sys.argv[1]) / 'publications/index.html').read_text())
# New arrivals and an earlier imported eprint must expose clickable primary sources.
for ident in ('2612.29074', '2612.29073', '2612.02769', '2611.41737', '2611.33239', '2611.31123',
              '2611.26534', '2609.29969', '2610.40144'):
    assert f'https://arxiv.org/abs/{ident}' in page.hrefs, ident
assert 'https://arxiv.org/abs/' not in page.hrefs, 'Empty arXiv button'
# A late-added September entry must not precede October/November/December.
positions = [page.ids.index('arxiv-' + ident)
             for ident in ('2612.02769', '2611.26534', '2610.40144', '2609.29969')]
assert positions == sorted(positions), 'Within-year month ordering regressed'
print('Rendered bibliography primary links passed')
