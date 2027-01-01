#!/usr/bin/env python3
"""Baut den Comic "Wozu ein eigener Server?" in beiden Sprachen.

Figuren, Bausteine und Gestaltung kommen aus dem Bauskript des Loop-Specials, das
hier nur gelesen wird. Ändert sich dort das Aussehen, ändert es sich hier mit.

    python3 build.py   schreibt server-comic.html und server-comic-en.html
"""
import sys
import pathlib
HIER = pathlib.Path(__file__).resolve().parent
# im Arbeitsordner heißt der Nachbar loop-anleitung, im Repo loop-comic
QUELLE = next(p for n in ("loop-anleitung", "loop-comic")
              if (p := HIER.parent / n / "build.py").exists())
_t = QUELLE.read_text(encoding="utf-8")
_kopf, _rest = _t.split("# --- 1: Titel ---", 1)
_bau = "def bubbles(q, a):" + _rest.split("def bubbles(q, a):", 1)[1].split("gewuenscht = [", 1)[0]
__file__ = str(QUELLE)          # damit die Schriften gefunden werden
exec(_kopf)

# ------------------------------------------------------- eigene Zeichnungen ---
def server(w=190, mond=False):
    m = ('<path d="M196 14 a26 26 0 1 0 22 40 a21 21 0 0 1 -22 -40z" fill="#f3c94b" stroke="#141414" stroke-width="3"/>'
         if mond else "")
    fach = "".join(f'<rect x="30" y="{y}" width="140" height="42" rx="6" class="sk"/>'
                   f'<circle cx="48" cy="{y+21}" r="5" fill="#2a7a3a"/><circle cx="64" cy="{y+21}" r="5" fill="{f}"/>'
                   f'<path d="M92 {y+15} h62 M92 {y+27} h62" class="ln" stroke-width="2.6"/>'
                   for y, f in ((48, "#d97b20"), (98, "#2a7a3a"), (148, "#1a3a8f")))
    return f'''<svg viewBox="0 0 230 215" style="width:{w}px;flex:0 0 auto"><g class="ink">
<rect x="18" y="36" width="164" height="166" rx="10" class="sk"/>{fach}{m}
<g class="hatch"><line x1="14" y1="210" x2="60" y2="210"/><line x1="130" y1="210" x2="190" y2="210"/></g></g></svg>'''

def laptop(w=190, zu=False):
    if zu:
        k = ('<path d="M26 120 h168 l10 16 h-188z" class="sk"/><path d="M30 108 h160 q6 0 6 12 h-172 q0 -12 6 -12z" class="sk"/>'
             '<text x="96" y="88" class="mlabel" style="font-size:34px">z</text><text x="120" y="66" class="mlabel" style="font-size:44px">z</text>'
             '<text x="150" y="40" class="mlabel" style="font-size:54px">z</text>')
    else:
        k = ('<rect x="40" y="16" width="140" height="92" rx="8" class="sk"/><circle cx="92" cy="54" r="5" fill="#141414"/>'
             '<circle cx="128" cy="54" r="5" fill="#141414"/><path d="M90 74 q20 16 40 0" class="ln"/>'
             '<path d="M26 112 h168 l12 20 h-192z" class="sk"/>')
    return f'<svg viewBox="0 0 220 145" style="width:{w}px;flex:0 0 auto"><g class="ink">{k}</g></svg>'

def handy(w=74):
    return f'''<svg viewBox="0 0 90 150" style="width:{w}px;flex:0 0 auto"><g class="ink">
<rect x="8" y="6" width="74" height="138" rx="13" class="sk"/><rect x="17" y="24" width="44" height="18" rx="8" fill="#dfe6f7" stroke="#1a3a8f" stroke-width="2.5"/>
<rect x="29" y="52" width="44" height="28" rx="8" fill="#141414"/><rect x="17" y="90" width="36" height="18" rx="8" fill="#dfe6f7" stroke="#1a3a8f" stroke-width="2.5"/>
<path d="M36 132 h18" class="ln"/></g></svg>'''

