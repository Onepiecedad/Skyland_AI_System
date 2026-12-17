"""Generates the skylandai.se pages (SV + EN) into app/. Edit copy here, then run: python3 scripts/build_site.py"""
import html, os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','app')
SITE='https://skylandai.se'
CAR={'sv': {'h': 'Så ser det ut', 'lab': 'Exempel på hur Nora arbetar', 'prev': 'Föregående', 'next': 'Nästa', 's': [('chat', 'Svarar på kvällen, på gästens språk', 'En tysk gäst skriver 22:47. Nora svarar med bilder och frågar om hon vill bli uppringd.'), ('crm', 'Alla förfrågningar på en tavla', 'Nora sorterar i Pratar, Överlämnad, Tyst och Bokad. Du ser direkt vem som är varm.'), ('morning', 'Tyst på natten, samlat på morgonen', 'Inget plingar mellan 22 och 07. Nattens varma kommer i ett kort klockan 07:00.'), ('langs', 'Sex språk på samma gång', 'Tyska, engelska, polska, franska, italienska och svenska. Nora svarar alla på deras eget språk.'), ('limits', 'Hon vet sina gränser', 'Datum utanför paketen lämnas över till dig. När du själv tar över håller hon tyst.')]}, 'en': {'h': 'See Nora at work', 'lab': 'Examples of how Nora works', 'prev': 'Previous', 'next': 'Next', 's': [('chat', 'Answers in the evening, in the guest’s language', 'A German guest writes at 22:47. Nora replies with photos and asks if she wants a call.'), ('crm', 'Every inquiry on one board', 'Nora sorts them into Talking, Handed over, Silent and Booked. You see at once who is warm.'), ('morning', 'Quiet at night, together in the morning', 'Nothing pings between 22 and 07. The night’s warm leads arrive in one card at 07:00.'), ('langs', 'Six languages at once', 'German, English, Polish, French, Italian and Swedish. Nora answers everyone in their own language.'), ('limits', 'She knows her limits', 'Dates outside the packages are handed to you. When you take over yourself, she stays quiet.')]}}
GAL={'hasse': {'sv': [('hasse-chat', 'Frågar innan något blir fel', 'Leveransen kom inte i går. Hasse frågar om han ska ringa grossisten och föreslår att beställa havremjölk som vanligt.'), ('hasse-inv', 'Fakturor som redan är kontrollerade', 'Hasse stämmer av varje faktura mot beställning och leverans. Det som stämmer godkänner du med ett tryck, avvikelser flaggas.'), ('hasse-staff', 'Personalen vet vad som gäller', 'Varje anställd ser sitt pass, sina uppgifter och rutinerna i en egen portal, i stället för fem appar.'), ('hasse-week', 'Veckan på en skärm', 'Försäljning, ärenden Hasse löste och det som väntar på dig, plus vad han föreslår till nästa vecka.')], 'en': [('hasse-chat', 'Asks before something goes wrong', 'Yesterday’s delivery never came. Hasse asks whether to call the wholesaler and suggests the usual oat milk order.'), ('hasse-inv', 'Invoices already checked', 'Hasse matches every invoice against order and delivery. Approve the ones that match with one tap, differences are flagged.'), ('hasse-staff', 'Staff know what to do', 'Every employee sees their shift, tasks and routines in their own portal, instead of five apps.'), ('hasse-week', 'The week on one screen', 'Sales, issues Hasse solved and what is waiting for you, plus what he suggests for next week.')]}, 'el': {'sv': [('ads-pair', 'Samma budskap i Google och på Instagram', 'Sökannonsen fångar dem som letar nu. Instagram når dem som inte har börjat leta än.'), ('ads-camp', 'Du ser vad pengarna ger', 'Budget, förfrågningar och vad varje förfrågan kostar, vecka för vecka.'), ('ads-wa', 'Klick på annonsen, svar direkt', 'Annonsen kan leda till WhatsApp där Nora svarar på en gång, även på kvällen.'), ('ads-report', 'En kort rapport varje månad', 'Vad som fungerade, vad vi ändrar och vad vi testar härnäst. På ren svenska.')], 'en': [('ads-pair', 'The same message on Google and Instagram', 'The search ad catches people looking right now. Instagram reaches those who have not started looking yet.'), ('ads-camp', 'See what the money brings', 'Budget, inquiries and what each inquiry costs, week by week.'), ('ads-wa', 'Click the ad, get an answer', 'The ad can lead to WhatsApp where Nora replies at once, evenings too.'), ('ads-report', 'A short report every month', 'What worked, what we change and what we test next. In plain language.')]}}
ALT={'sv': {'prod-nora': 'Exempel: Nora svarar en tysk gäst på WhatsApp klockan 22:47 och lämnar över en varm lead', 'prod-hasse': 'Exempel: Hasse frågar ägaren om en utebliven leverans och en beställning', 'prod-el': 'Exempel: en Google-annons och en Instagram-annons på tyska för en upplevelse i Lappland'}, 'en': {'prod-nora': 'Example: Nora answers a German guest on WhatsApp at 22:47 and hands over a warm lead', 'prod-hasse': 'Example: Hasse asks the owner about a missed delivery and an order', 'prod-el': 'Example: a Google ad and an Instagram ad in German for an experience in Lapland'}}
CAL='https://cal.com/joakim-landqvist-yrcioq/15min'
E=html.escape

LOGO='''<svg viewBox="0 0 100 80" aria-hidden="true"><defs><linearGradient id="sc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C9CDD1"/><stop offset=".45" stop-color="#8A9097"/><stop offset="1" stop-color="#5E646C"/></linearGradient></defs><path fill="url(#sc)" d="M50 0 100 80H91L50 13 9 80H0Z"/><path fill="url(#sc)" d="M47.5 33 26 80h21.5z"/><path fill="url(#sc)" d="M53 47v33h14z"/></svg>'''

FILES={'sv':{'home':'/','nora':'/nora/','hasse':'/hasse/','el':'/annonser/','svc':'/tjanster/','case':'/case/','about':'/om-skyland/','contact':'/kontakt/'},
       'en':{'home':'/en/','nora':'/en/nora/','hasse':'/en/hasse/','el':'/en/ads/','svc':'/en/services/','case':'/en/case/','about':'/en/about/','contact':'/en/contact/'}}

UI={
'sv':{'nav':[('nora','Nora'),('hasse','Hasse'),('el','Annonser'),('svc','Tjänster'),('case','Case'),('about','Om'),('contact','Kontakt')],
 'menu':'Meny', 'foot':'Skyland AI Solutions · Göteborg · joakim@skylandai.se','fnav':[('nora','Nora'),('hasse','Hasse'),('el','Annonser'),('svc','Tjänster'),('case','Case'),('about','Om'),('contact','Kontakt')],
 'form':{'name':'Namn','mail':'E-post','co':'Företag','msg':'Vad äter din tid?','send':'Skicka till Nora'},
 'talk':'Prata med Nora','write':'Skriv till Nora','tap':'Tryck för att prata med Nora'},
'en':{'nav':[('nora','Nora'),('hasse','Hasse'),('el','Ads'),('svc','Services'),('case','Case'),('about','About'),('contact','Contact')],
 'menu':'Menu','foot':'Skyland AI Solutions · Gothenburg, Sweden · joakim@skylandai.se','fnav':[('nora','Nora'),('hasse','Hasse'),('el','Ads'),('svc','Services'),('case','Case'),('about','About'),('contact','Contact')],
 'form':{'name':'Name','mail':'Email','co':'Company','msg':"What's eating your time?",'send':'Send to Nora'},
 'talk':'Talk to Nora','write':'Write to Nora','tap':'Tap to talk to Nora'}}

def href(l,key):
    page,_,frag=key.partition('#')
    return FILES[l][page]+('#'+frag if frag else '')

LD='''<script type="application/ld+json">{"@context":"https://schema.org","@type":"ProfessionalService","name":"Skyland AI Solutions","url":"https://skylandai.se/","email":"joakim@skylandai.se","founder":{"@type":"Person","name":"Joakim Landqvist"},"address":{"@type":"PostalAddress","addressLocality":"Mölndal","addressRegion":"Västra Götaland","addressCountry":"SE"},"areaServed":["SE","EU"]}</script>'''

