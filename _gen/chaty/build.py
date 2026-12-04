import html,os,sys,json
sys.path.insert(0,os.path.dirname(__file__))
from specs import SPECS
OUT=os.path.join(os.path.dirname(__file__),'..','..','chaty')
e=html.escape
CSS="""*{box-sizing:border-box}:root{--bg:#faf7f2;--surface:#fff;--fg:#26221d;--muted:#6b645a;--line:#e6dfd3;--accent:#2f5d3a;--on:#fff;--soft:#eaf2ea}
body{margin:0;background:var(--bg);color:var(--fg);font-family:'Work Sans',system-ui,sans-serif;font-size:15px;line-height:1.55}
h1,h2{font-family:'Fraunces',Georgia,serif;margin:0;text-wrap:balance}
.banner{background:#26221d;color:#faf7f2;font-size:13px;padding:9px 16px;text-align:center}.banner a{color:inherit;font-weight:600}
nav{max-width:1000px;margin:0 auto;padding:14px 16px;display:flex;justify-content:space-between;align-items:center;gap:12px}
.logo{font-family:'Fraunces',Georgia,serif;font-weight:650;font-size:20px}
nav a{font-weight:600;color:var(--on);background:var(--accent);padding:8px 14px;border-radius:9px;text-decoration:none;white-space:nowrap}
.gal{max-width:1000px;margin:0 auto;padding:0 16px;display:grid;grid-template-columns:2fr 1fr 1fr;grid-template-rows:180px 180px;gap:8px}
.gal div{border-radius:12px;background:#ccc center/cover}.gal div:first-child{grid-row:span 2}
@media(max-width:640px){.gal{grid-template-columns:1fr 1fr;grid-template-rows:220px 120px 120px}.gal div:first-child{grid-column:span 2;grid-row:auto}}
.wrap{max-width:1000px;margin:0 auto;padding:24px 16px 40px;display:grid;grid-template-columns:1.6fr 1fr;gap:28px;align-items:start}
@media(max-width:780px){.wrap{grid-template-columns:1fr}}
.main{display:grid;gap:26px;min-width:0}.main h1{font-size:30px;font-weight:650}.sub{color:var(--muted);margin-top:6px}
.facts{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}.facts span{background:var(--surface);border:1px solid var(--line);border-radius:999px;padding:5px 12px;font-size:13px}
h2{font-size:22px;font-weight:500;margin-bottom:10px}.main p{margin:0 0 8px}
.amen{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:8px;padding:0;margin:0;list-style:none}
.amen li{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:10px 12px}
.rev{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:14px;margin-bottom:10px}.rev p{margin:0 0 6px}.rev small{color:var(--muted)}
.box{position:sticky;top:12px;background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:18px;display:grid;gap:12px;box-shadow:0 8px 24px rgba(0,0,0,.06)}
.price{font-size:22px;font-weight:600}.price small{font-size:14px;font-weight:400;color:var(--muted)}
.save{background:var(--soft);color:var(--accent);font-weight:600;font-size:13px;padding:8px 10px;border-radius:9px}
.box label{display:grid;gap:4px;font-size:13px;font-weight:500}
.box input,.box select{font:inherit;padding:9px 10px;border-radius:9px;border:1px solid var(--line);background:var(--bg);color:var(--fg);width:100%;min-width:0}
.row{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.box button{font:inherit;font-weight:600;padding:12px;border-radius:10px;border:0;background:var(--accent);color:var(--on);cursor:pointer;width:100%}
.ok{display:none;background:var(--soft);color:var(--accent);padding:10px;border-radius:9px;font-size:14px}
.muted{color:var(--muted);font-size:13px}
.host{background:var(--surface);border:2px solid var(--accent);border-radius:14px;padding:20px;display:grid;gap:10px;max-width:968px;margin:0 16px 40px}
@media(min-width:1000px){.host{margin:0 auto 40px}}.host p{margin:0}.host ul{margin:0;padding-left:1.1em;display:grid;gap:4px}
.btns{display:flex;gap:10px;flex-wrap:wrap}.btn{display:inline-flex;font-weight:600;padding:11px 18px;border-radius:10px;text-decoration:none;border:1px solid var(--line);color:var(--fg);background:var(--bg)}
.btn.p{background:#25d366;color:#fff;border-color:transparent}
footer{text-align:center;color:var(--muted);font-size:13px;padding:0 16px 30px}"""
def page(s):
    s['imgs']=[u for u in s['imgs'] if not (u.startswith('https://cdn.kudyznudy') and u.endswith('.jpg'))]
    gal=''.join(f'<div style="background-image:url(\'{u}\')" role="img" aria-label="Fotka {e(s["name"])}"></div>' for u in s['imgs'][:5])
    facts=''.join(f'<span>{e(f)}</span>' for f in s['facts'])
    about=''.join(f'<p>{e(p)}</p>' for p in s['about'])
    amen=''.join(f'<li>{e(a)}</li>' for a in s['amen'])
    revs=''
    if s['reviews']:
        revs='<section><h2>Co píšou hosté</h2>'+''.join(f'<div class="rev"><p>„{e(t)}“</p><small>{e(w)}</small></div>' for t,w in s['reviews'])+'</section>'
    why=''.join(f'<li>{e(w)}</li>' for w in s['why'])
    wa="https://wa.me/420607525413?text="+__import__('urllib.parse').parse.quote(f"Dobrý den, viděl jsem ukázku webu pro {s['name']}.")
    pn=f'<p class="muted">{e(s["pricenote"])}</p>' if s['pricenote'] else ''
    return f"""<!doctype html><html lang="cs"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>{e(s['name'])} · ukázka webu</title><meta property="og:title" content="{e(s['name'])} · ukázka nového webu"><meta property="og:description" content="{e(s['h1'])}">
<meta property="og:image" content="{s['imgs'][0]}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,650&family=Work+Sans:wght@400;500;600&display=swap">
<style>{CSS}</style></head><body>
<div class="banner">Ukázka nového webu pro {e(s['name'])}. <a href="#pro-majitele">Pro majitele</a></div>
<nav><div class="logo">{e(s['name'])}</div><a href="#poptavka">Volné termíny</a></nav>
<div class="gal">{gal}</div>
<div class="wrap"><div class="main">
<header><h1>{e(s['h1'])}</h1><div class="sub">{e(s['place'])}</div><div class="facts">{facts}</div></header>
<section><h2>O chalupě</h2>{about}</section>
<section><h2>Co u nás najdete</h2><ul class="amen">{amen}</ul></section>
{revs}
</div>
<aside class="box" id="poptavka"><div class="price">{e(s['price'])} <small>{e(s['unit'])}</small></div>{pn}
<div class="save">Rezervace napřímo: nejlepší cena, bez poplatků portálů</div>
<form id="f"><div class="row"><label>Příjezd<input type="date" id="a" required></label><label>Odjezd<input type="date" id="d" required></label></div>
<label style="margin-top:8px">Počet osob<input type="number" min="1" value="4"></label>
<label style="margin-top:8px">E-mail nebo telefon<input required placeholder="jana@email.cz"></label>
<button type="submit" style="margin-top:10px">Poptat termín</button></form>
<div class="ok" id="ok">Děkujeme! Ozveme se vám do pár hodin s potvrzením termínu. (Ukázka: nic se neodeslalo.)</div></aside></div>
<section class="host" id="pro-majitele"><h2>Pro majitele: co by vám tento web přinesl</h2>
<p>Dobrý den, jsem Lukas. Tuhle stránku jsem připravil jako ukázku pro {e(s['name'])} z vašich veřejných fotek a textů.</p>
<ul>{why}<li>Funguje na mobilu, odkud dnes hledá většina hostů</li></ul>
<p>Texty, fotky, ceny i barvy upravím podle vás a web dám na vaši adresu. Platíte až po dodání, když se vám bude líbit.</p>
<div class="btns"><a class="btn p" href="{wa}" target="_blank" rel="noreferrer">Napsat Lukasovi na WhatsApp</a><a class="btn" href="mailto:lukydonner1132@gmail.com?subject={__import__('urllib.parse').parse.quote('Web pro '+s['name'])}">E-mail</a></div>
<p class="muted">Fotky a popis pocházejí z vaší veřejné prezentace a slouží jen pro tuto ukázku. Stránka není ve vyhledávačích. Pokud ji nechcete, napište a hned ji smažu.</p></section>
<footer>{e(s['name'])} · {e(s['place'])}</footer>
<script>const a=document.getElementById('a'),d=document.getElementById('d'),t=new Date(),iso=x=>x.toISOString().slice(0,10),add=(x,n)=>{{const y=new Date(x);y.setDate(y.getDate()+n);return y}};
a.value=iso(add(t,30));d.value=iso(add(t,33));a.min=d.min=iso(t);
document.getElementById('f').addEventListener('submit',ev=>{{ev.preventDefault();ev.target.style.display='none';document.getElementById('ok').style.display='block'}});</script>
</body></html>"""
for s in SPECS:
    p=os.path.join(OUT,s['slug']);os.makedirs(p,exist_ok=True)
    open(os.path.join(p,'index.html'),'w').write(page(s))
print(len(SPECS))
