#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Liest die Slash-Befehls-Definitionen aus der installierten Claude-Code-Binaerdatei.

Vorgehen: Jede Stelle `type:"local"|"local-jsx"|"prompt"` ist der Anker einer
Befehlsdefinition. Von dort werden die Grenzen des umschliessenden Objektliterals
per Klammerzaehlung bestimmt; Name und Beschreibung werden nur auf der obersten
Ebene *dieses* Objekts gelesen. Das verhindert, dass Angaben aus Nachbarobjekten
in einen Eintrag wandern (minifizierter Code liegt dicht an dicht).

Die Beschreibung steht entweder als fester Text (`description:"..."`), als
Pfeilfunktion, als Getter (`get description(){...}`), der je nach Umgebung
verschiedene Texte zurueckgibt — dann werden alle Textbausteine gesammelt —
oder als Verweis auf eine Variable bzw. Funktion im selben oder einem
importierten Modul (siehe `_text_suchen` fuer die Liste der Bauformen).

Aufruf:  python3 extract_slash.py [version]
"""
import re, json, pathlib, sys, bisect

VERSION = sys.argv[1] if len(sys.argv) > 1 else "2.1.228"
BIN = pathlib.Path.home() / f".local/share/claude/versions/{VERSION}"
data = BIN.read_bytes().decode("utf-8", "replace")

TYPE = re.compile(r'type:"(local|local-jsx|prompt)"')
AUS = re.compile(r'^\s*(!1|false)\s*$')
MAX_OBJ = 4000


def klammer_bereich(text, pos):
    """Grenzen des Objektliterals, das die Stelle `pos` enthaelt."""
    tiefe, i = 0, pos - 1
    start = None
    while i >= 0 and pos - i < MAX_OBJ:
        c = text[i]
        if c == '}':
            tiefe += 1
        elif c == '{':
            if tiefe == 0:
                start = i
                break
            tiefe -= 1
        i -= 1
    if start is None:
        return None
    tiefe, j = 0, start + 1
    while j < len(text) and j - start < MAX_OBJ:
        c = text[j]
        if c == '{':
            tiefe += 1
        elif c == '}':
            if tiefe == 0:
                return text[start:j + 1]
            tiefe -= 1
        j += 1
    return None


def feld_oberste_ebene(obj, muster):
    """Sucht `muster` nur auf der obersten Ebene des Objekts (Tiefe 0).

    Die oeffnende Klammer von `obj` selbst wird uebersprungen, sonst laege der
    gesamte Inhalt auf Tiefe 1 und nichts wuerde gefunden.
    """
    tiefe = 0
    for m in re.finditer(r'[{}]|' + muster, obj[1:]):
        s = m.group(0)
        if s == '{':
            tiefe += 1
        elif s == '}':
            tiefe -= 1
        elif tiefe == 0 and m.lastindex:
            return m
    return None


# --------------------------------------------------- Textbausteine lesen --
# JavaScript kennt drei Schreibweisen fuer Text: "..." und '...' (Strings) und
# `...` (Vorlagen mit eingebetteten Ausdruecken `${...}`). Regulaere Ausdruecke
# reichen dafuer nicht: eine Vorlage kann in `${...}` weitere Vorlagen und
# Strings mit Backticks enthalten, und Beschreibungen sind laenger als 200
# Zeichen (die alte Grenze liess /code-review durchs Raster fallen). Deshalb ein
# kleiner zeichenweiser Leser, der `${...}` als Ganzes ueberspringt und durch
# "…" ersetzt - der Rest der Vorlage bleibt lesbar und vor allem von Fassung zu
# Fassung stabil, egal was der Ausdruck zur Laufzeit ergaebe.
IDENT = r'[A-Za-z_$][\w$]*'
MAX_TEXT = 6000


def _string_lesen(s, i):
    """s[i] ist " oder ' -> (Inhalt, Index hinter dem Literal)."""
    q, j, raus = s[i], i + 1, []
    while j < len(s) and j - i < MAX_TEXT:
        c = s[j]
        if c == '\\':
            raus.append(s[j:j + 2])
            j += 2
            continue
        if c == q:
            return "".join(raus), j + 1
        raus.append(c)
        j += 1
    return None, i + 1


def _template_lesen(s, i):
    """s[i] ist ` -> (Inhalt mit `${...}` als "…", Index hinter der Vorlage)."""
    j, raus = i + 1, []
    while j < len(s) and j - i < MAX_TEXT:
        c = s[j]
        if c == '\\':
            raus.append(s[j:j + 2])
            j += 2
            continue
        if c == '`':
            return "".join(raus), j + 1
        if c == '$' and s[j + 1:j + 2] == '{':
            tiefe, j = 1, j + 2
            while j < len(s) and tiefe and j - i < MAX_TEXT:
                c = s[j]
                if c == '`':
                    _, j = _template_lesen(s, j)
                    continue
                if c in '"\'':
                    _, j = _string_lesen(s, j)
                    continue
                if c == '{':
                    tiefe += 1
                elif c == '}':
                    tiefe -= 1
                j += 1
            # Als Escape-Folge, nicht als Zeichen: alle Texte laufen danach
            # durch entschluesseln(), das ein echtes "…" zu Zeichensalat machte.
            raus.append('\\u2026')
            continue
        raus.append(c)
        j += 1
    return None, i + 1


