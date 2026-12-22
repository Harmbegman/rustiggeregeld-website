import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
os.makedirs(OUT,exist_ok=True)
# Genereert index, hulp, prijzen, over, hulpmiddelen, contact en stijl.css in de hoofdmap van de repo.
NAV=[('index.html','Home'),('hulp.html','Waarmee ik help'),('prijzen.html','Prijzen'),('over.html','Over mij'),('hulpmiddelen.html','Gratis hulpmiddelen'),('contact.html','Contact')]
def page(fn,title,desc,body):
    nav=''.join(f'<a href="{h}"{" aria-current=\"page\"" if h==fn else ""}>{t}</a>' for h,t in NAV)
    html=f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title} | Rustig geregeld</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="stijl.css">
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
    <p><a href="mailto:info@rustiggeregeld.nl">info@rustiggeregeld.nl</a> · <a href="voorwaarden.html">Algemene voorwaarden</a> · <a href="privacy.html">Privacyverklaring</a></p>
  </div>
</footer>
<script>
(function(){{var b=document.getElementById('groter'),k='rg-groot';function zet(a){{document.documentElement.classList.toggle('groot',a);b.setAttribute('aria-pressed',a);b.textContent=a?'Tekst normaal':'Tekst groter';}}
var a=false;try{{a=localStorage.getItem(k)==='1'}}catch(e){{}}zet(a);b.addEventListener('click',function(){{a=!a;zet(a);try{{localStorage.setItem(k,a?'1':'0')}}catch(e){{}}}});}})();
</script>
</body>
</html>'''
    open(OUT+fn,'w').write(html)

CTA='''<section class="cta"><div class="wrap smal">
<h2>Zullen we kennismaken?</h2>
<p>Het eerste gesprek is gratis en verplicht u tot niets. U krijgt binnen twee werkdagen antwoord.</p>
<p><a class="knop" href="kennismaking.html">Vraag een gratis kennismaking aan</a></p>
</div></section>'''

page('index.html','Hulp bij post, administratie en geldzaken, bij u thuis','Rustige hulp aan huis in Zeist en omgeving bij post, administratie, geldzaken en digitale zaken. U houdt zelf de regie.',f'''
<section class="hero"><div class="wrap smal">
<h1>Rust in uw post, administratie en geldzaken</h1>
<p class="groot-tekst">Ik kom bij u thuis en we regelen het samen, in uw tempo. U houdt zelf de regie.</p>
<p><a class="knop" href="kennismaking.html">Vraag een gratis kennismaking aan</a></p>
<p class="klein">Zeist en omgeving · overdag en 's avonds · antwoord binnen twee werkdagen</p>
</div></section>

<section><div class="wrap">
<h2>Voor wie zoekt u hulp?</h2>
<div class="keuze">
  <a class="tegel" href="hulp.html#uzelf"><strong>Voor mijzelf</strong><span>Ik wil overzicht in mijn post, papieren of geldzaken.</span></a>
  <a class="tegel" href="hulp.html#ouder"><strong>Voor mijn vader of moeder</strong><span>Ik wil dat er iemand rustig meekijkt.</span></a>
  <a class="tegel" href="hulp.html#mantelzorg"><strong>Ik ben mantelzorger</strong><span>Ik loop vast in aanvragen en loketten.</span></a>
</div>
</div></section>

<section class="band"><div class="wrap">
<h2>Waarmee ik u help</h2>
<ul class="lijst">
  <li><strong>Post en administratie.</strong> Brieven begrijpen, alles op een vaste plek en een vast moment om bij te blijven.</li>
  <li><strong>Geldzaken.</strong> Een begroting, overzicht van uw vaste lasten en nagaan of u toeslagen of regelingen misloopt.</li>
  <li><strong>Digitale zaken.</strong> DigiD, online formulieren en veilig internetbankieren. U logt zelf in; ik leg het uit.</li>
  <li><strong>Regelwerk.</strong> Instanties bellen, aanvragen voorbereiden en afspraken bijhouden.</li>
</ul>
<p><a class="link" href="hulp.html">Bekijk alles waarmee ik help</a></p>
</div></section>

<section><div class="wrap">
<h2>Zo werkt het</h2>
<ol class="stappen">
  <li><strong>Gratis kennismaking.</strong> U beantwoordt een paar korte vragen. Daarna bel of mail ik u, en zeg ik eerlijk of ik u kan helpen.</li>
  <li><strong>We spreken af wat we doen.</strong> U krijgt vooraf op papier wat we gaan doen, hoe lang het duurt en wat het kost.</li>
  <li><strong>Bezoek bij u thuis.</strong> We beginnen met wat haast heeft en regelen het samen.</li>
  <li><strong>U houdt overzicht.</strong> U krijgt op papier wat er geregeld is. Een week later bel ik u na.</li>
