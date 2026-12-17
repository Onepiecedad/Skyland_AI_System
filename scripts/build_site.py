"""Generates the skylandai.se pages (SV + EN) into app/. Edit copy here, then run: python3 scripts/build_site.py"""
import html, os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','app')
SITE='https://skylandai.se'
CAR={'sv': {'h': 'Så ser det ut', 'lab': 'Exempel på hur Nora arbetar', 'prev': 'Föregående', 'next': 'Nästa', 's': [('chat', 'Svarar på kvällen, på gästens språk', 'En tysk gäst skriver 22:47. Nora svarar med bilder och frågar om hon vill bli uppringd.'), ('crm', 'Alla förfrågningar på en tavla', 'Nora sorterar i Pratar, Överlämnad, Tyst och Bokad. Du ser direkt vem som är varm.'), ('morning', 'Tyst på natten, samlat på morgonen', 'Inget plingar mellan 22 och 07. Nattens varma kommer i ett kort klockan 07:00.'), ('langs', 'Sex språk på samma gång', 'Tyska, engelska, polska, franska, italienska och svenska. Nora svarar alla på deras eget språk.'), ('limits', 'Hon vet sina gränser', 'Datum utanför paketen lämnas över till dig. När du själv tar över håller hon tyst.')]}, 'en': {'h': 'See Nora at work', 'lab': 'Examples of how Nora works', 'prev': 'Previous', 'next': 'Next', 's': [('chat', 'Answers in the evening, in the guest’s language', 'A German guest writes at 22:47. Nora replies with photos and asks if she wants a call.'), ('crm', 'Every inquiry on one board', 'Nora sorts them into Talking, Handed over, Silent and Booked. You see at once who is warm.'), ('morning', 'Quiet at night, together in the morning', 'Nothing pings between 22 and 07. The night’s warm leads arrive in one card at 07:00.'), ('langs', 'Six languages at once', 'German, English, Polish, French, Italian and Swedish. Nora answers everyone in their own language.'), ('limits', 'She knows her limits', 'Dates outside the packages are handed to you. When you take over yourself, she stays quiet.')]}}
ALT={'sv': {'prod-nora': 'Exempel: Nora svarar en tysk gäst på WhatsApp klockan 22:47 och lämnar över en varm lead', 'prod-hasse': 'Exempel: Hasse frågar ägaren om en utebliven leverans och en beställning', 'prod-el': 'Exempel: en Google-annons och en Instagram-annons på tyska för en upplevelse i Lappland'}, 'en': {'prod-nora': 'Example: Nora answers a German guest on WhatsApp at 22:47 and hands over a warm lead', 'prod-hasse': 'Example: Hasse asks the owner about a missed delivery and an order', 'prod-el': 'Example: a Google ad and an Instagram ad in German for an experience in Lapland'}}
CAL='https://cal.com/joakim-landqvist-yrcioq/15min'
E=html.escape

LOGO='''<svg viewBox="0 0 100 80" aria-hidden="true"><defs><linearGradient id="sc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C9CDD1"/><stop offset=".45" stop-color="#8A9097"/><stop offset="1" stop-color="#5E646C"/></linearGradient></defs><path fill="url(#sc)" d="M50 0 100 80H91L50 13 9 80H0Z"/><path fill="url(#sc)" d="M47.5 33 26 80h21.5z"/><path fill="url(#sc)" d="M53 47v33h14z"/></svg>'''

FILES={'sv':{'home':'/','nora':'/nora/','hasse':'/hasse/','el':'/experience-launch/','svc':'/tjanster/','case':'/case/','about':'/om-skyland/','contact':'/kontakt/'},
       'en':{'home':'/en/','nora':'/en/nora/','hasse':'/en/hasse/','el':'/en/experience-launch/','svc':'/en/services/','case':'/en/case/','about':'/en/about/','contact':'/en/contact/'}}