def _funktions_koerper(feld, pos):
    """`pos` steht direkt hinter der oeffnenden Klammer eines Rumpfs -> Inhalt.

    Klammern innerhalb von Strings und Vorlagen zaehlen nicht mit.
    """
    tiefe, j = 1, pos
    while j < len(feld) and tiefe and j - pos < 40000:
        c = feld[j]
        if c in '"\'':
            _, j = _string_lesen(feld, j)
            continue
        if c == '`':
            _, j = _template_lesen(feld, j)
            continue
        if c == '{':
            tiefe += 1
        elif c == '}':
            tiefe -= 1
        j += 1
    return feld[pos:j - 1]


def texte_aus(koerper):
    """Alle Textbausteine eines JS-Stuecks in Reihenfolge, kurze und technische
    (tengu_-Kennungen, Adressen) ausgesiebt."""
    raus, j = [], 0
    while j < len(koerper):
        c = koerper[j]
        if c in '"\'':
            t, j = _string_lesen(koerper, j)
        elif c == '`':
            t, j = _template_lesen(koerper, j)
        else:
            j += 1
            continue
        if t is None:
            continue
        t = t.strip()
        # Schwelle 8 statt frueher 12: "Exit the CLI" hat genau 12 Zeichen und
        # fiel sonst heraus, uebrig blieb der Sonderfall "Detach from this
        # background session". Vergleichswerte wie "live" bleiben draussen.
        if len(t) >= 8 and not t.startswith(("tengu_", "http")):
            raus.append(entschluesseln(t).strip())
    return raus


def getter_texte(obj, vor_position):
    """Textbausteine aus `get description(){ ... }` sammeln.

    Steht im Rumpf kein Text, sondern nur ein Aufruf (`return msr()`), liegt der
    Text in dieser Hilfsfunktion - so bei /ultrareview und /exit (2.1.260), deren
    Beschreibung je nach Umgebung wechselt. Dann der Funktion nachgehen.
    """
    g = re.search(r'get description\(\)\s*\{', obj)
    if not g:
        return []
    koerper = _funktions_koerper(obj, g.end())
    texte = texte_aus(koerper)
    if not texte:
        for fn in dict.fromkeys(re.findall(r'(' + IDENT + r')\(\)', koerper)):
            t = variable_aufloesen(fn, vor_position)
            if t:
                texte.append(t)
    return texte


VARCACHE = {}