def head(l,page,title,desc):
    other='en' if l=='sv' else 'sv'
    url=SITE+FILES[l][page]
    return f'''<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="{l}" href="{url}">
<link rel="alternate" hreflang="{other}" href="{SITE+FILES[other][page]}">
<link rel="alternate" hreflang="x-default" href="{SITE+FILES['sv'][page]}">
<meta name="theme-color" content="#F1F0EC">
<meta property="og:type" content="website"><meta property="og:site_name" content="Skyland AI Solutions">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}"><meta property="og:locale" content="{'sv_SE' if l=='sv' else 'en_US'}">
<link rel="icon" href="/v2/favicon.svg" type="image/svg+xml">
{LD if page=='home' else ''}
<script>try{{localStorage.setItem('skyland_lang','{l}')}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=Instrument+Serif&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/v2/site.css">
</head>
<body>
<header class="hd{' solid' if page=='contact' else ''}"{' data-fixed="1"' if page=='contact' else ''}><div class="wrap">
<a class="logo" href="{FILES[l]['home']}" aria-label="Skyland">{LOGO}<span>SKYLAND</span></a>
<nav class="nav" id="nav">{''.join(f'<a href="{href(l,k)}"'+(' aria-current="page"' if k==page else '')+f'>{E(t)}</a>' for k,t in UI[l]['nav'])}</nav>
<button class="menu" aria-expanded="false" aria-controls="nav">{UI[l]['menu']}</button>
<div class="lang"><a href="{FILES['sv'][page]}" data-l="sv" lang="sv"{' aria-current="true"' if l=='sv' else ''}>SV</a><a href="{FILES['en'][page]}" data-l="en" lang="en"{' aria-current="true"' if l=='en' else ''}>EN</a></div>
</div></header>
'''

def foot(l):
    pol='Integritetspolicy' if l=='sv' else 'Privacy policy'
    return f'''<footer class="ft"><div class="wrap">
<a class="logo" href="{FILES[l]['home']}">{LOGO}<span>SKYLAND</span></a>
<span>{E(UI[l]['foot'])}</span>
<nav>{''.join(f'<a href="{href(l,k)}">{E(t)}</a>' for k,t in UI[l]['fnav'])}<a href="/integritetspolicy.html">{pol}</a></nav>
</div></footer>
<script src="/session.js"></script>
<script src="/lang.js"></script>
<script src="/api.js"></script>
<script src="/tracker.js"></script>
<script src="/v2/site.js"></script>
<script src="/v2/nora.js"></script>
</body></html>'''

def ticks(items):
    return '<ul class="ticks">'+''.join(f'<li>{i}</li>' for i in items)+'</ul>'

def steps(items):
    return f'<ol class="steps" style="--n:{len(items)}">'+''.join(f'<li class="rv"><b>{E(a)}</b><span>{E(b)}</span></li>' for a,b in items)+'</ol>'

def contact(l,h,p,idp):
    f=UI[l]['form']
    cons=('Jag godkänner att Skyland behandlar mina uppgifter för att svara på mitt meddelande. <a href="/integritetspolicy.html">Integritetspolicy</a>' if l=='sv'
          else 'I agree that Skyland processes my details to answer my message. <a href="/integritetspolicy.html">Privacy policy</a>')
    return f'''<section class="contact band" id="kontakt">
<img src="/v2/img/env-contact.webp" alt="" loading="lazy">
<div class="wrap">
<div class="rv"><h2>{E(h)}</h2><p>{E(p)}</p>
<div class="voice"><button class="orb" type="button" aria-label="{E(UI[l]['talk'])}"></button><span aria-live="polite">{E(UI[l]['tap'])}</span></div>
<p class="note vnote" aria-live="polite"></p>
<div class="answer" id="nora-answer" hidden><b></b><p></p></div></div>
<form class="rv" id="contact-form" novalidate>
<label for="f-name">{f['name']}<input id="f-name" name="name" autocomplete="name" required></label>
<label for="f-mail">{f['mail']}<input id="f-mail" name="email" type="email" autocomplete="email" required></label>
<label for="f-co">{f['co']}<input id="f-co" name="company" autocomplete="organization"></label>
<label for="f-msg">{f['msg']}<textarea id="f-msg" name="message" required></textarea></label>
<label class="consent"><input type="checkbox" id="consent" name="consent"><span>{cons}</span></label>
<div><button class="btn solid" type="submit">{f['send']}</button></div>
<p class="note" role="status" aria-live="polite"></p>
</form>
</div></section>
'''

def gallery(l,key):
    items=[('nora-'+k,a,b) for k,a,b in CAR[l]['s']] if key=='nora' else GAL[key][l]
    lab={'sv':'Exempel','en':'Example'}[l]
    figs=''
    for i,(k,a,b) in enumerate(items):
        lazy=' loading="lazy"' if i else ''
        figs+=f'<figure><button class="zoom" type="button" aria-label="{E(a)}"><img src="/v2/img/{k}-{l}.webp" alt="{lab}: {E(a)}" width="1800" height="1200"{lazy}></button><details><summary>{E(a)}</summary><p>{E(b)}</p></details></figure>'
    dots=''.join(f'<button type="button" aria-label="{i+1} / {len(items)}"></button>' for i in range(len(items)))
    return f'<div class="gal rv" aria-roledescription="carousel"><div class="car" tabindex="0">{figs}</div><div class="dots">{dots}</div></div>'

def faq(items):
    return '<div class="faq rv">'+''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in items)+'</div>'



def write(path,s):
    d=os.path.join(OUT,path.strip('/'))
    os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w').write(s)

