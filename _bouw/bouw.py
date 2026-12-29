"""Bouwt de zes hoofdpagina's, de vragenlijst en stijl.css van rustiggeregeld.nl.
Gebruik: python3 _bouw/bouw.py  (teksten hier aanpassen, niet in de html)."""
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '')
NAV = [('index.html', 'Home'), ('hulp.html', 'Waarmee ik help'), ('prijzen.html', 'Prijzen'),
       ('over.html', 'Over mij'), ('hulpmiddelen.html', 'Gratis hulpmiddelen'), ('contact.html', 'Contact')]

# ---------- beeld (eigen tekeningen, geen externe bestanden) ----------
TAFEL = '''<svg class="tekening" viewBox="0 0 520 400" role="img" aria-label="Tekening van een keukentafel met een opgeruimde map, post en twee koppen koffie">
<ellipse cx="260" cy="205" rx="250" ry="190" fill="#d9ecf8"/>
<rect x="330" y="40" width="130" height="150" rx="10" fill="#fff" stroke="#9cc4df" stroke-width="5"/>
<line x1="395" y1="40" x2="395" y2="190" stroke="#9cc4df" stroke-width="5"/><line x1="330" y1="115" x2="460" y2="115" stroke="#9cc4df" stroke-width="5"/>
<circle cx="428" cy="78" r="17" fill="#bcdcf0"/>
<path d="M92 150c0-34 14-60 34-60s34 26 34 60z" fill="#7fb98f"/><path d="M126 96v54" stroke="#4f8f63" stroke-width="4"/>
<path d="M100 150h52l-7 44h-38z" fill="#e58f5a"/>
<rect x="40" y="250" width="440" height="26" rx="13" fill="#c9966b"/>
<rect x="70" y="276" width="20" height="100" rx="8" fill="#b07f55"/><rect x="430" y="276" width="20" height="100" rx="8" fill="#b07f55"/>
<path d="M170 250l14-78h150l14 78z" fill="#2f6f9f"/><path d="M190 240l10-58h118l10 58z" fill="#fff"/>
<line x1="212" y1="198" x2="306" y2="198" stroke="#9cc4df" stroke-width="5" stroke-linecap="round"/><line x1="209" y1="214" x2="309" y2="214" stroke="#9cc4df" stroke-width="5" stroke-linecap="round"/><line x1="206" y1="230" x2="280" y2="230" stroke="#9cc4df" stroke-width="5" stroke-linecap="round"/>
<circle cx="322" cy="187" r="13" fill="#3f9d6b"/><path d="M315 187l5 5 9-10" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="62" y="216" width="84" height="34" rx="5" fill="#fff" stroke="#9cc4df" stroke-width="4"/><path d="M64 219l40 19 40-19" stroke="#9cc4df" stroke-width="4" fill="none"/>
<rect x="74" y="202" width="84" height="14" rx="4" fill="#bcdcf0"/>
<path d="M372 212h44v24a14 14 0 0 1-14 14h-16a14 14 0 0 1-14-14z" fill="#fff" stroke="#1d4e79" stroke-width="4"/><path d="M416 220h8a9 9 0 0 1 0 18h-8" fill="none" stroke="#1d4e79" stroke-width="4"/>
<path d="M386 200c-5-7 5-9 0-16M402 200c-5-7 5-9 0-16" stroke="#9cc4df" stroke-width="4" fill="none" stroke-linecap="round"/>
<path d="M440 222h34v18a10 10 0 0 1-10 10h-14a10 10 0 0 1-10-10z" fill="#bcdcf0" stroke="#1d4e79" stroke-width="4"/>
</svg>'''

CHECK = '''<svg class="tekening klein-t" viewBox="0 0 360 300" role="img" aria-label="Tekening van een klembord met afgevinkte punten en een potlood">
<ellipse cx="180" cy="155" rx="170" ry="135" fill="#d9ecf8"/>
<rect x="95" y="45" width="150" height="210" rx="14" fill="#2f6f9f"/><rect x="109" y="62" width="122" height="180" rx="8" fill="#fff"/>
<rect x="140" y="34" width="60" height="26" rx="9" fill="#1d4e79"/>
<circle cx="132" cy="100" r="11" fill="#3f9d6b"/><path d="M126 100l4 5 8-9" stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/><line x1="154" y1="100" x2="214" y2="100" stroke="#9cc4df" stroke-width="6" stroke-linecap="round"/>
<circle cx="132" cy="140" r="11" fill="#3f9d6b"/><path d="M126 140l4 5 8-9" stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/><line x1="154" y1="140" x2="206" y2="140" stroke="#9cc4df" stroke-width="6" stroke-linecap="round"/>
<circle cx="132" cy="180" r="11" fill="#3f9d6b"/><path d="M126 180l4 5 8-9" stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/><line x1="154" y1="180" x2="214" y2="180" stroke="#9cc4df" stroke-width="6" stroke-linecap="round"/>
<circle cx="132" cy="218" r="11" fill="#fff" stroke="#9cc4df" stroke-width="3.5"/><line x1="154" y1="218" x2="196" y2="218" stroke="#9cc4df" stroke-width="6" stroke-linecap="round"/>
<g transform="rotate(35 290 170)"><rect x="282" y="95" width="16" height="120" rx="3" fill="#e58f5a"/><path d="M282 215h16l-8 20z" fill="#c9966b"/><rect x="282" y="95" width="16" height="16" rx="3" fill="#1d4e79"/></g>
<path d="M36 212c0-26 10-46 26-46s26 20 26 46z" fill="#7fb98f"/><path d="M40 212h44l-6 38H46z" fill="#e58f5a"/>
</svg>'''

BRIEF = '''<svg class="tekening klein-t" viewBox="0 0 360 300" role="img" aria-label="Tekening van een open envelop met een brief en een telefoon">
<ellipse cx="180" cy="155" rx="170" ry="135" fill="#d9ecf8"/>
<rect x="110" y="60" width="140" height="130" rx="8" fill="#fff" stroke="#9cc4df" stroke-width="4"/>
<line x1="132" y1="92" x2="228" y2="92" stroke="#9cc4df" stroke-width="6" stroke-linecap="round"/><line x1="132" y1="116" x2="228" y2="116" stroke="#9cc4df" stroke-width="6" stroke-linecap="round"/><line x1="132" y1="140" x2="196" y2="140" stroke="#9cc4df" stroke-width="6" stroke-linecap="round"/>
<path d="M70 150l110 70 110-70v100a10 10 0 0 1-10 10H80a10 10 0 0 1-10-10z" fill="#2f6f9f"/>
<path d="M70 250l80-60M290 250l-80-60" stroke="#1d4e79" stroke-width="4"/>
<circle cx="268" cy="78" r="30" fill="#fff" stroke="#1d4e79" stroke-width="4"/><path d="M268 96s-17-10-17-22a9 9 0 0 1 17-4 9 9 0 0 1 17 4c0 12-17 22-17 22z" fill="#3f9d6b"/>
</svg>'''

HUIS = '''<svg class="tekening klein-t" viewBox="0 0 360 300" role="img" aria-label="Tekening van een huis met een slotje">
<ellipse cx="180" cy="160" rx="170" ry="130" fill="#d9ecf8"/>
<path d="M70 150l110-90 110 90z" fill="#2f6f9f"/><rect x="95" y="150" width="170" height="110" fill="#fff" stroke="#9cc4df" stroke-width="4"/>
<rect x="160" y="190" width="42" height="70" rx="4" fill="#c9966b"/><circle cx="193" cy="226" r="4" fill="#1d4e79"/>
<rect x="112" y="172" width="34" height="34" rx="4" fill="#bcdcf0" stroke="#9cc4df" stroke-width="4"/><rect x="216" y="172" width="34" height="34" rx="4" fill="#bcdcf0" stroke="#9cc4df" stroke-width="4"/>
<circle cx="280" cy="92" r="34" fill="#fff" stroke="#1d4e79" stroke-width="4"/><rect x="265" y="90" width="30" height="22" rx="4" fill="#3f9d6b"/><path d="M271 90v-7a9 9 0 0 1 18 0v7" fill="none" stroke="#3f9d6b" stroke-width="4"/>
<path d="M30 232c0-22 9-38 22-38s22 16 22 38z" fill="#7fb98f"/><rect x="48" y="232" width="8" height="28" fill="#b07f55"/>
<path d="M20 260h320" stroke="#9cc4df" stroke-width="4" stroke-linecap="round"/>
</svg>'''