def _text_suchen(bezeichner, feld, tiefe=0):
    """Text hinter einem Bezeichner in einem Modul-Ausschnitt finden.

    Bekannte Bauformen, alle in echten Fassungen aufgetreten:
      X="..."  /  X='...'          fester Text
      X=["...", "..."]             Array - der erste Eintrag ist die Kurzfassung
      X=`...${a}...`               Vorlage (Backticks), seit 2.1.260 bei /claude-code-docs
      X=Y+`...`  /  X=Y            Aliaskette - dem ersten Bezeichner nachgehen
      function X(){...return`...`} Funktion - der letzte Text im Rumpf (2.1.260:
                                   /code-review, /ultrareview, /exit)
    Mehrere Zuweisungen an denselben Bezeichner sind im Modul moeglich; die
    erste, die einen Text hergibt, zaehlt.
    """
    b = re.escape(bezeichner)
    for m in re.finditer(r'(?:var\s+|[,;{}\s])' + b + r'\s*=\s*(?!=)', feld):
        j = m.end()
        if feld[j:j + 1] == '[':
            j += 1 + len(feld[j + 1:j + 20]) - len(feld[j + 1:j + 20].lstrip())
        c = feld[j:j + 1]
        if c in '"\'':
            t, _ = _string_lesen(feld, j)
        elif c == '`':
            t, _ = _template_lesen(feld, j)
        elif tiefe < 3:
            w = re.match(IDENT + r'(?=\s*[+,;])', feld[j:j + 40])
            t = _text_suchen(w.group(0), feld, tiefe + 1) if w else None
        else:
            t = None
        if t and t.strip():
            return entschluesseln(t).strip()
    for m in re.finditer(r'function\s+' + b + r'\s*\([^)]{0,80}\)\s*\{', feld):
        koerper = _funktions_koerper(feld, m.end())
        tx = texte_aus(koerper)
        if not tx:
            continue
        if len(tx) == 1:
            return tx[0]
        # Mehrere Textstuecke im Rumpf sind entweder eine VERKETTUNG
        # (`return "a"+X+"b"`, so bei /design seit 2.1.266: alle Stuecke
        # gehoeren zu EINEM Satz) oder eine ALTERNATIVE (`return b?"a":"b"`,
        # so bei /exit, /ultrareview seit 2.1.260: nur eins gilt zur
        # Laufzeit). Ternary-Operator ausserhalb von Strings/Vorlagen
        # unterscheidet die Faelle: kein "?" -> Verkettung, alle Stuecke
        # gehoeren zusammen und werden wie bei einer Vorlage mit "…"
        # verbunden; sonst bleibt es bei "letztes Stueck zaehlt".
        ohne_text = re.sub(r'"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'|`(?:[^`\\]|\\.)*`',
                            '', koerper)
        if '?' not in ohne_text:
            return '…'.join(tx)
        return tx[-1]
    return ""


def variable_aufloesen(bezeichner, vor_position):
    """`description:kd` -> den Text hinter `kd='...'` (oder `function kd(){}`) suchen.

    Wie bei den Namen gilt seit 2.1.243: erst im eigenen Modul suchen, sonst
    greift man bei einbuchstabigen Bezeichnern einen fremden Text ab. Steht der
    Bezeichner nicht im Modul, ist er importiert - dann im Herkunftsmodul.
    """
    i = modul_von(vor_position)
    if i is None:
        return ""
    schluessel = (bezeichner, i)
    if schluessel in VARCACHE:
        return VARCACHE[schluessel]
    start, ende = modul_bereich(i)
    text = _text_suchen(bezeichner, data[start:ende])
    if not text:
        herkunft = IMPORTE[i].get(bezeichner)
        if herkunft:
            chunk, export = herkunft
            j, lokal = herkunft_modul(chunk, export)
            if j is not None and lokal:
                qstart, qende = modul_bereich(j)
                text = _text_suchen(lokal, data[qstart:qende])
    VARCACHE[schluessel] = text
    return text


def _objekt_feld_suchen(bezeichner, feldname, feld):
    """`X={description:"...",...}` im Ausschnitt finden und das Feld lesen."""
    b = re.escape(bezeichner)
    for m in re.finditer(r'(?:var\s+|[,;{}\s])' + b + r'\s*=\s*\{', feld):
        obj = klammer_bereich(feld, m.end())
        if not obj:
            continue
        f = feld_oberste_ebene(obj, re.escape(feldname) + r':"((?:[^"\\]|\\.)*)"')
        if f:
            return entschluesseln(f.group(1)).strip()
    return ""


def objekt_feld_aufloesen(bezeichner, feldname, vor_position):
    """`description:pKe.description` -> Text aus `pKe={description:"..."}`.

    Seit 2.1.332 (/stickers) steht die Beschreibung in einem eigenen
    Datenobjekt, oft in einem anderen Modul (importiert). Wie bei
    variable_aufloesen: erst im eigenen Modul, sonst im Herkunftsmodul.
    """
    i = modul_von(vor_position)
    if i is None:
        return ""
    start, ende = modul_bereich(i)
    text = _objekt_feld_suchen(bezeichner, feldname, data[start:ende])
    if not text:
        herkunft = IMPORTE[i].get(bezeichner)
        if herkunft:
            chunk, export = herkunft
            j, lokal = herkunft_modul(chunk, export)
            if j is not None and lokal:
                qstart, qende = modul_bereich(j)
                text = _objekt_feld_suchen(lokal, feldname, data[qstart:qende])
    return text


# Kurze Zuweisungen `VAR="wert"` einmalig einsammeln, MIT Position. Einzeln zu
# suchen waere unbezahlbar: die Datei hat ~300 Mio Zeichen und es gibt hunderte
# Bezeichner. Derselbe kurze Bezeichner (z.B. `$ne`) wird im minifizierten Bundle
# aber fuer VIELE unabhaengige Variablen in verschiedenen Modulen wiederverwendet -
# ein globales "letzter Treffer gewinnt" greift dann leicht daneben (so verschwand
# /artifact-capabilities am 23.08.2026 aus der Liste: seine echte Zuweisung
# `$ne="artifact-capabilities"` lag 18 Mio Zeichen VOR der Objektstelle, eine
# voellig fremde `$ne="trigger-hover"` aus einer UI-Bibliothek aber 14 Mio Zeichen
# DANACH - und gewann als letzter Fund im Dict. Deshalb je Bezeichner eine nach
# Position sortierte Liste vorhalten und bei Bedarf die naechste vorangehende
# Zuweisung vor der Objektstelle waehlen - Variablen sind an dieser Stelle im
# Bundle immer schon zugewiesen, eine nachfolgende ist zwangslaeufig ein anderer
# Gueltigkeitsbereich.
NAMEN_POS = {}
for m in re.finditer(r'([A-Za-z_$][\w$]{0,8})\s*=\s*["\']([a-z0-9][a-z0-9:_-]{1,30})["\']', data):
    NAMEN_POS.setdefault(m.group(1), []).append((m.start(), m.group(2)))


# ------------------------------------------------------------ Module --------
# Seit 2.1.243 ist das Bundle nicht mehr ein durchgehender Block, sondern in
# Module ("chunks") zerlegt, die sich gegenseitig importieren:
#
#   import{Ofb as Qe}from"/$bunfs/root/chunk-vtt3ymv6.js";  ...  {name:Qe,...}
#
# `Qe` ist damit KEINE Zuweisung mehr, sondern ein Import-Alias - die Suche nach
# `Qe="..."` geht ins Leere. Genau daran fielen am 25.08.2026 vierzehn Befehle
# aus der Liste (alle gebuendelten Skills: /dataviz, /loop, /simplify, ...) und
# sahen im Versionsvergleich aus wie geloescht.
#
# Zusaetzlich sind die modulinternen Bezeichner auf EINEN Buchstaben geschrumpft
# (`k="dataviz"`). Ein Bezeichner wie `b` kommt im Bundle zehntausendfach vor,
# eine bundleweite Suche nach der naechsten vorangehenden Zuweisung trifft also
# fast immer daneben. Beides loest derselbe Schritt: erst das Modul bestimmen,
# dann nur noch INNERHALB des Moduls suchen - und wenn der Bezeichner dort
# importiert wird, dem Import ins Herkunftsmodul folgen.
# 2.1.246 benennt Module zusaetzlich als `_668.js` statt `chunk-vtt3ymv6.js`.
# Beide Formen muessen erkannt werden, sonst landet `modul_von()` im falschen
# Modul und Namen/Beschreibungen lassen sich nicht mehr aufloesen - die Befehle
# sehen dann im Versionsvergleich aus wie geloescht.
CHUNKNAME = r'(?:chunk-[a-z0-9]+|_[0-9]+)\.js'
MODULKOPF = re.compile(r'/\$bunfs/root/(' + CHUNKNAME + r')\x00// @bun')
MODUL_START = [(m.start(), m.group(1)) for m in MODULKOPF.finditer(data)]

# 2.1.246 hat das Layout erneut geaendert: der Modulpfad steht nicht mehr
# unmittelbar vor dem Kopf (der Marker heisst dort `\x00// @bun @bytecode`).
# Dafuer endet jedes Modul sichtbar mit seinem Export-Satz
# `export{u as sxd,v as txd,...};`, und die Import-Saetze der anderen Module
# nennen genau diese Aliase. Ein Modul laesst sich also ueber seine Exporte
# identifizieren statt ueber den Pfad - das bleibt gueltig, egal wie die
# Chunk-Dateien beim naechsten Umbau heissen.
LAYOUT = "pfad" if MODUL_START else "export"
if LAYOUT == "export":
    MODUL_START = [(m.start(), None) for m in re.finditer(r'\x00// @bun', data)]
