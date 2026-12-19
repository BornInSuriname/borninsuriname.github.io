from pathlib import Path
from html import escape
BASE='https://fabianvroom.org'
ARCHIVE='https://mifamiribuku.fabianvroom.org'
FAMILY='https://familiekring-productie.fvroom.workers.dev'
SPOT='https://open.spotify.com/artist/5mSbaJEE18XgHTsqCXowx8'
YT='https://www.youtube.com/@iamfabianvroom'
TIK='https://www.tiktok.com/@iamfromu'
GEM='https://www.amsterdam.nl/samenstelling-stadsdeelcommissie-zuidoost/'
CAMP='https://borninsuriname.github.io/Fabian-Vroom-ZuidOost/'
BIJ='https://amsterdam.bij1.org/stadsdeelcommissies'
LINKED='https://www.linkedin.com/in/fabian-vroom/'
routes={'':'Start','over-mij':'Over mij','fromu':'FROMU','mifamiribuku':'Mi Famiri Buku','familiekring':'Familiekring','maatschappij':'Maatschappij & Politiek','contact':'Contact'}
def path(slug):return '/'+(slug+'/' if slug else '')
def link(url,label,cls='action'):return f'<a class="{cls}" href="{escape(url,quote=True)}">{escape(label)}</a>'
def card(title,tag,body,url=None,label=None,icon=None,tone=''):
    ico=f'<span class="icon" aria-hidden="true">{escape(icon)}</span>' if icon else ''
    return f'<article class="card" data-tone="{tone}"><div class="topline"><p class="eyebrow">{escape(tag)}</p>{ico}</div><h3>{escape(title)}</h3><p>{body}</p>{link(url,label) if url else ""}</article>'