</ol>
<p>De meeste mensen beginnen met een bezoek van 2 uur voor € 150. Is er meer uit te zoeken, dan past een eerste bezoek van 3 uur voor € 225 beter. <a class="link" href="prijzen.html">Bekijk alle prijzen</a></p>
</div></section>

<section class="band"><div class="wrap">
<h2>Veilig en vertrouwd</h2>
<ul class="vink">
  <li>Ik raak uw geld, bankpas en wachtwoorden niet aan.</li>
  <li>Een familielid is welkom bij het eerste bezoek.</li>
  <li>Vaste prijs vooraf, op papier. Geen verrassingen achteraf.</li>
  <li>Verklaring Omtrent het Gedrag en een onafhankelijke klachtenregeling.</li>
</ul>
<p><a class="link" href="over.html">Lees meer over mij en mijn werkwijze</a></p>
</div></section>
{CTA}''')

page('hulp.html','Waarmee ik help','Hulp bij post, administratie, budgetteren, toeslagen, digitale zaken, pgb en regelwerk voor mantelzorgers.',f'''
<section><div class="wrap smal">
<h1>Waarmee ik help</h1>
<p class="groot-tekst">Alles wat met papieren, geld en instanties te maken heeft. Klein of groot, eenmalig of vaker.</p>
</div></section>

<section class="band" id="uzelf"><div class="wrap">
<h2>Voor uzelf</h2>
<div class="blokken">
  <div><h3>Administratie op orde</h3><p>Post en brieven uitzoeken, een overzichtelijk systeem thuis, en een vast moment in de week zodat het bijblijft.</p></div>
  <div><h3>Budgetteren</h3><p>Samen een begroting maken, inzicht in uw vaste lasten, een betaalritme en potjes die werken.</p></div>
  <div><h3>Toeslagen en regelingen</h3><p>We lopen na of u geld misloopt, zoals zorgtoeslag, huurtoeslag of kwijtschelding van gemeentebelasting. U vraagt zelf aan; ik help u erbij.</p></div>
  <div><h3>Achterstanden</h3><p>Achterstanden overzichtelijk maken en samen een betalingsregeling voorbereiden die u zelf aanvraagt.</p></div>
  <div><h3>Digitaal en veilig</h3><p>DigiD, online formulieren, Mijn Belastingdienst en veilig internetbankieren. Ook: oplichting leren herkennen.</p></div>
  <div><h3>Afspraken en weekstructuur</h3><p>Instanties bellen, afspraken bijhouden en een planning die u zelf kunt volhouden.</p></div>
  <div><h3>Mijn belangrijke papieren</h3><p>Eén map met polissen, contracten, vaste lasten en contactpersonen. Zo weet uw familie waar alles ligt.</p></div>
  <div><h3>Pgb-administratie</h3><p>Zorgovereenkomsten, declaraties en brieven van de SVB of het zorgkantoor. U blijft zelf budgethouder.</p></div>
</div>
</div></section>

<section id="ouder"><div class="wrap smal">
<h2>Voor uw vader of moeder</h2>
<p>Veel kinderen regelen dit voor een ouder. U woont misschien verder weg of heeft het druk, en u wilt dat iemand rustig meekijkt.</p>
<ul class="vink">
  <li>U kunt de kennismaking aanvragen en de factuur betalen.</li>
  <li>U bent welkom bij het eerste bezoek, ook via beeldbellen.</li>
  <li>Uw ouder beslist zelf of het bezoek doorgaat en wat er met u wordt gedeeld.</li>
  <li>Als uw ouder dat wil, krijgt u na elk bezoek een korte update.</li>
</ul>
<p>Twijfelt u of het nodig is? Doe samen de <a href="checklist.html">gratis check "Mis ik regelingen of toeslagen?"</a></p>
</div></section>

<section class="band" id="mantelzorg"><div class="wrap smal">
<h2>Voor mantelzorgers</h2>
<p>Zorgt u voor een naaste? Ik regel het papierwerk met u, zodat u tijd overhoudt om te zorgen.</p>
<ul class="vink">
  <li>Een Wmo-melding en het keukentafelgesprek voorbereiden. Ik ga mee als u dat wilt.</li>
  <li>Een aanvraag voor langdurige zorg bij het CIZ voorbereiden.</li>
  <li>Een budgetplan voor een pgb.</li>
  <li>Een overzicht van wie in de familie wat doet.</li>
</ul>
<p>Werkt u naast uw mantelzorg? Vraag uw werkgever of hij deze hulp vergoedt.</p>
</div></section>

