"""Wide (1200x800) Nora carousel views, SV + EN. Run: python3 make2.py"""
import asyncio, html, os, importlib.util
from playwright.async_api import async_playwright
E = html.escape
D = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('m1', os.path.join(D, 'make.py')); m1 = importlib.util.module_from_spec(spec)
src = open(os.path.join(D, 'make.py')).read().split('\nasync def main')[0]; exec(src, m1.__dict__)
CSS = m1.CSS.replace('body{width:900px;height:900px', 'body{width:1200px;height:800px').replace('.scene{position:relative;width:900px;height:900px', '.scene{position:relative;width:1200px;height:800px') + """
.win{position:absolute;background:#FAFAF8;border:1px solid #C9CCCF;box-shadow:0 40px 80px -40px rgba(13,15,18,.4);overflow:hidden}
.wbar{display:flex;align-items:center;gap:14px;padding:14px 18px;border-bottom:1px solid #E2E1DC;background:#F1F0EC}
.wbar b{font:400 22px 'Instrument Serif'}.wbar span{font-size:12.5px;color:#6F6E6A}
.cols{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;padding:14px}
.col h6{font:600 11px 'Instrument Sans';letter-spacing:.1em;text-transform:uppercase;color:#6F6E6A;margin-bottom:9px;display:flex;justify-content:space-between}
.lc{background:#fff;border:1px solid #E2E1DC;padding:10px 11px;margin-bottom:8px;font-size:12.5px}
.lc b{display:block;font-size:13.5px;font-weight:600;margin-bottom:3px}
.lc .meta{display:flex;justify-content:space-between;color:#6F6E6A;font-size:11.5px}
.lc.sel{border-color:#0D0F12;box-shadow:0 0 0 1px #0D0F12}
.lang{display:inline-block;font:600 10.5px 'Instrument Sans';letter-spacing:.06em;border:1px solid #878C91;padding:1px 5px;margin-right:5px;color:#2A2E33}
.detail{position:absolute;background:#fff;border:1px solid #C9CCCF;box-shadow:0 40px 80px -30px rgba(13,15,18,.45);padding:22px}
.detail h4{font:400 28px/1.1 'Instrument Serif';margin:6px 0 4px}
.detail .sum{font-size:13.5px;color:#2A2E33;margin:12px 0;padding:12px;background:#F4F3EF}
.btnrow{display:flex;gap:8px;margin-top:12px}.btnrow span{flex:1;text-align:center;padding:9px;font-weight:600;font-size:13.5px;border:1px solid #0D0F12}
.btnrow span.on{background:#0D0F12;color:#F1F0EC}
.row{display:grid;grid-template-columns:52px 150px 1fr 120px;gap:12px;align-items:center;padding:13px 18px;border-bottom:1px solid #ECEBE6;font-size:13.5px}
.row .snip{color:#2A2E33;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.row .st{font-size:12px;color:#4E545B;text-align:right}
.pill{display:inline-block;font:600 11px 'Instrument Sans';letter-spacing:.06em;padding:4px 9px;border:1px solid #878C91;color:#2A2E33;background:#fff}
.note{position:absolute;background:#fff;border:1px solid #C9CCCF;padding:16px 18px;width:330px;box-shadow:0 30px 60px -30px rgba(13,15,18,.35);font-size:14px}
.note .k{font:600 11px 'Instrument Sans';letter-spacing:.1em;text-transform:uppercase;color:#6F6E6A;margin-bottom:6px}
"""

