"""Erzeugt die Verkaufsseiten /budget/ und /antrag-hilfe/ (gemeinsames Layout).
Aufruf im Repo-Ordner:  python3 tools/build_shop.py
Preis und Digistore24-ID kommen zur Laufzeit aus data/produkte.json (Admin-Panel)."""

def fill(s, **kw):
    for k, v in kw.items():
        s = s.replace('{' + k + '}', v)
    return s

HEAD = '''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="canonical" href="https://stehtdirzu.de{path}">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#ffd84a">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="stehtdirzu.de">
<meta property="og:title" content="{ogt}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://stehtdirzu.de{path}">
<meta property="og:image" content="https://stehtdirzu.de{img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/fonts/manrope-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>
@font-face{font-family:Manrope;font-style:normal;font-weight:400 800;font-display:swap;src:url(/fonts/manrope-latin.woff2) format("woff2")}
:root{color-scheme:light dark;--bg:light-dark(#fff,#101418);--ink:light-dark(#101418,#eef1f4);--mute:light-dark(#56626d,#a2adb7);--line:light-dark(#dfe4e8,#2a343e);--card:light-dark(#f5f7f9,#171d23);--y:#ffd84a}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.6 Manrope,system-ui,sans-serif}
.wrap{max-width:1080px;margin:0 auto;padding:clamp(20px,4vw,48px) max(5vw,16px) 48px}
.brand{display:inline-flex;align-items:center;gap:10px;font-weight:800;font-size:20px;color:var(--ink);text-decoration:none;margin-bottom:28px}.brand .tld{color:var(--mute);font-weight:600;margin-left:-10px}.mark{width:36px;height:36px}
.top{display:grid;gap:36px;align-items:center}
@media(min-width:900px){.top{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}}
h1{font-size:clamp(34px,5.5vw,52px);line-height:1.06;margin:0 0 14px;font-weight:800;letter-spacing:-.025em;text-wrap:balance}
h2{font-size:24px;margin:44px 0 12px;font-weight:800}
.lead{font-size:20px;color:var(--mute);margin:0 0 22px}
.buy{display:flex;gap:18px;align-items:center;flex-wrap:wrap}
.price{font-size:34px;font-weight:800;letter-spacing:-.02em;line-height:1.1}
.price small{display:block;font-size:14px;font-weight:600;color:var(--mute);letter-spacing:0}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:60px;padding:10px 26px;border-radius:14px;background:var(--ink);color:var(--bg);font-weight:800;font-size:20px;text-decoration:none;border:0}
.btn[aria-disabled=true]{background:var(--line);color:var(--mute);cursor:default}
.note{font-size:15px;color:var(--mute);margin-top:12px}
.shot{width:100%;height:auto;border-radius:18px;border:2px solid var(--line);display:block}
.card{background:var(--y);color:#101418;border-radius:22px;padding:28px}
.card ol{margin:0;padding-left:22px;font-weight:700}.card li{margin:8px 0}.card small{display:block;font-weight:500}
.feat{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));margin:0;padding:0;list-style:none}
.feat li{border:2px solid var(--line);border-radius:16px;padding:16px 18px}.feat b{display:block;font-size:18px;margin-bottom:4px}.feat span{color:var(--mute);font-size:16px}
.steps{counter-reset:s;list-style:none;padding:0;margin:0;display:grid;gap:10px}
.steps li{counter-increment:s;display:grid;grid-template-columns:40px 1fr;gap:12px;align-items:start}
.steps li::before{content:counter(s);display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:var(--ink);color:var(--bg);font-weight:800}
details{border-top:1px solid var(--line);padding:4px 0}summary{cursor:pointer;font-weight:700;min-height:48px;display:flex;align-items:center}details p{color:var(--mute);margin:0 0 12px}
.foot{border-top:1px solid var(--line);margin-top:48px;padding-top:12px;display:flex;flex-wrap:wrap;gap:6px 20px;font-size:15px;color:var(--mute)}.foot a{color:var(--mute);min-height:44px;display:inline-flex;align-items:center}
a:focus-visible{outline:3px solid var(--y);outline-offset:2px}
</style>
</head>
<body>
<main class="wrap">
<a class="brand" href="/"><svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="16" fill="#ffd84a"/><g fill="none" stroke="#101418" stroke-width="5.5" stroke-linecap="round"><path d="M44.6 21.4 A15 15 0 1 0 44.6 42.6"/><path d="M14 28.5 H35 M14 36 H32"/></g></svg>stehtdirzu<span class="tld">.de</span></a>
'''