MODUL_POS = [p for p, _ in MODUL_START]


def modul_von(pos):
    """Index des Moduls, in dem `pos` liegt (oder None ausserhalb)."""
    i = bisect.bisect_right(MODUL_POS, pos) - 1
    return i if i >= 0 else None


def modul_bereich(i):
    start = MODUL_POS[i]
    ende = MODUL_POS[i + 1] if i + 1 < len(MODUL_POS) else len(data)
    return start, ende


# Export-Layout: je Modul `Exportalias -> lokaler Bezeichner` aus dem
# abschliessenden `export{...}` lesen, dazu global `Exportalias -> Modulindex`.
EXPORT_LOKAL = [dict() for _ in MODUL_START]
ALIAS_MODUL = {}
if LAYOUT == "export":
    EXPORT_SATZ = re.compile(r'export\{([^}]{1,8000})\};?\s*$')
    for i in range(len(MODUL_START)):
        start = MODUL_POS[i]
        ende = MODUL_POS[i + 1] if i + 1 < len(MODUL_POS) else len(data)
        m = EXPORT_SATZ.search(data[max(start, ende - 9000):ende])
        if not m:
            continue
        for paar in m.group(1).split(","):
            teile = paar.split(" as ")
            if len(teile) == 2:
                lokal, alias = teile[0].strip(), teile[1].strip()
            elif len(teile) == 1:
                lokal = alias = teile[0].strip()
            else:
                continue
            if lokal and alias:
                EXPORT_LOKAL[i][alias] = lokal
                ALIAS_MODUL.setdefault(alias, i)   # erster Fund gewinnt

# Importe je Modul einsammeln: lokaler Alias -> (Herkunftsmodul, Exportname).
IMPORTE = [dict() for _ in MODUL_START]
IMPORT_SATZ = re.compile(r'import\{([^}]{1,4000})\}from"/\$bunfs/root/(' + CHUNKNAME + r')"')
GEFRAGT = {}              # chunkname -> Menge der von aussen genutzten Exportnamen
for m in IMPORT_SATZ.finditer(data):
    i = modul_von(m.start())
    if i is None:
        continue
    quelle = m.group(2)
    for paar in m.group(1).split(","):
        teile = paar.split(" as ")
        if len(teile) == 2:
            export, lokal = teile[0].strip(), teile[1].strip()
        elif len(teile) == 1:
            # Ohne Umbenennung (`import{fut}from"..."`) ist der lokale Name
            # identisch mit dem Exportnamen - seit 2.1.248 kommt das vor und
            # liess z.B. /dataviz (Export "fut") aus der Liste fallen, weil
            # nur `Export as Lokal`-Paare erkannt wurden.
            export = lokal = teile[0].strip()
        else:
            continue
        if export and lokal:
            IMPORTE[i][lokal] = (quelle, export)
            GEFRAGT.setdefault(quelle, set()).add(export)

# Modulname -> Index (ein Chunk kommt genau einmal als Modulkopf vor)
NACH_NAME = {}
for i, (_, nm) in enumerate(MODUL_START):
    NACH_NAME.setdefault(nm, i)

def herkunft_modul(chunk, export):
    """(Modulindex, lokaler Bezeichner) fuer einen Import - fuer beide Layouts."""
    if LAYOUT == "export":
        j = ALIAS_MODUL.get(export)
        return (j, EXPORT_LOKAL[j].get(export)) if j is not None else (None, None)
    j = NACH_NAME.get(chunk)
    return j, export_tabelle(chunk).get(export)


EXPORT_CACHE = {}


