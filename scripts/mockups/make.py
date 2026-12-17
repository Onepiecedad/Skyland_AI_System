import asyncio, html, os
from playwright.async_api import async_playwright
E = html.escape
D = os.path.dirname(os.path.abspath(__file__))

CSS = """
*{box-sizing:border-box;margin:0}
body{width:900px;height:900px;overflow:hidden;font:15px/1.45 'Instrument Sans',sans-serif;color:#0D0F12}
.scene{position:relative;width:900px;height:900px;overflow:hidden}
.kalkbg{background:#F1F0EC url(kalk.webp) center/900px}
.titanbg{background:#2A2E33 url(titan.webp) center/900px}
.tag{position:absolute;left:36px;top:32px;font:600 12px 'Instrument Sans';letter-spacing:.12em;text-transform:uppercase;color:#6F6E6A}
.titanbg .tag{color:#878C91}
.phone{position:absolute;width:340px;height:700px;border-radius:46px;background:linear-gradient(135deg,#3A3F46,#1C1F24);padding:11px;box-shadow:0 40px 80px -30px rgba(13,15,18,.45),0 2px 0 rgba(255,255,255,.06) inset}
.screen{width:100%;height:100%;border-radius:36px;background:#F4F3EF;overflow:hidden;display:flex;flex-direction:column}
.bar{display:flex;align-items:center;gap:12px;padding:44px 18px 14px;background:#E9E8E3;border-bottom:1px solid #D9D8D2}
.av{width:38px;height:38px;border-radius:50%;background:linear-gradient(135deg,#DADDE1,#8A9097);display:grid;place-items:center;font:400 20px 'Instrument Serif';color:#0D0F12}
.bar b{display:block;font-weight:600;font-size:16px}.bar span{font-size:12px;color:#6F6E6A}
.msgs{flex:1;padding:16px 14px;display:flex;flex-direction:column;gap:9px}
.m{max-width:82%;padding:9px 12px;border-radius:14px;font-size:14px;line-height:1.38}
.m small{display:block;text-align:right;font-size:10.5px;color:#878C91;margin-top:3px}
.in{background:#fff;align-self:flex-start;border-top-left-radius:4px;box-shadow:0 1px 0 #E2E1DC}
.out{background:#2A2E33;color:#EDEEF0;align-self:flex-end;border-top-right-radius:4px}
.out small{color:#9AA0A6}
.pics{display:grid;grid-template-columns:1fr 1fr;gap:4px;margin-top:7px}
.pics img{width:100%;height:78px;object-fit:cover;border-radius:8px;display:block}
.qr{display:flex;gap:6px;align-self:flex-start}
.qr span{border:1px solid #6F6E6A;border-radius:20px;padding:6px 12px;font-size:13px;font-weight:500;background:#fff}
.qr span.on{background:#0D0F12;color:#F1F0EC;border-color:#0D0F12}
.card{position:absolute;background:#fff;border:1px solid #C9CCCF;padding:20px 22px;width:330px;box-shadow:0 30px 60px -30px rgba(13,15,18,.35)}
.card h4{font:400 26px/1.1 'Instrument Serif';margin-bottom:10px}
.card .k{font:600 11px 'Instrument Sans';letter-spacing:.12em;text-transform:uppercase;color:#6F6E6A;margin-bottom:8px}
.card p{font-size:14px;color:#2A2E33}
.card ul{list-style:none;padding:0;margin-top:10px;font-size:14px}
.card li{padding:7px 0;border-top:1px solid #E2E1DC;display:flex;justify-content:space-between;gap:10px}
.dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:#5E646C;margin-right:8px;vertical-align:middle}
.serp{position:absolute;background:#fff;border:1px solid #C9CCCF;width:520px;padding:22px 24px;box-shadow:0 30px 60px -30px rgba(13,15,18,.3)}
.q{border:1px solid #C9CCCF;border-radius:24px;padding:10px 18px;font-size:15px;color:#2A2E33;margin-bottom:18px}
.ad small{font-size:12px;color:#2A2E33}.ad small b{font-weight:600}
.ad h5{font:500 19px/1.3 'Instrument Sans';color:#1F3A5F;margin:4px 0 5px}
.ad p{font-size:14px;color:#4E545B}
.links{display:flex;gap:16px;margin-top:8px;font-size:13.5px;color:#1F3A5F}
.post img{width:100%;height:300px;object-fit:cover;display:block}
.post .head{display:flex;gap:10px;align-items:center;padding:44px 14px 10px}
.post .head i{width:32px;height:32px;border-radius:50%;background:#B5B3AE;display:block}
.post .head b{font-size:13.5px}.post .head span{display:block;font-size:11px;color:#6F6E6A}
.post .cta{margin:10px 14px;background:#0D0F12;color:#F1F0EC;text-align:center;padding:10px;border-radius:8px;font-weight:600;font-size:14px}
.post p{padding:0 14px;font-size:13.5px}
"""

