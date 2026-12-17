"""Wide (1200x800) carousel views for Hasse and Ads, SV + EN. Run: python3 make3.py"""
import asyncio, html, os
from playwright.async_api import async_playwright
E = html.escape
D = os.path.dirname(os.path.abspath(__file__))
g = {'__file__': os.path.join(D, 'make2.py')}; exec(open(os.path.join(D, 'make2.py')).read().split('\nasync def main')[0], g)
CSS = g['CSS'] + """
.kv{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;padding:16px 18px}
.kv div{background:#fff;border:1px solid #E2E1DC;padding:12px 14px}
.kv small{display:block;font-size:11.5px;color:#6F6E6A;margin-bottom:4px}
.kv b{font:400 30px/1 'Instrument Serif'}
.bars{display:flex;align-items:flex-end;gap:10px;height:170px;padding:10px 18px 0}
.bars i{flex:1;background:#5E646C;display:block}
.bars i.hi{background:#0D0F12}
.days{display:flex;gap:10px;padding:6px 18px 16px;font-size:11.5px;color:#6F6E6A}.days span{flex:1;text-align:center}
.inv{display:grid;grid-template-columns:1.4fr 1fr .9fr 1.4fr;gap:10px;padding:12px 18px;border-bottom:1px solid #ECEBE6;font-size:13.5px;align-items:center}
.inv.h{font:600 11px 'Instrument Sans';letter-spacing:.08em;text-transform:uppercase;color:#6F6E6A}
.ok{color:#2A2E33}.warn{font-weight:600}
.task{display:flex;gap:10px;align-items:flex-start;padding:9px 0;border-top:1px solid #E2E1DC;font-size:13.5px}
.box{width:16px;height:16px;border:1.5px solid #4E545B;flex:none;margin-top:2px}.box.done{background:#4E545B}
"""