def export_tabelle(chunk):
    """Exportname -> lokaler Bezeichner fuer ein Modul.

    Vor jedem Modulkopf steht eine Symboltabelle als reiner ASCII-Lauf, in der
    Export- und lokaler Name unmittelbar hintereinander stehen, ohne Trenner:
    `IfbbJfbSKfbM...` = Ifb->b, Jfb->S, Kfb->M. Weil die Laengen variieren, wird
    an den bekannten Exportnamen verankert (die stehen in den Import-Saetzen der
    anderen Module) und das Stueck bis zum naechsten Exportnamen als lokaler
    Bezeichner gelesen.
    """
    if chunk in EXPORT_CACHE:
        return EXPORT_CACHE[chunk]
    zuordnung = {}
    i = NACH_NAME.get(chunk)
    wanted = GEFRAGT.get(chunk)
    if i is not None and wanted:
        kopf = MODUL_POS[i]
        feld = data[max(0, kopf - 60000):kopf]
        # Unmittelbar vor dem Modulkopf steht die Liste der importierten
        # Chunk-Pfade. Sie wird abgeschnitten; was davor liegt, endet mit der
        # Symboltabelle. (Nicht die ERSTE Pfadstelle im Fenster nehmen - die
        # gehoert noch zu einem frueheren Modul.)
        pfadliste = re.search(r'(?:/\$bunfs/root/' + CHUNKNAME + r')+$', feld)
        if pfadliste:
            feld = feld[:pfadliste.start()]
        funde = []
        for name in wanted:
            p = feld.rfind(name)
            if p >= 0:
                funde.append((p, name))
        funde.sort()
        for k, (p, name) in enumerate(funde):
            ende = funde[k + 1][0] if k + 1 < len(funde) else len(feld)
            lokal = feld[p + len(name):ende]
            if re.fullmatch(r'[A-Za-z_$][\w$]{0,3}', lokal):
                zuordnung[name] = lokal
    EXPORT_CACHE[chunk] = zuordnung
    return zuordnung


def name_aufloesen(bezeichner, vor_position):
    """`name:Qe` -> "dataviz".

    Erst im eigenen Modul nach einer Zuweisung suchen, dann dem Import folgen.
    """
    i = modul_von(vor_position)
    if i is not None:
        start, ende = modul_bereich(i)
        # 1. Zuweisung im selben Modul, die naechste VOR der Fundstelle
        beste = ""
        for pos, wert in NAMEN_POS.get(bezeichner, ()):
            if pos >= vor_position:
                break
            if pos >= start:
                beste = wert
        if beste:
            return beste
        # 2. Import-Alias: ins Herkunftsmodul wechseln
        herkunft = IMPORTE[i].get(bezeichner)
        if herkunft:
            chunk, export = herkunft
            j, lokal = herkunft_modul(chunk, export)
            if j is not None and lokal:
                qstart, qende = modul_bereich(j)
                for pos, wert in NAMEN_POS.get(lokal, ()):
                    if qstart <= pos < qende:
                        return wert
    return ""


def entschluesseln(s):
    try:
        return s.encode().decode("unicode_escape")
    except Exception:
        return s


def _objekt_liste_suchen(bezeichner, feldname, feld):
    """`X={aliases:["a","b"],...}` im Ausschnitt finden und die Liste lesen."""
    b = re.escape(bezeichner)
    for m in re.finditer(r'(?:var\s+|[,;{}\s])' + b + r'\s*=\s*\{', feld):
        obj = klammer_bereich(feld, m.end())
        if not obj:
            continue
        f = feld_oberste_ebene(obj, re.escape(feldname) + r':\[([^\]]{0,160})\]')
        if f:
            return [x.strip() for x in f.group(1).replace('"', '').split(",") if x.strip()]
    return []


def objekt_liste_aufloesen(bezeichner, feldname, vor_position):
    """`aliases:wxo.aliases` -> Liste aus `wxo={aliases:[...]}` (seit 2.1.334, /doctor)."""
    i = modul_von(vor_position)
    if i is None:
        return []
    start, ende = modul_bereich(i)
    liste = _objekt_liste_suchen(bezeichner, feldname, data[start:ende])
    if not liste:
        herkunft = IMPORTE[i].get(bezeichner)
        if herkunft:
            chunk, export = herkunft
            j, lokal = herkunft_modul(chunk, export)
            if j is not None and lokal:
                qstart, qende = modul_bereich(j)
                liste = _objekt_liste_suchen(lokal, feldname, data[qstart:qende])
    return liste


# Huellfunktionen, die ein nacktes `{name,description}` zum Befehl machen, seit
# 2.1.334: `DBt({name:"radio",description:"..."})` mit
# `function DBt(e){return{...e,type:"local",holdsMovedName:!0,...}}`. So stehen
# /radio und /stickers da, seit sie in das eingebaute Plugin cc-plugin-promos
# umgezogen sind - der Platzhalter haelt den Namen frei und verweist aufs Plugin.
# Ohne diese Tabelle fehlte dem Objekt jedes befehlstypische Feld, und die
# Handbremse meldete beide als weggefallen.
# Namen ab ZWEI Zeichen (/cd, /pr) seit 06.12.2026 - vorher fehlten beide
# in allen Fassungen, weil die Muster drei Zeichen verlangten.
# Seit 2.1.337 steht vor dem `return` noch eine Anweisung
# (`function Evt(e){let o=[e.name,...];return{...e,type:"local",...`) - darum
# nicht mehr `{return{` direkt hinter dem Kopf verlangen, sondern das `return`
# im Rumpf suchen (ohne in eine andere Funktion hineinzulaufen).
HUELLEN = {}
for hm in re.finditer(r'function ([A-Za-z_$][\w$]{0,8})\(([A-Za-z_$][\w$]{0,3})\)\{', data):
    kopf = data[hm.end():hm.end() + 300]
    rm = re.search(r'return\{\.\.\.' + re.escape(hm.group(2)) + r',type:"(local|local-jsx|prompt)"', kopf)
    if not rm or "function" in kopf[:rm.start()]:
        continue
    # isEnabled nur auf oberster Ebene des zurueckgegebenen Objekts lesen,
    # nicht aus einem Nachbarobjekt dahinter (Codex-Gutachten 06.12.2026).
    rueck = klammer_bereich(data, hm.end() + rm.start() + len("return{")) or ""
    en = feld_oberste_ebene(rueck, r'isEnabled:\(\)=>([^,}]{0,120})')
    HUELLEN[hm.group(1)] = (rm.group(1), en.group(1).strip() if en else "true", hm.group(2), hm.start())