UI={
'sv':{'nav':[('nora','Nora'),('hasse','Hasse'),('el','Experience Launch'),('svc','Tjänster'),('case','Case'),('about','Om'),('contact','Kontakt')],
 'menu':'Meny', 'foot':'Skyland AI Solutions · Göteborg · joakim@skylandai.se','fnav':[('nora','Nora'),('hasse','Hasse'),('el','Experience Launch'),('svc','Tjänster'),('case','Case'),('about','Om'),('contact','Kontakt')],
 'form':{'name':'Namn','mail':'E-post','co':'Företag','msg':'Vad äter din tid?','send':'Skicka till Nora'},
 'talk':'Prata med Nora','write':'Skriv till Nora','tap':'Tryck för att prata med Nora'},
'en':{'nav':[('nora','Nora'),('hasse','Hasse'),('el','Experience Launch'),('svc','Services'),('case','Case'),('about','About'),('contact','Contact')],
 'menu':'Menu','foot':'Skyland AI Solutions · Gothenburg, Sweden · joakim@skylandai.se','fnav':[('nora','Nora'),('hasse','Hasse'),('el','Experience Launch'),('svc','Services'),('case','Case'),('about','About'),('contact','Contact')],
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

def faq(items):
    return '<div class="faq rv">'+''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in items)+'</div>'



def write(path,s):
    d=os.path.join(OUT,path.strip('/'))
    os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w').write(s)

# ---------- HOME ----------
H={
'sv':dict(title='Skyland AI Solutions: Tid tillbaka',desc='Vi tar hand om det som äter din tid, så att du kan göra det du är bra på. AI som svarar dina kunder, följer upp och håller ordning.',
 h1='Tid tillbaka.',sub='Vi tar hand om det som äter din tid, så att du kan göra det du är bra på. Skyland bygger AI som svarar dina kunder, följer upp och håller ordning. Du betalar när det ger resultat.',
 b1=('Testa Nora själv','#kontakt'),b2=('Boka ett samtal','#kontakt'),
 stats=[('750 000 kr','i bokningar på fyra månader'),('1 300+','förfrågningar besvarade'),('6+ språk','dygnet runt')],src='Nora hos Cold Experience, Lappland',
 ph='Allt hänger på dig.',pl=['Kunder hör av sig när du inte kan svara, och väljer någon annan.','Uppföljningen blir aldrig gjord, för det finns alltid något mer akut.','Kvällarna går åt till administration i stället för till kunderna eller familjen.'],
 bh='Det vi bygger',cards=[('nora','prod-nora','Nora','','Svarar varje förfrågan direkt, på kundens språk. Lämnar över dem som vill boka.','Läs om Nora'),
   ('hasse','prod-hasse','Hasse','Pilot','En AI som håller koll på verksamheten åt dig: leverantörer, beställningar, fakturor och personal. Säger till när något behöver dig.','Läs om Hasse'),
   ('el','prod-el','Experience Launch','','Google- och Meta-annonser för upplevelseföretag som säljer utomlands. Fast pris från EUR 850, klart på fyra veckor.','Läs om Experience Launch')],
 sh='Så fungerar Nora',st=[('Vi lär oss din verksamhet.','Dina paket, priser, vanliga frågor och hur du vill låta.'),('Nora går live där dina kunder redan skriver.','WhatsApp, formulär, mejl och Messenger.'),('Du ringer bara dem som vill boka.','Nora lämnar över med hela konversationen.')],
 ch='Cold Experience fick 1 300 förfrågningar. De ringde bara dem som ville boka.',cp='Cold Experience säljer veckolånga vinterupplevelser i Lappland till gäster från hela Europa. Förfrågningarna kom snabbare än de hann svara, och på fler språk än de talade. Nora svarar nu alla direkt, skickar bilder, frågar om gästen vill prata i telefon och lämnar över de varma. På fyra månader gav det bokningar för 750 000 kr.',
 prh='Ingen startavgift. Du betalar för resultat.',pri=[('1 000 kr','per varm lead'),('10 %','av försäljningen som Nora har gett dig')],free='De första 5 varma leadsen är gratis. Ingen bindningstid.',
 fine='En varm lead är en kund som har sagt ja till att prata med dig i telefon, eller som har bett om att boka specifika datum. Du betalar själv eventuell annonsbudget.',
 svh='Mer vi gör',svc=[('Hemsidor som säljer','Snabba, egna sajter med bokning och SEO. Till exempel gkmk.se.'),('Annonser','Meta och Google, uppsatta och drivna av oss.'),('Skyland-systemet','Kundregister, portal och alla kanaler i en inkorg.')],
 about='Jag heter Joakim Landqvist och driver Skyland i Göteborg. Nästan 20 år som osteopat har lärt mig att lyssna innan jag gör något. Jag börjar med hur din vardag ser ut, sedan bygger jag.',
 kh='Vad äter din tid?',kp='Berätta i formuläret eller prata med Nora. Hon svarar direkt, och Joakim hör av sig om du vill gå vidare.'),
'en':dict(title='Skyland AI Solutions: Time back',desc='We take care of what eats your time, so you can do what you do best. AI that answers your customers, follows up and keeps things running.',
 h1='Time back.',sub='We take care of what eats your time, so you can do what you do best. Skyland builds AI that answers your customers, follows up and keeps things running. You pay when it delivers.',
 b1=('Try Nora yourself','#kontakt'),b2=('Book a call','#kontakt'),
 stats=[('SEK 750,000','in bookings in four months'),('1,300+','inquiries answered'),('6+ languages','around the clock')],src='Nora at Cold Experience, Swedish Lapland',
 ph='Everything depends on you.',pl=["Customers get in touch when you can't answer, and choose someone else.",'Follow-ups never happen, because something more urgent always comes first.','Your evenings go to admin instead of your customers or your family.'],
 bh='What we build',cards=[('nora','prod-nora','Nora','','Answers every inquiry instantly, in your customer\'s language. Hands over the ones ready to book.','About Nora'),
   ('hasse','prod-hasse','Hasse','Pilot','An AI that keeps an eye on your business: suppliers, orders, invoices and staff. Tells you when something needs you.','About Hasse'),
   ('el','prod-el','Experience Launch','','Google and Meta ads for experience companies selling abroad. Fixed price from EUR 850, live in four weeks.','About Experience Launch')],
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
<div class="lyr ledge" data-speed=".02"><img src="/v2/img/hero-ledge.webp" alt=""></div>
<div class="txt wrap"><h1>{E(c['h1'])}</h1><p class="sub">{E(c['sub'])}</p>
<div class="btns"><a class="btn solid" href="{FILES[l]['contact']}">{E(c['b1'][0])}</a><a class="btn line" href="{CAL}">{E(c['b2'][0])}</a></div></div>
</section>
<section class="titan band"><div class="wrap">
<div class="stats">{''.join(f'<div class="stat rv"><b class="chrome">{E(a)}</b><span>{E(b)}</span></div>' for a,b in c['stats'])}</div>
<p class="src">{E(c['src'])}</p></div></section>
<section class="kalk band"><div class="wrap two"><h2 class="rv">{E(c['ph'])}</h2><div class="rv">{ticks([E(x) for x in c['pl']])}</div></div></section>
<section class="kalk band" style="padding-top:0"><div class="wrap"><h2 class="rv">{E(c['bh'])}</h2>
<div class="cards">{''.join(f'<a class="card rv" href="{FILES[l][k]}"><img src="/v2/img/{img}-{l}.webp" alt="{E(ALT[l][img])}" loading="lazy"><div>'+(f'<span class="pill">{E(pl)}</span>' if pl else '')+f'<h3>{E(t)}</h3><p>{E(d)}</p><span class="more">{E(mo)}</span></div></a>' for k,img,t,pl,d,mo in c['cards'])}</div>
<p class="rv" style="margin-top:40px"><a class="btn line" href="{FILES[l]['svc']}">{E(m['svc'])}</a></p></div></section>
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
 h1='Möt Nora. Hon svarar dina kunder medan du sover.',sub='Nora tar emot alla förfrågningar, svarar direkt på kundens språk och lämnar över dem som vill boka. Du ringer bara dem som är redo.',b1='Prata med Nora',b2='Se vad det kostar',
 fh='För dig som får fler förfrågningar än du hinner svara på.',fp='Nora passar när varje kund är värd mycket och svaren tar för mycket tid. Upplevelser och resor, event och lokaler, kliniker och studios, hantverkare och verkstäder. Särskilt om dina kunder skriver på flera språk eller hör av sig när du inte kan svara.',
 wh='Vad Nora gör',wl=[('Svarar direkt','på kvällar, helger och mitt i högsäsong.'),('Talar kundens språk.','Svenska, engelska, tyska, polska, franska, italienska och fler.'),('Skickar bilder och detaljer','om dina paket, precis som du skulle ha gjort.'),('Frågar om kunden vill prata med dig','och lämnar över dem som säger ja.'),('Säger aldrig nej åt dig.','Frågor om datum, pris eller specialönskemål som hon inte säkert kan svara på lämnar hon över.')],
 hh='Så fungerar det',st=[('Vi lär oss din verksamhet.','Dina paket, priser, vanliga frågor och hur du vill låta.'),('Nora går live där dina kunder redan skriver.','WhatsApp, formulär, mejl och Messenger.'),('Du får de varma i telefonen.','Ett kort med namn, önskemål och hela konversationen, så att du kan ringa direkt.'),('Du ser allt på ett ställe.','En översikt över varje förfrågan, vad Nora har svarat och vem som är varm. Vill du ha full inkorg och kundregister finns Skyland-systemet som tillägg.')],
 rh='750 000 kr i bokningar på fyra månader.',rp='Hos Cold Experience i Lappland har Nora besvarat över 1 300 förfrågningar på minst sex språk. De ringer bara dem som vill boka.',
 qh='Vanliga frågor',q=[('Vem äger kunddatan?','Du. All data om dina kunder är din. Vi skriver ett personuppgiftsbiträdesavtal innan Nora går live.'),('Låter Nora som en robot?','Nej. Hon skriver med din ton och dina formuleringar, och hon säger inte att hon är du.'),('Vad händer om Nora inte kan svara?','Då lämnar hon över till dig i stället för att gissa.'),('Behöver jag byta system?','Nej. Nora kopplas till kanalerna du redan har. En översikt över dina leads ingår. Full inkorg och kundregister finns som tillägg.'),('Hur lång tid tar det att komma igång?','Inom två veckor från att du sagt ja. Det mesta av tiden går åt till att koppla upp WhatsApp hos Meta och att slipa Noras ton tillsammans med dig.'),('Kan jag sluta när jag vill?','Ja. Det finns ingen bindningstid.')],
 kh='Prata med Nora.',kp='Fråga henne vad du vill om hur hon skulle fungera hos dig. Vill du gå vidare lämnar hon över till Joakim.'),
'en':dict(title='Nora: Skyland AI Solutions',desc="Nora answers your customers around the clock in their language and hands over the ones ready to book. No setup fee.",
 h1='Meet Nora. She answers your customers while you sleep.',sub="Nora takes every inquiry, replies instantly in your customer's language and hands over the ones ready to book. You only call the ones who are ready.",b1='Talk to Nora',b2='See pricing',
 fh='For businesses with more inquiries than time to answer them.',fp="Nora fits when every customer is worth a lot and replying takes too much time. Experiences and travel, events and venues, clinics and studios, trades and workshops. Especially if your customers write in several languages or get in touch when you can't answer.",
 wh='What Nora does',wl=[('Replies instantly,','evenings, weekends and in peak season.'),("Speaks your customer's language.",'Swedish, English, German, Polish, French, Italian and more.'),('Sends photos and details','about your packages, just as you would.'),('Asks if the customer wants to talk to you','and hands over the ones who say yes.'),('Never says no on your behalf.',"Questions about dates, prices or special requests she can't answer for sure are handed over.")],
 hh='How it works',st=[('We learn your business.','Your packages, prices, common questions and your tone.'),('Nora goes live where your customers already write.','WhatsApp, forms, email and Messenger.'),('Warm leads land on your phone.','A card with name, wishes and the full conversation, so you can call right away.'),('See everything in one place.','An overview of every inquiry, every reply from Nora and who is warm. For a full inbox and customer records, add the Skyland system.')],
 rh='SEK 750,000 in bookings in four months.',rp='At Cold Experience in Swedish Lapland, Nora has answered more than 1,300 inquiries in at least six languages. They only call the ones ready to book.',
 qh='Questions',q=[('Who owns the customer data?','You do. All data about your customers is yours. We sign a data processing agreement before Nora goes live.'),('Does Nora sound like a robot?','No. She writes in your tone and words, and she never claims to be you.'),("What if Nora can't answer?",'She hands over to you instead of guessing.'),('Do I need to switch systems?','No. Nora connects to the channels you already use. An overview of your leads is included. A full inbox and customer records are available as an add-on.'),('How long does it take to get started?',"Within two weeks of your yes. Most of that time goes to connecting WhatsApp with Meta and fine-tuning Nora's tone together with you."),('Can I stop whenever I want?','Yes. There is no lock-in.')],
 kh='Talk to Nora.',kp='Ask her anything about how she would work for you. If you want to move forward, she hands you over to Joakim.')}

for l,c in N.items():
    hc=H[l]
    s=head(l,'nora',c['title'],c['desc'])
    s+=f'''<main>
<section class="kalk phero"><div class="wrap grid">
<div class="rv"><h1 style="font-size:clamp(44px,6.4vw,92px)">{E(c['h1'])}</h1><p class="sub">{E(c['sub'])}</p>
<div class="btns"><a class="btn solid" href="#kontakt">{E(c['b1'])}</a><a class="btn line" href="#pris">{E(c['b2'])}</a></div></div>
<img class="rv" src="/v2/img/prod-nora-{l}.webp" alt="{E(ALT[l]['prod-nora'])}"></div></section>
<section class="betong band"><div class="wrap two"><h2 class="rv">{E(c['fh'])}</h2><p class="rv" style="font-size:19px">{E(c['fp'])}</p></div></section>
<section class="kalk band"><div class="wrap two"><h2 class="rv">{E(c['wh'])}</h2><div class="rv">{ticks([f'<b>{E(a)}</b> {E(b)}' for a,b in c['wl']])}</div></div></section>
<section class="betong band carousel" aria-roledescription="carousel" aria-label="{E(CAR[l]['lab'])}"><div class="wrap"><h2 class="rv">{E(CAR[l]['h'])}</h2>
<div class="car" tabindex="0">{''.join(f'<figure><img src="/v2/img/nora-{k}-{l}.webp" alt="{E(CAR[l]["lab"])}: {E(a)}" loading="lazy" width="1800" height="1200"><figcaption><b>{E(a)}</b><span>{E(b)}</span></figcaption></figure>' for k,a,b in CAR[l]['s'])}</div>
<div class="carnav"><button type="button" data-dir="-1" aria-label="{E(CAR[l]['prev'])}">←</button><button type="button" data-dir="1" aria-label="{E(CAR[l]['next'])}">→</button><output aria-live="polite"></output></div></div></section>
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
 h1='Möt Hasse. Han håller koll på verksamheten medan du är mitt i den.',sub='Hasse är en AI som följer leverantörer, beställningar, fakturor och personal åt dig. Han säger till när något har gått fel eller behöver ditt ja. Resten sköter han.',b1='Boka en genomgång',b2='Så fungerar Hasse',
 ph='Företaget går. Men det går genom dig.',pl=[('Leveransen som aldrig kom','märks först när hyllan är tom eller kunden står och väntar.'),('Fakturan som blev liggande','dyker upp igen som en påminnelse med avgift.'),('Den nya medarbetaren som inte kunde rutinen','ringer dig, för det finns ingen annan att fråga.')],
 wh='Vad Hasse gör',wl=[('Följer leverantörer och beställningar.','Ser vad som är beställt, vad som har kommit och vad som saknas.'),('Varnar innan lagret tar slut.','Ser vad som säljer och säger till i tid, så att du hinner beställa.'),('Håller ordning på fakturorna.','Kopplad till Fortnox, så att inget blir liggande.'),('Bevakar försäljningen.','Hämtar siffrorna från ditt kassa- eller bokningssystem.'),('Ger personalen en egen portal.','Schema, rutiner och uppgifter på ett ställe, i stället för fem appar.'),('Säger till när något behöver dig.','Till dig eller till den som är ansvarig, aldrig i onödan.')],
 hh='Så fungerar det',st=[('Vi går igenom hur ditt företag fungerar i dag.','Leverantörer, system, personal och var det skaver.'),('Vi kopplar Hasse till det du redan har.','Kassa- eller bokningssystem, Fortnox och dina leverantörer.'),('Personalen får sin portal.','Var och en loggar in och ser sitt schema, sina rutiner och sina uppgifter.'),('Hasse börjar bevaka.','Du får besked när något behöver dig, och en översikt när du vill ha den.')],
 pih='Hasse byggs just nu tillsammans med en livsmedelsbutik i Göteborg.',pip='Vi tar in ett fåtal företag till som pilotkunder. Du får Hasse anpassad efter din verksamhet och är med och formar produkten.',
 qh='Vanliga frågor',q=[('Vad kostar Hasse?','Från 2 990 kr i månaden, exklusive moms. Det exakta priset beror på hur mycket som ska kopplas ihop och sätts efter första genomgången.'),('Fungerar Hasse med mina system?','Det beror på systemet. Vi går igenom det i första samtalet.'),('Vem äger datan?','Du. Vi skriver ett personuppgiftsbiträdesavtal innan Hasse kopplas in.')],
 kh='Boka en genomgång av ditt företag.',kp='15 minuter där vi går igenom hur det fungerar i dag och var Hasse skulle göra mest nytta.',kb='Välj en tid'),
'en':dict(title='Hasse: Skyland AI Solutions',desc='Hasse is an AI that keeps track of suppliers, orders, invoices and staff. Pilot, from SEK 2,990 per month.',
 h1="Meet Hasse. He keeps an eye on the business while you're in the middle of it.",sub='Hasse is an AI that follows suppliers, orders, invoices and staff for you. He tells you when something has gone wrong or needs your yes. He handles the rest.',b1='Book a walkthrough',b2='How Hasse works',
 ph='The business runs. But it runs through you.',pl=[('The delivery that never came','is noticed when the shelf is empty or the customer is waiting.'),('The invoice that got left behind','comes back as a reminder with a fee.'),("The new hire who didn't know the routine",'calls you, because there is no one else to ask.')],
 wh='What Hasse does',wl=[('Follows suppliers and orders.','Sees what has been ordered, what has arrived and what is missing.'),('Warns before stock runs out.','Sees what is selling and tells you in time to reorder.'),('Keeps invoices in order.','Connected to Fortnox, so nothing gets left behind.'),('Watches sales.','Pulls the numbers from your POS or booking system.'),('Gives staff their own portal.','Schedules, routines and tasks in one place, instead of five apps.'),('Tells you when something needs you.','You or whoever is responsible, never without reason.')],
 hh='How it works',st=[('We go through how your business works today.','Suppliers, systems, staff and where things rub.'),('We connect Hasse to what you already use.','Your POS or booking system, Fortnox and your suppliers.'),('Your staff get their portal.','Everyone logs in and sees their schedule, routines and tasks.'),('Hasse starts watching.','You hear from him when something needs you, and get an overview when you want one.')],
 pih='Hasse is being built right now with a grocery store in Gothenburg.',pip='We are taking on a few more businesses as pilot customers. You get Hasse fitted to your business and help shape the product.',
 qh='Questions',q=[('What does Hasse cost?','From SEK 2,990 per month, excluding VAT. The exact price depends on how much needs connecting and is set after our first walkthrough.'),('Does Hasse work with my systems?','It depends on the system. We go through it in the first call.'),('Who owns the data?','You do. We sign a data processing agreement before Hasse is connected.')],
 kh='Book a walkthrough of your business.',kp='15 minutes where we go through how things work today and where Hasse would help most.',kb='Pick a time')}

for l,c in A.items():
    s=head(l,'hasse',c['title'],c['desc'])
    s+=f'''<main>
<section class="kalk phero"><div class="wrap grid">
<div class="rv"><span class="pill">Pilot</span><h1 style="font-size:clamp(40px,5.6vw,80px)">{E(c['h1'])}</h1><p class="sub">{E(c['sub'])}</p>
<div class="btns"><a class="btn solid" href="#boka">{E(c['b1'])}</a><a class="btn line" href="#hur">{E(c['b2'])}</a></div></div>
<img class="rv" src="/v2/img/prod-hasse-{l}.webp" alt="{E(ALT[l]['prod-hasse'])}"></div></section>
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

# ---------- EXPERIENCE LAUNCH ----------
X={
'en':dict(title='Experience Launch: Skyland AI Solutions',desc='Google and Meta ads for experience companies selling abroad. Fixed price from EUR 850, live in four weeks.',
 h2='Google and Meta ads for experience companies selling abroad. Fixed price, live in four weeks.',sub='We set up Google Search and Meta ads for your foreign markets, from targeting to tracking, and hand you working accounts with a written review.',b1="See what's included",b2='Book a call',
 ph="Your guests are out there. They just don't know you exist.",pl=['Guests in Germany, Switzerland or the Netherlands search in their own language, and travel agencies take the top spots.','On Instagram and Facebook they dream about their next trip, but your experience never shows up in their feed.',"Ads in the wrong market or with the wrong targeting burn budget, and without tracking you can't tell which ones bring guests."],
 ih="What's included",both='Both channels',bl=[('Market review.',"Who your guests are, what they search for and what it costs, per country."),('Account structure per country.','Separate campaigns so each market can be steered on its own.'),('Tracking.','GA4, Google Ads conversions, Meta pixel and Conversions API, including a consent mode check.'),('Two-week review.',"A written summary of what's working and what to change.")],
 g='Google Search',gl=['Keywords and a travel negative list of 150+ terms that stop clicks from people who will never book.','Ads in up to two languages, with sitelinks, callouts and your photos.'],
 m='Meta (Facebook and Instagram)',ml=['Audiences per country, built around who actually books.','Up to 3 ad variants per language, made from your own photos and film.','Ads that lead to WhatsApp or a lead form, ready for Nora.'],
 ai="Add-on: AI film, EUR 850. A 15 to 30 second ad film made from your photos, one version per language. For when your own footage isn't enough.",
 prh='Fixed price. No monthly fee.',pri=[('EUR 850','first channel and market'),('EUR 450','each extra channel or market')],ex='Google in one market EUR 850. Google in two markets, or Google and Meta in one market, EUR 1,300. Google and Meta in two markets EUR 2,200.',
 pf='50% at start, 50% after the two-week review. Optional follow-up review about 60 days after launch: EUR 450. Included: two rounds of changes and four weeks of email support. Not included: your ad budget and changes to your website.',
 th='Four weeks',tl=[('Week 1','Market review and account structure.'),('Week 2','Keywords, ads and tracking. Campaigns go live.'),('Weeks 3 to 4','Data comes in. Review and written summary.')],
 nh='More guests means more inquiries.',np="When the ads start working, inquiries follow. That's where Nora comes in: she answers every one instantly, in the guest's language, and hands over the ones ready to book.",nb='Meet Nora',
 kh='Which markets do you want to reach?',kp='Tell us in the form. Nora replies right away, and Joakim gets in touch.'),
'sv':dict(title='Experience Launch: Skyland AI Solutions',desc='Google- och Meta-annonser för upplevelseföretag som säljer utomlands. Fast pris från EUR 850, klart på fyra veckor.',
 h2='Google- och Meta-annonser för upplevelseföretag som säljer utomlands. Fast pris, klart på fyra veckor.',sub='Vi sätter upp Google Search och Meta-annonser för dina utländska marknader, från målgrupp till spårning, och lämnar över fungerande konton med en skriftlig genomgång.',b1='Se vad som ingår',b2='Boka ett samtal',
 ph='Dina gäster finns där ute. De vet bara inte att du finns.',pl=['Gäster i Tyskland, Schweiz eller Nederländerna söker på sitt eget språk, och resebyråerna tar topplatserna.','På Instagram och Facebook drömmer de om nästa resa, men din upplevelse dyker aldrig upp i deras flöde.','Annonser på fel marknad eller med fel målgrupp bränner budget, och utan spårning vet du inte vilka som ger gäster.'],
 ih='Vad som ingår',both='Båda kanalerna',bl=[('Marknadsgenomgång.','Vilka dina gäster är, vad de söker på och vad det kostar, per land.'),('Kontostruktur per land.','Separata kampanjer så att varje marknad kan styras för sig.'),('Spårning.','GA4, konverteringar i Google Ads, Meta-pixel och Conversions API, inklusive kontroll av consent mode.'),('Genomgång efter två veckor.','En skriftlig sammanfattning av vad som fungerar och vad som bör ändras.')],
 g='Google Search',gl=['Sökord och en negativlista för resor med 150+ termer som stoppar klick från dem som aldrig kommer att boka.','Annonser på upp till två språk, med webbplatslänkar, tillägg och dina bilder.'],
 m='Meta (Facebook och Instagram)',ml=['Målgrupper per land, byggda kring dem som faktiskt bokar.','Upp till 3 annonsvarianter per språk, gjorda av dina egna foton och filmer.','Annonser som leder till WhatsApp eller ett leadformulär, redo för Nora.'],
 ai='Tillval: AI-film, EUR 850. En annonsfilm på 15 till 30 sekunder gjord av dina bilder, en version per språk. För när ditt eget material inte räcker.',
 prh='Fast pris. Ingen månadsavgift.',pri=[('EUR 850','första kanal och marknad'),('EUR 450','varje extra kanal eller marknad')],ex='Google i en marknad EUR 850. Google i två marknader, eller Google och Meta i en marknad, EUR 1 300. Google och Meta i två marknader EUR 2 200.',
 pf='50 % vid start, 50 % efter genomgången efter två veckor. Uppföljning cirka 60 dagar efter lansering som tillval: EUR 450. Ingår: två ändringsrundor och fyra veckors mejlsupport. Ingår inte: annonsbudget och ändringar på din sajt.',
 th='Fyra veckor',tl=[('Vecka 1','Marknadsgenomgång och kontostruktur.'),('Vecka 2','Sökord, annonser och spårning. Kampanjerna går live.'),('Vecka 3–4','Data kommer in. Genomgång och skriftlig sammanfattning.')],
 nh='Fler gäster betyder fler förfrågningar.',np='När annonserna börjar fungera kommer förfrågningarna. Där kommer Nora in: hon svarar varje gäst direkt, på gästens språk, och lämnar över dem som vill boka.',nb='Möt Nora',
 kh='Vilka marknader vill du nå?',kp='Berätta i formuläret. Nora svarar direkt, och Joakim hör av sig.')}

for l,c in X.items():
    s=head(l,'el',c['title'],c['desc'])
    s+=f'''<main>
<section class="kalk phero"><div class="wrap grid">
<div class="rv"><h1 style="font-size:clamp(52px,7vw,100px)">Experience Launch</h1><p style="font:400 clamp(24px,2.6vw,34px)/1.15 var(--serif);max-width:24ch">{E(c['h2'])}</p><p class="sub">{E(c['sub'])}</p>
<div class="btns"><a class="btn solid" href="#ingar">{E(c['b1'])}</a><a class="btn line" href="{CAL}">{E(c['b2'])}</a></div></div>
<img class="rv" src="/v2/img/prod-el-{l}.webp" alt="{E(ALT[l]['prod-el'])}"></div></section>
<section class="env"><img src="/v2/img/env-el.webp" alt="" data-speed=".08" loading="lazy"><div class="wrap"><div class="panel rv"><h2 style="font-size:clamp(34px,4.4vw,56px)">{E(c['ph'])}</h2></div></div></section>
<section class="kalk band"><div class="wrap">{ticks([E(x) for x in c['pl']])}</div></section>
<section class="titan band" id="ingar"><div class="wrap"><h2 class="rv">{E(c['ih'])}</h2>
<h3 class="rv" style="margin-top:40px">{E(c['both'])}</h3>{steps(c['bl'])}
<div class="two" style="margin-top:64px"><div class="rv"><h3>{E(c['g'])}</h3>{ticks([E(x) for x in c['gl']])}</div><div class="rv"><h3>{E(c['m'])}</h3>{ticks([E(x) for x in c['ml']])}</div></div>
<p class="rv" style="margin-top:48px;font-size:18px">{E(c['ai'])}</p></div></section>
<section class="kalk band"><div class="wrap"><h2 class="rv">{E(c['prh'])}</h2>
<div class="price">{''.join(f'<div class="rv"><b>{E(a)}</b>{E(b)}</div>' for a,b in c['pri'])}</div>
<p class="free rv" style="font-size:18px;font-weight:500">{E(c['ex'])}</p><p class="fine rv">{E(c['pf'])}</p></div></section>
<section class="betong band"><div class="wrap"><h2 class="rv">{E(c['th'])}</h2>
<ol class="steps" style="--n:3">{''.join(f'<li class="rv"><b>{E(a)}</b><span>{E(b)}</span></li>' for a,b in c['tl'])}</ol></div></section>
<section class="kalk band"><div class="wrap two"><h2 class="rv">{E(c['nh'])}</h2><div class="rv"><p style="font-size:19px">{E(c['np'])}</p><a class="btn solid" href="{FILES[l]['nora']}">{E(c['nb'])}</a></div></div></section>
{contact(l,c['kh'],c['kp'],'el')}
</main>
'''
    write(FILES[l]['el'],s+foot(l))

# ---------- TJÄNSTER ----------
S={
'sv':dict(title='Tjänster: Skyland AI Solutions',desc='Hemsidor som säljer, annonser i Meta och Google och Skyland-systemet. Fast pris eller abonnemang, priset sätts innan vi börjar.',
 h1='Mer än Nora.',sub='Utöver våra produkter bygger vi det som får kunderna att hitta dig och det som håller ordning på dem när de väl har hört av sig.',
 items=[('Hemsidor som säljer','Snabba, egna sajter med bokning, formulär och SEO, byggda för att ge förfrågningar och inte bara se bra ut. Du äger din domän och ditt innehåll. Från 14 990 kr exklusive moms.',['gkmk.se, ny sajt för Göteborgs Krav Maga Klubb','Flerspråkig bokningssajt för Cold Experience'],None),
        ('Annonser','Meta och Google, uppsatta och drivna av oss. För upplevelseföretag som säljer utomlands finns Experience Launch till fast pris.',['Annonskampanjer för lokala företag','Experience Launch för utländska marknader'],('el','Läs om Experience Launch')),
        ('Skyland-systemet','Kundregister, kundportal och alla kanaler i en inkorg: WhatsApp, mejl, formulär och Messenger. Som tjänst hos oss eller som egen instans.',['Portal där du ser varje kund och konversation','Kopplas till Nora och Hasse'],None),
        ('Annat vi bygger','När behovet inte passar en färdig produkt bygger vi det: AI-telefonist, automatisk uppföljning, reaktivering av gamla kunder och integrationer mellan dina system.',[],None)],
 ph='Vad det kostar',pp='Fast pris per projekt eller ett månadsabonnemang, beroende på vad du behöver. Hemsidor från 14 990 kr exklusive moms. Du får priset innan vi börjar, inga timmar som rullar.',
 kh='Vad behöver du?',kp='Berätta i formuläret. Nora svarar direkt, och Joakim hör av sig.'),
'en':dict(title='Services: Skyland AI Solutions',desc='Websites that sell, Meta and Google ads and the Skyland system. Fixed price or subscription, priced before we start.',
 h1='More than Nora.',sub='Beyond our products we build what helps customers find you, and what keeps them in order once they get in touch.',
 items=[('Websites that sell','Fast, custom sites with booking, forms and SEO, built to bring in inquiries, not just to look good. You own your domain and your content. From SEK 14,990 excluding VAT.',['gkmk.se, a new site for a Krav Maga club in Gothenburg','Multilingual booking site for Cold Experience'],None),
        ('Ads','Meta and Google, set up and run by us. For experience companies selling abroad there is Experience Launch at a fixed price.',['Ad campaigns for local businesses','Experience Launch for foreign markets'],('el','About Experience Launch')),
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
'sv':dict(title='Case: Skyland AI Solutions',desc='Cold Experience, Göteborgs Krav Maga Klubb och MarinMekaniker. Vad vi byggde och vad det gav.',
 h1='Det vi har byggt.',sub='Riktiga kunder, riktiga system. Siffrorna gäller december 2026.',
 ce=dict(lab='Nora · Upplevelser',h='Cold Experience fick 1 300 förfrågningar. De ringde bara dem som ville boka.',intro='Cold Experience säljer veckolånga vinterupplevelser i Lappland till gäster från hela Europa.',
   before='Förfrågningarna kom snabbare än de hann svara, och på fler språk än de talade. Gäster som skrev på kvällen fick vänta till nästa dag.',
   built=['Nora svarar alla förfrågningar direkt, på WhatsApp, i formulär och via mejl.','Hon svarar på gästens språk och skickar bilder och detaljer om paketen.','Hon frågar om gästen vill prata i telefon och lämnar över de varma med hela konversationen.','En översikt där varje förfrågan och varje överlämning syns.'],
   stats=[('750 000 kr','i bokningar på fyra månader'),('1 300+','förfrågningar besvarade'),('6+','språk, dygnet runt')]),
 gk=dict(lab='Hemsida · Annonser',h='Göteborgs Krav Maga Klubb',p='En ny, snabb sajt på gkmk.se som publicerades i oktober 2026. Vi sköter sajten och kör klubbens annonser.'),
 mm=dict(lab='Skyland-systemet',h='MarinMekaniker',p='Ett komplett system för en marinmekaniker på Göteborgskusten: produktkatalog, orderhantering och ett kundregister som känner igen kunden på mejl eller telefon.'),
 before='Utgångsläget',built='Det vi byggde',res='Resultatet',
 kh='Vill du ha samma resultat?',kp='Berätta om ditt företag. Nora svarar direkt, och Joakim hör av sig.'),
'en':dict(title='Case: Skyland AI Solutions',desc='Cold Experience, a Krav Maga club in Gothenburg and MarinMekaniker. What we built and what it delivered.',
 h1="What we've built.",sub='Real customers, real systems. Figures as of December 2026.',
 ce=dict(lab='Nora · Experiences',h='Cold Experience got 1,300 inquiries. They only called the ones ready to book.',intro='Cold Experience sells week-long winter experiences in Swedish Lapland to guests from all over Europe.',
   before='Inquiries came in faster than they could reply, in more languages than they spoke. Guests who wrote in the evening waited until the next day.',
   built=['Nora answers every inquiry instantly, on WhatsApp, in forms and by email.',"She replies in the guest's language and sends photos and details about the packages.",'She asks if the guest wants a call and hands over the warm ones with the full conversation.','An overview showing every inquiry and every handover.'],
   stats=[('SEK 750,000','in bookings in four months'),('1,300+','inquiries answered'),('6+','languages, around the clock')]),
 gk=dict(lab='Website · Ads',h='Göteborgs Krav Maga Klubb',p="A new, fast site at gkmk.se, launched in October 2026. We run the site and the club's ads."),
 mm=dict(lab='The Skyland system',h='MarinMekaniker',p='A complete system for a marine mechanic on the Gothenburg coast: product catalogue, order management and customer records that recognise the customer by email or phone.'),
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
<div class="wrap two" style="margin-top:64px"><h3 class="rv">{E(c['built'])}</h3><div class="rv">{ticks([E(x) for x in ce['built']])}</div></div></section>
<section class="betong band"><div class="wrap two"><div class="rv"><span class="pill">{E(c['gk']['lab'])}</span><h2>{E(c['gk']['h'])}</h2><p style="font-size:18px">{E(c['gk']['p'])}</p></div>
<div class="rv"><span class="pill">{E(c['mm']['lab'])}</span><h2>{E(c['mm']['h'])}</h2><p style="font-size:18px">{E(c['mm']['p'])}</p></div></div></section>
{contact(l,c['kh'],c['kp'],'case')}
</main>
'''
    write(FILES[l]['case'],s+foot(l))

# ---------- OM ----------
O={
'sv':dict(title='Om Skyland AI Solutions',desc='Skyland drivs av Joakim Landqvist i Göteborg. Lyssna först, bygg sedan.',
 h1='Lyssna först. Bygg sedan.',p1='Jag heter Joakim Landqvist och driver Skyland i Göteborg. Nästan 20 år som osteopat har lärt mig att lyssna innan jag gör något. Jag börjar med hur din vardag ser ut, sedan bygger jag.',
 h2='Så jobbar vi',pts=[('Du äger din data.','Allt om dina kunder är ditt. Vi skriver ett personuppgiftsbiträdesavtal innan något kopplas in.'),('Du betalar för resultat.','Nora kostar inget att starta, och vi säger priset innan vi börjar på allt annat.'),('Allt körs på vår egen plattform.','Skyland Command Center driver Nora, Hasse och kundportalerna, och vi övervakar dem dygnet runt.'),('Vi säger som det är.','Det som fungerar, det som är i test och det som inte passar dig.')],
 h3='Skyland AI Solutions',facts='Grundat 2025 i Göteborg. joakim@skylandai.se',
 kh='Hör av dig.',kp='Berätta om ditt företag. Nora svarar direkt, och Joakim hör av sig.'),
'en':dict(title='About Skyland AI Solutions',desc='Skyland is run by Joakim Landqvist in Gothenburg, Sweden. Listen first, then build.',
 h1='Listen first. Then build.',p1="I'm Joakim Landqvist and I run Skyland in Gothenburg, Sweden. Almost 20 years as an osteopath taught me to listen before I do anything. I start with how your days actually look, then I build.",
 h2='How we work',pts=[('You own your data.','Everything about your customers is yours. We sign a data processing agreement before anything is connected.'),('You pay for results.','Nora costs nothing to start, and for everything else you get the price before we begin.'),('Everything runs on our own platform.','Skyland Command Center runs Nora, Hasse and the customer portals, and we monitor them around the clock.'),('We tell it like it is.',"What works, what is in testing and what doesn't fit you.")],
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