REKEN = '''<svg class="tekening klein-t" viewBox="0 0 360 300" role="img" aria-label="Tekening van een overzichtelijke prijslijst met een rekenmachine">
<ellipse cx="180" cy="155" rx="170" ry="135" fill="#d9ecf8"/>
<rect x="70" y="50" width="150" height="200" rx="10" fill="#fff" stroke="#9cc4df" stroke-width="4"/>
<circle cx="145" cy="92" r="22" fill="#2f6f9f"/><path d="M152 84a10 10 0 1 0 0 16M134 89h13M134 95h13" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>
<line x1="92" y1="140" x2="160" y2="140" stroke="#9cc4df" stroke-width="6" stroke-linecap="round"/><line x1="178" y1="140" x2="198" y2="140" stroke="#1d4e79" stroke-width="6" stroke-linecap="round"/>
<line x1="92" y1="170" x2="150" y2="170" stroke="#9cc4df" stroke-width="6" stroke-linecap="round"/><line x1="178" y1="170" x2="198" y2="170" stroke="#1d4e79" stroke-width="6" stroke-linecap="round"/>
<line x1="92" y1="200" x2="164" y2="200" stroke="#9cc4df" stroke-width="6" stroke-linecap="round"/><line x1="178" y1="200" x2="198" y2="200" stroke="#1d4e79" stroke-width="6" stroke-linecap="round"/>
<rect x="212" y="120" width="90" height="130" rx="10" fill="#2f6f9f"/><rect x="224" y="132" width="66" height="26" rx="4" fill="#fff"/>
<g fill="#bcdcf0"><rect x="224" y="170" width="18" height="16" rx="3"/><rect x="248" y="170" width="18" height="16" rx="3"/><rect x="272" y="170" width="18" height="16" rx="3"/><rect x="224" y="194" width="18" height="16" rx="3"/><rect x="248" y="194" width="18" height="16" rx="3"/><rect x="272" y="194" width="18" height="16" rx="3"/><rect x="224" y="218" width="18" height="16" rx="3"/><rect x="248" y="218" width="18" height="16" rx="3"/></g><rect x="272" y="218" width="18" height="16" rx="3" fill="#3f9d6b"/>
</svg>'''

def icoon(pad):
    return f'<svg class="icoon" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="24" fill="#d9ecf8"/>{pad}</svg>'
I_POST = icoon('<rect x="11" y="15" width="26" height="18" rx="3" fill="#fff" stroke="#1d4e79" stroke-width="2.5"/><path d="M12 17l12 9 12-9" fill="none" stroke="#1d4e79" stroke-width="2.5"/>')
I_GELD = icoon('<circle cx="24" cy="24" r="12" fill="#fff" stroke="#1d4e79" stroke-width="2.5"/><path d="M28 19a6 6 0 1 0 0 10M17 22h8M17 26h8" fill="none" stroke="#1d4e79" stroke-width="2.5" stroke-linecap="round"/>')
I_DIGI = icoon('<rect x="13" y="13" width="22" height="16" rx="2" fill="#fff" stroke="#1d4e79" stroke-width="2.5"/><path d="M9 34h30" stroke="#1d4e79" stroke-width="2.5" stroke-linecap="round"/>')
I_BEL = icoon('<path d="M17 12h5l2 7-4 2a12 12 0 0 0 7 7l2-4 7 2v5c0 2-2 3-4 3-10-1-18-9-19-19 0-2 1-3 4-3z" fill="#fff" stroke="#1d4e79" stroke-width="2.5" stroke-linejoin="round"/>')
I_HART = icoon('<path d="M24 35s-11-7-11-15a6 6 0 0 1 11-3 6 6 0 0 1 11 3c0 8-11 15-11 15z" fill="#fff" stroke="#1d4e79" stroke-width="2.5" stroke-linejoin="round"/>')
I_MAP = icoon('<path d="M11 17a2 2 0 0 1 2-2h8l3 3h11a2 2 0 0 1 2 2v13a2 2 0 0 1-2 2H13a2 2 0 0 1-2-2z" fill="#fff" stroke="#1d4e79" stroke-width="2.5" stroke-linejoin="round"/>')
I_SLOT = icoon('<rect x="14" y="22" width="20" height="14" rx="3" fill="#fff" stroke="#1d4e79" stroke-width="2.5"/><path d="M18 22v-4a6 6 0 0 1 12 0v4" fill="none" stroke="#1d4e79" stroke-width="2.5"/>')
I_HUIS = icoon('<path d="M12 24l12-11 12 11v12H12z" fill="#fff" stroke="#1d4e79" stroke-width="2.5" stroke-linejoin="round"/><rect x="21" y="27" width="6" height="9" fill="#1d4e79"/>')
I_PAPIER = icoon('<path d="M15 11h13l6 6v20H15z" fill="#fff" stroke="#1d4e79" stroke-width="2.5" stroke-linejoin="round"/><path d="M19 22h10M19 27h10M19 32h6" stroke="#1d4e79" stroke-width="2.5" stroke-linecap="round"/>')
I_KLOK = icoon('<circle cx="24" cy="24" r="12" fill="#fff" stroke="#1d4e79" stroke-width="2.5"/><path d="M24 17v8l5 3" fill="none" stroke="#1d4e79" stroke-width="2.5" stroke-linecap="round"/>')

GOLF = '<svg class="golf" viewBox="0 0 1200 60" preserveAspectRatio="none" aria-hidden="true"><path d="M0 30c200 40 400-30 600 0s400 30 600 0v30H0z" fill="currentColor"/></svg>'


LD = '{"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Rustig geregeld", "alternateName": "Harmzorg", "url": "https://rustiggeregeld.nl/", "image": "https://rustiggeregeld.nl/harm.jpg", "email": "info@rustiggeregeld.nl", "description": "Hulp aan huis bij post, administratie, geldzaken en digitale zaken in Zeist en omgeving.", "founder": {"@type": "Person", "name": "Harm Begeman"}, "address": {"@type": "PostalAddress", "addressLocality": "Zeist", "addressRegion": "Utrecht", "addressCountry": "NL"}, "areaServed": ["Zeist", "Bilthoven", "De Bilt", "Driebergen", "Bunnik", "Soest", "Utrechtse Heuvelrug"], "priceRange": "€ 40 - € 225"}'


def page(fn, title, desc, body, extra=''):
    nav = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h == fn else ""}>{t}</a>' for h, t in NAV)
    canon = 'https://rustiggeregeld.nl/' + ('' if fn == 'index.html' else fn[:-5])
    ld = ('<meta name="msvalidate.01" content="4E211EB7C048704A1B581377A7675A27">\n<script type="application/ld+json">' + LD + '</script>\n') if fn == 'index.html' else ''
    html = f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Rustig geregeld</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:locale" content="nl_NL">
<meta property="og:site_name" content="Rustig geregeld">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="https://rustiggeregeld.nl/harm.jpg">
{ld}<link rel="stylesheet" href="stijl.css">
</head>
<body>
<a class="skip" href="#inhoud">Direct naar de inhoud</a>
<header class="top">
  <div class="wrap top-in">
    <a class="logo" href="index.html">Rustig geregeld<span>Hulp bij post, administratie en geldzaken</span></a>
    <button class="groter" type="button" id="groter" aria-pressed="false">Tekst groter</button>
  </div>
  <nav class="wrap menu" aria-label="Hoofdmenu">{nav}</nav>
</header>
<main id="inhoud">
{body}
</main>
<footer>
  <div class="wrap">
    <p><strong>Rustig geregeld</strong> is een dienst van Harmzorg · Harm Begeman · Melis Stokestraat 20, 3702 BM Zeist · KvK 93595050 · Btw-id NL005033805B66</p>
    <p><a href="tel:+31618097959">06 18 09 79 59</a> · <a href="mailto:info@rustiggeregeld.nl">info@rustiggeregeld.nl</a> · <a href="voorwaarden.html">Algemene voorwaarden</a> · <a href="privacy.html">Privacyverklaring</a></p>
  </div>
</footer>
<script>
(function(){{var b=document.getElementById('groter'),k='rg-groot';function zet(a){{document.documentElement.classList.toggle('groot',a);b.setAttribute('aria-pressed',a);b.textContent=a?'Tekst normaal':'Tekst groter';}}
var a=false;try{{a=localStorage.getItem(k)==='1'}}catch(e){{}}zet(a);b.addEventListener('click',function(){{a=!a;zet(a);try{{localStorage.setItem(k,a?'1':'0')}}catch(e){{}}}});}})();
</script>{extra}
</body>
</html>'''
    open(OUT + fn, 'w').write(html)


CTA = f'''<section class="cta"><div class="wrap cta-in">
<div>
<h2>Zullen we kennismaken?</h2>
<p>Het eerste gesprek is gratis en verplicht u tot niets. U krijgt binnen twee werkdagen antwoord.</p>
</div>
<p><a class="knop" href="kennismaking.html">Vraag een gratis kennismaking aan</a></p>
</div></section>'''

# ---------- Home ----------
page('index.html', 'Hulp bij post, administratie en geldzaken, bij u thuis', 'Rustige hulp aan huis in Zeist en omgeving bij post, administratie, geldzaken en digitale zaken. U houdt zelf de regie.', f'''
<section class="hero"><div class="wrap hero-in">
<div>
<p class="label">Zeist en omgeving · bij u thuis</p>
<h1>Rust in uw post, administratie en geldzaken</h1>
<p class="groot-tekst">Ik kom bij u thuis en neem de tijd voor u. We zetten een kop koffie, pakken de stapel erbij en regelen het samen in uw tempo. U houdt zelf de regie.</p>
<p><a class="knop" href="kennismaking.html">Vraag een gratis kennismaking aan</a></p>
<p class="klein">Overdag en 's avonds · antwoord binnen twee werkdagen</p>
</div>
{TAFEL}
</div></section>

