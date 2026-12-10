#!/usr/bin/env python3
"""Construye herramientas/<slug>/index.html desde tools/src/<slug>.html y el hub."""
import re, os, json, html
root = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(root, '..', 'herramientas')
tpl = open(os.path.join(root, 'template.html'), encoding='utf-8').read()
meta = []
for fn in sorted(os.listdir(os.path.join(root, 'src'))):
    if not fn.endswith('.html'): continue
    src = open(os.path.join(root, 'src', fn), encoding='utf-8').read()
    m = re.match(r'---\n(.*?)\n---\n(.*)', src, re.S); head, rest = m.group(1), m.group(2)
    d = dict(l.split(': ', 1) for l in head.split('\n') if ': ' in l)
    css = ''; mc = re.search(r'<style>(.*?)</style>', rest, re.S)
    if mc: css = mc.group(1); rest = rest.replace(mc.group(0), '')
    script = ''; ms = re.search(r'<script>(.*)</script>', rest, re.S)
    if ms: script = ms.group(1); rest = rest.replace(ms.group(0), '')
    page = tpl
    for k, v in {'__TITLE__': d['title'], '__DESC__': d['desc'], '__SLUG__': d['slug'], '__CAT__': d['cat'], '__EXTRA_CSS__': css, '__BODY__': rest.strip(), '__SCRIPT__': script}.items():
        page = page.replace(k, v)
    os.makedirs(os.path.join(out, d['slug']), exist_ok=True)
    open(os.path.join(out, d['slug'], 'index.html'), 'w', encoding='utf-8').write(page)
    meta.append(d)
# hub (usa la misma plantilla)
cards = json.dumps([{k: d[k] for k in ('slug', 'title', 'desc', 'cat')} | {'order': int(d.get('order', 99))} for d in meta], ensure_ascii=False)
src = open(os.path.join(root, 'hub.html'), encoding='utf-8').read()
m = re.match(r'---\n(.*?)\n---\n(.*)', src, re.S); d = dict(l.split(': ', 1) for l in m.group(1).split('\n') if ': ' in l); rest = m.group(2)
css = ''; mc = re.search(r'<style>(.*?)</style>', rest, re.S)
if mc: css = mc.group(1); rest = rest.replace(mc.group(0), '')
ms = re.search(r'<script>(.*)</script>', rest, re.S); script = ms.group(1).replace('__TOOLS__', cards); rest = rest.replace(ms.group(0), '')
page = tpl.replace('/herramientas/__SLUG__/', '/herramientas/')
for k, v in {'__TITLE__': d['title'], '__DESC__': d['desc'], '__SLUG__': 'hub', '__CAT__': d['cat'], '__EXTRA_CSS__': css, '__BODY__': rest.strip(), '__SCRIPT__': script}.items():
    page = page.replace(k, v)
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page)
print(len(meta), 'herramientas')