# ---------- HOME ----------
H={
'sv':dict(title='Skyland AI Solutions: Tid tillbaka',desc='Vi tar hand om det som äter din tid, så att du kan göra det du är bra på. AI som svarar dina kunder, följer upp och håller ordning.',
 h1='Tid tillbaka.',sub='Vi tar hand om det som äter din tid, så att du kan göra det du är bra på. Skyland bygger AI-medarbetare åt företag där varje kund är värd mycket. En svarar dina kunder, en håller ordning på driften. Du väljer en eller båda.',
 b1=('Testa Nora själv','#kontakt'),b2=('Boka ett samtal','#kontakt'),
 stats=[('750 000 kr','i bokningar på fyra månader'),('1 300+','förfrågningar besvarade'),('6+ språk','dygnet runt')],src='Nora hos Cold Experience, Lappland',
 ph='Allt hänger på dig.',pl=['Kunder hör av sig när du inte kan svara, och väljer någon annan.','Uppföljningen blir aldrig gjord, för det finns alltid något mer akut.','Kvällarna går åt till administration i stället för till kunderna eller familjen.'],
 vh='Vi jobbar med företag där varje kund är värd mycket.',segs=[('Bygg och renovering','Ett obesvarat samtal kan vara ett kök för 100 000 kr. Förfrågningarna kommer på kvällen, när du står mitt i någon annans badrum.'),('Studios och kliniker','Tatuering och estetik, där en bokad heldag är värd mycket och en förfrågan utan svar går vidare till nästa studio.'),('Upplevelser','Gäster från andra länder som bokar dyrt, frågar mycket och skriver på sitt eget språk. Som Cold Experience och Makutsi Safari Springs.')],
 bh='Två roller. Välj en eller båda.',cards=[('nora','prod-nora','Nora','Utåt · Kundservice','Svarar dina kunder direkt, på deras språk, och lämnar över dem som vill köpa. Nora byggdes för Cold Experience.','Läs om Nora'),
   ('hasse','prod-hasse','Hasse','Inåt · Driften','Håller ordning på personal, lager, leverantörer och uppföljning, och säger till när något behöver ditt beslut. Hasse byggs för Hasselblads Livs.','Läs om Hasse')],
 nh='Din agent får eget namn. Och någon som vakar över den.',np=['Nora och Hasse är namnen på rollerna. Hos dig kan de heta Kajsa och Bosse, byggda för dina tjänster, dina priser och ditt sätt att prata.','Allt körs i Skyland-systemet. Bakom varje agent står Alex, vår egen agent, som övervakar alla system dygnet runt och larmar oss om något avviker.','Vill du ha hela systemet, med inkorg, kundregister och en portal för personalen, bygger vi det efter din verksamhet.'],nb='Boka en genomgång',
 sh='Så fungerar Nora',st=[('Vi lär oss din verksamhet.','Dina paket, priser, vanliga frågor och hur du vill låta.'),('Nora går live där dina kunder redan skriver.','WhatsApp, formulär, mejl och Messenger.'),('Du ringer bara dem som vill boka.','Nora lämnar över med hela konversationen.')],
 ch='Cold Experience fick 1 300 förfrågningar. De ringde bara dem som ville boka.',cp='Cold Experience säljer veckolånga vinterupplevelser i Lappland till gäster från hela Europa. Förfrågningarna kom snabbare än de hann svara, och på fler språk än de talade. Nora svarar nu alla direkt, skickar bilder, frågar om gästen vill prata i telefon och lämnar över de varma. På fyra månader gav det bokningar för 750 000 kr.',
 prh='Ingen startavgift. Du betalar för resultat.',pri=[('1 000 kr','per varm lead'),('10 %','av försäljningen som Nora har gett dig')],free='De första 5 varma leadsen är gratis. Ingen bindningstid.',
 fine='En varm lead är en kund som har sagt ja till att prata med dig i telefon, eller som har bett om att boka specifika datum. Du betalar själv eventuell annonsbudget.',
 svh='Mer vi gör',svc=[('Hemsidor som säljer','Snabba, egna sajter med bokning och SEO. Till exempel gkmk.se.'),('Annonser','Meta och Google, uppsatta och drivna av oss.'),('Skyland-systemet','Kundregister, portal och alla kanaler i en inkorg.')],
 about='Jag heter Joakim Landqvist och driver Skyland i Göteborg. Nästan 20 år som osteopat har lärt mig att lyssna innan jag gör något. Jag börjar med hur din vardag ser ut, sedan bygger jag.',
 kh='Vad äter din tid?',kp='Berätta i formuläret eller prata med Nora. Hon svarar direkt, och Joakim hör av sig om du vill gå vidare.'),
'en':dict(title='Skyland AI Solutions: Time back',desc='We take care of what eats your time, so you can do what you do best. AI that answers your customers, follows up and keeps things running.',
 h1='Time back.',sub='We take care of what eats your time, so you can do what you do best. Skyland builds AI staff for businesses where every customer is worth a lot. One answers your customers, one keeps operations in order. Pick one or both.',
 b1=('Try Nora yourself','#kontakt'),b2=('Book a call','#kontakt'),
 stats=[('SEK 750,000','in bookings in four months'),('1,300+','inquiries answered'),('6+ languages','around the clock')],src='Nora at Cold Experience, Swedish Lapland',
 ph='Everything depends on you.',pl=["Customers get in touch when you can't answer, and choose someone else.",'Follow-ups never happen, because something more urgent always comes first.','Your evenings go to admin instead of your customers or your family.'],
 vh='We work with businesses where every customer is worth a lot.',segs=[('Construction and renovation','A missed call can be a SEK 100,000 kitchen. Inquiries come in at night, while you are standing in someone else\'s bathroom.'),('Studios and clinics','Tattoo and aesthetics, where a booked full day is worth a lot and an unanswered inquiry moves on to the next studio.'),('Experiences','Guests from other countries who book high-value trips, ask a lot and write in their own language. Like Cold Experience and Makutsi Safari Springs.')],
 bh='Two roles. Pick one or both.',cards=[('nora','prod-nora','Nora','Outward · Customer service','Answers your customers instantly, in their language, and hands over the ones ready to buy. Nora was built for Cold Experience.','About Nora'),
   ('hasse','prod-hasse','Hasse','Inward · Operations','Keeps staff, stock, suppliers and follow-ups in order, and tells you when something needs your decision. Hasse is being built for Hasselblads Livs.','About Hasse')],
 nh='Your agent gets its own name. And someone watching over it.',np=['Nora and Hasse are the names of the roles. At your business they could be called Kajsa and Bosse, built for your services, your prices and the way you talk.','Everything runs in the Skyland system. Behind every agent is Alex, our own agent, who monitors every system around the clock and alerts us if anything looks off.','If you want the whole system, with an inbox, customer records and a portal for your staff, we build it around your business.'],nb='Book a walkthrough',
 sh='How Nora works',st=[('We learn your business.','Your packages, prices, common questions and your tone.'),('Nora goes live where your customers already write.','WhatsApp, forms, email and Messenger.'),('You only call the ones ready to book.','Nora hands them over with the full conversation.')],
 ch='Cold Experience got 1,300 inquiries. They only called the ones ready to book.',cp='Cold Experience sells week-long winter experiences in Swedish Lapland to guests from all over Europe. Inquiries came in faster than they could reply, in more languages than they spoke. Nora now answers every one instantly, sends photos, asks if the guest wants a call and hands over the warm ones. In four months that led to bookings worth SEK 750,000.',
 prh='No setup fee. You pay for results.',pri=[('EUR 90','per warm lead'),('10%','of the sales Nora brings you')],free='Your first 5 warm leads are free. No lock-in.',
 fine='A warm lead is a customer who has agreed to talk with you by phone, or asked to book specific dates. Any ad budget is paid by you.',
 svh='More we do',svc=[('Websites that sell','Fast, custom sites with booking and SEO. For example gkmk.se.'),('Ads','Meta and Google, set up and run by us.'),('The Skyland system','Customer records, portal and every channel in one inbox.')],
 about="I'm Joakim Landqvist and I run Skyland in Gothenburg, Sweden. Almost 20 years as an osteopath taught me to listen before I do anything. I start with how your days actually look, then I build.",
 kh="What's eating your time?",kp='Tell us in the form or talk to Nora. She replies right away, and Joakim gets in touch if you want to move forward.')}

MORE={'sv':dict(case='Läs hela caset',svc='Se alla tjänster',about='Mer om Skyland',cta='Gå till kontakt'),'en':dict(case='Read the full case',svc='See all services',about='More about Skyland',cta='Go to contact')}
for l,c in H.items():
    m=MORE[l]
    s=head(l,'home',c['title'],c['desc'])
    s+=f'''<main>
<section class="hero">
<div class="lyr sky" data-speed=".08"><img src="/v2/img/hero-sky.webp" alt="" fetchpriority="high"></div>
<div class="lyr ridge" data-speed=".16"><img src="/v2/img/hero-ridge.webp" alt=""></div>
<div class="txt wrap"><h1>{E(c['h1'])}</h1><p class="sub">{E(c['sub'])}</p>
<div class="btns"><a class="btn solid" href="{FILES[l]['contact']}">{E(c['b1'][0])}</a><a class="btn line" href="{CAL}">{E(c['b2'][0])}</a></div></div>
</section>
<section class="titan band"><div class="wrap">
<div class="stats">{''.join(f'<div class="stat rv"><b class="chrome">{E(a)}</b><span>{E(b)}</span></div>' for a,b in c['stats'])}</div>
<p class="src">{E(c['src'])}</p></div></section>
<section class="kalk band"><div class="wrap two"><h2 class="rv">{E(c['ph'])}</h2><div class="rv">{ticks([E(x) for x in c['pl']])}</div></div></section>
<section class="betong band"><div class="wrap"><h2 class="rv" style="max-width:20ch">{E(c['vh'])}</h2>
<div class="segs">{''.join(f'<div class="rv"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a,b in c['segs'])}</div></div></section>
<section class="kalk band"><div class="wrap"><h2 class="rv">{E(c['bh'])}</h2>
<div class="cards two-up">{''.join(f'<a class="card rv" href="{FILES[l][k]}"><img src="/v2/img/{img}-{l}.webp" alt="{E(ALT[l][img])}" loading="lazy"><div>'+(f'<span class="pill">{E(pl)}</span>' if pl else '')+f'<h3>{E(t)}</h3><p>{E(d)}</p><span class="more">{E(mo)}</span></div></a>' for k,img,t,pl,d,mo in c['cards'])}</div>
<p class="rv" style="margin-top:40px"><a class="btn line" href="{FILES[l]['svc']}">{E(m['svc'])}</a></p></div></section>
<section class="titan band"><div class="wrap two"><h2 class="rv">{E(c['nh'])}</h2><div class="rv">{''.join(f'<p style="font-size:19px">{E(x)}</p>' for x in c['np'])}<a class="btn line" href="{CAL}" style="border-color:#878C91;color:#EDEEF0">{E(c['nb'])}</a></div></div></section>
<section class="betong band"><div class="wrap"><h2 class="rv">{E(c['sh'])}</h2>{steps(c['st'])}</div></section>
<section class="titan band case"><div class="wrap two"><blockquote class="rv">{E(c['ch'])}</blockquote><div class="rv"><p>{E(c['cp'])}</p><a class="btn line" href="{FILES[l]['case']}">{E(m['case'])}</a></div></div></section>
<section class="kalk band"><div class="wrap two"><p class="rv" style="font:400 clamp(26px,3.2vw,40px)/1.2 var(--serif);max-width:30ch;margin:0">{E(c['about'])}</p><div class="rv"><a class="btn line" href="{FILES[l]['about']}">{E(m['about'])}</a></div></div></section>
<section class="contact band"><img src="/v2/img/env-contact.webp" alt="" loading="lazy"><div class="wrap"><div class="rv"><h2>{E(c['kh'])}</h2><p>{E(c['kp'])}</p><div class="btns"><a class="btn solid" href="{FILES[l]['contact']}">{E(m['cta'])}</a></div></div></div></section>
</main>
'''
    write(FILES[l]['home'],s+foot(l))