befehle = {}
# Wird ein Anker gefunden, dessen Name und Merkmale stimmen, aus dem sich aber
# kein Beschreibungstext aufloesen laesst, faellt der Befehl still aus der Liste.
# Genau so ist `/artifact-pr-review` seit mindestens 2.1.235 unbemerkt gefehlt:
# Die Handbremse vergleicht nur zwei Fassungen und sieht deshalb nie, was schon
# vorher verschwunden war. VERWORFEN sammelt diese Faelle, damit sie in der
# Tagesmeldung auftauchen statt lautlos zu verschwinden.
VERWORFEN = []
# Kein Slash-Befehl, sondern ein zufaellig passendes Objekt (`files_with_matches`
# ist ein Grep-Parameter, `shell_expansion` seit 2.1.307 ein Prueftyp der
# Shell-Sicherheitspruefung, `text` seit 2.1.317 ein Inhaltsblock-Typ in der
# Routine, die Memory-Tags aus Text-/Thinking-Bloecken entfernt). Bekannte Fehltreffer werden nicht gemeldet, sonst
# gewoehnt man sich an die Meldung und liest sie nicht mehr.
VERWORFEN_FEHLTREFFER = {"files_with_matches", "shell_expansion", "text", "estimate", "read_fail"}  # estimate: interner Ausloeser der Kontext-Komprimierung (2.1.329); read_fail: Name aus Fehlercode-Tabelle, Text aus Worktree-Hinweis (2.1.332)
# Echte Befehle, deren Bauform der Auslesecode noch nicht beherrscht. Bekannt und
# offen - sie werden gemeldet, aber als Altlast, nicht als Neuigkeit. Wer einen
# davon auslesbar macht, nimmt ihn hier heraus. Seit 05.09.2026 leer: die vier
# letzten (/code-review, /ultrareview, /exit, /claude-code-docs) lesen sich seit
# dem Umbau von _text_suchen()/getter_texte() aus.
VERWORFEN_BEKANNT = set()
# Anker sind die Beschreibungen. Ein Objekt gilt als Slash-Befehl, wenn es auf
# oberster Ebene einen kleingeschriebenen `name` und eine Beschreibung hat und
# zusaetzlich mindestens ein befehlstypisches Feld (type / isEnabled / aliases /
# requires). `inputSchema` schliesst Werkzeuge und Agenten aus. Diese Regel ist
# unabhaengig von den Minifier-Namen und damit ueber Versionen hinweg vergleichbar.
ANKER = re.compile(r'description:(?:"|\(\)\s*=>|[A-Za-z_$][\w$]{0,6}(?:\.description)?[,}])'
                   r'|get description\(\)\s*\{')