def zeit(uhr, was, farbe):
    return f'<div class="zeit"><b class="c-{farbe}">{uhr}</b><span>{was}</span></div>'

# ------------------------------------------------------------------- Seiten ---
panel("Titel", None, None, f'''<div class="cover">
<div class="cover-bubbles">
  <div class="titel">Wozu ein eigener Server?</div>
  <div class="bubble b-tail-l" style="max-width:600px">Ich zahle doch schon für&nbsp;Claude. Warum soll ich jetzt noch einen Server <b>dazu</b>&nbsp;mieten?</div>
</div>
<div class="cover-stage">{human("confused")}
  <div class="cloud"><span class="q">?</span>{server(200, True)}</div>
  <div class="right-of-stage">
    <div class="bubble b-tail-r">Weil ich sonst Feierabend habe, sobald du den Laptop&nbsp;zuklappst.</div>{bean("point")}
  </div></div></div>''', num=False)

panel("Kollege und Schreibtisch",
  "Also: Was kaufe ich da&nbsp;eigentlich?",
  ["Dein Abo bezahlt den <b>Kollegen</b>. Der Server ist sein <b>Schreibtisch</b>: ein kleiner Mietrechner im Internet, der nie&nbsp;ausgeht.",
   "Ohne Schreibtisch arbeite ich bei dir mit, solange du da bist. Mit Schreibtisch habe ich einen festen Platz, mit meinen Unterlagen und Werkzeugen."],
  breit(human("think",.78), bean("right",.78),
    f'<div class="chain gross">{chip("Claude-Abo","blue",sub="der Kollege")}<div class="arw">+</div>{chip("Server","orange",sub="sein Schreibtisch")}<div class="arw">=</div>{chip("Assistent","green",sub="immer im Dienst")}</div>',
    server(165),
    '<div class="cap">etwa 6&#8211;13&nbsp;€ im Monat, also 20 bis 45&nbsp;Cent am&nbsp;Tag</div>'))

panel("Laptop",
  "Claude läuft doch auch auf meinem&nbsp;Laptop!",
  ["Stimmt, und solange du davorsitzt, ist das&nbsp;prima.",
   "Aber klapp ihn mal zu. Dann schlafe ich auch, mitten im Satz. Der Server hat keinen Deckel. Du gibst mir etwas auf, steckst das Handy ein, und ich mache&nbsp;weiter."],
  f'''<div class="stage-wide"><div class="half"><div class="half-title t-red">Laptop zu</div>{laptop(230, True)}
<div class="cap c-red">Aufgabe bleibt liegen</div>{human("confused",.66)}</div><div class="divider"></div>
<div class="half"><div class="half-title t-green">Server an</div>{server(200, True)}
<div class="cap c-green">Aufgabe läuft weiter</div>{bean("thumbs",.66)}</div></div>''')

panel("Nacht",
  "Und was machst du da die ganze&nbsp;Nacht?",
  ["Das hier. Nicht ausgedacht, sondern ein Auszug aus meinem echten&nbsp;Dienstplan.",
   "Vieles davon sind kleine Programme, die ich <b>einmal</b> geschrieben habe. Die laufen von allein. Nur wenn ich selbst lese oder schreibe, zählt das zum&nbsp;Abo."],
  breit(human("happy",.7), bean("hips",.7),
    '<div class="plan">'
    + zeit("stündlich", "Ist Post da? Lesen, einordnen, beantworten", "blue")
    + zeit("3:15", "Alles verschlüsselt auf einen zweiten Rechner sichern", "green")
    + zeit("6:10", "Nachrichten zu deinen Themen zusammenfassen", "orange")
    + zeit("7:35", "Nachsehen, ob das Ladegerät wieder lieferbar ist", "red")
    + zeit("alle 2 Wochen", "Spielt die Lieblingsband endlich in der Nähe?", "blue")
    + '</div>',
    '<div class="cap c-green">Du schläfst. Aufs Handy kommt nur, was wichtig&nbsp;ist.</div>'))

