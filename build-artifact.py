#!/usr/bin/env python3
"""Inline every local asset into a single self-contained page for publishing."""
import base64, re, sys

src   = open('index.html').read()
body  = src.split('<body>', 1)[1].split('</body>', 1)[0]
style = src.split('<style>', 1)[1].split('</style>', 1)[0]
title = re.search(r'<title>(.*?)</title>', src).group(1)

MIME = {'png': 'image/png', 'jpg': 'image/jpeg', 'jpeg': 'image/jpeg'}

def uri(path):
    ext = path.rsplit('.', 1)[-1].lower()
    return 'data:%s;base64,%s' % (MIME[ext], base64.b64encode(open(path, 'rb').read()).decode())

# src="assets/..." (grid thumbs, logo) and data-zoom="assets/..." (hi-res)
body = re.sub(r'src="(assets/[^"]+)"',       lambda m: 'src="%s"' % uri(m.group(1)), body)
body = re.sub(r'data-zoom="(assets/[^"]+)"', lambda m: 'data-zoom="%s"' % uri(m.group(1)), body)

out = '<title>%s</title>\n<style>%s</style>\n%s' % (title, style, body)
open('artifact.html', 'w').write(out)

leftover = re.findall(r'(?:src|data-zoom)="assets/', out)
print('artifact.html  %.2f MB' % (len(out) / 1024 / 1024))
print('inlined thumbs+logo: %d | inlined zooms: %d | leftover refs: %d'
      % (out.count('src="data:image/png'), out.count('data-zoom="data:image/jpeg'), len(leftover)))
sys.exit(1 if leftover else 0)