# ---------- NORA ----------
N={
'sv':dict(title='Nora: Skyland AI Solutions',desc='Nora svarar dina kunder dygnet runt på deras språk och lämnar över dem som vill boka. Ingen startavgift.',
 h1='Möt Nora. Hon svarar dina kunder medan du sover.',sub='Nora är rollen som svarar dina kunder. Hon byggdes för Cold Experience i Lappland. Din får eget namn och byggs för din verksamhet: hon tar emot alla förfrågningar, svarar direkt på kundens språk och lämnar över dem som vill boka.',b1='Prata med Nora',b2='Se vad det kostar',
 fh='För dig som får fler förfrågningar än du hinner svara på.',fp='Nora passar när varje kund är värd mycket och svaren tar för mycket tid. Bygg och renovering, tatuering och estetik, upplevelser med gäster från andra länder. Särskilt om dina kunder hör av sig när du inte kan svara, eller skriver på flera språk.',
 wh='Vad Nora gör',wl=[('Svarar direkt','på kvällar, helger och mitt i högsäsong.'),('Talar kundens språk.','Svenska, engelska, tyska, polska, franska, italienska och fler.'),('Skickar bilder och detaljer','om dina paket, precis som du skulle ha gjort.'),('Frågar om kunden vill prata med dig','och lämnar över dem som säger ja.'),('Säger aldrig nej åt dig.','Frågor om datum, pris eller specialönskemål som hon inte säkert kan svara på lämnar hon över.')],
 hh='Så fungerar det',st=[('Vi lär oss din verksamhet.','Dina paket, priser, vanliga frågor och hur du vill låta.'),('Nora går live där dina kunder redan skriver.','WhatsApp, formulär, mejl och Messenger.'),('Du får de varma i telefonen.','Ett kort med namn, önskemål och hela konversationen, så att du kan ringa direkt.'),('Du ser allt på ett ställe.','En översikt över varje förfrågan, vad Nora har svarat och vem som är varm. Vill du ha full inkorg och kundregister finns Skyland-systemet som tillägg.')],
 rh='750 000 kr i bokningar på fyra månader.',rp='Hos Cold Experience i Lappland har Nora besvarat över 1 300 förfrågningar på minst sex språk. De ringer bara dem som vill boka.',
 qh='Vanliga frågor',q=[('Måste hon heta Nora?','Nej. Din agent får det namn du vill och byggs för dina tjänster, dina priser och ditt sätt att prata.'),('Kan jag ha Nora utan Hasse?','Ja. Rollerna köps var för sig eller tillsammans, och allt körs i samma Skyland-system.'),('Vem äger kunddatan?','Du. All data om dina kunder är din. Vi skriver ett personuppgiftsbiträdesavtal innan Nora går live.'),('Låter Nora som en robot?','Nej. Hon skriver med din ton och dina formuleringar, och hon säger inte att hon är du.'),('Vad händer om Nora inte kan svara?','Då lämnar hon över till dig i stället för att gissa.'),('Behöver jag byta system?','Nej. Nora kopplas till kanalerna du redan har. En översikt över dina leads ingår. Full inkorg och kundregister finns som tillägg.'),('Hur lång tid tar det att komma igång?','Inom två veckor från att du sagt ja. Det mesta av tiden går åt till att koppla upp WhatsApp hos Meta och att slipa Noras ton tillsammans med dig.'),('Kan jag sluta när jag vill?','Ja. Det finns ingen bindningstid.')],
 kh='Prata med Nora.',kp='Fråga henne vad du vill om hur hon skulle fungera hos dig. Vill du gå vidare lämnar hon över till Joakim.'),
'en':dict(title='Nora: Skyland AI Solutions',desc="Nora answers your customers around the clock in their language and hands over the ones ready to book. No setup fee.",
 h1='Meet Nora. She answers your customers while you sleep.',sub="Nora is the role that answers your customers. She was built for Cold Experience in Swedish Lapland. Yours gets its own name and is built for your business: she takes every inquiry, replies instantly in your customer's language and hands over the ones ready to book.",b1='Talk to Nora',b2='See pricing',
 fh='For businesses with more inquiries than time to answer them.',fp="Nora fits when every customer is worth a lot and replying takes too much time. Construction and renovation, tattoo and aesthetics, experiences with guests from abroad. Especially if your customers get in touch when you can't answer, or write in several languages.",
 wh='What Nora does',wl=[('Replies instantly,','evenings, weekends and in peak season.'),("Speaks your customer's language.",'Swedish, English, German, Polish, French, Italian and more.'),('Sends photos and details','about your packages, just as you would.'),('Asks if the customer wants to talk to you','and hands over the ones who say yes.'),('Never says no on your behalf.',"Questions about dates, prices or special requests she can't answer for sure are handed over.")],
 hh='How it works',st=[('We learn your business.','Your packages, prices, common questions and your tone.'),('Nora goes live where your customers already write.','WhatsApp, forms, email and Messenger.'),('Warm leads land on your phone.','A card with name, wishes and the full conversation, so you can call right away.'),('See everything in one place.','An overview of every inquiry, every reply from Nora and who is warm. For a full inbox and customer records, add the Skyland system.')],
 rh='SEK 750,000 in bookings in four months.',rp='At Cold Experience in Swedish Lapland, Nora has answered more than 1,300 inquiries in at least six languages. They only call the ones ready to book.',
 qh='Questions',q=[('Does she have to be called Nora?','No. Your agent gets whatever name you like and is built for your services, your prices and the way you talk.'),('Can I have Nora without Hasse?','Yes. The roles are sold separately or together, and everything runs in the same Skyland system.'),('Who owns the customer data?','You do. All data about your customers is yours. We sign a data processing agreement before Nora goes live.'),('Does Nora sound like a robot?','No. She writes in your tone and words, and she never claims to be you.'),("What if Nora can't answer?",'She hands over to you instead of guessing.'),('Do I need to switch systems?','No. Nora connects to the channels you already use. An overview of your leads is included. A full inbox and customer records are available as an add-on.'),('How long does it take to get started?',"Within two weeks of your yes. Most of that time goes to connecting WhatsApp with Meta and fine-tuning Nora's tone together with you."),('Can I stop whenever I want?','Yes. There is no lock-in.')],
 kh='Talk to Nora.',kp='Ask her anything about how she would work for you. If you want to move forward, she hands you over to Joakim.')}

for l,c in N.items():
    hc=H[l]
    s=head(l,'nora',c['title'],c['desc'])
    s+=f'''<main>
<section class="kalk phero"><div class="wrap grid">
<div class="rv"><h1 style="font-size:clamp(44px,6.4vw,92px)">{E(c['h1'])}</h1><p class="sub">{E(c['sub'])}</p>
<div class="btns"><a class="btn solid" href="#kontakt">{E(c['b1'])}</a><a class="btn line" href="#pris">{E(c['b2'])}</a></div></div>
{gallery(l,'nora')}</div></section>
<section class="betong band"><div class="wrap two"><h2 class="rv">{E(c['fh'])}</h2><p class="rv" style="font-size:19px">{E(c['fp'])}</p></div></section>
<section class="kalk band"><div class="wrap two"><h2 class="rv">{E(c['wh'])}</h2><div class="rv">{ticks([f'<b>{E(a)}</b> {E(b)}' for a,b in c['wl']])}</div></div></section>
<section class="titan band"><div class="wrap"><h2 class="rv">{E(c['hh'])}</h2>{steps(c['st'])}</div></section>
<section class="kalk band"><div class="wrap two"><h2 class="rv chrome" style="font-size:clamp(44px,6vw,84px)">{E(c['rh'])}</h2><p class="rv" style="font-size:19px">{E(c['rp'])}</p></div></section>
<section class="betong band" id="pris"><div class="wrap"><h2 class="rv">{E(hc['prh'])}</h2>
<div class="price">{''.join(f'<div class="rv"><b>{E(a)}</b>{E(b)}</div>' for a,b in hc['pri'])}</div>
<p class="free rv">{E(hc['free'])}</p><p class="fine rv" style="color:#3c3d3b">{E(hc['fine'])}</p></div></section>
<section class="kalk band"><div class="wrap two"><h2 class="rv">{E(c['qh'])}</h2>{faq(c['q'])}</div></section>
{contact(l,c['kh'],c['kp'],'nora')}
</main>
'''
    write(FILES[l]['nora'],s+foot(l))