L = {
 'sv': dict(ex='Exempel', ch='WhatsApp · svarar direkt', warm='Varm lead',
   board='Förfrågningar', bsub='Nora sorterar, du ringer', cols=['Pratar med Nora', 'Överlämnad', 'Tyst, ring kallt', 'Bokad'],
   msgs='medd.', ago=['2 min', '14 min', '1 h', '3 h', 'i går', '2 dagar'],
   sumh='Sammanfattning', sum='Två personer, vill komma i februari. Frågade om polarljus och skoterturen. Sa ja till samtal 22:49.', call='Ring', write='Skriv', convo='Hela samtalet · 9 meddelanden',
   morning='Skyland', msub='Morgonkort', mtxt='God morgon. I natt kom 3 varma förfrågningar:', mitems=['Lena M. · tyska · vill bli uppringd', 'Lukas F. · tyska · vill boka 14–21 feb', 'Agnieszka W. · polska · vill bli uppringd'], mbtn=('Ring Lena', 'Visa alla'),
   quiet='Tyst läge', qtxt='22:00–07:00 plingar inget. Nattens varma kommer samlat klockan 07:00.',
   inbox='Pågående samtal', isub='Nora svarar på gästens språk', st=['Nora svarade', 'Väntar på gäst', 'Överlämnad', 'Nora svarade', 'Väntar på gäst', 'Nora svarade'],
   h1='Datum utanför paketen', h1t='Nora säger aldrig nej. Hon lämnar över till dig.', ho='Överlämnad 10:41', h2='Du tog över', h2t='Du skrev själv till Marie 11:02. Nora håller tyst tills du är klar.', h3='Påminnelse', h3t='Marie har väntat på svar i 24 timmar.'),
 'en': dict(ex='Example', ch='WhatsApp · replies instantly', warm='Warm lead',
   board='Inquiries', bsub='Nora sorts, you call', cols=['Talking to Nora', 'Handed over', 'Silent, cold call', 'Booked'],
   msgs='msgs', ago=['2 min', '14 min', '1 h', '3 h', 'yesterday', '2 days'],
   sumh='Summary', sum='Two guests, want to come in February. Asked about northern lights and the snowmobile tour. Said yes to a call at 22:49.', call='Call', write='Write', convo='Full conversation · 9 messages',
   morning='Skyland', msub='Morning card', mtxt='Good morning. 3 warm inquiries came in overnight:', mitems=['Lena M. · German · wants a call', 'Lukas F. · German · wants to book 14–21 Feb', 'Agnieszka W. · Polish · wants a call'], mbtn=('Call Lena', 'Show all'),
   quiet='Quiet hours', qtxt='Nothing pings 22:00–07:00. The night\u2019s warm leads arrive together at 07:00.',
   inbox='Live conversations', isub="Nora replies in the guest's language", st=['Nora replied', 'Waiting for guest', 'Handed over', 'Nora replied', 'Waiting for guest', 'Nora replied'],
   h1='Dates outside the packages', h1t='Nora never says no. She hands it to you.', ho='Handed over 10:41', h2='You took over', h2t='You wrote to Marie yourself at 11:02. Nora stays quiet until you are done.', h3='Reminder', h3t='Marie has waited 24 hours for a reply.'),
}

CARDS = [  # column, name, lang, msgs, ago-index
 (0, 'Thomas K.', 'DE', 6, 0), (0, 'Sophie L.', 'FR', 4, 1), (0, 'Erik S.', 'SV', 3, 2),
 (1, 'Lena M.', 'DE', 9, 0), (1, 'Lukas F.', 'DE', 5, 2), (1, 'Agnieszka W.', 'PL', 7, 3),
 (2, 'Giulia B.', 'IT', 2, 4), (2, 'James R.', 'EN', 1, 5),
 (3, 'Marie D.', 'FR', 12, 4), (3, 'Anna H.', 'SV', 8, 5)]

def crm(l):
    t = L[l]
    cols = ''
    for i, name in enumerate(t['cols']):
        cs = [c for c in CARDS if c[0] == i]
        cols += f'<div class="col"><h6><span>{E(name)}</span><span>{len(cs)}</span></h6>' + ''.join(
            f'<div class="lc{" sel" if n == "Lena M." else ""}"><b>{n}</b><div class="meta"><span><span class="lang">{lg}</span>{m} {t["msgs"]}</span><span>{t["ago"][a]}</span></div></div>'
            for _, n, lg, m, a in cs) + '</div>'
    return f'''<div class="scene kalkbg"><span class="tag">{t['ex']}</span>
<div class="win" style="left:40px;top:90px;width:780px"><div class="wbar"><b>{t['board']}</b><span>{t['bsub']}</span></div><div class="cols">{cols}</div></div>
<div class="detail" style="right:50px;top:330px;width:380px"><div class="k" style="font:600 11px Instrument Sans;letter-spacing:.1em;text-transform:uppercase;color:#6F6E6A"><span class="dot"></span>{t['warm']} · 22:49</div>
<h4>Lena M.</h4><span class="lang">DE</span><span style="font-size:13px;color:#6F6E6A">WhatsApp</span>
<div class="sum"><b style="display:block;font-size:12px;color:#6F6E6A;margin-bottom:4px">{t['sumh']}</b>{E(t['sum'])}</div>
<div style="font-size:13px;color:#6F6E6A">{t['convo']}</div>
<div class="btnrow"><span class="on">{t['call']}</span><span>{t['write']}</span></div></div></div>'''