<section class="wit"><div class="wrap">
<h2 class="midden">Voor wie zoekt u hulp?</h2>
<div class="keuze">
  <a class="tegel" href="hulp.html#uzelf">{I_HUIS}<strong>Voor mijzelf</strong><span>Ik wil weer overzicht in mijn post, papieren of geldzaken.</span></a>
  <a class="tegel" href="hulp.html#ouder">{I_HART}<strong>Voor mijn vader of moeder</strong><span>Ik wil dat er iemand rustig meekijkt, ook als ik er zelf niet bij kan zijn.</span></a>
  <a class="tegel" href="hulp.html#mantelzorg">{I_PAPIER}<strong>Ik ben mantelzorger</strong><span>Ik loop vast in aanvragen en loketten en kan wel wat hulp gebruiken.</span></a>
</div>
</div></section>

<section class="blauw">{GOLF}<div class="wrap">
<h2 class="midden">Waarmee ik u help</h2>
<div class="vier">
  <div class="kaart">{I_POST}<h3>Post en administratie</h3><p>Samen brieven lezen en begrijpen. Alles krijgt een vaste plek, zodat u het daarna zelf kunt bijhouden.</p></div>
  <div class="kaart">{I_GELD}<h3>Geldzaken</h3><p>Een helder overzicht van wat er binnenkomt en uitgaat. We kijken ook of u toeslagen of regelingen misloopt.</p></div>
  <div class="kaart">{I_DIGI}<h3>Digitale zaken</h3><p>DigiD, online formulieren en veilig internetbankieren. U logt zelf in en ik leg het rustig uit.</p></div>
  <div class="kaart">{I_BEL}<h3>Regelwerk</h3><p>Samen een instantie bellen, een aanvraag voorbereiden of afspraken bijhouden.</p></div>
</div>
<p class="midden"><a class="link" href="hulp.html">Bekijk alles waarmee ik help</a></p>
</div></section>

<section class="wit"><div class="wrap">
<h2 class="midden">Zo werkt het</h2>
<ol class="stappen rij">
  <li><h3>Gratis kennismaking</h3><p>U beantwoordt een paar korte vragen. Daarna bel of mail ik u en zeg ik eerlijk of ik u kan helpen.</p></li>
  <li><h3>Heldere afspraak</h3><p>U krijgt vooraf op papier wat we gaan doen, hoe lang het duurt en wat het kost.</p></li>
  <li><h3>Bezoek bij u thuis</h3><p>We beginnen met wat haast heeft en regelen het samen, stap voor stap.</p></li>
  <li><h3>U houdt overzicht</h3><p>U krijgt op papier wat er geregeld is. Een week later bel ik u om te horen hoe het gaat.</p></li>
</ol>
<p class="midden">De meeste mensen beginnen met een bezoek van 2 uur voor € 150. <a class="link" href="prijzen.html">Bekijk de prijzen</a></p>
</div></section>

<section class="blauw">{GOLF}<div class="wrap duo midden-v">
{HUIS}
<div>
<h2>Veilig en vertrouwd</h2>
<p>U laat iemand binnen bij uw post en uw geldzaken. Dan wilt u zeker weten dat het goed zit. Daarom raak ik uw geld, uw bankpas en uw wachtwoorden nooit aan. Een familielid is altijd welkom bij het eerste bezoek.</p>
<p>U weet vooraf wat het kost. Ik heb een Verklaring Omtrent het Gedrag en ben aangesloten bij een onafhankelijke klachtenregeling.</p>
<p class="met-foto"><img src="harm.jpg" alt="" width="72" height="72"><a class="link" href="over.html">Maak kennis met Harm</a></p>
</div>
</div>
<div class="wrap"><blockquote>“Als er maandag geen antwoord is, bel ik zelf de verhuurder. De brief zit voorin de blauwe map en de afspraak staat in mijn agenda.”<cite>Zo kan het er na een bezoek uitzien</cite></blockquote></div>
</section>
{CTA}''')

# ---------- Waarmee ik help ----------
page('hulp.html', 'Waarmee ik help', 'Hulp bij post, administratie, budgetteren, toeslagen, digitale zaken, pgb en regelwerk voor mantelzorgers.', f'''
<section class="kop"><div class="wrap kop-in">
<div>
<h1>Waarmee ik help</h1>
<p class="groot-tekst">Ik help bij alles wat met papieren, geld en instanties te maken heeft. Dat kan iets kleins of iets groots zijn, één keer of vaker. We doen het samen, zodat u het daarna zelf weer kunt.</p>
</div>
{CHECK}
</div></section>

<section class="wit" id="uzelf"><div class="wrap">
<h2>Voor uzelf</h2>
<div class="blokken">
  <div class="kaart">{I_POST}<h3>Administratie op orde</h3><p>We zoeken uw post en brieven uit en maken een overzichtelijk systeem. Met een vast moment in de week blijft u daarna bij.</p></div>
  <div class="kaart">{I_GELD}<h3>Budgetteren</h3><p>Samen maken we een begroting. U ziet uw vaste lasten en krijgt een betaalritme en potjes die bij u passen.</p></div>
  <div class="kaart">{I_PAPIER}<h3>Toeslagen en regelingen</h3><p>We lopen na of u geld misloopt, zoals zorgtoeslag, huurtoeslag of kwijtschelding. U vraagt zelf aan en ik help u erbij.</p></div>
  <div class="kaart">{I_KLOK}<h3>Achterstanden</h3><p>We brengen achterstanden rustig in beeld en bereiden een betalingsregeling voor. Die vraagt u zelf aan.</p></div>
  <div class="kaart">{I_DIGI}<h3>Digitaal en veilig</h3><p>Hulp bij DigiD, online formulieren, Mijn Belastingdienst en veilig internetbankieren. U leert ook hoe u oplichting herkent.</p></div>
  <div class="kaart">{I_BEL}<h3>Afspraken en weekstructuur</h3><p>We bellen samen met instanties, houden afspraken bij en maken een planning die u zelf kunt volhouden.</p></div>
  <div class="kaart">{I_MAP}<h3>Mijn belangrijke papieren</h3><p>We maken één map met uw polissen, contracten, vaste lasten en contactpersonen. Zo weet ook uw familie waar alles ligt.</p></div>
  <div class="kaart">{I_SLOT}<h3>Pgb-administratie</h3><p>Hulp bij zorgovereenkomsten, declaraties en brieven van de SVB of het zorgkantoor. U blijft zelf budgethouder.</p></div>
</div>
</div></section>

<section class="blauw" id="ouder">{GOLF}<div class="wrap duo">
<div>
<h2>Voor uw vader of moeder</h2>
<p>Veel kinderen regelen dit voor een ouder. Misschien woont u verder weg of heeft u het druk en wilt u dat er iemand rustig meekijkt.</p>
<p>U kunt de kennismaking aanvragen en de factuur betalen. Bij het eerste bezoek bent u van harte welkom, ook via beeldbellen. Uw vader of moeder beslist zelf of het bezoek doorgaat en wat ik met u deel. Als uw ouder dat wil, krijgt u na elk bezoek een korte update.</p>
</div>
<div class="kaart zacht">{I_HART}<h3>Twijfelt u of het nodig is?</h3><p>Doe samen de gratis check "Mis ik regelingen of toeslagen?". Het zijn tien vragen en het kost drie minuten.</p><p><a class="link" href="checklist.html">Open de checklist</a></p></div>
</div></section>

<section class="wit" id="mantelzorg"><div class="wrap duo">
<div>
<h2>Voor mantelzorgers</h2>
<p>Zorgt u voor een naaste? Dan komt er veel papierwerk bij. Ik regel dat met u, zodat u tijd overhoudt om te zorgen.</p>
<p>Ik help u bij het voorbereiden van een Wmo-melding en het keukentafelgesprek. Als u dat wilt, ga ik mee. U kunt ook op mij rekenen bij een aanvraag voor langdurige zorg, een budgetplan voor een pgb of een overzicht van wie in de familie wat doet.</p>
<p class="tip">Werkt u naast uw mantelzorg? Vraag uw werkgever of hij deze hulp vergoedt.</p>
</div>
<div>
<h2>Na een ingrijpende gebeurtenis</h2>
<p>Na het overlijden van een partner, een scheiding, een verhuizing of een ziekenhuisopname komt er veel tegelijk op u af. We maken samen een lijst en werken die stap voor stap af.</p>
</div>
</div></section>