for t in ANKER.finditer(data):
    obj = klammer_bereich(data, t.start())
    if obj is None or "inputSchema" in obj[:400]:
        continue
    huelle = None
    ostart = data.rfind(obj, max(0, t.start() - MAX_OBJ), t.start() + len(obj))
    if ostart > 0 and data[ostart - 1] == '(':
        vm = re.search(r'([A-Za-z_$][\w$]{0,8})$', data[max(0, ostart - 10):ostart - 1])
        # Nur im selben Modul: Minifier-Namen wiederholen sich ueber Module hinweg.
        if vm and vm.group(1) in HUELLEN and modul_von(HUELLEN[vm.group(1)][3]) == modul_von(ostart):
            huelle = HUELLEN[vm.group(1)]
    nm = feld_oberste_ebene(obj, r'name:"([a-z0-9][a-z0-9:_-]{1,30})"')
    name_aus_variable = False
    if nm:
        name = nm.group(1)
    else:
        # Seit 2.1.232 steht der Name teilweise in einer Variablen: `name:TEn`
        # statt `name:"loop"`. Ohne diese Aufloesung fielen solche Befehle aus
        # der Liste - und sahen im Versionsvergleich aus wie geloescht.
        nv = feld_oberste_ebene(obj, r'name:([A-Za-z_$][\w$]{0,8})\s*[,}]')
        name = name_aufloesen(nv.group(1), t.start()) if nv else ""
        if not name:
            # `name:wxo.name` (seit 2.1.334 bei /doctor): Name steht in einem
            # Datenobjekt, ggf. in einem importierten Modul.
            no = feld_oberste_ebene(obj, r'name:([A-Za-z_$][\w$]{0,8})\.name\s*[,}]')
            if no:
                name = objekt_feld_aufloesen(no.group(1), "name", t.start())
        if not re.fullmatch(r'[a-z0-9][a-z0-9:_-]{1,30}', name):
            continue
        name_aus_variable = True
        # Vorlage fuer Plugin-Skills (`{type:"prompt",name:e,...,source:"plugin"}`,
        # seit 2.1.337 als /session_start aufgetaucht): `e` ist ein Parameter, die
        # "Aufloesung" findet nur irgendeine fruehere Zuweisung im Modul.
        if feld_oberste_ebene(obj, r'(?<![\w$])(source):"plugin"'):
            continue
    typ = feld_oberste_ebene(obj, r'type:"(local|local-jsx|prompt)"')
    hat_merkmal = typ or feld_oberste_ebene(obj, r'(isEnabled|aliases|requires|userInvocable|getPromptForCommand)[:(]') \
        or None
    if huelle and not typ:
        hat_merkmal = True
    if not hat_merkmal:
        continue
    # Bekannter Fehltreffer: nie aufnehmen, auch nicht, wenn sich (wie seit
    # 2.1.277) zufaellig ein Beschreibungstext aufloesen laesst.
    if name in VERWORFEN_FEHLTREFFER:
        continue

    ds = feld_oberste_ebene(obj, r'description:"((?:[^"\\]|\\.)*)"')
    if ds:
        desc, variabel = entschluesseln(ds.group(1)).strip(), False
    else:
        pf = feld_oberste_ebene(obj, r'description:\(\)\s*=>\s*"((?:[^"\\]|\\.)*)"')
        if pf:
            desc, variabel = entschluesseln(pf.group(1)).strip(), False
            tx = []
        else:
            tx = getter_texte(obj, t.start())
            desc, variabel = (tx[-1] if tx else ""), len(tx) > 1
        if not desc:
            # description verweist auf eine Variable (so liegen die Skill-Texte vor)
            vr = feld_oberste_ebene(obj, r'description:([A-Za-z_$][\w$]{0,6})')
            if vr:
                desc = variable_aufloesen(vr.group(1), t.start())
        if not desc:
            # `description:pKe.description` (seit 2.1.332 bei /stickers): Text
            # steht in einem Datenobjekt, ggf. in einem importierten Modul.
            of = feld_oberste_ebene(obj, r'description:([A-Za-z_$][\w$]{0,6})\.description\s*[,}]')
            if of:
                desc = objekt_feld_aufloesen(of.group(1), "description", t.start())
    if not desc:
        # Seit 2.1.260 kann die Beschreibung eine Pfeilfunktion sein, die je nach
        # Umgebung einen von mehreren Textbausteinen zurueckgibt:
        # `description:()=>ze()==="live"?ds:cs` (so bei /whiteboard, seit die
        # Mehrspieler-Fassung /whiteboard-mp darin aufgegangen ist). Anders als
        # beim schon bekannten `description:()=>"fester Text"` steht hier kein
        # Literal, sondern ein Ausdruck ueber Variablen. Alle darin genannten
        # Bezeichner aufloesen und den laengsten Text nehmen - kurze Treffer sind
        # Funktionsnamen und Vergleichswerte ("live"), keine Beschreibungen.
        af = feld_oberste_ebene(obj, r'description:\(\)\s*=>\s*([^,}]{0,200})')
        if af:
            ausdruck = af.group(1)
            kand = []
            for bm in re.finditer(r'[A-Za-z_$][\w$]{0,6}', ausdruck):
                # Bezeichner mit unmittelbar folgendem "(" oder vorangehendem "."
                # sind Funktionsrufe/Objektzugriffe (`n().description()`, seit
                # 2.1.266 bei /design), keine Textvariablen. Bar aufgeloest treffen
                # sie im Bundle fast immer eine falsche, gleichbenannte Stelle -
                # am haeufigsten bei einzeichigen Bezeichnern wie `n`.
                if ausdruck[bm.end():bm.end() + 1] == '(' or ausdruck[:bm.start()].rstrip().endswith('.'):
                    continue
                tkand = variable_aufloesen(bm.group(0), t.start())
                if tkand:
                    kand.append(tkand)
            # Aufgeloester Text mit geschweiften Klammern ist keine Beschreibung,
            # sondern eine zufaellig getroffene Code-/Datenstelle - verwerfen statt
            # als Beschreibung zu veroeffentlichen.
            kand = [k for k in kand if len(k) > 20 and '{' not in k and '}' not in k]
            if kand:
                desc, variabel = max(kand, key=len), len(set(kand)) > 1
    if not desc:
        # Hub-Befehle mit mehreren Modi (z.B. /design seit 2.1.266: types/hub/
        # canvas/consent) loesen ihre description ueber eine Tabelle auf, die
        # der obige Ausdrucks-Fallback nicht durchschauen kann (`n().description()`
        # statt eines einfachen Bezeichners). Die Tabelle selbst steht aber im
        # selben Modul und benennt ihre Standard-Auspraegung meist "hub" -
        # dort direkt nachschauen.
        if feld_oberste_ebene(obj, r'(subcommands):'):
            i = modul_von(t.start())
            if i is not None:
                mstart, mende = modul_bereich(i)
                hm = re.search(r'\bhub:\{description:([A-Za-z_$][\w$]{0,6})', data[mstart:mende])
                if hm:
                    tkand = variable_aufloesen(hm.group(1), t.start())
                    if tkand and len(tkand) > 20:
                        desc, variabel = tkand, False
    if not desc:
        # Letzter Rueckfall: der kurze Menuetext, den die Befehlsauswahl zeigt.
        # Er ist immer ein festes Literal und macht das Verfahren unempfindlich
        # gegen die naechste noch unbekannte Bauform der Langbeschreibung.
        md = feld_oberste_ebene(obj, r'menuDescription:"((?:[^"\\]|\\.)*)"')
        if md:
            desc, variabel = entschluesseln(md.group(1)).strip(), False
    if not desc:
        VERWORFEN.append(name)
        continue

    h = feld_oberste_ebene(obj, r'argumentHint:"((?:[^"\\]|\\.)*)"')
    hint = h.group(1) if h else ""
    if not hint:
        # `argumentHint:Ei` - auch der Hinweis kann aus einer Variablen oder
        # Funktion kommen (2.1.260: /code-review). Laufzeitteile werden zu "…".
        hv = feld_oberste_ebene(obj, r'argumentHint:([A-Za-z_$][\w$]{0,6})\s*[,}]')
        if hv:
            hint = variable_aufloesen(hv.group(1), t.start())
    if not hint and feld_oberste_ebene(obj, r'(subcommands):'):
        # Derselbe Hub-Tabellen-Fallback wie bei der Beschreibung, fuer den
        # Hinweistext (`argumentHint:()=>n().hint` bei /design seit 2.1.266).
        i = modul_von(t.start())
        if i is not None:
            mstart, mende = modul_bereich(i)
            hhm = re.search(r'\bhub:\{[^{}]{0,300}?hint:"((?:[^"\\]|\\.)*)"', data[mstart:mende])
            if hhm:
                hint = entschluesseln(hhm.group(1))
    a = feld_oberste_ebene(obj, r'aliases:\[([^\]]{0,160})\]')
    aliases = []
    for x in (a.group(1).split(",") if a else []):
        x = x.strip()
        if x.startswith('"') and x.endswith('"'):
            aliases.append(x[1:-1])
        elif re.fullmatch(r'[A-Za-z_$][\w$]{0,8}', x):
            # `aliases:[uo]` (seit 2.1.334 bei /code-review, /loop): der Alias
            # steht in einer Variablen. Unaufgeloest stuende "uo" in der Referenz.
            wert = variable_aufloesen(x, t.start())
            if re.fullmatch(r'[a-z0-9][a-z0-9:_-]{1,30}', wert or ""):
                aliases.append(wert)
        elif x:
            aliases.append(x.replace('"', ''))
    if not a:
        ao = feld_oberste_ebene(obj, r'aliases:([A-Za-z_$][\w$]{0,8})\.aliases\s*[,}]')
        if ao:
            aliases = objekt_liste_aufloesen(ao.group(1), "aliases", t.start())
    e = feld_oberste_ebene(obj, r'isEnabled:\s*\(\)\s*=>\s*([^,}]{0,120})')
    enabled = e.group(1).strip() if e else "true"
    if huelle and not e:
        enabled = huelle[1].replace(huelle[2] + ".name", json.dumps(name))

    eintrag = {
        "name": name,
        "typ": typ.group(1) if typ else (huelle[0] if huelle else "registriert"),
        "desc": desc, "variabel": variabel,
        "hint": hint,
        "aliases": aliases,
        "enabled": enabled,
    }
    eintrag["verfuegbar"] = not AUS.match(eintrag["enabled"])
    # Bei ueber eine Variable aufgeloesten Namen ist die Verwechslungsgefahr groesser:
    # ein beliebiges Objekt kann zufaellig `name` und `description` tragen. Eine
    # Beschreibung, die nur ein einzelnes kurzes Wort ist (z.B. "method"), ist keine -
    # solche Treffer verwerfen. Bei Namen als Literal bleibt es wie bisher.
    if name_aus_variable and " " not in desc and len(desc) < 20:
        continue
    # Manche Namen kommen im Bundle mehrfach vor - etwa `/design` als Hub UND
    # als enger `consent|revoke`-Variante. Welcher Eintrag frueher in der Datei
    # steht, wechselt zwischen Fassungen; ein "der erste gewinnt" liesse die
    # Referenz deshalb grundlos hin- und herspringen. Deterministisch den
    # aussagekraeftigsten Eintrag waehlen: mit Text vor ohne, dann laengerer
    # Argument-Hinweis (ein Hub listet alle Unterbefehle), dann laengerer Text.
    guete = (bool(desc), len(eintrag["hint"]), len(desc))
    alt = befehle.get(name)
    if alt is None or guete > (bool(alt["desc"]), len(alt["hint"]), len(alt["desc"])):
        befehle[name] = eintrag