# ---------- HASSE ----------
A={
'sv':dict(title='Hasse: Skyland AI Solutions',desc='Hasse är en AI som håller koll på leverantörer, beställningar, fakturor och personal. Pilot, från 2 990 kr i månaden.',
 h1='Möt Hasse. Han håller koll på verksamheten medan du är mitt i den.',sub='Hasse är rollen som håller ordning på driften. Han byggs just nu för Hasselblads Livs. Din får eget namn och följer leverantörer, beställningar, fakturor och personal åt dig. Han säger till när något har gått fel eller behöver ditt ja.',b1='Boka en genomgång',b2='Så fungerar Hasse',
 ph='Företaget går. Men det går genom dig.',pl=[('Leveransen som aldrig kom','märks först när hyllan är tom eller kunden står och väntar.'),('Fakturan som blev liggande','dyker upp igen som en påminnelse med avgift.'),('Den nya medarbetaren som inte kunde rutinen','ringer dig, för det finns ingen annan att fråga.')],
 wh='Vad Hasse gör',wl=[('Följer leverantörer och beställningar.','Ser vad som är beställt, vad som har kommit och vad som saknas.'),('Varnar innan lagret tar slut.','Ser vad som säljer och säger till i tid, så att du hinner beställa.'),('Håller ordning på fakturorna.','Kopplad till Fortnox, så att inget blir liggande.'),('Bevakar försäljningen.','Hämtar siffrorna från ditt kassa- eller bokningssystem.'),('Ger personalen en egen portal.','Schema, rutiner och uppgifter på ett ställe, i stället för fem appar.'),('Säger till när något behöver dig.','Till dig eller till den som är ansvarig, aldrig i onödan.')],
 hh='Så fungerar det',st=[('Vi går igenom hur ditt företag fungerar i dag.','Leverantörer, system, personal och var det skaver.'),('Vi kopplar Hasse till det du redan har.','Kassa- eller bokningssystem, Fortnox och dina leverantörer.'),('Personalen får sin portal.','Var och en loggar in och ser sitt schema, sina rutiner och sina uppgifter.'),('Hasse börjar bevaka.','Du får besked när något behöver dig, och en översikt när du vill ha den.')],
 pih='Hasse byggs just nu tillsammans med Hasselblads Livs, en livsmedelsbutik i Göteborg.',pip='Vi tar in ett fåtal företag till som pilotkunder. Du får Hasse anpassad efter din verksamhet och är med och formar produkten.',
 qh='Vanliga frågor',q=[('Måste han heta Hasse?','Nej. Din agent får det namn du vill och byggs för hur just ditt företag fungerar.'),('Kan jag ha Hasse utan Nora?','Ja. Rollerna köps var för sig eller tillsammans, och allt körs i samma Skyland-system.'),('Vad kostar Hasse?','Från 2 990 kr i månaden, exklusive moms. Det exakta priset beror på hur mycket som ska kopplas ihop och sätts efter första genomgången.'),('Fungerar Hasse med mina system?','Det beror på systemet. Vi går igenom det i första samtalet.'),('Vem äger datan?','Du. Vi skriver ett personuppgiftsbiträdesavtal innan Hasse kopplas in.')],
 kh='Boka en genomgång av ditt företag.',kp='15 minuter där vi går igenom hur det fungerar i dag och var Hasse skulle göra mest nytta.',kb='Välj en tid'),
'en':dict(title='Hasse: Skyland AI Solutions',desc='Hasse is an AI that keeps track of suppliers, orders, invoices and staff. Pilot, from SEK 2,990 per month.',
 h1="Meet Hasse. He keeps an eye on the business while you're in the middle of it.",sub='Hasse is the role that keeps operations in order. He is being built right now for Hasselblads Livs. Yours gets its own name and follows suppliers, orders, invoices and staff for you. He tells you when something has gone wrong or needs your yes.',b1='Book a walkthrough',b2='How Hasse works',
 ph='The business runs. But it runs through you.',pl=[('The delivery that never came','is noticed when the shelf is empty or the customer is waiting.'),('The invoice that got left behind','comes back as a reminder with a fee.'),("The new hire who didn't know the routine",'calls you, because there is no one else to ask.')],
 wh='What Hasse does',wl=[('Follows suppliers and orders.','Sees what has been ordered, what has arrived and what is missing.'),('Warns before stock runs out.','Sees what is selling and tells you in time to reorder.'),('Keeps invoices in order.','Connected to Fortnox, so nothing gets left behind.'),('Watches sales.','Pulls the numbers from your POS or booking system.'),('Gives staff their own portal.','Schedules, routines and tasks in one place, instead of five apps.'),('Tells you when something needs you.','You or whoever is responsible, never without reason.')],
 hh='How it works',st=[('We go through how your business works today.','Suppliers, systems, staff and where things rub.'),('We connect Hasse to what you already use.','Your POS or booking system, Fortnox and your suppliers.'),('Your staff get their portal.','Everyone logs in and sees their schedule, routines and tasks.'),('Hasse starts watching.','You hear from him when something needs you, and get an overview when you want one.')],
 pih='Hasse is being built right now with Hasselblads Livs, a grocery store in Gothenburg.',pip='We are taking on a few more businesses as pilot customers. You get Hasse fitted to your business and help shape the product.',
 qh='Questions',q=[('Does he have to be called Hasse?','No. Your agent gets whatever name you like and is built around how your business works.'),('Can I have Hasse without Nora?','Yes. The roles are sold separately or together, and everything runs in the same Skyland system.'),('What does Hasse cost?','From SEK 2,990 per month, excluding VAT. The exact price depends on how much needs connecting and is set after our first walkthrough.'),('Does Hasse work with my systems?','It depends on the system. We go through it in the first call.'),('Who owns the data?','You do. We sign a data processing agreement before Hasse is connected.')],
 kh='Book a walkthrough of your business.',kp='15 minutes where we go through how things work today and where Hasse would help most.',kb='Pick a time')}

for l,c in A.items():
    s=head(l,'hasse',c['title'],c['desc'])
    s+=f'''<main>
<section class="kalk phero"><div class="wrap grid">
<div class="rv"><span class="pill">Pilot</span><h1 style="font-size:clamp(40px,5.6vw,80px)">{E(c['h1'])}</h1><p class="sub">{E(c['sub'])}</p>
<div class="btns"><a class="btn solid" href="#boka">{E(c['b1'])}</a><a class="btn line" href="#hur">{E(c['b2'])}</a></div></div>
{gallery(l,'hasse')}</div></section>
<section class="kalk band" style="padding-top:0"><div class="wrap two"><h2 class="rv">{E(c['ph'])}</h2><div class="rv">{ticks([f'<b>{E(a)}</b> {E(b)}' for a,b in c['pl']])}</div></div></section>
<section class="kalk band"><div class="wrap two"><h2 class="rv">{E(c['wh'])}</h2><div class="rv">{ticks([f'<b>{E(a)}</b> {E(b)}' for a,b in c['wl']])}</div></div></section>
<section class="titan band" id="hur"><div class="wrap"><h2 class="rv">{E(c['hh'])}</h2>{steps(c['st'])}</div></section>
<section class="betong band"><div class="wrap two"><h2 class="rv">{E(c['pih'])}</h2><div class="rv"><p style="font-size:19px">{E(c['pip'])}</p><a class="btn solid" href="#boka">{E(c['b1'])}</a></div></div></section>
<section class="kalk band"><div class="wrap two"><h2 class="rv">{E(c['qh'])}</h2>{faq(c['q'])}</div></section>
<section class="contact band" id="boka"><img src="/v2/img/env-contact.webp" alt="" loading="lazy"><div class="wrap"><div class="rv"><h2>{E(c['kh'])}</h2><p>{E(c['kp'])}</p>
<div class="btns"><a class="btn solid" href="{CAL}">{E(c['kb'])}</a></div><p class="note vnote" aria-live="polite"></p></div></div></section>
</main>
'''
    write(FILES[l]['hasse'],s+foot(l))