<section><div class="wrap smal">
<h2>Na een ingrijpende gebeurtenis</h2>
<p>Na het overlijden van een partner, een scheiding, een verhuizing of een ziekenhuisopname komt er veel tegelijk op u af. We maken samen een lijst en werken die stap voor stap af.</p>
<h2>Wat ik niet doe</h2>
<ul class="kruis">
  <li>Uw geld beheren. Dat doet een bewindvoerder.</li>
  <li>Schulden regelen met schuldeisers. Dat doet de gemeente; ik help u de weg erheen te vinden.</li>
  <li>Inloggen met uw DigiD, pincode of wachtwoord. Dat doet u zelf.</li>
  <li>Advies geven over leningen, verzekeringen of beleggingen.</li>
</ul>
</div></section>
{CTA}''')

page('prijzen.html','Prijzen','Vaste prijzen voor hulp aan huis: basisbezoek € 150, startbezoek € 225. Vooraf duidelijk wat u krijgt.',f'''
<section><div class="wrap smal">
<h1>Prijzen</h1>
<p class="groot-tekst">Vaste prijzen, vooraf op papier. U zit nergens aan vast: u bepaalt zelf of er een vervolg komt.</p>
</div></section>

<section class="band"><div class="wrap">
<div class="prijzen">
  <div class="prijs"><h2>Kennismaking</h2><p class="bedrag">Gratis</p><p>Een kort gesprek: waar loopt u tegenaan, en past mijn hulp?</p></div>
  <div class="prijs"><h2>Basisbezoek</h2><p class="bedrag">€ 150 <span>2 uur</span></p><p>Twee uur samen aan de slag met wat u het belangrijkst vindt. Meestal is één zaak dan afgerond. U krijgt een vaste plek voor uw post en een afsprakenblad. Een week later bel ik u na.</p></div>
  <div class="prijs uit"><h2>Startbezoek</h2><p class="bedrag">€ 225 <span>3 uur</span></p><p>Voor als er meer uit te zoeken is. Hetzelfde als het basisbezoek, plus een overzicht van uw inkomsten en vaste lasten en de check of u toeslagen of regelingen misloopt. Soms verdient het bezoek zich zo terug.</p></div>
</div>
</div></section>

<section><div class="wrap smal">
<h2>Meer mogelijkheden</h2>
<dl class="tarief">
  <div><dt>Traject "Grip op geld"<span>3 bezoeken van 2 uur</span></dt><dd>€ 420</dd></div>
  <div><dt>Vast moment<span>bijvoorbeeld elke 2 weken 2 uur</span></dt><dd>€ 150 per bezoek</dd></div>
  <div><dt>Kort contact op afstand<span>30 minuten bellen of beeldbellen</span></dt><dd>€ 40</dd></div>
  <div><dt>Pgb-administratie</dt><dd>€ 75 per uur</dd></div>
  <div><dt>Regelhulp voor mantelzorgers</dt><dd>vanaf € 150</dd></div>
  <div><dt>Hulp na een ingrijpende gebeurtenis</dt><dd>vanaf € 225</dd></div>
</dl>
<p class="klein">Prijzen voor particulieren zijn inclusief btw.</p>

<h2>Wat zit er in de prijs?</h2>
<ul class="vink">
  <li>De afgesproken tijd bij u thuis.</li>
  <li>Mijn voorbereiding en het afsprakenblad dat u houdt.</li>
  <li>Eén keer nabellen, ongeveer tien minuten.</li>
  <li>Reiskosten binnen ongeveer 15 kilometer van Zeist. Daarbuiten betaalt u € 15 per bezoek.</li>
</ul>
<h2>Wat zit er niet in?</h2>
<ul class="lijst">
  <li><strong>Uitloop.</strong> Is er meer tijd nodig, dan overleggen we eerst. Extra tijd kost € 37,50 per half uur, of we maken een nieuwe afspraak.</li>
  <li><strong>Werk tussen de bezoeken door.</strong> Uitzoekwerk of telefoontjes die ik op uw verzoek buiten het bezoek doe, kosten € 37,50 per half uur. Ik doe dit alleen na overleg.</li>
  <li><strong>Een uitkomst.</strong> Ik help u met aanvragen en brieven, maar de instantie beslist. Ik kan dus geen toekenning of bedrag beloven.</li>
</ul>

<h2>Betalen en afzeggen</h2>
<ul class="lijst">
  <li><strong>Aanbetaling.</strong> Bij uw eerste afspraak vraag ik een aanbetaling van € 50. Die trek ik af van de factuur.</li>
  <li><strong>De rest betaalt u na het bezoek</strong>, binnen 14 dagen na de factuur.</li>
  <li><strong>Afzeggen of verzetten</strong> kan kosteloos tot 24 uur voor de afspraak. Zegt u later af, of bent u niet thuis, dan betaalt u het afgesproken bezoek.</li>
  <li><strong>Overmacht.</strong> Bij een ziekenhuisopname of een overlijden in uw naaste omgeving reken ik niets.</li>
</ul>
<p><a href="voorwaarden.html">Lees de algemene voorwaarden</a></p>