<section class="wit"><div class="wrap">
<h2>Lees verder over uw situatie</h2>
<div class="keuze twee">
  <a class="tegel" href="hulp-voor-uw-ouder.html">{I_HART}<strong>Hulp voor uw vader of moeder</strong></a>
  <a class="tegel" href="na-een-overlijden.html">{I_PAPIER}<strong>Papierwerk na een overlijden</strong></a>
  <a class="tegel" href="mantelzorgers.html">{I_KLOK}<strong>Hulp voor mantelzorgers</strong></a>
  <a class="tegel" href="digitale-hulp.html">{I_SLOT}<strong>Hulp met DigiD en digitale zaken</strong></a>
</div>
</div></section>

<section class="blauw">{GOLF}<div class="wrap smal">
<h2>Wat ik niet doe</h2>
<p>Ik beheer geen geld en regel geen schulden met schuldeisers. Dat doen een bewindvoerder en de gemeente. Ik help u wel graag de weg daarheen te vinden. Ik log nooit in met uw DigiD, pincode of wachtwoord. Ook geef ik geen advies over leningen, verzekeringen of beleggingen.</p>
</div></section>
{CTA}''')

# ---------- Vier pagina's per situatie (teksten akkoord Harm 29-12-2026, marketingplan) ----------
def situatie(fn, title, desc, h1, intro, blokken):
    body = f'<section class="kop"><div class="wrap smal">\n<h1>{h1}</h1>\n<p class="groot-tekst">{intro}</p>\n</div></section>\n<section class="wit"><div class="wrap smal">\n'
    body += ''.join(f'<h2>{k}</h2>\n{t}\n' for k, t in blokken)
    body += '<p><a class="knop" href="kennismaking.html">Vraag een gratis kennismaking aan</a></p>\n</div></section>'
    page(fn, title, desc, body)


situatie('hulp-voor-uw-ouder.html', 'Hulp bij de administratie van uw ouder in Zeist',
    'Raakt uw vader of moeder het overzicht kwijt? Ik kom bij uw ouder thuis en we pakken post en administratie samen aan.',
    'Uw vader of moeder raakt het overzicht kwijt. Ik kijk rustig mee.',
    'De post blijft liggen, een rekening is dubbel betaald of het lukt niet meer op de computer. U wilt helpen, maar u woont verder weg of heeft het druk. Ik kom bij uw ouder thuis en we pakken het samen aan, in het tempo van uw vader of moeder.',
    [('Zo werkt het', '<p>U vraagt de kennismaking aan en we bellen een kwartier. Daarna spreken we af wat ik ga doen en wat het kost. Bij het eerste bezoek bent u van harte welkom, ook via beeldbellen. Als uw ouder dat goed vindt, krijgt u na elk bezoek een korte update.</p>'),
     ('Uw ouder beslist', '<p>Uw vader of moeder bepaalt of het bezoek doorgaat en wat ik met u deel. Ik raak geld, bankpas en wachtwoorden nooit aan.</p>'),
     ('Waar beginnen we?', '<p>Vaak is “Alles op een rij” een goed begin. In 3 uur maken we een overzicht van inkomsten en vaste lasten en kijken we of er toeslagen worden gemist. Dat kost € 225. Is er één duidelijke vraag, dan is een bezoek van 2 uur voor € 150 meestal genoeg.</p>')])

situatie('na-een-overlijden.html', 'Hulp bij papierwerk na een overlijden, regio Zeist',
    'Na een overlijden komt er veel post. Ik kom bij u thuis, we maken samen één lijst en werken die stap voor stap af.',
    'Na een overlijden komt er veel post. U hoeft het niet alleen te doen.',
    'Er moeten dingen worden opgezegd, veranderd en doorgegeven, terwijl uw hoofd er niet naar staat. Ik kom bij u thuis. We maken samen één lijst en werken die stap voor stap af.',
    [('Waar we samen naar kijken', '<ul>\n<li>verzekeringen, abonnementen en lidmaatschappen</li>\n<li>energie, water, internet en telefoon</li>\n<li>brieven over pensioen, AOW en toeslagen</li>\n<li>rekeningen die nog binnenkomen</li>\n<li>een nieuw overzicht van uw eigen inkomsten en vaste lasten</li>\n</ul>'),
     ('Wat ik niet doe', '<p>De erfenis en de aangifte regelt u met een notaris of belastingadviseur. Ik zorg dat de papieren die zij nodig hebben bij elkaar liggen.</p>'),
     ('Wat kost het?', '<p>Een goed begin is een bezoek van 3 uur voor € 225. U bepaalt daarna zelf of ik nog een keer kom.</p>')])

situatie('mantelzorgers.html', 'Hulp bij regelwerk voor mantelzorgers in Zeist',
    'U zorgt al genoeg. Ik help u met formulieren, aanvragen en het voorbereiden van gesprekken.',
    'U zorgt al genoeg. Ik help u met het papierwerk.',
    'Wie voor een ander zorgt, krijgt er formulieren, gesprekken en telefoontjes bij. Ik help u om dat op een rij te zetten, zodat u tijd overhoudt om te zorgen.',
    [('Waarmee ik help', '<p>We bereiden samen een Wmo-melding en het keukentafelgesprek voor. Als u dat wilt, ga ik mee. Ik help ook bij een aanvraag voor langdurige zorg, een budgetplan voor een pgb of een overzicht van wie in de familie wat doet.</p>'),
     ('Kijk ook naar gratis hulp', '<p>Het Steunpunt Mantelzorg Zeist denkt met u mee: 030 692 53 19. Werkt u naast uw mantelzorg, vraag dan uw werkgever of hij mijn hulp vergoedt.</p>'),
     ('Wat kost het?', '<p>Een bezoek van 2 uur kost € 150. De kennismaking is gratis.</p>')])

situatie('digitale-hulp.html', 'Hulp aan huis met DigiD en online formulieren in Zeist',
    'Alles moet online. Ik kom bij u thuis en we doen het samen op uw eigen computer, tablet of telefoon.',
    'Alles moet online. Ik leg het rustig uit, bij u aan tafel.',
    'DigiD aanvragen, een formulier invullen of veilig bankieren: het gaat vaak net te snel. Ik kom bij u thuis en we doen het samen op uw eigen computer, tablet of telefoon. U logt zelf in en ik kijk mee.',
    [('Is dit bericht echt?', '<p>We oefenen hoe u een nepbericht herkent en wat u doet als u twijfelt. U krijgt de stappen op papier.</p>'),
     ('Kijk ook naar gratis hulp', '<p>Heeft u één korte vraag? Bij de Bibliotheek Zeist, Markt 1, is een gratis digitaal spreekuur zonder afspraak. Wilt u liever thuis hulp met meer tijd, dan kom ik graag.</p>'),
     ('Wat kost het?', '<p>Een bezoek van 2 uur kost € 150. De kennismaking is gratis.</p>')])

# ---------- Prijzen ----------
page('prijzen.html', 'Prijzen', 'Vaste prijzen voor hulp aan huis: één zaak regelen € 150, alles op een rij € 225. Vooraf duidelijk wat u krijgt.', f'''
<section class="kop"><div class="wrap kop-in">
<div>
<h1>Prijzen</h1>
<p class="groot-tekst">Ik werk met vaste prijzen, die u vooraf op papier krijgt. U zit nergens aan vast en bepaalt zelf of er een vervolg komt.</p>
</div>
{REKEN}
</div></section>

<section class="wit"><div class="wrap">
<div class="prijzen">
  <div class="prijs"><h2>Kennismaking</h2><p class="bedrag">Gratis <span>15 minuten bellen</span></p><p>We bespreken waar u tegenaan loopt en of mijn hulp bij u past.</p></div>
  <div class="prijs"><h2>Brief-check</h2><p class="bedrag">€ 40 <span>op afstand</span></p><p>U mailt een foto van één brief. Ik bel u binnen twee werkdagen een half uur en leg uit wat er staat, wat u moet doen en vóór welke datum.</p></div>