# ---------- ANNONSER (with Experience Launch as a variant) ----------
X={
'sv':dict(title='Annonser: Skyland AI Solutions',desc='Vi sätter upp och sköter dina annonser i Google och Meta. Uppstart från 4 990 kr, drift från 1 990 kr i månaden, ingen bindningstid.',
 h1='Annonser som ger förfrågningar.',sub='Vi sätter upp och sköter dina annonser i Google och Meta, så att du slipper. Du får kunder, inte ett annonskonto att lära dig.',b1='Se vad det kostar',b2='Boka ett samtal',
 ph='Du vet att du borde annonsera. Du hinner bara inte.',pl=['Annonskonton är krångliga och tar tid att lära sig.','Fel målgrupp bränner budget utan att ge en enda kund.','Utan uppföljning vet du inte vad som fungerar och vad som bara kostar.'],
 ih='Vad som ingår',
 up='Uppstart',upl=['Genomgång av din verksamhet, dina kunder och dina konkurrenter.','Annonskonto och spårning, så att vi ser vilka annonser som ger förfrågningar.','Målgrupper och sökord.','Annonser med text och bild gjorda av ditt eget material.','Lansering och kontroll efter första veckan.'],
 dr='Löpande drift',drl=['Vi justerar budget, målgrupper och sökord efter vad som fungerar.','Nya annonsvarianter testas varje månad.','En kort rapport första måndagen varje månad.','Annonser som leder till WhatsApp kan kopplas till Nora.'],
 prh='Fast pris. Ingen bindningstid.',pri=[('Från 4 990 kr','uppstart per kanal, Google eller Meta'),('Från 1 990 kr','i månaden för löpande drift')],
 pf='Priserna är exklusive moms. Annonsbudgeten betalar du direkt till Google och Meta, och du bestämmer själv hur stor den är.',
 elh='Experience Launch',elsub='För upplevelseföretag med utländska gäster',elp='En färdig uppstart för dig som säljer upplevelser till gäster i andra länder: marknadsgenomgång per land, annonser på gästernas språk i Google och Meta, en negativlista för resor med 150+ termer och en skriftlig genomgång efter två veckor. Klart på fyra veckor. Samma uppsättning gör vi just nu för Makutsi Safari Springs i Sydafrika.',
 elpri='EUR 850 för första kanal och marknad, sedan EUR 450 per extra kanal eller marknad. Tillval: AI-film av dina bilder, EUR 850.',
 nh='Fler förfrågningar? Låt Nora svara.',np='När annonserna börjar fungera kommer förfrågningarna, ofta på kvällen. Nora svarar varje kund direkt och lämnar över dem som vill boka.',nb='Möt Nora',
 kh='Vad vill du ha fler av?',kp='Berätta i formuläret. Nora svarar direkt, och Joakim hör av sig.'),
'en':dict(title='Ads: Skyland AI Solutions',desc='We set up and run your Google and Meta ads. Setup from SEK 4,990, management from SEK 1,990 a month, no lock-in.',
 h1='Ads that bring inquiries.',sub='We set up and run your Google and Meta ads, so you don’t have to. You get customers, not an ad account to learn.',b1='See pricing',b2='Book a call',
 ph='You know you should advertise. You just don’t have the time.',pl=['Ad accounts are complicated and take time to learn.','The wrong audience burns budget without bringing a single customer.','Without follow-up you can’t tell what works and what only costs money.'],
 ih="What's included",
 up='Setup',upl=['A review of your business, your customers and your competitors.','Ad account and tracking, so we can see which ads bring inquiries.','Audiences and keywords.','Ads with copy and images made from your own material.','Launch and a check after the first week.'],
 dr='Ongoing management',drl=['We adjust budget, audiences and keywords based on what works.','New ad variants are tested every month.','A short report on the first Monday of every month.','Ads that lead to WhatsApp can be connected to Nora.'],
 prh='Fixed price. No lock-in.',pri=[('From SEK 4,990','setup per channel, Google or Meta'),('From SEK 1,990','a month for ongoing management')],
 pf='Prices exclude VAT. You pay the ad budget directly to Google and Meta, and you decide how big it is.',
 elh='Experience Launch',elsub='For experience companies with guests from abroad',elp='A ready-made setup for businesses selling experiences to guests in other countries: a market review per country, ads in your guests’ languages on Google and Meta, a travel negative list of 150+ terms and a written review after two weeks. Live in four weeks. We are doing the same setup right now for Makutsi Safari Springs in South Africa.',
 elpri='EUR 850 for the first channel and market, then EUR 450 per extra channel or market. Add-on: AI film made from your photos, EUR 850.',
 nh='More inquiries? Let Nora answer.',np='When the ads start working, inquiries follow, often in the evening. Nora answers every customer instantly and hands over the ones ready to book.',nb='Meet Nora',
 kh='What do you want more of?',kp='Tell us in the form. Nora replies right away, and Joakim gets in touch.')}

for l,c in X.items():
    s=head(l,'el',c['title'],c['desc'])
    s+=f'''<main>
<section class="kalk phero"><div class="wrap grid">
<div class="rv"><h1 style="font-size:clamp(44px,6.4vw,92px)">{E(c['h1'])}</h1><p class="sub">{E(c['sub'])}</p>
<div class="btns"><a class="btn solid" href="#pris">{E(c['b1'])}</a><a class="btn line" href="{CAL}">{E(c['b2'])}</a></div></div>
{gallery(l,'el')}</div></section>
<section class="kalk band" style="padding-top:0"><div class="wrap two"><h2 class="rv">{E(c['ph'])}</h2><div class="rv">{ticks([E(x) for x in c['pl']])}</div></div></section>
<section class="titan band"><div class="wrap"><h2 class="rv">{E(c['ih'])}</h2>
<div class="two" style="margin-top:40px"><div class="rv"><h3>{E(c['up'])}</h3>{ticks([E(x) for x in c['upl']])}</div><div class="rv"><h3>{E(c['dr'])}</h3>{ticks([E(x) for x in c['drl']])}</div></div></div></section>
<section class="kalk band" id="pris"><div class="wrap"><h2 class="rv">{E(c['prh'])}</h2>
<div class="price">{''.join(f'<div class="rv"><b>{E(a)}</b>{E(b)}</div>' for a,b in c['pri'])}</div>
<p class="fine rv">{E(c['pf'])}</p></div></section>
<section class="betong band" id="experience-launch"><div class="wrap two"><div class="rv"><span class="pill">{E(c['elsub'])}</span><h2>{E(c['elh'])}</h2><p style="font-size:18px">{E(c['elp'])}</p><p style="font-size:16px;font-weight:600">{E(c['elpri'])}</p></div>
<img class="rv" src="/v2/img/prod-el-{l}.webp" alt="{E(ALT[l]['prod-el'])}" loading="lazy" style="width:100%;aspect-ratio:1;object-fit:cover;border:1px solid var(--stal)"></div></section>
<section class="kalk band"><div class="wrap two"><h2 class="rv">{E(c['nh'])}</h2><div class="rv"><p style="font-size:19px">{E(c['np'])}</p><a class="btn solid" href="{FILES[l]['nora']}">{E(c['nb'])}</a></div></div></section>
{contact(l,c['kh'],c['kp'],'el')}
</main>
'''
    write(FILES[l]['el'],s+foot(l))

