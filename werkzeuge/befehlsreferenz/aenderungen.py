# -*- coding: utf-8 -*-
"""Der Kasten „Was sich seit der letzten Fassung geändert hat" — je Sprache.

Wird bei jeder neuen Programmfassung neu geschrieben (siehe bin/refcheck.sh).
BEIDE Sprachen beschreiben denselben Sachverhalt; wenn Du eine änderst, ändere
die andere mit. Reines HTML, wie es im Kasten steht (<p>…</p>).
"""

DE = """
<p>Gegenüber {vorg}: <b>zwei kleine Änderungen in der Kommandozeilen-Hilfe; bei den Slash-Befehlen nichts.</b></p>
<ul>
<li><code>claude doctor</code>: Der Beschreibung fehlt der Schlusssatz „For a full checkup that can also fix issues, run /doctor in a session.“ Übrig bleibt: Prüft den Zustand der Installation und liest Einstellungsdateien im aktuellen Verzeichnis ohne Vertrauensabfrage.</li>
<li><code>claude gateway</code>: Neue Option <code>--check &lt;checks...&gt;</code> – führt die genannten Prüfungen (kommagetrennt oder mit Leerzeichen) aus und beendet sich, ohne zu starten. Verfügbar ist derzeit: <code>config</code>.</li>
</ul>
<p>Slash-Befehle: weiterhin 136 (keiner neu, keiner weg, keine Beschreibung geändert).</p>
"""

EN = """
<p>Compared with {vorg}: <b>two small changes in the command-line help; nothing in the slash commands.</b></p>
<ul>
<li><code>claude doctor</code>: the description no longer ends with “For a full checkup that can also fix issues, run /doctor in a session.” What remains: checks the health of the installation and reads settings files in the current directory without a trust prompt.</li>
<li><code>claude gateway</code>: new option <code>--check &lt;checks...&gt;</code> – runs the named checks (comma or space-separated) and exits without starting. Currently available: <code>config</code>.</li>
</ul>
<p>Slash commands: still 136 (none new, none removed, no description changed).</p>
"""
