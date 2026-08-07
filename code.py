"""Emit the full platform: letterhead, WebGL2 surface, slices, exports."""
import re
from pathlib import Path

out = (Path('template.html').read_text()
       .replace('__PAYLOAD__', Path('payload.json').read_text())
       .replace('__SURFACE__', Path('surface.json').read_text())
       .replace('__LOGOS__',   Path('logos.json').read_text()))

# Structural checks. An unclosed container does not fail visibly — it silently
# turns every following section into a grid item of .layout — so it is checked.
body = out[out.index('<body>'):out.index('</body>')]
o, c = len(re.findall(r'<div\b', body)), len(re.findall(r'</div>', body))
assert o == c, f'unbalanced <div>: {o} open, {c} close'

depth = 0
i = body.index('<div class="layout"')
closed_before_details = False
for m in re.finditer(r'<(/?)div\b', body):
    if m.start() < i:
        continue
    depth += -1 if m.group(1) else 1
    if depth == 0:
        closed_before_details = m.start() < body.index('<details')
        break
assert closed_before_details, '.layout does not close before the collapsible sections'

css = re.search(r'<style>(.*?)</style>', out, re.S).group(1)
assert css.count('{') == css.count('}'), 'unbalanced CSS braces'

p = Path('/mnt/user-data/outputs/language_coverage_atlas.html')
p.write_text(out)
print('written', p, round(p.stat().st_size / 1e6, 2), 'MB — structure checks passed')