out = sorted(befehle.values(), key=lambda b: b["name"])
pathlib.Path(f"slash-{VERSION}.json").write_text(
    json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")

aus = [b for b in out if not b["verfuegbar"]]
ohne = [b for b in out if not b["desc"]]
print(f"{len(out)} Slash-Befehle · {len(aus)} abgeschaltet · {len(ohne)} ohne Text"
      f"  ->  slash-{VERSION}.json")

# Nur melden, was es auch wirklich nicht in die Liste geschafft hat: derselbe
# Name kann an einer Fundstelle scheitern und an einer anderen gelingen.
fehlend = {n for n in VERWORFEN if n not in befehle} - VERWORFEN_FEHLTREFFER
neu = sorted(fehlend - VERWORFEN_BEKANNT)
offen = sorted(fehlend & VERWORFEN_BEKANNT)
print(f"VERWORFEN: {len(neu)} neu · {len(offen)} bekannt offen"
      + (f" · NEU: {', '.join('/' + n for n in neu)}" if neu else "")
      + (f" · offen: {', '.join('/' + n for n in offen)}" if offen else ""))
if len(sys.argv) > 2:
    for b in out:
        mark = "  << ABGESCHALTET" if not b["verfuegbar"] else ""
        al = f"  (auch: {', '.join(b['aliases'])})" if b["aliases"] else ""
        print(f"  /{b['name']:<20} {b['desc'][:58]}{al}{mark}")