# ---------- TJÄNSTER ----------
S={
'sv':dict(title='Tjänster: Skyland AI Solutions',desc='Hemsidor som säljer, annonser i Meta och Google och Skyland-systemet. Fast pris eller abonnemang, priset sätts innan vi börjar.',
 h1='Mer än Nora.',sub='Utöver våra produkter bygger vi det som får kunderna att hitta dig och det som håller ordning på dem när de väl har hört av sig.',
 items=[('Hemsidor som säljer','Snabba, egna sajter med bokning, formulär och SEO, byggda för att ge förfrågningar och inte bara se bra ut. Du äger din domän och ditt innehåll. Från 14 990 kr exklusive moms.',['gkmk.se, ny sajt för Göteborgs Krav Maga Klubb','bjornolssonmusic.com, artistsajt med 3D-galleri','Flerspråkig bokningssajt för Cold Experience'],None),
        ('Annonser','Vi sätter upp och sköter dina annonser i Google och Meta. Uppstart från 4 990 kr, drift från 1 990 kr i månaden, ingen bindningstid.',['Kampanjer för lokala företag och butiker','Experience Launch för upplevelseföretag med utländska gäster, till exempel Makutsi Safari Springs i Sydafrika'],('el','Läs om annonser')),
        ('Skyland-systemet','Kundregister, kundportal och alla kanaler i en inkorg: WhatsApp, mejl, formulär och Messenger. Som tjänst hos oss eller som egen instans.',['Portal där du ser varje kund och konversation','Kopplas till Nora och Hasse'],None),
        ('Annat vi bygger','När behovet inte passar en färdig produkt bygger vi det: AI-telefonist, automatisk uppföljning, reaktivering av gamla kunder och integrationer mellan dina system.',[],None)],
 ph='Vad det kostar',pp='Fast pris per projekt eller ett månadsabonnemang, beroende på vad du behöver. Hemsidor från 14 990 kr exklusive moms. Du får priset innan vi börjar, inga timmar som rullar.',
 kh='Vad behöver du?',kp='Berätta i formuläret. Nora svarar direkt, och Joakim hör av sig.'),
'en':dict(title='Services: Skyland AI Solutions',desc='Websites that sell, Meta and Google ads and the Skyland system. Fixed price or subscription, priced before we start.',
 h1='More than Nora.',sub='Beyond our products we build what helps customers find you, and what keeps them in order once they get in touch.',
 items=[('Websites that sell','Fast, custom sites with booking, forms and SEO, built to bring in inquiries, not just to look good. You own your domain and your content. From SEK 14,990 excluding VAT.',['gkmk.se, a new site for a Krav Maga club in Gothenburg','bjornolssonmusic.com, an artist site with a 3D gallery','Multilingual booking site for Cold Experience'],None),
        ('Ads','We set up and run your Google and Meta ads. Setup from SEK 4,990, management from SEK 1,990 a month, no lock-in.',['Campaigns for local businesses and shops','Experience Launch for experience companies with guests from abroad, such as Makutsi Safari Springs in South Africa'],('el','About ads')),
        ('The Skyland system','Customer records, a customer portal and every channel in one inbox: WhatsApp, email, forms and Messenger. Hosted by us or as your own instance.',['A portal where you see every customer and conversation','Connects to Nora and Hasse'],None),
        ('Other things we build',"When the need doesn't fit a ready product, we build it: AI receptionist, automated follow-up, reactivating past customers and integrations between your systems.",[],None)],
 ph='What it costs',pp='A fixed price per project or a monthly subscription, depending on what you need. Websites from SEK 14,990 excluding VAT. You get the price before we start, no hours ticking.',
 kh='What do you need?',kp='Tell us in the form. Nora replies right away, and Joakim gets in touch.')}
for l,c in S.items():
    s=head(l,'svc',c['title'],c['desc'])
    rows=''
    for i,(t,d,ex,link) in enumerate(c['items']):
        bg='kalk' if i%2==0 else 'betong'
        lk=f'<a class="btn line" href="{FILES[l][link[0]]}">{E(link[1])}</a>' if link else ''
        rows+=f'<section class="{bg} band"><div class="wrap two"><h2 class="rv">{E(t)}</h2><div class="rv"><p style="font-size:19px">{E(d)}</p>{ticks([E(x) for x in ex]) if ex else ""}{"<div class=btns>"+lk+"</div>" if lk else ""}</div></div></section>\n'
    s+=f'''<main>
<section class="kalk phero"><div class="wrap"><h1 class="rv">{E(c['h1'])}</h1><p class="sub rv" style="font-size:20px;max-width:46ch">{E(c['sub'])}</p></div></section>
{rows}<section class="titan band"><div class="wrap two"><h2 class="rv">{E(c['ph'])}</h2><p class="rv" style="font-size:19px">{E(c['pp'])}</p></div></section>
{contact(l,c['kh'],c['kp'],'svc')}
</main>
'''
    write(FILES[l]['svc'],s+foot(l))

# ---------- CASE ----------
C={
'sv':dict(title='Case: Skyland AI Solutions',desc='Cold Experience, Göteborgs Krav Maga Klubb, Björn Olsson, Hasselblads Livs, Makutsi Safari Springs, All Gold Tattoo och MarinMekaniker. Vad vi byggde och vad det gav.',
 h1='Det vi har byggt.',sub='Riktiga kunder, riktiga system. Siffrorna gäller december 2026.',
 ce=dict(lab='Nora · Upplevelser',h='Cold Experience fick 1 300 förfrågningar. De ringde bara dem som ville boka.',intro='Cold Experience säljer veckolånga vinterupplevelser i Lappland till gäster från hela Europa.',
   before='Förfrågningarna kom snabbare än de hann svara, och på fler språk än de talade. Gäster som skrev på kvällen fick vänta till nästa dag.',
   built=['Nora svarar alla förfrågningar direkt, på WhatsApp, i formulär och via mejl.','Hon svarar på gästens språk och skickar bilder och detaljer om paketen.','Hon frågar om gästen vill prata i telefon och lämnar över de varma med hela konversationen.','En översikt där varje förfrågan och varje överlämning syns.'],
   stats=[('750 000 kr','i bokningar på fyra månader'),('1 300+','förfrågningar besvarade'),('6+','språk, dygnet runt')]),
 cards=[dict(lab='Hemsida · Annonser',h='Göteborgs Krav Maga Klubb',p='En ny, snabb sajt på gkmk.se som publicerades i oktober 2026. Vi sköter sajten och kör klubbens annonser.',url='https://gkmk.se',lt='Besök gkmk.se'),
  dict(lab='Hemsida',h='Björn Olsson',p='En personlig sajt för en musikproducent och artist, med ett 3D-galleri som rör sig i takt med musiken.',url='https://bjornolssonmusic.com',lt='Besök bjornolssonmusic.com'),
  dict(lab='Hemsida · Hasse',h='Hasselblads Livs',p='Vi byggde hemsidan och en webbshop för en livsmedelsbutik i Göteborg, med ett komplett produktregister (PIM) och en bildfunktion som hittar och lägger in produktbilder automatiskt. Nu bygger vi Hasse här, som pilot.',url='https://hasselbladslivs.se',lt='Besök hasselbladslivs.se'),
  dict(lab='Annonser · Experience Launch',h='Makutsi Safari Springs',p='En familjedriven safarianläggning i Sydafrika som tar emot gäster från Europa. Vi sätter upp deras Google-annonser för Schweiz och Tyskland: marknadsgenomgång per land, sökord, en negativlista för resor och spårning.',url='https://www.makutsi.com',lt='Besök makutsi.com'),
  dict(lab='Annonser',h='All Gold Tattoo',p='Ett annonssystem för en tatueringsstudio som sållar ut de varma leadsen från Meta-annonserna. Varje lead får ett sms, och studion får bara besked om dem som svarar. Ny hemsida med bokning är på väg.'),
  dict(lab='Skyland-systemet',h='MarinMekaniker',p='Ett komplett system för en marinmekaniker på Göteborgskusten: produktkatalog, orderhantering och ett kundregister som känner igen kunden på mejl eller telefon.')],
 celink=('https://coldexperience.se','Besök coldexperience.se'),
 before='Utgångsläget',built='Det vi byggde',res='Resultatet',
 kh='Vill du ha samma resultat?',kp='Berätta om ditt företag. Nora svarar direkt, och Joakim hör av sig.'),
'en':dict(title='Case: Skyland AI Solutions',desc='Cold Experience, a Krav Maga club in Gothenburg, Björn Olsson, Hasselblads Livs, Makutsi Safari Springs, All Gold Tattoo and MarinMekaniker. What we built and what it delivered.',
 h1="What we've built.",sub='Real customers, real systems. Figures as of December 2026.',
 ce=dict(lab='Nora · Experiences',h='Cold Experience got 1,300 inquiries. They only called the ones ready to book.',intro='Cold Experience sells week-long winter experiences in Swedish Lapland to guests from all over Europe.',
   before='Inquiries came in faster than they could reply, in more languages than they spoke. Guests who wrote in the evening waited until the next day.',
   built=['Nora answers every inquiry instantly, on WhatsApp, in forms and by email.',"She replies in the guest's language and sends photos and details about the packages.",'She asks if the guest wants a call and hands over the warm ones with the full conversation.','An overview showing every inquiry and every handover.'],
   stats=[('SEK 750,000','in bookings in four months'),('1,300+','inquiries answered'),('6+','languages, around the clock')]),
 cards=[dict(lab='Website · Ads',h='Göteborgs Krav Maga Klubb',p="A new, fast site at gkmk.se, launched in October 2026. We run the site and the club's ads.",url='https://gkmk.se',lt='Visit gkmk.se'),
  dict(lab='Website',h='Björn Olsson',p='A personal site for a music producer and artist, with a 3D gallery that moves in time with the music.',url='https://bjornolssonmusic.com',lt='Visit bjornolssonmusic.com'),
  dict(lab='Website · Hasse',h='Hasselblads Livs',p='We built the website and a webshop for a grocery store in Gothenburg, with a complete product information system (PIM) and an image tool that finds and adds product photos automatically. Now we are building Hasse here, as a pilot.',url='https://hasselbladslivs.se',lt='Visit hasselbladslivs.se'),
  dict(lab='Ads · Experience Launch',h='Makutsi Safari Springs',p='A family-run safari lodge in South Africa that welcomes guests from Europe. We are setting up their Google ads for Switzerland and Germany: a market review per country, keywords, a travel negative list and tracking.',url='https://www.makutsi.com',lt='Visit makutsi.com'),
  dict(lab='Ads',h='All Gold Tattoo',p="An ad system for a tattoo studio that filters the warm leads out of its Meta ads. Every lead gets a text message, and the studio only hears about the ones who reply. A new website with booking is on the way."),
  dict(lab='The Skyland system',h='MarinMekaniker',p='A complete system for a marine mechanic on the Gothenburg coast: product catalogue, order management and customer records that recognise the customer by email or phone.')],
 celink=('https://coldexperience.se','Visit coldexperience.se'),
 before='Before',built='What we built',res='The result',
 kh='Want the same result?',kp='Tell us about your business. Nora replies right away, and Joakim gets in touch.')}