BUY = '''<div class="buy"><div class="price"><span data-preis>{preis}</span><small>einmalig, kein Abo</small></div><a class="btn" data-kaufen aria-disabled="true">Bald erhältlich</a></div>
<p class="note">Kauf und Zahlung über Digistore24 (Vertragspartner) – dort findest du AGB, Widerrufsbelehrung und Datenschutz.</p>'''

FOOT = '''<footer class="foot"><a href="/">Leistungs-Check</a><a href="/2027/">2027-Check</a><a href="/antrag-hilfe/">Antrag-Hilfe</a><a href="/budget/">Familien-Budget</a><a href="/impressum/">Impressum</a><a href="/datenschutz/">Datenschutz</a><span>© 2026 AKRK Webs</span></footer>
</main>
<script>
fetch('/data/produkte.json',{cache:'no-cache'}).then(r=>r.json()).then(all=>{const p=all['{key}'];if(!p)return;
  document.querySelectorAll('[data-preis]').forEach(e=>e.textContent=p.preis);
  if(p.aktiv&&/^\\d+$/.test(p.ds24))document.querySelectorAll('[data-kaufen]').forEach(a=>{a.href='https://www.digistore24.com/product/'+p.ds24;a.removeAttribute('aria-disabled');a.textContent='Jetzt kaufen';a.rel='noopener'});
}).catch(()=>{});
</script>
</body>
</html>
'''

budget = fill(HEAD, title='Familien-Budget: Wie viel darfst du heute ausgeben? | stehtdirzu.de', path='/budget/',
  desc='Haushaltsbuch für Familien in Deutschland: zeigt jeden Tag, wie viel du noch ausgeben darfst. Mit Töpfen, Sparzielen und Fristen für Wohngeld und Kinderzuschlag. Ohne Konto, ohne Abo.',
  ogt='Familien-Budget: Wie viel darfst du heute ausgeben?', img='/budget/vorschau.png') + '''<div class="top"><div>
<h1>Wie viel darfst du heute ausgeben?</h1>
<p class="lead">Das Familien-Budget sagt es dir jeden Tag mit einer einzigen Zahl. Einfach, ohne Konto, ohne Abo – deine Daten bleiben auf deinem Gerät.</p>
''' + fill(BUY, preis='4,99 €') + '''
</div><img class="shot" src="/budget/vorschau.png" width="1200" height="820" alt="Familien-Budget: oben groß „Heute darfst du noch ausgeben: 17,03 €“, darunter Ausgabe eintragen, Einnahmen, feste Kosten und Töpfe."></div>
<h2>Das kann das Familien-Budget</h2>
<ul class="feat">
<li><b>Eine Zahl für heute</b><span>Wie viel Geld du heute noch ausgeben kannst, ohne dass es am Monatsende knapp wird.</span></li>
<li><b>Ausgaben in 5 Sekunden</b><span>Betrag, Topf, fertig. Kein Kassenbon-Scannen, keine Bank-Verbindung.</span></li>
<li><b>Töpfe für den Alltag</b><span>Lebensmittel, Kinder, Drogerie, Freizeit … mit Balken, die zeigen, wie viel noch drin ist.</span></li>
<li><b>Einnahmen mit Leistungen</b><span>Lohn, Kindergeld, Kinderzuschlag, Wohngeld, Unterhalt – mit einem Klick angelegt.</span></li>
<li><b>Sparziele</b><span>Notgroschen, Klassenfahrt, Waschmaschine – und wie viel du dafür jeden Monat zurücklegen musst.</span></li>
<li><b>Fristen nicht verpassen</b><span>Wohngeld neu beantragen, Kinderzuschlag verlängern, Krankenkasse prüfen – direkt in deinen Kalender.</span></li>
<li><b>Monatsübersicht</b><span>Alle Ausgaben als Liste, als Tabelle (CSV) oder zum Ausdrucken.</span></li>
<li><b>Privat</b><span>Kein Konto, keine Werbung, kein Internet nötig. Mit Sicherung zum Mitnehmen auf ein neues Gerät.</span></li>
</ul>
<h2>So bekommst du es</h2>
<ol class="steps">
<li>Auf „Jetzt kaufen“ tippen und bei Digistore24 bezahlen.</li>
<li>Du bekommst sofort einen Download-Link per E-Mail.</li>
<li>Die Datei „Familien-Budget.html“ öffnen – sie läuft in deinem Browser, auch ohne Internet.</li>
</ol>
<h2>Häufige Fragen</h2>
<details><summary>Auf welchen Geräten läuft es?</summary><p>Am besten am Computer (Windows oder Mac) in Chrome, Edge, Firefox oder Safari. Auf dem Handy ist das Öffnen von Dateien je nach Gerät eingeschränkt – darum empfehlen wir den Computer.</p></details>
<details><summary>Wo sind meine Daten?</summary><p>Nur in deinem Browser auf deinem Gerät. Wir sehen nichts davon. Mit „Sicherung speichern“ kannst du eine Kopie machen und auf einem anderen Gerät laden.</p></details>
<details><summary>Ist das ein Abo?</summary><p>Nein. Du zahlst einmal und behältst die Datei.</p></details>
<details><summary>Brauche ich eine Bank-Verbindung?</summary><p>Nein. Du trägst Ausgaben selbst ein. Das dauert ein paar Sekunden und hilft, bewusster auszugeben.</p></details>
''' + fill(FOOT, key='budget')