T = {
 'sv': dict(ex='Exempel',
   inv='Fakturor att godkänna', invsub='Hasse har stämt av mot beställningar och leveranser', ih=['Leverantör', 'Belopp', 'Förfaller', 'Hasses kontroll'],
   invs=[('Grossisten AB', '18 420 kr', 'i morgon', 'Stämmer med leveransen', 0), ('Mejeriet', '6 380 kr', '23 dec', 'Stämmer med leveransen', 0), ('Brödbagarna', '3 150 kr', '28 dec', '2 backar saknas på följesedeln', 1), ('Städservice', '2 900 kr', '31 dec', 'Samma som förra månaden', 0)],
   iapp='Godkänn 3 som stämmer', iask='Fråga om avvikelsen',
   staff='Personal', ssub='Saras dag', shi='Hej Sara! I dag jobbar du 10–18.', stasks=[('Öppna kassan', 1), ('Ta emot leverans från grossisten 11:00. Hasse har redan kollat följesedeln.', 0), ('Fyll på kylen med havremjölk', 0), ('Stäng och räkna kassan', 0)], srout='Rutiner', srtxt='Så tar du emot en leverans',
   week='Veckan i butiken', wsub='Hasses sammanfattning, söndag 18:00', kv=[('Försäljning', '148 300 kr'), ('Ärenden Hasse löste', '23'), ('Väntar på dig', '2')], wd=['mån', 'tis', 'ons', 'tor', 'fre', 'lör', 'sön'], wnote='Fredag var veckans bästa dag. Havremjölk och kaffe tog slut två gånger, jag föreslår större beställning.',
   # ads
   q='bilverkstad mölndal', sp='Sponsrad', adt='Hamnens Bilverkstad | Service samma dag i Mölndal', add='Boka service eller däckbyte direkt. Vi svarar på SMS och WhatsApp, även på kvällen.', al=['Boka tid', 'Priser', 'Hitta hit'], igcap='Däckbyte innan halkan kommer. Boka på två minuter, vi svarar direkt.', igcta='Boka tid', igh='Däckbyte innan halkan kommer.',
   camp='Kampanjöversikt', csub='Google och Meta, senaste 30 dagarna', ckv=[('Annonsbudget', '6 000 kr'), ('Förfrågningar', '41'), ('Kostnad per förfrågan', '146 kr')], cw=['v. 47', 'v. 48', 'v. 49', 'v. 50'],
   rep='Månadsrapport', rsub='Skickas första måndagen varje månad', rlines=['Fler förfrågningar än förra månaden, mest från Instagram.', 'Annonsen om däckbyte gav flest bokningar. Vi lägger mer budget där.', 'Två nya varianter testas i december.', 'Sökord utan bokningar är pausade.'],
   wa='Annons till WhatsApp', wasub='Klick på annonsen öppnar ett samtal där Nora svarar direkt'),
 'en': dict(ex='Example',
   inv='Invoices to approve', invsub='Hasse has checked them against orders and deliveries', ih=['Supplier', 'Amount', 'Due', "Hasse's check"],
   invs=[('Wholesaler AB', 'SEK 18,420', 'tomorrow', 'Matches the delivery', 0), ('The Dairy', 'SEK 6,380', '23 Dec', 'Matches the delivery', 0), ('The Bakers', 'SEK 3,150', '28 Dec', '2 crates missing on the delivery note', 1), ('Cleaning service', 'SEK 2,900', '31 Dec', 'Same as last month', 0)],
   iapp='Approve the 3 that match', iask='Ask about the difference',
   staff='Staff', ssub="Sara's day", shi='Hi Sara! Today you work 10–18.', stasks=[('Open the till', 1), ("Receive the wholesaler's delivery at 11:00. Hasse has already checked the delivery note.", 0), ('Restock the fridge with oat milk', 0), ('Close and count the till', 0)], srout='Routines', srtxt='How to receive a delivery',
   week='The week in the shop', wsub="Hasse's summary, Sunday 18:00", kv=[('Sales', 'SEK 148,300'), ('Issues Hasse solved', '23'), ('Waiting for you', '2')], wd=['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], wnote='Friday was the best day of the week. Oat milk and coffee ran out twice, so I suggest a bigger order.',
   q='car repair gothenburg', sp='Sponsored', adt='Harbour Car Repair | Same-day service in Mölndal', add='Book a service or a tyre change online. We answer by text and WhatsApp, evenings too.', al=['Book', 'Prices', 'Find us'], igcap='Change your tyres before the ice comes. Book in two minutes, we reply instantly.', igcta='Book now', igh='New tyres before the ice comes.',
   camp='Campaign overview', csub='Google and Meta, last 30 days', ckv=[('Ad budget', 'SEK 6,000'), ('Inquiries', '41'), ('Cost per inquiry', 'SEK 146')], cw=['wk 47', 'wk 48', 'wk 49', 'wk 50'],
   rep='Monthly report', rsub='Sent on the first Monday of every month', rlines=['More inquiries than last month, most from Instagram.', 'The tyre-change ad brought the most bookings. We are moving budget there.', 'Two new variants are being tested in December.', 'Keywords without bookings are paused.'],
   wa='Ad to WhatsApp', wasub='A click on the ad opens a chat where Nora replies instantly'),
}

def h_chat(l):
    s = g['m1'].hasse(l) if 'm1' in g else None
    return g['m1'].hasse(l).replace('left:100px;top:100px', 'left:230px;top:50px').replace('right:70px;top:300px', 'right:220px;top:300px')

def h_inv(l):
    t = T[l]
    rows = ''.join(f'<div class="inv"><b>{E(a)}</b><span>{E(b)}</span><span>{E(c)}</span><span class="{"warn" if w else "ok"}">{E(d)}</span></div>' for a, b, c, d, w in t['invs'])
    return f'''<div class="scene kalkbg"><span class="tag">{t['ex']}</span>
<div class="win" style="left:110px;top:120px;width:980px"><div class="wbar"><b>{t['inv']}</b><span>{t['invsub']}</span></div>
<div class="inv h">{''.join(f'<span>{E(x)}</span>' for x in t['ih'])}</div>{rows}
<div class="btnrow" style="padding:16px 18px;margin:0;max-width:520px"><span class="on">{t['iapp']}</span><span>{t['iask']}</span></div></div></div>'''

def h_staff(l):
    t = T[l]
    tasks = ''.join(f'<div class="task"><span class="box{" done" if d else ""}"></span><span>{E(x)}</span></div>' for x, d in t['stasks'])
    return f'''<div class="scene titanbg"><span class="tag">{t['ex']}</span>
<div class="phone" style="left:200px;top:50px;background:linear-gradient(135deg,#4E545B,#23272D)"><div class="screen">
<div class="bar"><div class="av">S</div><div><b>{t['staff']}</b><span>{t['ssub']}</span></div></div>
<div class="msgs"><div style="font:400 24px/1.15 'Instrument Serif';margin:4px 2px 8px">{E(t['shi'])}</div>{tasks}</div></div></div>
<div class="note" style="right:190px;top:330px"><div class="k">{t['srout']}</div><div style="font:400 22px/1.2 'Instrument Serif'">{E(t['srtxt'])}</div></div></div>'''

def h_week(l):
    t = T[l]
    vals = [38, 52, 47, 61, 92, 80, 34]
    bars = ''.join(f'<i class="{"hi" if v == max(vals) else ""}" style="height:{v}%"></i>' for v in vals)
    return f'''<div class="scene kalkbg"><span class="tag">{t['ex']}</span>
<div class="win" style="left:110px;top:100px;width:980px"><div class="wbar"><b>{t['week']}</b><span>{t['wsub']}</span></div>
<div class="kv">{''.join(f'<div><small>{E(a)}</small><b>{E(b)}</b></div>' for a, b in t['kv'])}</div>
<div class="bars">{bars}</div><div class="days">{''.join(f'<span>{d}</span>' for d in t['wd'])}</div>
<div style="margin:0 18px 18px;padding:14px;background:#F4F3EF;font-size:14px"><b style="display:block;font-size:12px;color:#6F6E6A;margin-bottom:4px">Hasse</b>{E(t['wnote'])}</div></div></div>'''

def a_ads(l):
    t = T[l]
    return f'''<div class="scene kalkbg"><span class="tag">{t['ex']}</span>
<div class="serp" style="left:60px;top:110px;width:560px"><div class="q">{t['q']}</div>
<div class="ad"><small><b>{t['sp']}</b> · hamnensbilverkstad.example</small><h5>{E(t['adt'])}</h5><p>{E(t['add'])}</p>
<div class="links">{''.join(f'<span>{x}</span>' for x in t['al'])}</div></div></div>
<div class="phone" style="right:120px;top:70px;height:680px"><div class="screen post">
<div class="head"><i></i><div><b>hamnensbilverkstad</b><span>{t['sp']}</span></div></div>
<div style="height:300px;background:#2A2E33 url(titan.webp) center/600px;display:flex;align-items:flex-end;padding:24px;color:#EDEEF0;font:400 40px/1.05 'Instrument Serif'">{E(t['igh'])}</div><div class="cta">{t['igcta']}</div>
<p><b>hamnensbilverkstad</b> {E(t['igcap'])}</p></div></div></div>'''

def a_camp(l):
    t = T[l]
    vals = [42, 58, 71, 88]
    bars = ''.join(f'<i class="{"hi" if i == 3 else ""}" style="height:{v}%"></i>' for i, v in enumerate(vals))
    return f'''<div class="scene kalkbg"><span class="tag">{t['ex']}</span>
<div class="win" style="left:150px;top:110px;width:900px"><div class="wbar"><b>{t['camp']}</b><span>{t['csub']}</span></div>
<div class="kv">{''.join(f'<div><small>{E(a)}</small><b>{E(b)}</b></div>' for a, b in t['ckv'])}</div>
<div class="bars" style="height:220px;padding:10px 60px 0">{bars}</div><div class="days" style="padding:6px 60px 20px">{''.join(f'<span>{d}</span>' for d in t['cw'])}</div></div></div>'''

def a_wa(l):
    t = T[l]
    chat = g['m1'].nora(l)
    inner = chat.split('<div class="phone"', 1)[1].split('<div class="card"', 1)[0]
    return f'''<div class="scene kalkbg"><span class="tag">{t['ex']}</span>
<div class="phone" style="left:150px;top:40px;height:620px"><div class="screen post">
<div class="head"><i></i><div><b>nordlicht.lodge</b><span>{T[l]['sp']}</span></div></div>
<img src="photo3.jpg"><div class="cta">Auf WhatsApp schreiben</div>
<p><b>nordlicht.lodge</b> Eine Woche unter dem Polarlicht.</p></div></div>
<div style="position:absolute;left:540px;top:320px;font:400 44px 'Instrument Serif';color:#6F6E6A">→</div>
<div class="phone"{inner.replace('style="left:120px;top:100px"', 'style="left:710px;top:40px;height:620px"')}
<div class="note" style="left:300px;top:690px;width:600px;text-align:center"><div class="k">{t['wa']}</div>{E(t['wasub'])}</div></div>'''

def a_rep(l):
    t = T[l]
    lines = ''.join(f'<div class="task"><span class="box done" style="width:8px;height:8px;border-radius:50%;margin-top:7px"></span><span>{E(x)}</span></div>' for x in t['rlines'])
    return f'''<div class="scene titanbg"><span class="tag">{t['ex']}</span>
<div class="detail" style="left:260px;top:120px;width:680px;padding:34px"><div class="k" style="font:600 11px Instrument Sans;letter-spacing:.1em;text-transform:uppercase;color:#6F6E6A">{t['rsub']}</div>
<h4 style="font-size:40px;margin:8px 0 18px">{t['rep']}</h4>{lines}</div></div>'''

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1200, 'height': 800}, device_scale_factor=2)
        for l in ['sv', 'en']:
            for name, fn in [('hasse-chat', h_chat), ('hasse-inv', h_inv), ('hasse-staff', h_staff), ('hasse-week', h_week),
                             ('ads-pair', a_ads), ('ads-camp', a_camp), ('ads-wa', a_wa), ('ads-report', a_rep)]:
                doc = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=Instrument+Serif&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>{fn(l)}</body></html>'''
                path = os.path.join(D, f'w-{name}-{l}.html'); open(path, 'w').write(doc)
                await pg.goto('file://' + path); await pg.wait_for_load_state('networkidle'); await pg.wait_for_timeout(300)
                await pg.screenshot(path=os.path.join(D, f'wide-{name}-{l}.png'))
        await b.close()
asyncio.run(main())