def wrap(label,body,slug,title,tag,lead,redirect=None,noindex=False):
    section=f'<div class="sections wrap">{body}</div>'
    nav=''.join(f'<a href="{path(p)}"'+(' aria-current="page"' if p==slug else '')+f'>{escape(n)}</a>' for p,n in routes.items())
    file=f'{slug}/index.html' if slug else 'index.html'
    target=Path(file); target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(f'''<!doctype html>
<html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(label)} | Fabian Vroom</title><meta name="description" content="{escape(lead,quote=True)}">
<link rel="canonical" href="{BASE}{path(slug)}"><meta name="theme-color" content="#243A32">
<meta property="og:type" content="website"><meta property="og:title" content="{escape(label,quote=True)} | Fabian Vroom"><meta property="og:description" content="{escape(lead,quote=True)}"><meta property="og:url" content="{BASE}{path(slug)}">
{'<meta name="robots" content="noindex,follow">' if noindex else ''}
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'; object-src 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="stylesheet" href="/assets/platform.css"><link rel="icon" href="/assets/fv.svg" type="image/svg+xml">
</head><body><a class="skip" href="#inhoud">Direct naar de inhoud</a>
<header><div class="bar wrap"><a class="brand" href="/"><span aria-hidden="true">FV</span> Fabian Vroom</a><nav aria-label="Hoofdnavigatie">{nav}</nav></div></header>
<main id="inhoud" tabindex="-1"><section class="hero"><div class="hero-inner wrap{' sub' if slug else ''}"><div><p class="eyebrow">{escape(tag)}</p><h1>{escape(title)}</h1><p>{escape(lead)}</p></div>{'' if slug else '<img class="mark" src="/assets/roots.svg" alt="" width="320" height="320">'}</div></section>{section}</main>
<footer class="bottom" id="contact"><div class="wrap"><p><strong>Fabian Vroom</strong><br>Suriname · Amsterdam Zuidoost</p><p><a href="/contact/">Contact en samenwerking</a></p></div></footer>
</body></html>
''',encoding='utf-8')
def grid(cards):return '<div class="grid">'+''.join(cards)+'</div>'
opening=grid([
card('FROMU','Music & Creativity','Hiphop, gospel, dancehall, reggae en soul. Muziek over geloof, liefde en identiteit.','/fromu/','Ontdek FROMU','♫',''),
card('Mi Famiri Buku','Wi Rutu, Wi Tori','Een openbaar Surinaams familiearchief met verhalen, historische bronnen en familieverbanden.','/mifamiribuku/','Naar het familiearchief','✦','green'),
card('Familiekring','Verbonden door familie','Een besloten plek waar familieleden de voor hen vrijgegeven stamboom kunnen bekijken.','/familiekring/','Naar Familiekring','◎','sand'),
card('Maatschappij & Politiek','Betrokkenheid & verandering','Mijn werk in Amsterdam Zuidoost, met openbare bijdragen en het campagne­archief.','/maatschappij/','Bekijk mijn maatschappelijke werk','+','')])
wrap('Persoonlijk platform','<section aria-labelledby="werelden"><div class="intro"><p class="eyebrow">Suriname · Amsterdam Zuidoost</p><h2 id="werelden">Vier kanten van mijn verhaal</h2></div>'+opening+'<div class="buttons bridge" id="projecten"><a id="over-mij" class="action" href="/over-mij/">Meer over mij en mijn digitale projecten</a><a id="themas" class="action" href="/maatschappij/">Mijn maatschappelijke thema’s</a></div></section>' , '', 'Fabian Vroom','Mijn roots. Mijn verhaal. Mijn bijdrage.','Muziek, familiegeschiedenis, cultuur en betrokkenheid bij Amsterdam Zuidoost.')
wrap('Over mij','''<div class="about"><div class="reading"><h2>Van Paramaribo naar Zuidoost</h2><p>Ik ben geboren in Paramaribo, Suriname, en woon sinds 2002 in Nederland. Amsterdam Zuidoost is mijn thuis. Ik werk als trambestuurder, maak muziek als FROMU en leg met Mi Famiri Buku onze familiegeschiedenis vast.</p><p>In Zuidoost komen mijn werk en betrokkenheid bij de buurt samen. Mijn bestuurlijke bijdragen en het campagnearchief hebben hier een eigen plek.</p>'''+link('/maatschappij/','Lees over mijn maatschappelijke werk')+'''</div><aside class="card"><p class="eyebrow">Ook op deze site</p><h2>Wat ik maak</h2><p>Naast muziek en familiegeschiedenis bouw en verken ik praktische digitale hulpmiddelen.</p>'''+link('https://borninsuriname.github.io/ai-automation-lab/','Open het Fabian AI Command Center')+'''<br>'''+link('https://github.com/BornInSuriname','Bekijk mijn openbare repositories')+'''</aside></div>''','over-mij','Over mij','Achtergrond & biografie','Geboren in Suriname. Thuis in Amsterdam Zuidoost.')
tracks=[
('Alles In Mij','0Qqn8uSjLWUZCSGk1wewQx','alles-in-mij','41y0aa4XfHk'),
('Bij U Hoef Ik Niet Sterk Te Zijn','44jyHwauKoHs1BiSMYdrrR','bij-u','bMuVjKJ1YMA'),
('Onze Vader, Mijn Herder','2N03JSBRKjVZRCixV4qHFS','onze-vader','caD4884JgqA'),
('Ik Loop Niet Alleen','0kkQbEDLcNCA8iI4bGnTbp','ik-loop','fWUhFLnntqA')]
trackcards=''.join(f'<article class="card"><img class="cover" src="/assets/{art}.webp" width="300" height="300" loading="lazy" alt=""><p class="eyebrow">Release · 2026</p><h3>{escape(name)}</h3><div class="buttons">{link("https://open.spotify.com/track/"+sid,"Luister naar "+name+" op Spotify")}{link("https://www.youtube.com/watch?v="+yid,"Bekijk op YouTube")}</div></article>' for name,sid,art,yid in tracks)
videos=grid([card('Suriname, mijn medicijn','Video','Een muzikale ode aan Suriname.','https://www.youtube.com/watch?v=8AWkbqavQt4','Bekijk Suriname, mijn medicijn'),card('More Than the Blessings','Video','Surinaamse gospel en dancehall.','https://www.youtube.com/watch?v=4Fp0vPYaqWQ','Bekijk More Than the Blessings')])
wrap('FROMU','''<section class="reading"><h2>Music &amp; Creativity</h2><p>FROMU (uitgesproken als FROH-MOE) is het artiestenproject van Fabian Vroom, geboren in Suriname en gevestigd in Amsterdam. De muziek brengt hiphop, gospel, dancehall, reggae en soul samen. In het Nederlands, Engels en Sranantongo vertelt FROMU over geloof, liefde, identiteit en het leven.</p><div class="buttons">'''+link(SPOT,'Spotify','btn')+link(YT,'YouTube','btn')+link(TIK,'TikTok','btn')+'''</div></section><section aria-labelledby="releases"><h2 class="intro" id="releases">Releases</h2><div class="grid">'''+trackcards+'''</div></section><section class="reading" aria-labelledby="video"><h2 class="intro" id="video">Video’s</h2></section>'''+videos,'fromu','FROMU','Artiestenplatform','Muziek over geloof, liefde, identiteit en het leven.')
wrap('Mi Famiri Buku','<div class="reading"><h2>Het openbare familiearchief</h2><p>Doorzoek de openbare stamboom, bekijk de tijdlijn en lees over het genealogisch onderzoek. Het archief en Familiekring zijn afzonderlijke websites.</p>'+link(ARCHIVE,'Open het openbare familiearchief','btn')+'</div>','mifamiribuku','Mi Famiri Buku','Wi Rutu, Wi Tori','Onze wortels, ons verhaal, onze familie.')
wrap('Familiekring','<div class="reading"><h2>Inloggen bij Familiekring</h2><p>Familiekring is besloten. Je ziet alleen de gegevens die voor jouw account zijn vrijgegeven. Gebruik je bestaande inlogmethode op de vertrouwde Familiekring-omgeving.</p>'+link(FAMILY,'Naar de huidige Familiekring-inlog','btn')+'</div>','familiekring','Familiekring','Verbonden door familie','Een besloten plek voor de familie. Inloggen is vereist.',noindex=True)
pol=grid([card('Stadsdeelcommissie Zuidoost','Officiële rol','Lid van de stadsdeelcommissie Amsterdam Zuidoost voor BIJ1. Voor de actuele samenstelling en officiële contactgegevens:','https://www.amsterdam.nl/stadsdelen/zuidoost/bestuur/samenstelling-stadsdeelcommissie/','Bekijk Gemeente Amsterdam'),card('BIJ1 Amsterdam','Partijbron','Voor officiële partijstandpunten en de vertegenwoordiging van BIJ1. Verkiezingsteksten zijn geen actuele toezeggingen. ',BIJ,'Naar BIJ1 Amsterdam',tone='sand'),card('Campagnewebsite 2026','Historisch archief','De oorspronkelijke campagnepagina blijft intact. Speerpunten, steminformatie en bijdragen zijn te lezen in hun oorspronkelijke context.',CAMP,'Open het campagnearchief'),card('Openbare bijdragen en dossiers','Bestuurlijke bron','Raadpleeg gepubliceerde stukken en vergaderingen via het bestuurlijke informatiesysteem van de gemeente.', 'https://amsterdam.raadsinformatie.nl/','Zoek openbare vergaderstukken',tone='green')])
wrap('Maatschappij & Politiek','''<section id="themas"><div class="intro"><h2>Betrokkenheid &amp; verandering</h2><p class="note">Dit is een persoonlijke website, geen partijkanaal. Officiële stukken, partijbronnen en historische campagne-inhoud staan daarom apart.</p></div>'''+pol+'''</section><section class="reading" id="projecten"><h2>Openbare projecten</h2>'''+link('https://borninsuriname.github.io/ai-automation-lab/','Fabian AI Command Center')+'''<br>'''+link('https://github.com/BornInSuriname/Fabian-Zuidoost','Oudere campagnerepository')+'''</section>''','maatschappij','Maatschappij & Politiek','Amsterdam Zuidoost','Mijn maatschappelijke betrokkenheid, bestuurlijk werk en openbare publicaties.')
wrap('Contact','<div class="grid">'+card('Contact en samenwerking','Algemeen','Voor vragen over muziek, cultuur en digitale projecten kun je me benaderen via mijn openbare profiel.',LINKED,'Contact via LinkedIn',tone='green')+card('Vragen over stadsdeelwerk','Maatschappij & Politiek','Voor bestuurlijke vragen gebruik je de officiële contactgegevens zoals vermeld door de gemeente.','https://www.amsterdam.nl/stadsdelen/zuidoost/bestuur/samenstelling-stadsdeelcommissie/','Bekijk de officiële contactgegevens')+'</div>','contact','Contact','Contact en samenwerking','Neem contact met me op via het kanaal dat bij je vraag past.')
Path('robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+BASE+'/sitemap.xml\n')
Path('sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{path(r)}</loc></url>' for r in routes if r!='familiekring')+'</urlset>\n')