<h2>Heeft u een persoonsgebonden budget (pgb)?</h2>
<p>Wilt u mijn begeleiding uit een pgb voor langdurige zorg betalen? Neem contact op. We beginnen pas als de hulp binnen uw budget past en de zorgovereenkomst is goedgekeurd.</p>

<h2>Voor werkgevers en organisaties</h2>
<p>U biedt medewerkers of bewoners een proefdag aan: drie huisbezoeken van 90 minuten voor € 395, exclusief eventuele btw. Deelnemers betalen niets en hun gegevens blijven privé.</p>

<h2>Is betaalde hulp te duur voor u?</h2>
<p>Dan wijs ik u graag de weg naar gratis hulp, zoals Sociaal Raadslieden of het Sociaal Team van uw gemeente. <a href="hulpmiddelen.html#gratis">Bekijk de gratis hulp</a></p>
</div></section>
{CTA}''')

page('over.html','Over mij','Harm Begeman uit Zeist: thuisbegeleider en budgetcoach. Rustig, in uw tempo en zonder oordeel.',f'''
<section><div class="wrap over">
<div class="foto" role="img" aria-label="Foto van Harm Begeman volgt">Foto van Harm volgt</div>
<div>
<h1>Over mij</h1>
<p class="groot-tekst">Ik ben Harm Begeman, geboren in 1980 in Utrecht. Ik woon in Zeist en help mensen in Zeist en omgeving.</p>
<p>Mensen noemen mij rustig en hartelijk. Ik neem de tijd, luister eerst en werk in uw tempo. Ik werk graag volgens een plan, zodat u weet waar u aan toe bent, maar ik ben flexibel als het anders loopt. Wat ik hoor en zie, blijft tussen ons.</p>
<p>Op latere leeftijd heb ik bewust voor dit werk gekozen. In 2017 volgde ik de opleiding tot budgetcoach bij LearnCare Academy, volgens de norm NEN 8048. In 2022 ben ik de zorg in gegaan als verzorgende, en sinds 2026 werk ik als ambulant begeleider. Daarnaast volg ik de opleiding tot persoonlijk begeleider.</p>
<p>In mijn werk kom ik dagelijks bij mensen thuis. Ik zie hoe een stapel post, onduidelijke rekeningen of een website waar je niet uitkomt iemand onrust kunnen geven, en hoe opgelucht mensen zijn als het weer geregeld is. Daarom ben ik Rustig geregeld gestart.</p>
<p>U hoeft zich nergens voor te schamen: bijna iedereen loopt weleens vast in brieven, formulieren en regels. Ik oordeel niet, ik zeg eerlijk wat ik wel en niet voor u kan doen, en ik kom mijn afspraken na.</p>
</div>
</div></section>

<section class="band"><div class="wrap smal">
<h2>Mijn vaste afspraken met u</h2>
<ul class="vink">
  <li><strong>Ik raak uw geld, bankpas en wachtwoorden niet aan.</strong> U logt zelf in en u betaalt zelf.</li>
  <li><strong>Een familielid of bekende is welkom</strong> bij de kennismaking en het eerste bezoek.</li>
  <li><strong>Vaste prijs vooraf, op papier.</strong> Bij de eerste afspraak een aanbetaling van € 50, de rest na het bezoek.</li>
  <li><strong>Alles blijft bij u thuis.</strong> Ik neem geen post mee en maak geen foto's van uw brieven.</li>
  <li><strong>Eerlijk advies.</strong> Past gratis hulp beter, dan zeg ik dat.</li>
  <li><strong>Tijd voor u.</strong> Ik werk met maximaal zes vaste klanten tegelijk.</li>
</ul>
<h2>Goed om te weten</h2>
<ul class="lijst">
  <li>Verklaring Omtrent het Gedrag voor zorg en welzijn. U mag die inzien.</li>
  <li>Onafhankelijke klachtenregeling en geschilleninstantie.</li>
  <li>Beroepsaansprakelijkheidsverzekering.</li>
  <li>Ingeschreven bij de Kamer van Koophandel onder nummer 93595050.</li>
  <li>Werkgebied: Zeist, De Bilt, Bunnik, Driebergen-Rijsenburg, Soest en Utrecht-Oost.</li>
