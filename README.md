# rustiggeregeld.nl

Statische website van Rustig geregeld (een dienst van Harmzorg). Geen build-stap: Cloudflare Pages publiceert de bestanden in de hoofdmap.

Zolang de site niet officieel live is, blokkeren `robots.txt` en `<meta name="robots" content="noindex">` zoekmachines.

## Opbouw (sinds 22-12-2026)

Zes korte pagina's voor een oudere doelgroep: `index`, `hulp`, `prijzen`, `over`, `hulpmiddelen`, `contact`. Deze zes en `stijl.css` worden gemaakt door `_bouw/bouw.py` (`python3 _bouw/bouw.py`): pas teksten dáár aan, niet in de html. De losse pagina's `checklist`, `brieven`, `kalender`, `voorwaarden` en `privacy` zijn gewone html en delen dezelfde kop en `stijl.css`.

De branch `aanbod-2027` is een voorbereiding op de oude eenpagina-opzet en moet opnieuw worden opgebouwd in `_bouw/bouw.py` als Harm dat aanbod kiest.