def morning(l):
    t = L[l]
    items = ''.join(f'<div style="padding:7px 0;border-top:1px solid #E2E1DC;font-size:13.5px">{E(x)}</div>' for x in t['mitems'])
    return f'''<div class="scene titanbg"><span class="tag">{t['ex']}</span>
<div class="phone" style="left:190px;top:60px;height:700px;background:linear-gradient(135deg,#4E545B,#23272D)"><div class="screen">
<div class="bar"><div class="av">S</div><div><b>{t['morning']}</b><span>{t['msub']}</span></div></div>
<div class="msgs"><div class="m in" style="max-width:92%">{E(t['mtxt'])}<div style="margin-top:6px">{items}</div><small>07:00</small></div>
<div class="qr"><span class="on">{E(t['mbtn'][0])}</span><span>{E(t['mbtn'][1])}</span></div></div></div></div>
<div class="note" style="right:170px;top:300px"><div class="k">{t['quiet']}</div><div style="font:400 34px/1 'Instrument Serif';margin:4px 0 10px">22:00–07:00</div>{E(t['qtxt'])}</div></div>'''

INBOX = [('DE', 'Thomas K.', 'Gibt es im März noch freie Plätze für vier Personen?'),
         ('EN', 'James R.', 'Is the airport transfer included in the price?'),
         ('PL', 'Agnieszka W.', 'Czy możemy przyjechać z dwójką dzieci?'),
         ('FR', 'Sophie L.', 'Est-ce que les combinaisons chaudes sont fournies ?'),
         ('IT', 'Giulia B.', 'Quante notti dura il pacchetto aurora boreale?'),
         ('SV', 'Erik S.', 'Hur tidigt behöver vi boka inför februari?')]

def langs(l):
    t = L[l]
    rows = ''.join(f'<div class="row"><span class="lang">{lg}</span><b>{n}</b><span class="snip">{E(s)}</span><span class="st">{E(t["st"][i])}</span></div>' for i, (lg, n, s) in enumerate(INBOX))
    return f'''<div class="scene kalkbg"><span class="tag">{t['ex']}</span>
<div class="win" style="left:110px;top:120px;width:980px"><div class="wbar"><b>{t['inbox']}</b><span>{t['isub']}</span></div>{rows}</div></div>'''

def limits(l):
    t = L[l]
    return f'''<div class="scene kalkbg"><span class="tag">{t['ex']}</span>
<div class="phone" style="left:110px;top:60px;height:700px"><div class="screen">
<div class="bar"><div class="av">N</div><div><b>Nora</b><span>{t['ch']}</span></div></div>
<div class="msgs">
<div class="m in">Bonjour ! Pourrions-nous venir du 2 au 5 mars plutôt que la semaine complète ?<small>10:39</small></div>
<div class="m out">Bonne question ! Ces dates sont en dehors de nos forfaits, alors je transmets votre demande à notre hôte. Il vous répond aujourd’hui.<small>10:40</small></div>
<div class="m in">Parfait, merci !<small>10:41</small></div>
</div></div></div>
<div class="note" style="left:520px;top:110px"><div class="k">{t['h1']}</div><div style="font:400 24px/1.15 'Instrument Serif';margin:2px 0 8px">{E(t['h1t'])}</div><span class="pill">{t['ho']}</span></div>
<div class="note" style="left:620px;top:330px"><div class="k">{t['h2']}</div>{E(t['h2t'])}</div>
<div class="note" style="left:560px;top:520px"><div class="k"><span class="dot"></span>{t['h3']}</div>{E(t['h3t'])}</div></div>'''

def nora_wide(l):
    s = m1.nora(l)
    return s.replace('left:120px;top:100px', 'left:220px;top:60px').replace('right:60px;top:430px', 'right:200px;top:330px')

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1200, 'height': 800}, device_scale_factor=2)
        for l in ['sv', 'en']:
            for name, fn in [('chat', nora_wide), ('crm', crm), ('morning', morning), ('langs', langs), ('limits', limits)]:
                doc = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=Instrument+Serif&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>{fn(l)}</body></html>'''
                path = os.path.join(D, f'w-{name}-{l}.html'); open(path, 'w').write(doc)
                await pg.goto('file://' + path); await pg.wait_for_load_state('networkidle'); await pg.wait_for_timeout(300)
                await pg.screenshot(path=os.path.join(D, f'wide-{name}-{l}.png'))
        await b.close()
asyncio.run(main())