</ul>
</div></section>
{CTA}''')

page('hulpmiddelen.html','Gratis hulpmiddelen','Gratis checklist, uitleg bij lastige brieven, een begroting en een jaarkalender. Plus gratis hulp in Zeist.',f'''
<section><div class="wrap smal">
<h1>Gratis hulpmiddelen</h1>
<p class="groot-tekst">Hiermee kunt u vandaag al zelf aan de slag. Printen mag, doorgeven ook.</p>
</div></section>
<section class="band"><div class="wrap">
<div class="keuze twee">
  <a class="tegel" href="checklist.html"><strong>Mis ik regelingen of toeslagen?</strong><span>Tien vragen, drie minuten. Voor uzelf of voor uw vader of moeder.</span></a>
  <a class="tegel" href="brieven.html"><strong>Uitleg bij lastige brieven</strong><span>Een aanmaning, toeslag terugbetalen of een brief van het CAK.</span></a>
  <a class="tegel" href="mijn-begroting.pdf"><strong>Mijn begroting per maand</strong><span>Een invulblad om te printen en met pen in te vullen.</span></a>
  <a class="tegel" href="kalender.html"><strong>Wat komt er wanneer?</strong><span>Een jaarkalender met één tip per maand.</span></a>
</div>
</div></section>
<section id="gratis"><div class="wrap smal">
<h2>Liever eerst gratis hulp?</h2>
<p>Niet iedereen heeft betaalde hulp nodig. Gaat het om één formulier, of is uw budget krap? In Zeist kunt u hier terecht. Woont u ergens anders, dan heeft uw gemeente vergelijkbare loketten.</p>
<ul class="lijst">
  <li><strong>Eén brief of regeling:</strong> Sociaal Raadslieden Zeist geeft gratis advies.</li>
  <li><strong>U loopt steeds vast:</strong> Sociaal Team Zeist, 030 69 87 222, maandag tot en met vrijdag van 9.00 tot 17.00 uur.</li>
  <li><strong>Iemand die met u meegaat:</strong> MEE Dichtbij, 030 264 22 55.</li>
  <li><strong>Hulp met de computer:</strong> het Informatiepunt Digitale Overheid in de bibliotheek.</li>
</ul>
</div></section>
{CTA}''')

page('contact.html','Contact','Vraag een gratis kennismaking aan bij Rustig geregeld. Antwoord binnen twee werkdagen.','''
<section><div class="wrap smal">
<h1>Kennismaken</h1>
<p class="groot-tekst">Mail mij gerust. Het eerste gesprek is gratis en verplicht u tot niets.</p>
<p><a class="knop" href="kennismaking.html">Beantwoord de vragen voor een kennismaking</a></p>
<p>Dat kost u ongeveer vijf minuten. Zo weet ik vooraf wat er speelt en of ik de juiste hulp voor u ben. Liever gewoon een mail sturen? Dat kan ook: <a href="mailto:info@rustiggeregeld.nl?subject=Kennismaking">info@rustiggeregeld.nl</a></p>
<ul class="vink">
  <li>U krijgt binnen twee werkdagen antwoord.</li>
  <li>Belt u liever? Zet uw telefoonnummer en een handig moment in de mail. Dan bel ik u terug.</li>
  <li>Neemt u contact op namens uw vader of moeder? Ook dan hoor ik graag van u.</li>