T = {
 'sv': dict(ex='Exempel', ch='WhatsApp · svarar direkt', warm='Varm lead', lead='Lena M.',
            rows=[('Personer','2'),('Önskar','Nordlicht-veckan, februari'),('Språk','Tyska'),('Vill','Bli uppringd')], conv='Hela samtalet bifogat',
            hname='Hasse', hsub='Din butik i dag',
            h1='God morgon. Leveransen från grossisten kom inte i går. Ska jag ringa och fråga?', b1=('Ja, ring','Jag tar det'),
            h2='Havremjölken säljer snabbt. 6 kvar, det räcker till i morgon. Beställa 24 som vanligt?', b2=('Beställ','Vänta'),
            me='Beställ', h3='Klart. Beställningen är skickad.',
            today='I dag', trows=[('Klart utan dig','3'),('Väntar på ditt ja','1'),('Fakturor att betala','2')],
            sp='Sponsrad', web='Webbplats'),
 'en': dict(ex='Example', ch='WhatsApp · replies instantly', warm='Warm lead', lead='Lena M.',
            rows=[('Guests','2'),('Wants','Northern lights week, February'),('Language','German'),('Next step','Call back')], conv='Full conversation attached',
            hname='Hasse', hsub='Your shop today',
            h1="Good morning. Yesterday's delivery from the wholesaler never came. Shall I call them?", b1=('Yes, call','I\'ll do it'),
            h2='Oat milk is selling fast. 6 left, enough until tomorrow. Order 24 as usual?', b2=('Order','Wait'),
            me='Order', h3='Done. The order has been sent.',
            today='Today', trows=[('Done without you','3'),('Waiting for your yes','1'),('Invoices to pay','2')],
            sp='Sponsored', web='Website'),
}

def nora(l):
    t = T[l]
    return f'''<div class="scene kalkbg"><span class="tag">{t['ex']}</span>
<div class="phone" style="left:120px;top:100px"><div class="screen">
<div class="bar"><div class="av">N</div><div><b>Nora</b><span>{t['ch']}</span></div></div>
<div class="msgs">
<div class="m in">Hallo! Habt ihr noch Plätze für die Nordlicht-Woche im Februar? Wir sind zu zweit.<small>22:47</small></div>
<div class="m out">Hallo und willkommen! Ja, im Februar gibt es noch Plätze. So sieht es bei uns aus:<div class="pics"><img src="photo1.jpg"><img src="photo2.jpg"></div><small>22:47</small></div>
<div class="m out">Möchtet ihr kurz mit dem Gastgeber telefonieren? Er beantwortet alle Fragen zu Terminen und Preisen.<small>22:48</small></div>
<div class="qr"><span class="on">Ja, gerne</span><span>Nein, danke</span></div>
</div></div></div>
<div class="card" style="right:60px;top:430px"><div class="k"><span class="dot"></span>{t['warm']} · 22:49</div><h4>{t['lead']}</h4>
<ul>{''.join(f'<li><span>{E(a)}</span><b>{E(b)}</b></li>' for a,b in t['rows'])}</ul><p style="margin-top:10px;color:#6F6E6A;font-size:13px">{t['conv']}</p></div></div>'''

def hasse(l):
    t = T[l]
    return f'''<div class="scene titanbg"><span class="tag">{t['ex']}</span>
<div class="phone" style="left:100px;top:100px;background:linear-gradient(135deg,#4E545B,#23272D)"><div class="screen">
<div class="bar"><div class="av">H</div><div><b>{t['hname']}</b><span>{t['hsub']}</span></div></div>
<div class="msgs">
<div class="m in">{E(t['h1'])}<small>07:02</small></div>
<div class="qr"><span>{E(t['b1'][0])}</span><span>{E(t['b1'][1])}</span></div>
<div class="m in">{E(t['h2'])}<small>07:03</small></div>
<div class="qr"><span class="on">{E(t['b2'][0])}</span><span>{E(t['b2'][1])}</span></div>
<div class="m in">{E(t['h3'])}<small>07:05</small></div>
</div></div></div>
<div class="card" style="right:70px;top:300px;width:300px"><div class="k">{t['today']}</div>
<ul>{''.join(f'<li><span>{E(a)}</span><b style="font:400 24px/1 Instrument Serif">{E(b)}</b></li>' for a,b in t['trows'])}</ul></div></div>'''

def el(l):
    t = T[l]
    return f'''<div class="scene kalkbg"><span class="tag">{t['ex']}</span>
<div class="serp" style="left:50px;top:90px;width:470px"><div class="q">nordlichter lappland reise</div>
<div class="ad"><small><b>{t['sp']}</b> · nordlicht-lodge.example</small>
<h5>Nordlicht-Woche in Lappland | Kleine Gruppen, eigene Lodge</h5>
<p>Sieben Nächte mit Hundeschlitten und Polarlicht. Jetzt freie Termine im Februar ansehen.</p>
<div class="links"><span>Termine</span><span>Preise</span><span>Anfrage</span></div></div></div>
<div class="phone" style="right:50px;top:300px;height:640px"><div class="screen post">
<div class="head"><i></i><div><b>nordlicht.lodge</b><span>{t['sp']}</span></div></div>
<img src="photo3.jpg">
<div class="cta">Auf WhatsApp schreiben</div>
<p><b>nordlicht.lodge</b> Eine Woche unter dem Polarlicht. Schreib uns, wir antworten sofort, auch am Abend.</p>
</div></div></div>'''

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 900, 'height': 900}, device_scale_factor=2)
        for l in ['sv', 'en']:
            for name, fn in [('nora', nora), ('hasse', hasse), ('el', el)]:
                doc = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=Instrument+Serif&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>{fn(l)}</body></html>'''
                path = os.path.join(D, f'{name}-{l}.html'); open(path, 'w').write(doc)
                await pg.goto('file://' + path); await pg.wait_for_load_state('networkidle'); await pg.wait_for_timeout(400)
                await pg.screenshot(path=os.path.join(D, f'mock-{name}-{l}.png'))
        await b.close()
asyncio.run(main())