panel("Sofa",
  "Muss ich dafür am Computer&nbsp;sitzen?",
  ["Nein. Du schreibst mir in der Claude-App, vom Sofa, aus der Bahn oder an der&nbsp;Supermarktkasse.",
   "Die Arbeit passiert auf dem Server. Dein Handy ist nur das <b>Funkgerät</b>. Abends am PC geht dasselbe Gespräch&nbsp;weiter."],
  breit(human("point",.74), bean("thumbs",.74),
    f'<div class="mini-row" style="gap:26px">{handy(92)}<div class="arw">&#8594;</div>{server(170)}<div class="arw">&#8594;</div>{chip("fertig","green",big=True)}</div>',
    f'<div class="mini-row">{chip("&#8222;Such uns eine Reise.&#8220;","blue")}{chip("&#8222;Leg das PDF ab.&#8220;","orange")}{chip("&#8222;Entwirf den Brief.&#8220;","red")}{chip("&#8222;Bau mir eine Webseite.&#8220;","green")}</div>'))

panel("Gedächtnis",
  "Und morgen erkläre ich dir wieder alles von&nbsp;vorn?",
  ["Eben nicht. Ich führe Notizen: was du magst, was schiefging, wo wir stehen&nbsp;geblieben&nbsp;sind.",
   "Notizen kann ich auch auf dem Laptop führen. Auf dem Server liegt aber alles an <b>einem</b> Ort, egal von wo du schreibst. Und jedes Werkzeug, das ich baue, ist beim nächsten Mal schon&nbsp;da."],
  breit(human("think",.74), bean("point",.74),
    f'<div class="chain gross">{chip("Woche 1","red",sub="erklären")}{AR}{chip("Monat 1","orange",sub="kurz zurufen")}{AR}{chip("Monat 6","green",sub="&#8222;wie letztes Mal&#8220;")}</div>',
    row(doc("Notizen","blue"), doc("Werkzeuge","orange"), doc("Projekte","green")),
    '<div class="cap">Damit nichts verloren geht, richtest du dazu eine nächtliche Sicherung&nbsp;ein.</div>'))

panel("Ergebnis",
  "Schön. Aber werden die <b>Antworten</b> dadurch&nbsp;besser?",
  ["Ja, und das ist der eigentliche Gewinn. Im normalen Chat kenne ich deine Frage, ein paar Notizen über dich und was du&nbsp;hochlädst.",
   "Hier kann ich nachschlagen: was ihr letztes Mal gemacht habt, was dir wichtig war, was in deinen Unterlagen steht. Gleiches Modell, gleiche Frage, <b>andere&nbsp;Antwort</b>."],
  breit(human("point",.62), bean("thumbs",.62),
    chip("&#8222;Plan uns ein langes Wochenende.&#8220;","blue",big=True),
    '''<div class="vergleich"><div class="antwort c-red"><b>Chat ohne Vorwissen</b>
<p>&#8222;Gern! Hier sind zehn beliebte Ziele. Wie viele seid ihr? Wann? Was mögt&nbsp;ihr?&#8220;</p></div>
<div class="antwort c-green"><b>Assistent auf dem Server</b>
<p>&#8222;Der Brückentag im Mai passt. Zug ab eurem Bahnhof, Zimmer für vier. Diesmal ohne Straßenlärm, der hat euch letztes Mal&nbsp;gestört.&#8220;</p></div></div>''',
    '<div class="cap c-green">Die eine Antwort ist richtig. Die andere ist für&nbsp;dich.</div>'))

panel("Dateien",
  "Dafür müssen meine Unterlagen aber alle ins&nbsp;Internet?",
  ["Sie liegen auf <b>deinem</b> Server, in deinen Ordnern. Du bestimmst, was dort landet, wer hineinkommt und wann etwas gelöscht&nbsp;wird.",
   "Ehrlich dazu: Was ich <b>lese</b>, geht zur Verarbeitung an Anthropic. Auch unser Gespräch wird dort gespeichert, damit Handy und PC es zeigen. Also leg nur hin, was ich sehen&nbsp;darf."],
  breit(human("think",.66), bean("right",.66),
    f'<div class="mini-row" style="gap:16px">{col(row(doc("Verträge","blue"), doc("Briefe","orange")), row(doc("Reisen","green"), doc("Projekte","red")))}<div class="arw">&#8594;</div>{server(165)}</div>',
    f'<div class="chain gross">{chip("alles liegt bei dir","green")}{AR}{chip("nur das Nötige","orange",sub="geht an Anthropic")}{AR}{chip("passende Antwort","blue")}</div>',
    '<div class="cap">kein Hochladen vor jeder Frage, kein Suchen nach der letzten&nbsp;Fassung</div>'))