</ul>
<p class="klein">Stuur bij het eerste contact geen brieven, foto's van documenten, wachtwoorden of medische gegevens mee.</p>
<p>Ik werk met maximaal zes vaste klanten tegelijk. Is mijn agenda vol, dan hoort u eerlijk wanneer ik weer ruimte heb.</p>
</div></section>''')

page('kennismaking.html','Gratis kennismaking aanvragen','Beantwoord een paar korte vragen voor een gratis kennismaking met Rustig geregeld.','''
<section><div class="wrap smal">
<h1>Gratis kennismaking aanvragen</h1>
<p class="groot-tekst">Beantwoord een paar korte vragen. Zo weet ik wat er speelt en of ik de juiste hulp voor u ben.</p>
<p class="klein">Vul geen burgerservicenummer, wachtwoorden, rekeningnummers of medische gegevens in. Weet u een antwoord niet? Sla de vraag dan gerust over.</p>
<form id="intake" class="formulier">
<fieldset><legend>1. Voor wie zoekt u hulp?</legend>
<label><input type="radio" name="voorwie" value="Voor mijzelf"> Voor mijzelf</label>
<label><input type="radio" name="voorwie" value="Voor mijn vader of moeder"> Voor mijn vader of moeder</label>
<label><input type="radio" name="voorwie" value="Voor iemand anders"> Voor iemand anders</label>
<label class="los">Vraagt u het voor een ander? Weet die persoon ervan en vindt hij of zij het goed?
<select name="toestemming"><option value="">Maak een keuze</option><option>Ja</option><option>Nog niet</option><option>Niet van toepassing</option></select></label>
</fieldset>
<fieldset><legend>2. Waarbij zoekt u hulp?</legend>
<p class="klein">U mag meer vakjes aankruisen.</p>
<label><input type="checkbox" name="hulp" value="Post en brieven"> Post en brieven</label>
<label><input type="checkbox" name="hulp" value="Administratie ordenen"> Administratie ordenen</label>
<label><input type="checkbox" name="hulp" value="Overzicht in geldzaken of budgetteren"> Overzicht in geldzaken of budgetteren</label>
<label><input type="checkbox" name="hulp" value="Toeslagen en regelingen"> Toeslagen en regelingen</label>
<label><input type="checkbox" name="hulp" value="Betalingsachterstanden"> Betalingsachterstanden</label>
<label><input type="checkbox" name="hulp" value="Digitale zaken"> Digitale zaken, zoals DigiD of internetbankieren</label>
<label><input type="checkbox" name="hulp" value="Aanvragen bij gemeente of zorg"> Aanvragen bij de gemeente of voor zorg</label>
<label><input type="checkbox" name="hulp" value="Pgb-administratie"> Pgb-administratie</label>
<label><input type="checkbox" name="hulp" value="Na overlijden, scheiding of verhuizing"> Regelwerk na een overlijden, scheiding of verhuizing</label>
<label><input type="checkbox" name="hulp" value="Iets anders"> Iets anders</label>
</fieldset>
<label class="los">3. Vertel in een paar zinnen wat er speelt.
<textarea name="situatie" rows="5"></textarea></label>
<fieldset><legend>4. Is er haast bij?</legend>
<label><input type="radio" name="haast" value="Ja, er ligt een brief of rekening met een datum binnen twee weken"> Ja, er ligt een brief of rekening met een datum binnen twee weken</label>
<label><input type="radio" name="haast" value="Een beetje, het moet deze maand"> Een beetje, het moet deze maand</label>
<label><input type="radio" name="haast" value="Nee, geen haast"> Nee, geen haast</label>
</fieldset>
<fieldset><legend>5. Krijgt u al hulp bij uw administratie of geldzaken?</legend>
<label><input type="checkbox" name="alhulp" value="Familie of bekende"> Van familie of een bekende</label>
<label><input type="checkbox" name="alhulp" value="Bewindvoerder of mentor"> Van een bewindvoerder of mentor</label>
<label><input type="checkbox" name="alhulp" value="Schuldhulp via de gemeente"> Schuldhulp via de gemeente</label>
<label><input type="checkbox" name="alhulp" value="Sociaal Team of andere hulpverlener"> Van het Sociaal Team of een andere hulpverlener</label>
<label><input type="checkbox" name="alhulp" value="Nee"> Nee</label>
</fieldset>
<fieldset><legend>6. Hoe wilt u de hulp betalen?</legend>
<label><input type="radio" name="betalen" value="Zelf"> Zelf</label>
<label><input type="radio" name="betalen" value="Familie betaalt"> Een familielid betaalt</label>
<label><input type="radio" name="betalen" value="Uit een pgb"> Uit een persoonsgebonden budget (pgb)</label>
<label><input type="radio" name="betalen" value="Weet ik nog niet"> Weet ik nog niet</label>
</fieldset>
<fieldset><legend>7. Wanneer past een bezoek u het best?</legend>
<label><input type="checkbox" name="wanneer" value="Overdag"> Overdag</label>
<label><input type="checkbox" name="wanneer" value="'s Avonds"> 's Avonds</label>
<label><input type="checkbox" name="wanneer" value="In het weekend"> In het weekend</label>
</fieldset>
<fieldset><legend>8. Uw gegevens</legend>
<label class="los">Uw naam <input type="text" name="naam" autocomplete="name"></label>
<label class="los">Woonplaats van degene die hulp krijgt <input type="text" name="woonplaats"></label>
<label class="los">Telefoonnummer, als u gebeld wilt worden <input type="tel" name="telefoon" autocomplete="tel"></label>
<label class="los">Wanneer mag ik u bellen? <input type="text" name="belmoment"></label>
</fieldset>
<p><button class="knop" type="submit">Zet mijn antwoorden in een mail</button></p>
<p class="klein">Er opent een mail aan info@rustiggeregeld.nl met uw antwoorden. U verstuurt die zelf. U krijgt binnen twee werkdagen antwoord.</p>
</form>
<div id="klaar" hidden>
<h2>Opent er geen mail?</h2>
<p>Kopieer dan de tekst hieronder en stuur die naar <a href="mailto:info@rustiggeregeld.nl">info@rustiggeregeld.nl</a>.</p>
<textarea id="tekst" rows="12" readonly></textarea>
<p><button class="knop licht" type="button" id="kopieer">Kopieer de tekst</button></p>
</div>
<p class="klein">Ik gebruik uw antwoorden alleen om contact met u op te nemen en te beoordelen of ik u kan helpen. Lees de <a href="privacy.html">privacyverklaring</a>.</p>
</div></section>
<script>
(function(){var f=document.getElementById('intake');if(!f)return;
function v(n){var e=f.querySelectorAll('[name="'+n+'"]'),o=[];for(var i=0;i<e.length;i++){var x=e[i];if(x.type==='checkbox'||x.type==='radio'){if(x.checked)o.push(x.value)}else if(x.value.trim())o.push(x.value.trim())}return o.join(', ')||'-'}
f.addEventListener('submit',function(ev){ev.preventDefault();
var t=['Aanvraag gratis kennismaking','','1. Voor wie: '+v('voorwie'),'   Weet de ander ervan: '+v('toestemming'),'2. Hulp bij: '+v('hulp'),'3. Wat er speelt: '+v('situatie'),'4. Haast: '+v('haast'),'5. Krijgt al hulp van: '+v('alhulp'),'6. Betalen: '+v('betalen'),'7. Bezoek past: '+v('wanneer'),'','Naam: '+v('naam'),'Woonplaats: '+v('woonplaats'),'Telefoon: '+v('telefoon'),'Bellen op: '+v('belmoment')].join('\\n');
document.getElementById('tekst').value=t;document.getElementById('klaar').hidden=false;
window.location.href='mailto:info@rustiggeregeld.nl?subject='+encodeURIComponent('Kennismaking')+'&body='+encodeURIComponent(t);
document.getElementById('klaar').scrollIntoView();});
document.getElementById('kopieer').addEventListener('click',function(){var t=document.getElementById('tekst');t.select();try{navigator.clipboard.writeText(t.value)}catch(e){document.execCommand('copy')}this.textContent='Gekopieerd';});
})();
</script>''')

open(OUT+'stijl.css','w').write('''/* Rustig geregeld, nieuwe opzet: groot, rustig, hoog contrast. Geen externe fonts. */
:root{--ink:#16232b;--muted:#3f4f5a;--bg:#fdfcf9;--band:#eef3ef;--accent:#1f5c43;--accent-d:#17442f;--line:#c9d4cd;--warm:#fbefd9}
*{box-sizing:border-box}
html{font-size:125%}html.groot{font-size:150%}
body{margin:0;overflow-wrap:break-word;font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:var(--ink);background:var(--bg);line-height:1.65}
.wrap{max-width:58rem;margin:0 auto;padding:0 1.25rem}.smal>*{max-width:40rem}
.skip{position:absolute;left:-999px}.skip:focus{left:1rem;top:1rem;background:#fff;padding:.5rem;z-index:9}
a{color:var(--accent-d);text-underline-offset:.15em}
a:focus-visible,button:focus-visible{outline:4px solid #c77d1e;outline-offset:3px}
.top{background:#fff;border-bottom:2px solid var(--line)}
.top-in{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:.75rem;padding-top:.9rem;padding-bottom:.5rem}
.logo{font-weight:700;font-size:1.25rem;text-decoration:none;color:var(--accent-d)}.logo span{display:block;font-weight:400;font-size:.8rem;color:var(--muted)}
.groter{font:inherit;font-size:.8rem;background:#fff;color:var(--ink);border:2px solid var(--ink);border-radius:.4rem;padding:.45rem .8rem;cursor:pointer;min-height:44px}
.menu{display:flex;flex-wrap:wrap;gap:.25rem .4rem;padding-bottom:.6rem}
.menu a{text-decoration:none;color:var(--ink);font-weight:600;font-size:.85rem;padding:.55rem .7rem;border-radius:.4rem;min-height:44px;display:inline-flex;align-items:center}
.menu a:hover{background:var(--band)}.menu a[aria-current]{background:var(--accent);color:#fff}
section{padding:2.75rem 0}.band{background:var(--band)}
.hero{padding:3.25rem 0 2.5rem}
h1{font-size:clamp(1.7rem,4.5vw,2.3rem);line-height:1.2;margin:0 0 1rem}
h2{font-size:1.4rem;line-height:1.25;margin:2rem 0 .8rem}section h2:first-child,.wrap>h2:first-child{margin-top:0}
h3{font-size:1.05rem;margin:0 0 .3rem}
p{margin:0 0 1rem}
.groot-tekst{font-size:1.15rem}.klein{font-size:.85rem;color:var(--muted)}
.knop{display:inline-block;background:var(--accent);color:#fff;text-decoration:none;font-weight:700;padding:.95rem 1.5rem;border-radius:.5rem;font-size:1.05rem}
.knop:hover{background:var(--accent-d)}
.link{font-weight:700}
.keuze{display:grid;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr));gap:1rem}.keuze.twee{grid-template-columns:repeat(auto-fit,minmax(18rem,1fr))}
.tegel{display:block;background:#fff;border:2px solid var(--accent);border-radius:.6rem;padding:1.2rem 1.3rem;text-decoration:none;color:var(--ink)}
.tegel strong{display:block;font-size:1.1rem;color:var(--accent-d);text-decoration:underline;text-underline-offset:.15em;margin-bottom:.3rem}
.tegel:hover{background:var(--warm)}
.lijst,.vink,.kruis{padding-left:0;list-style:none;margin:0 0 1rem}
.lijst li,.vink li,.kruis li{position:relative;padding-left:2rem;margin:.6rem 0}
.lijst li::before{content:"";position:absolute;left:.45rem;top:.7em;width:.5rem;height:.5rem;border-radius:50%;background:var(--accent)}
.vink li::before{content:"✓";position:absolute;left:.2rem;color:var(--accent);font-weight:700}
.kruis li::before{content:"✕";position:absolute;left:.2rem;color:#8f3220;font-weight:700}
.stappen{padding-left:0;list-style:none;counter-reset:s;margin:0 0 1rem}
.stappen li{counter-increment:s;position:relative;padding-left:3.2rem;margin:1rem 0;min-height:2.4rem}
.stappen li::before{content:counter(s);position:absolute;left:0;top:0;width:2.3rem;height:2.3rem;border-radius:50%;background:var(--accent);color:#fff;font-weight:700;display:grid;place-items:center}
.blokken{display:grid;grid-template-columns:repeat(auto-fit,minmax(17rem,1fr));gap:1rem}
.blokken>div{background:#fff;border:1px solid var(--line);border-radius:.6rem;padding:1.1rem 1.25rem}.blokken p{margin:0}
.prijzen{display:grid;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr));gap:1rem}
.prijs{background:#fff;border:1px solid var(--line);border-radius:.6rem;padding:1.3rem}.prijs.uit{border:3px solid var(--accent)}
.prijs h2{font-size:1.15rem;margin:0 0 .2rem}.prijs p:last-child{margin:0}
.bedrag{font-size:1.8rem;font-weight:700;margin:0 0 .5rem}.bedrag span{font-size:.85rem;font-weight:400;color:var(--muted)}
.tarief{margin:0 0 1rem}.tarief>div{display:flex;justify-content:space-between;gap:1rem;align-items:baseline;border-bottom:1px solid var(--line);padding:.7rem 0}
.tarief dt{font-weight:600}.tarief dt span{display:block;font-weight:400;font-size:.85rem;color:var(--muted)}.tarief dd{margin:0;font-weight:700;white-space:nowrap}
.over>*{min-width:0}.over{display:grid;grid-template-columns:minmax(12rem,16rem) 1fr;gap:2rem;align-items:start}
.foto{aspect-ratio:4/5;background:var(--band);border:2px dashed var(--line);border-radius:.6rem;display:grid;place-items:center;color:var(--muted);font-size:.85rem;text-align:center;padding:1rem}
.cta{background:var(--warm);text-align:left}
footer{padding:2rem 0;border-top:2px solid var(--line);font-size:.8rem;color:var(--muted)}
@media (max-width:640px){.over{grid-template-columns:1fr}.foto{max-width:14rem}.tarief>div{flex-direction:column;gap:.1rem}section{padding:2.25rem 0}}
/* losse pagina's (checklist, brieven, kalender, voorwaarden, privacy) */
.btn{display:inline-block;background:var(--accent);color:#fff;text-decoration:none;font-weight:700;padding:.8rem 1.3rem;border-radius:.5rem}
.lead{font-size:1.15rem}.note{font-size:.85rem;color:var(--muted)}.eyebrow{font-size:.8rem;font-weight:700;color:var(--accent);text-transform:uppercase;letter-spacing:.06em}
main>section>.wrap>p,main>section>.wrap>ul,main>section>.wrap>ol,main>section>.wrap>h1,main>section>.wrap>h2{max-width:44rem}
.tw{overflow-x:auto}
@media (max-width:640px){.tw table{font-size:.8rem}.tw th,.tw td{padding:.35rem!important}.tw .b{width:2.4rem!important}}
@media print{.top,.cta,.groter{display:none}}
.formulier fieldset{border:1px solid var(--line);border-radius:.6rem;padding:1rem 1.2rem;margin:0 0 1.2rem;background:#fff}
.formulier legend{font-weight:700;padding:0 .4rem}
.formulier label{display:flex;gap:.7rem;align-items:flex-start;padding:.45rem 0;cursor:pointer}
.formulier label.los{display:block;font-weight:600;margin:0 0 1rem}
.formulier fieldset label.los{margin:.6rem 0 0}
.formulier input[type=radio],.formulier input[type=checkbox]{width:1.4rem;height:1.4rem;flex:none;margin:.15rem 0 0;accent-color:var(--accent)}
.formulier input[type=text],.formulier input[type=tel],.formulier select,textarea{display:block;width:100%;font:inherit;padding:.6rem .7rem;border:2px solid var(--muted);border-radius:.4rem;background:#fff;color:var(--ink);margin-top:.3rem}
button.knop{border:0;cursor:pointer;font-family:inherit}
.knop.licht{background:#fff;color:var(--accent-d);border:2px solid var(--accent)}
''')
