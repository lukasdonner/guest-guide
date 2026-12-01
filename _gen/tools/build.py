#!/usr/bin/env python3
"""Build a personalised guest-guide demo: python3 build.py spec.json OUTDIR -> OUTDIR/d/<slug>/index.html"""
import json, sys, os, html
spec = json.load(open(sys.argv[1])); out = sys.argv[2]
tpl = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.html')).read()
E = html.escape
L = {'T_QUICK':'Quick info','T_EXTRAS':'Make your stay easier','T_EXTRAS_SUB':'Tap to request. {Host} confirms and sends a payment link.',
     'T_CHAT':'Ask the concierge','T_CHAT_SUB':"Write in any language. Anything it can't answer goes straight to {host}.",
     'T_PH':'Type your question…','T_SEND':'Send','T_HANDOFF':'Passed to the host','T_EXTRA':'Paid extra requested',
     'BANNER':'Demo guest guide prepared for {name}. Codes and prices are placeholders.','BANNER_LINK':'For the host'}
L.update(spec.get('labels', {}))
host = spec['host']
info = '\n'.join(f'        <details><summary><span>{E(i["title"])}</span><span>{E(i["hint"])}</span></summary><div class="g-body">{i["body"]}</div></details>' for i in spec['info'])
stay = ''.join(f'<span>{E(a)} <b>{E(b)}</b></span>' for a, b in spec['stay'])
accent = spec.get('accent')
rep = {'LANG': spec.get('lang', 'en'), 'NAME': E(spec['name']), 'OG': E(spec.get('og', 'Guest guide for ' + spec['name'])),
       'HERO': spec.get('hero', 'hsl(218 67% 37%)'), 'ACCENT_VARS': f'--g-accent:{accent};' if accent else '',
       'EYEBROW': E(spec['eyebrow']), 'H1': E(spec['h1']), 'TAGLINE': E(spec['tagline']), 'STAY': stay, 'INFO': info,
       'HOSTBOX': spec['hostbox'], 'FOOTER': E(spec['footer']),
       'DATA': json.dumps(spec['data'], ensure_ascii=False).replace('</', '<\\/')}
for k, v in L.items():
    rep[k] = E(v.format(host=host, Host=host[:1].upper()+host[1:], name=spec['name']))
for k, v in rep.items():
    tpl = tpl.replace('{{' + k + '}}', v)
assert '{{' not in tpl, tpl[tpl.index('{{'):tpl.index('{{') + 40]
d = os.path.join(out, 'd', spec['slug']); os.makedirs(d, exist_ok=True)
open(os.path.join(d, 'index.html'), 'w').write(tpl)
print('https://lukasdonner.github.io/guest-guide/d/' + spec['slug'] + '/')