panel("Mail und Webseite",
  "Und was kommt am Ende dabei&nbsp;heraus? Wieder nur&nbsp;Text?",
  ["Nein, fertige Sachen. Richte mir ein eigenes <b>Postfach</b> ein, dann schreibe und beantworte ich Mails. Gib mir Platz auf einer <b>Webseite</b>, dann stelle ich Ergebnisse gleich&nbsp;online.",
   "Auch dieser Comic ist so entstanden: gezeichnet, geprüft und gedruckt auf dem&nbsp;Server."],
  breit(human("happy",.7), bean("point",.7),
    f'<div class="chain gross">{chip("dein Auftrag","blue",sub="ein Satz vom Handy")}{AR}{chip("Assistent","orange",sub="kennt dich und deine Dateien")}{AR}{chip("Ergebnis","green",sub="fertig zum Benutzen")}</div>',
    f'<div class="mini-row">{chip("Mail verschickt","blue")}{chip("Webseite online","green")}{chip("PDF gedruckt","red")}{chip("Reiseangebot gebaut","orange")}{chip("Dokument abgelegt","blue")}</div>',
    '<div class="cap">Postfach und Webseite sind Extras. Du richtest sie ein, wann du&nbsp;willst.</div>'))

panel("Cloud",
  "Geht das nicht auch in der Cloud, ganz ohne&nbsp;Server?",
  ["Doch, und für manche reicht das völlig. Eine Zusammenfassung jeden Morgen? Nimm die&nbsp;Cloud.",
   "Der Server lohnt sich, wenn etwas <b>bleiben</b> soll: eigene Dateien, eigene Programme, eigene Zeitpläne. Dort richtest du alles ein, wie du es&nbsp;willst."],
  f'''<div class="stage-wide three"><div class="half"><div class="half-title t-orange">Laptop</div>{laptop(150)}
{chip("deine Dateien","orange")}{chip("nur wenn er an ist","orange")}<div class="cap c-orange">zum Mitarbeiten</div></div><div class="divider"></div>
<div class="half"><div class="half-title">Cloud</div><svg viewBox="0 0 160 105" style="width:150px"><path d="M40 88 q-30 0 -28 -26 q2 -20 24 -20 q6 -30 38 -28 q26 2 32 26 q36 -4 38 24 q0 24 -28 24z" class="wolke"/></svg>
{chip("Laptop darf aus sein","blue")}{chip("kein fester Platz","blue")}<div class="cap c-blue">für einzelne Aufgaben</div></div><div class="divider"></div>
<div class="half"><div class="half-title t-green">Server</div>{server(125)}
{chip("immer an","green")}{chip("alles bleibt da","green")}<div class="cap c-green">für den Dauerbetrieb</div></div></div>''')

panel("Haken",
  "Klingt zu gut. Wo ist der&nbsp;Haken?",
  ["Ein paar gibt es. Der Aufbau dauert etwa <b>75&nbsp;Minuten</b>, und danach gehört der Server dir, samt&nbsp;Verantwortung.",
   "Und ich mache Fehler. Gib mir also nur, was ich wirklich brauche, und behalte das letzte Wort bei Geld, Terminen und&nbsp;Zusagen."],
  breit(human("confused",.74), bean("hips",.74),
    f'<div class="mini-row">{chip("Tür abschließen","red",sub="Schlüssel statt Passwort")}{chip("Updates","orange",sub="alle paar Wochen")}{chip("Sicherung","blue",sub="auf einen anderen Rechner")}</div>',
    f'{chip("Claude-Abo bleibt nötig","red",sub="Pro, Max oder Ultra. Der Server kommt obendrauf.")}',
    '<div class="cap">Wie es geht, steht im zweiten Heft: &#8222;Dein eigener KI-Server-Assistent&#8220;.</div>'))