for l,c in C.items():
    ce=c['ce']
    s=head(l,'case',c['title'],c['desc'])
    s+=f'''<main>
<section class="kalk phero"><div class="wrap"><h1 class="rv">{E(c['h1'])}</h1><p class="sub rv" style="font-size:20px">{E(c['sub'])}</p></div></section>
<section class="titan band"><div class="wrap"><span class="pill rv" style="border-color:#878C91;color:#C7CACE">{E(ce['lab'])}</span>
<h2 class="rv" style="max-width:20ch">{E(ce['h'])}</h2><p class="rv" style="font-size:19px">{E(ce['intro'])}</p>
<div class="stats" style="margin-top:64px">{''.join(f'<div class="stat rv"><b class="chrome">{E(a)}</b><span>{E(b)}</span></div>' for a,b in ce['stats'])}</div></div></section>
<section class="kalk band"><div class="wrap two"><h3 class="rv">{E(c['before'])}</h3><p class="rv" style="font-size:19px">{E(ce['before'])}</p></div>
<div class="wrap two" style="margin-top:64px"><h3 class="rv">{E(c['built'])}</h3><div class="rv">{ticks([E(x) for x in ce['built']])}<a class="ext" href="{c['celink'][0]}" target="_blank" rel="noopener">{E(c['celink'][1])} ↗</a></div></div></section>
<section class="betong band"><div class="wrap cases">{''.join(f'<div class="rv"><span class="pill">{E(d["lab"])}</span><h2>{E(d["h"])}</h2><p style="font-size:18px">{E(d["p"])}</p>' + (f'<a class="ext" href="{d["url"]}" target="_blank" rel="noopener">{E(d["lt"])} ↗</a>' if d.get('url') else '') + '</div>' for d in c['cards'])}</div></section>
{contact(l,c['kh'],c['kp'],'case')}
</main>
'''
    write(FILES[l]['case'],s+foot(l))

# ---------- OM ----------
O={
'sv':dict(title='Om Skyland AI Solutions',desc='Skyland drivs av Joakim Landqvist i Göteborg. Lyssna först, bygg sedan.',
 h1='Lyssna först. Bygg sedan.',p1='Jag heter Joakim Landqvist och driver Skyland i Göteborg. Nästan 20 år som osteopat har lärt mig att lyssna innan jag gör något. Jag börjar med hur din vardag ser ut, sedan bygger jag.',
 h2='Så jobbar vi',pts=[('Du äger din data.','Allt om dina kunder är ditt. Vi skriver ett personuppgiftsbiträdesavtal innan något kopplas in.'),('Du betalar för resultat.','Nora kostar inget att starta, och vi säger priset innan vi börjar på allt annat.'),('Allt körs på vår egen plattform.','Skyland-systemet driver varje kunds agenter och portaler, och vår egen agent Alex övervakar dem dygnet runt.'),('Vi säger som det är.','Det som fungerar, det som är i test och det som inte passar dig.')],
 h3='Skyland AI Solutions',facts='Grundat 2025 i Göteborg. joakim@skylandai.se',
 kh='Hör av dig.',kp='Berätta om ditt företag. Nora svarar direkt, och Joakim hör av sig.'),
'en':dict(title='About Skyland AI Solutions',desc='Skyland is run by Joakim Landqvist in Gothenburg, Sweden. Listen first, then build.',
 h1='Listen first. Then build.',p1="I'm Joakim Landqvist and I run Skyland in Gothenburg, Sweden. Almost 20 years as an osteopath taught me to listen before I do anything. I start with how your days actually look, then I build.",
 h2='How we work',pts=[('You own your data.','Everything about your customers is yours. We sign a data processing agreement before anything is connected.'),('You pay for results.','Nora costs nothing to start, and for everything else you get the price before we begin.'),('Everything runs on our own platform.','The Skyland system runs every customer\'s agents and portals, and our own agent Alex monitors them around the clock.'),('We tell it like it is.',"What works, what is in testing and what doesn't fit you.")],
 h3='Skyland AI Solutions',facts='Founded 2025 in Gothenburg, Sweden. joakim@skylandai.se',
 kh='Get in touch.',kp='Tell us about your business. Nora replies right away, and Joakim gets in touch.')}
for l,c in O.items():
    s=head(l,'about',c['title'],c['desc'])
    s+=f'''<main>
<section class="kalk phero"><div class="wrap two"><h1 class="rv" style="font-size:clamp(48px,6.6vw,96px)">{E(c['h1'])}</h1><p class="rv" style="font:400 clamp(24px,2.6vw,32px)/1.25 var(--serif);margin-top:12px">{E(c['p1'])}</p></div></section>
<section class="betong band"><div class="wrap two"><h2 class="rv">{E(c['h2'])}</h2><div class="rv">{ticks([f'<b>{E(a)}</b> {E(b)}' for a,b in c['pts']])}</div></div></section>
<section class="titan band"><div class="wrap"><h3 class="rv">{E(c['h3'])}</h3><p class="rv">{E(c['facts'])}</p></div></section>
{contact(l,c['kh'],c['kp'],'about')}
</main>
'''
    write(FILES[l]['about'],s+foot(l))

# ---------- KONTAKT ----------
K={'sv':dict(title='Kontakt: Skyland AI Solutions',desc='Prata med Nora eller skriv i formuläret. Joakim hör av sig.',h='Vad äter din tid?',p='Berätta i formuläret eller prata med Nora. Hon svarar direkt, och Joakim hör av sig om du vill gå vidare. Du kan också mejla joakim@skylandai.se.'),
   'en':dict(title='Contact: Skyland AI Solutions',desc='Talk to Nora or write in the form. Joakim gets in touch.',h="What's eating your time?",p='Tell us in the form or talk to Nora. She replies right away, and Joakim gets in touch if you want to move forward. You can also email joakim@skylandai.se.')}
for l,c in K.items():
    s=head(l,'contact',c['title'],c['desc'])
    s+='<main>'+contact(l,c['h'],c['p'],'contact').replace('class="contact band"','class="contact band" style="padding-top:170px;min-height:100svh"')+'</main>\n'
    write(FILES[l]['contact'],s+foot(l))
print('built',[p for l in FILES for p in FILES[l].values()])