</div>
<h2 class="tussen">Hulp bij u thuis</h2>
<div class="prijzen">
  <div class="prijs"><h2>Eén zaak regelen</h2><p class="bedrag">€ 150 <span>2 uur</span></p><p>We gaan twee uur samen aan de slag met wat u het belangrijkst vindt. Meestal is die zaak dan afgerond. U krijgt een afsprakenblad en een week later bel ik u.</p></div>
  <div class="prijs uit"><p class="strik">Goed begin</p><h2>Alles op een rij</h2><p class="bedrag">€ 225 <span>3 uur</span></p><p>Voor als er meer uit te zoeken is. U krijgt een overzicht van uw inkomsten en vaste lasten. Ook kijken we of u toeslagen of regelingen misloopt.</p></div>
  <div class="prijs"><h2>Vaste hulp</h2><p class="bedrag">€ 150 <span>per bezoek van 2 uur</span></p><p>Ik kom op een vast moment, bijvoorbeeld elke twee weken of elke maand. Zo blijft uw administratie bij.</p></div>
</div>
<p class="klein prijsnoot">U betaalt geen btw bovenop deze prijzen. Heeft u een andere vraag, bijvoorbeeld over pgb-administratie? Dan maken we in overleg een afspraak op maat.</p>
</div></section>

<section class="blauw">{GOLF}<div class="wrap smal-blok">
<div class="kaart wit-kaart">
<h2>Goed om te weten</h2>
<p><strong>Wat zit erin.</strong> In de prijs van een bezoek zitten de afgesproken tijd bij u thuis, een kwartier voorbereiding en het afsprakenblad. Na een los bezoek bel ik u één keer na. Reizen in Zeist en tot ongeveer 5 kilometer daarbuiten is inbegrepen.</p>
<p><strong>Verder weg.</strong> Woont u 5 tot 15 kilometer van Zeist, dan betaalt u € 15 reiskosten per bezoek. Tussen 15 en 25 kilometer is dat € 30. Verder weg kom ik alleen in overleg.</p>
<p><strong>Meer tijd nodig.</strong> Dan overleggen we eerst. Extra tijd kost € 37,50 per half uur. Dat geldt ook voor werk dat ik op uw verzoek tussen de bezoeken door doe.</p>
<p><strong>Betalen.</strong> U betaalt aan het eind van het bezoek met een betaalverzoek. Lukt dat niet, dan maakt u het bedrag binnen 7 dagen over. Een aanbetaling van € 50 vraag ik alleen als u verder dan 15 kilometer van Zeist woont, of als een eerdere afspraak zonder bericht niet doorging.</p>
<p><strong>Herinnering.</strong> De dag voor het bezoek krijgt u een bericht ter herinnering.</p>
<p><strong>Afzeggen.</strong> Dat kan kosteloos tot 24 uur vooraf. Daarna betaalt u het afgesproken bezoek, behalve bij een ziekenhuisopname of overlijden in uw naaste omgeving.</p>
<p><a class="link" href="voorwaarden.html">Lees de algemene voorwaarden</a></p>
</div>
</div></section>

<section class="wit"><div class="wrap drie">
<div><h2>Een pgb?</h2><p>Wilt u mijn begeleiding uit een persoonsgebonden budget voor langdurige zorg betalen? Neem dan contact op. We beginnen pas als de hulp binnen uw budget past en de zorgovereenkomst is goedgekeurd.</p></div>
<div><h2>Te duur voor u?</h2><p>Dan wijs ik u graag de weg naar gratis hulp, zoals Sociaal Raadslieden of het Sociaal Team van uw gemeente.</p><p><a class="link" href="hulpmiddelen.html#gratis">Bekijk de gratis hulp</a></p></div>
</div></section>
{CTA}''')

# ---------- Over mij ----------
page('over.html', 'Over mij', 'Harm Begeman uit Zeist: ambulant begeleider en budgetcoach. Rustig, hartelijk en zonder oordeel.', f'''
<section class="kop"><div class="wrap over">
<img class="foto" src="harm.jpg" alt="Harm Begeman" width="720" height="720">
<div>
<p class="label">Even voorstellen</p>
<h1>Ik ben Harm</h1>
<p class="groot-tekst">Harm Begeman, geboren in 1980 in Utrecht. Ik woon in Zeist en help mensen in Zeist en omgeving.</p>
<p>Mensen noemen mij rustig en hartelijk. Ik neem de tijd, luister eerst en werk in uw tempo. Ik werk graag volgens een plan, zodat u weet waar u aan toe bent. Loopt het anders, dan pas ik me aan. Wat ik hoor en zie, blijft tussen ons.</p>
</div>
</div></section>

<section class="wit"><div class="wrap duo">
<div>
<h2>Waarom ik dit doe</h2>
<p>In mijn werk kom ik dagelijks bij mensen thuis. Ik zie hoeveel onrust een stapel post, een onduidelijke rekening of een lastige website kan geven. Ik zie ook hoe opgelucht mensen zijn als het weer geregeld is. Daarom ben ik <em>Rustig geregeld</em> gestart.</p>
<p>Bijna iedereen loopt weleens vast in brieven, formulieren en regels. Ik oordeel niet. Ik zeg eerlijk wat ik wel en niet voor u kan doen en ik kom mijn afspraken na.</p>
</div>
<div>
<h2>Mijn achtergrond</h2>
<p>Op latere leeftijd heb ik bewust voor dit werk gekozen. In 2017 volgde ik de opleiding tot budgetcoach bij LearnCare Academy, volgens de norm NEN 8048. In 2022 ben ik in de zorg gaan werken als verzorgende. Sinds 2026 werk ik als ambulant begeleider. Daarnaast volg ik de opleiding tot persoonlijk begeleider.</p>
</div>
</div></section>

<section class="blauw">{GOLF}<div class="wrap">
<h2 class="midden">Mijn vaste afspraken met u</h2>
<div class="vier">
  <div class="kaart">{I_SLOT}<h3>Uw geld blijft van u</h3><p>Ik raak uw geld, bankpas en wachtwoorden niet aan. U logt zelf in en betaalt zelf.</p></div>
  <div class="kaart">{I_HART}<h3>Familie is welkom</h3><p>Bij de kennismaking en het eerste bezoek mag er altijd iemand bij zijn die u vertrouwt.</p></div>
  <div class="kaart">{I_PAPIER}<h3>Alles blijft bij u</h3><p>Ik neem geen post mee en maak geen foto's van uw brieven. U weet vooraf wat het kost.</p></div>
  <div class="kaart">{I_KLOK}<h3>Tijd voor u</h3><p>Ik werk met maximaal zes vaste klanten tegelijk. Past gratis hulp beter, dan zeg ik dat eerlijk.</p></div>
</div>
</div></section>

<section class="wit"><div class="wrap smal">
<h2>Goed om te weten</h2>
<p>Ik heb een Verklaring Omtrent het Gedrag voor zorg en welzijn. Die mag u inzien. Ik ben aangesloten bij een onafhankelijke klachtenregeling en geschilleninstantie. Ook ben ik verzekerd voor beroepsaansprakelijkheid. <em>Rustig geregeld</em> is een dienst van Harmzorg, ingeschreven bij de Kamer van Koophandel onder nummer 93595050.</p>
<p>Ik werk in Zeist, De Bilt, Bunnik, Driebergen-Rijsenburg, Soest en Utrecht-Oost, overdag en 's avonds.</p>
</div></section>
{CTA}''')

# ---------- Gratis hulpmiddelen ----------
page('hulpmiddelen.html', 'Gratis hulpmiddelen', 'Gratis checklist, uitleg bij lastige brieven, een begroting en een jaarkalender. Plus gratis hulp in Zeist.', f'''
<section class="kop"><div class="wrap kop-in">
<div>
<h1>Gratis hulpmiddelen</h1>
<p class="groot-tekst">Hiermee kunt u vandaag al zelf aan de slag. U mag alles printen en doorgeven.</p>
</div>
{CHECK}
</div></section>
<section class="wit"><div class="wrap">
<div class="keuze twee">
  <a class="tegel" href="checklist.html">{I_PAPIER}<strong>Mis ik regelingen of toeslagen?</strong><span>Tien vragen in drie minuten, voor uzelf of voor uw vader of moeder.</span></a>
  <a class="tegel" href="brieven.html">{I_POST}<strong>Uitleg bij lastige brieven</strong><span>Over een aanmaning, het terugbetalen van toeslag en een brief van het CAK.</span></a>
  <a class="tegel" href="mijn-begroting.pdf">{I_GELD}<strong>Mijn begroting per maand</strong><span>Een invulblad om te printen en met pen in te vullen.</span></a>
  <a class="tegel" href="kalender.html">{I_KLOK}<strong>Wat komt er wanneer?</strong><span>Een jaarkalender met één tip per maand.</span></a>