panel("Für wen",
  "Und? Lohnt es sich für&nbsp;mich?",
  ["Kommt darauf an. Fragst du mich nur ab und zu etwas, spar dir das&nbsp;Geld.",
   "Denkst du aber öfter <i>&#8222;das müsste mal jemand machen&#8220;</i>, dann ja. Miete den Server erst mal für <b>einen Monat</b> und probier es&nbsp;aus."],
  f'''<div class="finale"><div class="fin-figs">{human("happy")}<div class="bulb">&#128161;</div>{bean("thumbs")}</div>
<div class="fin-box">
<div class="fin-line"><b>Nein</b> &#8211; du stellst nur gelegentlich eine Frage</div>
<div class="fin-line"><b>Nein</b> &#8211; du willst dich um gar nichts kümmern</div>
<div class="fin-line"><b>Ja</b> &#8211; du willst Ergebnisse, die zu dir passen</div>
<div class="fin-line"><b>Ja</b> &#8211; Dinge sollen laufen, während du schläfst</div>
<div class="fin-line"><b>Ja</b> &#8211; du willst vom Handy aus echte Arbeit abgeben</div>
<div class="fin-line"><b>Ja</b> &#8211; du hast Lust, dir etwas Eigenes aufzubauen</div></div>
<div class="zitat">&#8222;Für mich war das, gelinde gesagt, wirklich&nbsp;lebensverändernd.&#8220;<small>Christian, hat so einen&nbsp;Server</small></div></div>''')

exec(_bau)
CSS = '''
.titel { font-family:'CV'; font-weight:700; font-size:74px; line-height:1; color:#1a3a8f; text-align:center; }
.chain.gross .chip { font-size:27px; padding:9px 18px 11px; } .chain.gross { gap:12px; } .chain.gross .arw { font-size:36px; }
.plan { display:flex; flex-direction:column; gap:11px; width:100%; }
.zeit { display:flex; align-items:center; gap:16px; font-size:24px; }
.zeit b { flex:0 0 165px; font-weight:400; border:3px solid; border-radius:8px; text-align:center; padding:4px 6px 7px; background:#fff; }
.vergleich { display:flex; gap:16px; width:100%; align-items:stretch; }
.antwort { flex:1; border:3px solid; border-radius:12px; padding:10px 16px 12px; }
.antwort b { font-weight:400; font-size:23px; } .antwort p { margin:6px 0 0; font-size:22px; line-height:1.28; color:#141414; }
.wolke { fill:#fff; stroke:#141414; stroke-width:3.4; stroke-linejoin:round; }
.zitat { font-family:'CV'; font-weight:700; font-size:36px; line-height:1.1; text-align:center; color:#c26a12; }
.zitat small { display:block; font-family:'PH'; font-weight:400; font-size:19px; color:#555; margin-top:6px; }
'''
HTML = HTML.replace("</style>", CSS + "</style>", 1).replace("<title>Loop Engineering</title>", "<title>Wozu ein eigener Server?</title>", 1)
(HIER / "server-comic.html").write_text(HTML, encoding="utf-8")

sys.path.insert(0, str(QUELLE.parent))      # i18n.py liegt beim Loop-Special
sys.path.insert(0, str(HIER))               # texte_en.py liegt hier und geht vor
import i18n, texte_en
en, fehlt = i18n.uebersetze(HTML, texte_en.TEXTE)
if fehlt:
    print("FEHLENDE ÜBERSETZUNGEN (texte_en.py):")
    for f in fehlt:
        print("   ", repr(f))
    sys.exit(1)
en = (en.replace('<html lang="de">', '<html lang="en">', 1)
        .replace("<title>Wozu ein eigener Server?</title>", f"<title>{texte_en.TITEL}</title>", 1))
(HIER / "server-comic-en.html").write_text(en, encoding="utf-8")
print(f"geschrieben: server-comic.html und server-comic-en.html ({len(P)} Seiten)")