antrag = fill(HEAD, title='Antrag-Hilfe: Kindergeld, Kinderzuschlag, Wohngeld, Grundsicherung | stehtdirzu.de', path='/antrag-hilfe/',
  desc='Schritt-für-Schritt-Anleitungen in einfacher Sprache für die Anträge auf Kindergeld, Kinderzuschlag, Wohngeld und Grundsicherung – mit Checklisten, häufigen Fehlern und Vorlage für den Widerspruch.',
  ogt='Antrag-Hilfe: Anträge Schritt für Schritt ausfüllen', img='/og-image.png') + '''<div class="top"><div>
<h1>Anträge ausfüllen, ohne zu verzweifeln</h1>
<p class="lead">Schritt-für-Schritt-Anleitungen in einfacher Sprache für Kindergeld, Kinderzuschlag, Wohngeld und Grundsicherung. Mit Checklisten, typischen Fehlern und einer Vorlage für den Widerspruch.</p>
''' + fill(BUY, preis='9,99 €') + '''
</div><div class="card"><ol>
<li>So nutzt du die Antrag-Hilfe<small>Tipps, die für jeden Antrag gelten</small></li>
<li>Kindergeld<small>Familienkasse</small></li>
<li>Kinderzuschlag<small>Familienkasse</small></li>
<li>Wohngeld<small>Wohngeldstelle deiner Stadt</small></li>
<li>Grundsicherung<small>Jobcenter</small></li>
</ol></div></div>
<h2>In jeder Anleitung</h2>
<ul class="feat">
<li><b>Für wen ist das?</b><span>In ein paar Zeilen: Lohnt sich der Antrag für dich?</span></li>
<li><b>Unterlagen-Checkliste</b><span>Zum Abhaken – damit nichts fehlt und nichts zurückkommt.</span></li>
<li><b>Schritt für Schritt</b><span>Durch den Antrag in der Reihenfolge des Formulars, in einfachen Worten.</span></li>
<li><b>Häufige Fehler</b><span>Die Fehler, wegen denen Anträge lange liegen bleiben.</span></li>
<li><b>Fristen</b><span>Wann du neu beantragen musst und was nach dem Antrag passiert.</span></li>
<li><b>Wenn der Bescheid falsch ist</b><span>Wie ein Widerspruch geht – mit Vorlage zum Ausfüllen.</span></li>
</ul>
<h2>So bekommst du sie</h2>
<ol class="steps">
<li>Auf „Jetzt kaufen“ tippen und bei Digistore24 bezahlen.</li>
<li>Du bekommst sofort einen Download-Link per E-Mail.</li>
<li>Die Anleitungen als PDF öffnen, am Handy lesen oder ausdrucken.</li>
</ol>
<h2>Häufige Fragen</h2>
<details><summary>Ist das eine Rechtsberatung?</summary><p>Nein. Die Antrag-Hilfe erklärt allgemein, wie die Anträge funktionieren – wie ein Ratgeber-Buch. Für deinen Einzelfall helfen kostenlos zum Beispiel Beratungsstellen der Sozialverbände, der Caritas oder der Diakonie.</p></details>
<details><summary>Gibt es die Formulare nicht kostenlos?</summary><p>Doch, die Formulare selbst sind kostenlos – die Links stehen auch in unserem kostenlosen Leistungs-Check. Die Antrag-Hilfe erklärt dir, wie du sie richtig ausfüllst.</p></details>
<details><summary>Wie aktuell ist das?</summary><p>Stand Dezember 2026. Wenn sich Regeln ändern, bringen wir die Anleitungen auf den neuen Stand.</p></details>
''' + fill(FOOT, key='antrag')

import os
os.makedirs('budget', exist_ok=True); os.makedirs('antrag-hilfe', exist_ok=True)
open('budget/index.html', 'w', encoding='utf-8').write(budget)
open('antrag-hilfe/index.html', 'w', encoding='utf-8').write(antrag)
print('ok')
