// Ontvangt de vragenlijst en mailt de antwoorden naar info@rustiggeregeld.nl
// via de eigen mailbox (SMTP). Er wordt niets opgeslagen.
// Instellingen in Cloudflare Pages (Settings > Variables and Secrets):
//   SMTP_USER = info@rustiggeregeld.nl   SMTP_PASS = wachtwoord van die mailbox (als Secret)
import { connect } from 'cloudflare:sockets';

const NAAR = 'info@rustiggeregeld.nl';
const VELDEN = ['voorwie', 'toestemming', 'hulp', 'instantie', 'dringend', 'datum',
  'naam', 'woonplaats', 'telefoon', 'email', 'belmoment'];

const json = (obj, status = 200) => new Response(JSON.stringify(obj), {
  status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
});

const schoon = (v, max) => String(v == null ? '' : v).replace(/\r/g, '').replace(/[\u0000-\u0008\u000b-\u001f]/g, ' ').trim().slice(0, max);
const regel = (v, max) => schoon(v, max).replace(/\n+/g, ' ');

function b64(tekst) {
  const bytes = new TextEncoder().encode(tekst);
  let bin = '';
  for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode(...bytes.subarray(i, i + 0x8000));
  return btoa(bin);
}

async function verstuur(env, { onderwerp, tekst, antwoordAan }) {
  const socket = connect({ hostname: env.SMTP_HOST || 'smtp.migadu.com', port: 465 }, { secureTransport: 'on' });
  const schrijver = socket.writable.getWriter();
  const lezer = socket.readable.getReader();
  const enc = new TextEncoder();
  const dec = new TextDecoder();
  let buffer = '';
  async function lees() {
    for (;;) {
      if (buffer.endsWith('\r\n')) {
        const regels = buffer.split('\r\n');
        if (/^\d{3} /.test(regels[regels.length - 2])) { const uit = regels[regels.length - 2]; buffer = ''; return uit; }
      }
      const { value, done } = await lezer.read();
      if (done) throw new Error('verbinding gesloten');
      buffer += dec.decode(value, { stream: true });
    }
  }
  async function stap(opdracht, verwacht) {
    if (opdracht !== null) await schrijver.write(enc.encode(opdracht + '\r\n'));
    const antwoord = await lees();
    if (!antwoord.startsWith(String(verwacht))) throw new Error('smtp ' + verwacht + ': ' + antwoord.slice(0, 60));
  }
  try {
    await stap(null, 220);
    await stap('EHLO rustiggeregeld.nl', 250);
    await stap('AUTH LOGIN', 334);
    await stap(btoa(env.SMTP_USER), 334);
    await stap(b64(env.SMTP_PASS), 235);
    await stap('MAIL FROM:<' + env.SMTP_USER + '>', 250);
    await stap('RCPT TO:<' + NAAR + '>', 250);
    await stap('DATA', 354);
    const kop = [
      'From: =?UTF-8?B?' + b64('Website Rustig geregeld') + '?= <' + env.SMTP_USER + '>',
      'To: <' + NAAR + '>',
      antwoordAan ? 'Reply-To: <' + antwoordAan + '>' : null,
      'Subject: =?UTF-8?B?' + b64(onderwerp) + '?=',
      'Date: ' + new Date().toUTCString().replace('GMT', '+0000'),
      'Message-ID: <' + crypto.randomUUID() + '@rustiggeregeld.nl>',
      'MIME-Version: 1.0',
      'Content-Type: text/plain; charset=utf-8',
      'Content-Transfer-Encoding: base64',
    ].filter(Boolean).join('\r\n');
    const inhoud = b64(tekst).replace(/(.{76})/g, '$1\r\n');
    await stap(kop + '\r\n\r\n' + inhoud + '\r\n.', 250);
    await schrijver.write(enc.encode('QUIT\r\n'));
  } finally {
    try { await socket.close(); } catch (e) { /* al dicht */ }
  }
}

export async function onRequestPost({ request, env }) {
  if (!env.SMTP_USER || !env.SMTP_PASS) return json({ ok: false, reden: 'niet-ingesteld' }, 503);
  let d;
  try {
    const ruw = await request.text();
    if (ruw.length > 20000) return json({ ok: false, reden: 'te-groot' }, 413);
    d = JSON.parse(ruw);
  } catch (e) { return json({ ok: false, reden: 'ongeldig' }, 400); }
  if (!d || typeof d !== 'object') return json({ ok: false, reden: 'ongeldig' }, 400);
  // Vangnet tegen robots: onzichtbaar veld gevuld, of binnen 4 seconden verstuurd.
  if (schoon(d.website, 50) || Number(d.duur) < 4) return json({ ok: true });

  const v = {};
  for (const k of VELDEN) v[k] = k === 'dringend' ? schoon(d[k], 3000) : regel(d[k], 300);
  const email = /^[^\s<>@,;]+@[^\s<>@,;]+\.[^\s<>@,;]+$/.test(v.email) ? v.email : '';
  if (!v.naam || (!v.telefoon && !email)) return json({ ok: false, reden: 'onvolledig' }, 400);

  const s = (x) => x || '-';
  const tekst = [
    'NIEUWE AANVRAAG VIA DE WEBSITE',
    '',
    'DEEL 1 - CONTACTGEGEVENS (niet delen met AI)',
    'Naam: ' + s(v.naam),
    'Woonplaats: ' + s(v.woonplaats),
    'Telefoon: ' + s(v.telefoon),
    'E-mail: ' + s(email || v.email),
    'Bellen op: ' + s(v.belmoment),
    '',
    '----------------------------------------',
    'DEEL 2 - VOOR DE VOORBEREIDING (zonder naam en adres)',
    'Voor wie: ' + s(v.voorwie),
    'Weet de ander ervan: ' + s(v.toestemming),
    'Hulp bij: ' + s(v.hulp),
    'Instantie: ' + s(v.instantie),
    'Datum op brief of rekening: ' + s(v.datum),
    'Wat het dringendst is:',
    s(v.dringend),
    '',
  ].join('\n');

  try {
    await verstuur(env, { onderwerp: 'Aanvraag kennismaking via de website', tekst, antwoordAan: email });
    return json({ ok: true });
  } catch (e) {
    console.log('aanvraag mislukt: ' + (e && e.message));
    return json({ ok: false, reden: 'verzenden', detail: String((e && e.message) || e).slice(0, 120) }, 500);
  }
}