</div>
</div></section>
<section class="blauw" id="gratis">{GOLF}<div class="wrap">
<h2>Liever eerst gratis hulp?</h2>
<p class="smal-tekst">Niet iedereen heeft betaalde hulp nodig. Gaat het om één formulier of is uw budget krap? Dan kunt u in Zeist hier terecht. Woont u ergens anders, dan heeft uw gemeente vergelijkbare loketten.</p>
<div class="vier">
  <div class="kaart"><h3>Eén brief of regeling</h3><p>Sociaal Raadslieden Zeist geeft gratis advies.</p></div>
  <div class="kaart"><h3>U loopt steeds vast</h3><p>Sociaal Team Zeist, 030 69 87 222, op werkdagen van 9.00 tot 17.00 uur.</p></div>
  <div class="kaart"><h3>Iemand die met u meegaat</h3><p>MEE Dichtbij, 030 264 22 55.</p></div>
  <div class="kaart"><h3>Hulp met de computer</h3><p>Het Informatiepunt Digitale Overheid in de bibliotheek.</p></div>
</div>
</div></section>
{CTA}''')

# ---------- Contact ----------
page('contact.html', 'Contact', 'Vraag een gratis kennismaking aan bij Rustig geregeld. Antwoord binnen twee werkdagen.', f'''
<section class="kop"><div class="wrap kop-in">
<div>
<h1>Kennismaken</h1>
<p class="groot-tekst">Het eerste gesprek is gratis en verplicht u tot niets. Ik hoor graag wat er speelt.</p>
</div>
{BRIEF}
</div></section>
<section class="wit"><div class="wrap duo">
<div class="kaart zacht">
<h2>Beantwoord een paar vragen</h2>
<p>Dat kost u ongeveer vijf minuten. Zo weet ik vooraf wat er speelt en of ik de juiste hulp voor u ben.</p>
<p><a class="knop" href="kennismaking.html">Naar de vragen</a></p>
</div>
<div>
<h2>Of stuur een mail</h2>
<p><a class="groot-link" href="mailto:info@rustiggeregeld.nl?subject=Kennismaking">info@rustiggeregeld.nl</a></p>
<p>U krijgt binnen twee werkdagen antwoord. Wilt u liever bellen? Dat kan op <a href="tel:+31618097959">06 18 09 79 59</a>. Neem ik niet op, spreek dan gerust een bericht in. Ik bel u terug. Neemt u contact op namens uw vader of moeder? Ook dan hoor ik graag van u.</p>
<p class="klein">Stuur bij het eerste contact geen brieven, foto's van documenten, wachtwoorden of medische gegevens mee.</p>
</div>
</div></section>
''')

# ---------- Vragenlijst ----------
page('kennismaking.html','Gratis kennismaking aanvragen','Beantwoord een paar korte vragen voor een gratis kennismaking met Rustig geregeld.','''
<section class="kop"><div class="wrap smal">
<h1>Gratis kennismaking aanvragen</h1>
<p class="groot-tekst">Beantwoord vijf korte vragen. Dan weet ik wat er speelt en kan ik me goed voorbereiden voordat ik u bel.</p>
<p class="klein">Vul geen burgerservicenummer, wachtwoorden, rekeningnummers of medische gegevens in. Weet u een antwoord niet? Sla de vraag dan gerust over.</p>
<form id="intake" class="formulier" novalidate>
<fieldset><legend>1. Voor wie zoekt u hulp?</legend>
<label><input type="radio" name="voorwie" value="Voor mijzelf"> Voor mijzelf</label>
<label><input type="radio" name="voorwie" value="Voor mijn vader of moeder"> Voor mijn vader of moeder</label>
<label><input type="radio" name="voorwie" value="Voor iemand anders"> Voor iemand anders</label>
<label class="los">Vraagt u het voor een ander? Weet die persoon ervan en vindt hij of zij het goed?
<select name="toestemming"><option value="">Maak een keuze</option><option>Ja</option><option>Nog niet</option><option>Niet van toepassing</option></select></label>
</fieldset>
<fieldset><legend>2. Waar gaat het om?</legend>
<p class="klein">U mag meer vakjes aankruisen.</p>
<label><input type="checkbox" name="hulp" value="Een brief of rekening die ik niet begrijp"> Een brief of rekening die ik niet begrijp</label>
<label><input type="checkbox" name="hulp" value="Ik wil een Brief-check van 40 euro"> Ik wil een Brief-check op afstand (€ 40)</label>
<label><input type="checkbox" name="hulp" value="Mijn post en administratie op orde brengen"> Mijn post en administratie op orde brengen</label>
<label><input type="checkbox" name="hulp" value="Overzicht in mijn geldzaken"> Overzicht in mijn geldzaken</label>
<label><input type="checkbox" name="hulp" value="Toeslagen en regelingen"> Toeslagen en regelingen</label>
<label><input type="checkbox" name="hulp" value="Een betalingsachterstand"> Een betalingsachterstand</label>
<label><input type="checkbox" name="hulp" value="DigiD, internetbankieren of online formulieren"> DigiD, internetbankieren of online formulieren</label>
<label><input type="checkbox" name="hulp" value="Een aanvraag bij de gemeente of voor zorg"> Een aanvraag bij de gemeente of voor zorg</label>
<label><input type="checkbox" name="hulp" value="Regelwerk na een overlijden, scheiding of verhuizing"> Regelwerk na een overlijden, scheiding of verhuizing</label>
<label><input type="checkbox" name="hulp" value="Iets anders"> Iets anders</label>
</fieldset>
<fieldset><legend>3. Met welke instantie heeft het te maken?</legend>
<p class="klein">Kruis aan wat van toepassing is. Zo kan ik alvast uitzoeken wat er mogelijk is.</p>
<label><input type="checkbox" name="instantie" value="Belastingdienst of Toeslagen"> Belastingdienst of Toeslagen</label>
<label><input type="checkbox" name="instantie" value="Gemeente"> Gemeente</label>
<label><input type="checkbox" name="instantie" value="CAK"> CAK</label>
<label><input type="checkbox" name="instantie" value="SVB of pensioenfonds"> SVB of pensioenfonds</label>
<label><input type="checkbox" name="instantie" value="Zorgverzekeraar"> Zorgverzekeraar</label>
<label><input type="checkbox" name="instantie" value="Energie, water of internet"> Energie, water of internet</label>
<label><input type="checkbox" name="instantie" value="Incassobureau of deurwaarder"> Incassobureau of deurwaarder</label>
<label><input type="checkbox" name="instantie" value="Bank"> Bank</label>
<label><input type="checkbox" name="instantie" value="Woningcorporatie of verhuurder"> Woningcorporatie of verhuurder</label>
<label><input type="checkbox" name="instantie" value="Geen of weet ik niet"> Geen, of dat weet ik niet</label>
</fieldset>
<fieldset><legend>4. Wat is nu het dringendst?</legend>
<label class="los">Vertel het in een paar zinnen.
<textarea name="dringend" rows="5"></textarea></label>
<label class="los">Staat er een datum op een brief of rekening? Zo ja, welke?
<input type="text" name="datum"></label>
</fieldset>
<fieldset><legend>5. Uw gegevens</legend>
<label class="los">Uw naam <input type="text" name="naam" autocomplete="name" required></label>
<label class="los">Woonplaats van degene die hulp krijgt <input type="text" name="woonplaats"></label>
<label class="los">Telefoonnummer <input type="tel" name="telefoon" autocomplete="tel"></label>
<label class="los">E-mailadres <input type="email" name="email" autocomplete="email"></label>
<label class="los">Wanneer mag ik u bellen? <input type="text" name="belmoment"></label>
<label class="los vangnet" aria-hidden="true">Laat dit veld leeg <input type="text" name="website" tabindex="-1" autocomplete="off"></label>
</fieldset>
<p id="fout" class="melding" role="alert" hidden></p>
<p><button class="knop" type="submit" id="verstuur">Verstuur mijn aanvraag</button></p>
<p class="klein">Uw antwoorden gaan rechtstreeks naar mijn mailbox. U krijgt binnen twee werkdagen antwoord.</p>
</form>
<div id="gelukt" class="kaart zacht" role="status" tabindex="-1" hidden>
<h2>Dank u wel, uw aanvraag is verstuurd</h2>
<p>Ik neem binnen twee werkdagen contact met u op. U hoeft nu niets meer te doen.</p>
<p><a class="link" href="index.html">Terug naar de startpagina</a></p>
</div>
<div id="klaar" hidden>
<h2>Het versturen is niet gelukt</h2>
<p>Dat ligt niet aan u. Uw antwoorden staan hieronder. Kopieer de tekst en stuur die naar <a href="mailto:info@rustiggeregeld.nl">info@rustiggeregeld.nl</a>.</p>
<textarea id="tekst" rows="12" readonly></textarea>
<p><button class="knop licht" type="button" id="kopieer">Kopieer de tekst</button></p>
</div>
<p class="klein">Ik gebruik uw antwoorden alleen om contact met u op te nemen en te beoordelen of ik u kan helpen. Lees de <a href="privacy.html">privacyverklaring</a>.</p>
</div></section>
<script>
(function(){var f=document.getElementById('intake');if(!f)return;var start=Date.now();
var VELDEN=['voorwie','toestemming','hulp','instantie','dringend','datum','naam','woonplaats','telefoon','email','belmoment','website'];
function v(n){var e=f.querySelectorAll('[name="'+n+'"]'),o=[];for(var i=0;i<e.length;i++){var x=e[i];if(x.type==='checkbox'||x.type==='radio'){if(x.checked)o.push(x.value)}else if(x.value.trim())o.push(x.value.trim())}return o.join(', ')}
function toon(id){var e=document.getElementById(id);e.hidden=false;e.scrollIntoView();if(e.focus)e.focus()}
function fout(t){var e=document.getElementById('fout');e.textContent=t;e.hidden=false;e.scrollIntoView({block:'center'})}
f.addEventListener('submit',function(ev){ev.preventDefault();
var d={};for(var i=0;i<VELDEN.length;i++)d[VELDEN[i]]=v(VELDEN[i]);d.duur=Math.round((Date.now()-start)/1000);
document.getElementById('fout').hidden=true;
if(!d.naam){fout('Vul bij vraag 5 uw naam in.');return}
if(!d.telefoon&&!d.email){fout('Vul bij vraag 5 een telefoonnummer of e-mailadres in. Anders kan ik u niet bereiken.');return}
var knop=document.getElementById('verstuur');knop.disabled=true;knop.textContent='Bezig met versturen';
function terugval(){var s=function(x){return x||'-'};
document.getElementById('tekst').value=['Aanvraag gratis kennismaking','','Naam: '+s(d.naam),'Woonplaats: '+s(d.woonplaats),'Telefoon: '+s(d.telefoon),'E-mail: '+s(d.email),'Bellen op: '+s(d.belmoment),'','Voor wie: '+s(d.voorwie),'Weet de ander ervan: '+s(d.toestemming),'Hulp bij: '+s(d.hulp),'Instantie: '+s(d.instantie),'Datum op brief of rekening: '+s(d.datum),'Wat het dringendst is: '+s(d.dringend)].join('\\n');
knop.disabled=false;knop.textContent='Verstuur mijn aanvraag';toon('klaar')}
fetch('/api/aanvraag',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(d)})
.then(function(r){return r.json().then(function(j){return r.ok&&j&&j.ok})})
.then(function(ok){if(ok){f.hidden=true;document.getElementById('klaar').hidden=true;toon('gelukt')}else{terugval()}})
.catch(terugval);});
document.getElementById('kopieer').addEventListener('click',function(){var t=document.getElementById('tekst');t.select();try{navigator.clipboard.writeText(t.value)}catch(e){document.execCommand('copy')}this.textContent='Gekopieerd';});
})();
</script>''')


open(OUT + 'stijl.css', 'w').write('''/* Rustig geregeld: lichtblauw en rustig. Grote letter, hoog contrast, geen externe fonts. */
:root{--ink:#17293a;--muted:#40566a;--bg:#f6fafd;--blauw:#e3f1fa;--blauw-m:#9cc4df;--accent:#1d4e79;--accent-d:#163c5e;--line:#c5d9e8;--zacht:#eef6fc;--groen:#2f7d57}
*{box-sizing:border-box}
html{font-size:125%;scroll-behavior:smooth}html.groot{font-size:150%}
body{margin:0;overflow-wrap:break-word;font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:var(--ink);background:var(--bg);line-height:1.65}
.wrap{max-width:60rem;margin:0 auto;padding:0 1.25rem}.smal>*{max-width:42rem}.smal-tekst{max-width:42rem}
.skip{position:absolute;left:-999px}.skip:focus{left:1rem;top:1rem;background:#fff;padding:.5rem;z-index:9}
a{color:var(--accent);text-underline-offset:.18em}
a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible{outline:4px solid #0b6fb8;outline-offset:3px}
.top{background:#fff;box-shadow:0 2px 10px rgba(29,78,121,.08);position:relative;z-index:2}
.top-in{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:.75rem;padding-top:.9rem;padding-bottom:.4rem}
.logo{font-weight:800;font-size:1.3rem;text-decoration:none;color:var(--accent)}.logo span{display:block;font-weight:400;font-size:.8rem;color:var(--muted)}
.groter{font:inherit;font-size:.8rem;background:#fff;color:var(--accent);border:2px solid var(--accent);border-radius:2rem;padding:.4rem 1rem;cursor:pointer;min-height:44px}
.menu{display:flex;flex-wrap:wrap;gap:.25rem .4rem;padding-bottom:.7rem}
.menu a{text-decoration:none;color:var(--ink);font-weight:600;font-size:.85rem;padding:.5rem .9rem;border-radius:2rem;min-height:44px;display:inline-flex;align-items:center}
.menu a{border:2px solid var(--blauw-m);background:#fff}.menu a:hover{background:var(--blauw);border-color:var(--accent)}.menu a[aria-current]{background:var(--accent);border-color:var(--accent);color:#fff}
@media (max-width:760px){.top-in{flex-wrap:nowrap;align-items:flex-start}.top-in{align-items:center}.logo{font-size:1.15rem}.logo span{display:none}.groter{flex:none;white-space:nowrap}.menu{display:grid;grid-template-columns:1fr 1fr;gap:.5rem;padding-top:.3rem;padding-bottom:.9rem}.menu a{justify-content:center;text-align:center;border-radius:.8rem;font-size:.82rem;padding:.35rem .4rem;min-height:46px;line-height:1.2}}
section{padding:3.25rem 0;position:relative}
.wit{background:#fff}.blauw{background:var(--blauw)}
.kop{background:linear-gradient(180deg,var(--blauw),var(--bg));padding:3rem 0 2.5rem}
.hero{background:linear-gradient(160deg,var(--blauw) 0%,#f3f9fd 70%,#fff 120%);padding:3rem 0}
.hero-in{display:grid;grid-template-columns:1.15fr 1fr;gap:2rem;align-items:center}
.tekening{width:100%;height:auto;max-width:26rem;justify-self:center}
.golf{position:absolute;top:-1px;left:0;width:100%;height:2.2rem;color:#fff;transform:rotate(180deg)}
.blauw .golf+.wrap{padding-top:1.5rem}
.label{display:inline-block;background:#fff;color:var(--accent);font-weight:700;font-size:.8rem;border-radius:2rem;padding:.3rem .9rem;margin:0 0 1rem;box-shadow:0 1px 4px rgba(29,78,121,.12)}
h1{font-size:clamp(1.8rem,4.6vw,2.5rem);line-height:1.15;margin:0 0 1rem;color:var(--accent-d);letter-spacing:-.01em}
h2{font-size:1.5rem;line-height:1.25;margin:0 0 .9rem;color:var(--accent-d)}
h3{font-size:1.08rem;margin:0 0 .35rem;color:var(--accent-d)}
p{margin:0 0 1rem}.midden{text-align:center}h2.midden{margin-bottom:1.6rem}
.groot-tekst{font-size:1.15rem}.klein{font-size:.85rem;color:var(--muted)}
.knop{display:inline-block;background:var(--accent);color:#fff;text-decoration:none;font-weight:700;padding:.95rem 1.7rem;border-radius:2.5rem;font-size:1.05rem;box-shadow:0 4px 12px rgba(29,78,121,.25);transition:transform .15s,background .15s}
.knop:hover{background:var(--accent-d);transform:translateY(-2px)}
button.knop{border:0;cursor:pointer;font-family:inherit}
.knop.licht{background:#fff;color:var(--accent);border:2px solid var(--accent);box-shadow:none}
.link{font-weight:700}.groot-link{font-size:1.3rem;font-weight:700}
.icoon{width:3.2rem;height:3.2rem;display:block;margin:0 0 .7rem}
.kaart{background:#fff;border-radius:1.1rem;padding:1.4rem;box-shadow:0 3px 14px rgba(29,78,121,.09)}
.kaart p:last-child{margin-bottom:0}
.wit .kaart{background:var(--bg);box-shadow:none;border:1px solid var(--line)}
.kaart.zacht{background:var(--blauw);border:0;box-shadow:none}.blauw .kaart.zacht{background:#fff}.kaart.wit-kaart{background:#fff}
.keuze{display:grid;grid-template-columns:repeat(3,1fr);gap:1.2rem}.keuze.twee{grid-template-columns:repeat(4,1fr)}
.tegel{display:block;background:var(--bg);border:2px solid var(--blauw-m);border-radius:1.1rem;padding:1.4rem;text-decoration:none;color:var(--ink);transition:transform .15s,box-shadow .15s,border-color .15s}
.tegel strong{display:block;font-size:1.12rem;color:var(--accent);text-decoration:underline;text-underline-offset:.18em;margin-bottom:.3rem}
.tegel:hover{border-color:var(--accent);transform:translateY(-3px);box-shadow:0 8px 20px rgba(29,78,121,.14)}
.vier .kaart,.stappen.rij li,.keuze .tegel{text-align:center}.vier .icoon,.tegel .icoon{margin-left:auto;margin-right:auto}.vier h3{min-height:2.6em;display:flex;align-items:center;justify-content:center}.blokken .kaart{display:flex;flex-direction:column}
.kop-in{display:grid;grid-template-columns:1.3fr 1fr;gap:2rem;align-items:center}.kop-in>div>*{max-width:42rem}.klein-t{max-width:15rem}.midden-v{align-items:center}
.vier{display:grid;grid-template-columns:repeat(4,1fr);gap:1.2rem;margin-bottom:1.6rem}
.blokken{display:grid;grid-template-columns:repeat(4,1fr);gap:1.2rem}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:2.5rem;align-items:start}.duo>*{min-width:0}
.drie{display:grid;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr));gap:2rem}.drie h2{font-size:1.2rem}
.stappen{padding-left:0;list-style:none;counter-reset:s;margin:0 0 1.6rem}
.stappen.rij{display:grid;grid-template-columns:repeat(4,1fr);gap:1.2rem}.stappen.rij li{background:var(--bg);border:1px solid var(--line);border-radius:1.1rem;padding:4.6rem 1.2rem 1.4rem}.stappen.rij li::before{left:50%;top:1.2rem;transform:translateX(-50%)}.stappen.rij h3{min-height:2.6em;display:flex;align-items:center;justify-content:center}
.stappen li{counter-increment:s;position:relative;padding-top:3.4rem}
.stappen li::before{content:counter(s);position:absolute;left:0;top:0;width:2.7rem;height:2.7rem;border-radius:50%;background:var(--accent);color:#fff;font-weight:800;font-size:1.2rem;display:grid;place-items:center}
.stappen p{margin:0}
blockquote{margin:0;background:#fff;border-radius:1.1rem;padding:1.6rem 1.7rem;font-size:1.1rem;font-style:italic;box-shadow:0 3px 14px rgba(29,78,121,.09);border-left:.5rem solid var(--blauw-m);max-width:44rem;margin:2rem auto 0}
cite{display:block;margin-top:.7rem;font-size:.85rem;font-style:normal;color:var(--muted)}
.tip{background:var(--blauw);border-radius:.9rem;padding:.9rem 1.1rem}
.prijzen{display:grid;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr));gap:1.2rem;align-items:stretch}
.prijs{background:var(--bg);border:1px solid var(--line);border-radius:1.1rem;padding:1.5rem;position:relative}
.prijs.uit{background:var(--blauw);border:3px solid var(--accent)}
.strik{position:absolute;top:-.9rem;right:1rem;background:var(--accent);color:#fff;font-weight:700;font-size:.8rem;border-radius:2rem;padding:.2rem .8rem;margin:0}
.tussen{margin:2.2rem 0 1rem}.prijsnoot{margin:1.2rem 0 0}.smal-blok>.kaart{max-width:44rem;margin:0 auto}
.prijs h2{font-size:1.2rem;margin:0 0 .2rem}.prijs p:last-child{margin:0}
.bedrag{font-size:2rem;font-weight:800;margin:0 0 .5rem;color:var(--accent-d)}.bedrag span{font-size:.85rem;font-weight:400;color:var(--muted)}
.tarief{margin:0 0 1rem}.tarief>div{display:flex;justify-content:space-between;gap:1rem;align-items:baseline;border-bottom:1px solid var(--blauw-m);padding:.7rem 0}
.tarief dt{font-weight:600}.tarief dt span{display:block;font-weight:400;font-size:.85rem;color:var(--muted)}.tarief dd{margin:0;font-weight:700;white-space:nowrap}
.over{display:grid;grid-template-columns:minmax(12rem,17rem) 1fr;gap:2.5rem;align-items:center}.over>*{min-width:0}
.foto{aspect-ratio:1/1;background:#fff;border:3px dashed var(--blauw-m);border-radius:50%;display:grid;place-items:center;color:var(--muted);font-size:.85rem;text-align:center;padding:1rem}
.met-foto{display:flex;align-items:center;gap:.9rem}.met-foto img{width:3.6rem;height:3.6rem;border-radius:50%;object-fit:cover;border:.2rem solid #fff;box-shadow:0 2px 8px rgba(29,78,121,.2)}
img.foto{height:auto;aspect-ratio:1/1;border:.4rem solid #fff;padding:0;object-fit:cover;width:100%;box-shadow:0 6px 20px rgba(29,78,121,.18)}
.cta{background:#fff;padding-top:1rem}.blauw+.cta{padding-top:3.25rem}.cta p{margin:0}.cta-in{background:var(--blauw);border-radius:1.4rem;padding:2rem 2.2rem!important;max-width:57.5rem}
.cta-in{display:flex;flex-wrap:wrap;gap:1.5rem 2.5rem;align-items:center;justify-content:space-between}.cta-in>div{max-width:34rem}.cta-in>div p{opacity:.95}

footer{padding:2rem 0;font-size:.8rem;color:var(--muted);background:#fff}
/* losse pagina's (checklist, brieven, kalender, voorwaarden, privacy) */
.btn{display:inline-block;background:var(--accent);color:#fff;text-decoration:none;font-weight:700;padding:.8rem 1.4rem;border-radius:2.5rem}
.lead{font-size:1.15rem}.note{font-size:.85rem;color:var(--muted)}.eyebrow{font-size:.8rem;font-weight:700;color:var(--accent);text-transform:uppercase;letter-spacing:.06em}
main>section:only-child>.wrap>p,main>section:only-child>.wrap>ul,main>section:only-child>.wrap>ol,main>section:only-child>.wrap>h1,main>section:only-child>.wrap>h2{max-width:44rem}
main>section:only-child h2{margin-top:2rem}
.tw{overflow-x:auto}
.formulier fieldset{border:1px solid var(--line);border-radius:1.1rem;padding:1.1rem 1.3rem;margin:0 0 1.3rem;background:#fff}
.formulier legend{font-weight:700;padding:0 .5rem;color:var(--accent-d)}
.formulier label{display:flex;gap:.7rem;align-items:flex-start;padding:.45rem 0;cursor:pointer}
.formulier label.los{display:block;font-weight:600;margin:0 0 1rem}
.formulier fieldset label.los{margin:.6rem 0 0}
.formulier input[type=radio],.formulier input[type=checkbox]{width:1.4rem;height:1.4rem;flex:none;margin:.15rem 0 0;accent-color:var(--accent)}
.vangnet{position:absolute!important;left:-9999px;width:1px;height:1px;overflow:hidden}.melding{background:#fdecea;border:2px solid #b3261e;color:#7a1712;border-radius:.8rem;padding:.8rem 1rem;font-weight:600}#gelukt{margin:1rem 0 1.5rem}button.knop[disabled]{opacity:.6;cursor:wait}
.formulier input[type=text],.formulier input[type=tel],.formulier input[type=email],.formulier select,textarea{display:block;width:100%;font:inherit;padding:.6rem .8rem;border:2px solid var(--blauw-m);border-radius:.7rem;background:#fff;color:var(--ink);margin-top:.3rem}
@media (max-width:980px){.vier,.stappen.rij,.keuze.twee,.blokken{grid-template-columns:repeat(2,1fr)}}
@media (max-width:520px){.vier,.stappen.rij,.keuze.twee,.blokken{grid-template-columns:1fr}.vier h3,.stappen.rij h3{min-height:0}.vier,.stappen.rij,.keuze{gap:.7rem}.vier .kaart,.keuze .tegel{display:grid;grid-template-columns:2.8rem 1fr;column-gap:.9rem;text-align:left;padding:1rem 1.1rem;align-items:start}.vier .kaart .icoon,.keuze .tegel .icoon{grid-row:1 / span 3;width:2.8rem;height:2.8rem;margin:0}.vier .kaart>*:not(.icoon),.keuze .tegel>*:not(.icoon){grid-column:2}.vier h3{justify-content:flex-start;margin:0 0 .2rem}.stappen.rij li{text-align:left;padding:1rem 1.1rem 1rem 4.3rem}.stappen.rij li::before{left:1.1rem;top:1rem;transform:none}.stappen.rij h3{justify-content:flex-start;margin:0 0 .2rem}}
@media (max-width:760px){.hero-in,.duo,.over,.kop-in,.keuze{grid-template-columns:1fr}.klein-t{max-width:11rem}.cta-in{margin:0 1.25rem}.tekening{max-width:17rem}.foto{max-width:13rem}.tarief>div{flex-direction:column;gap:.1rem}section{padding:2.5rem 0}.tw table{font-size:.8rem}.tw th,.tw td{padding:.35rem!important}.tw .b{width:2.4rem!important}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}.knop,.tegel{transition:none}}
@media print{.top,.cta,.groter,.golf{display:none}}
''')
