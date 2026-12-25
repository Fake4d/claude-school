# -*- coding: utf-8 -*-
"""Der Kasten „Was sich seit der letzten Fassung geändert hat" — je Sprache.

Wird bei jeder neuen Programmfassung neu geschrieben (siehe bin/refcheck.sh).
BEIDE Sprachen beschreiben denselben Sachverhalt; wenn Du eine änderst, ändere
die andere mit. Reines HTML, wie es im Kasten steht (<p>…</p>).
"""

DE = """
<p>Gegenüber {vorg}: <b>In der Referenz hat sich inhaltlich nichts geändert.</b></p>
<ul>
<li>Kein Slash-Befehl ist hinzugekommen, weggefallen oder inhaltlich geändert – es bleibt bei 143.</li>
<li>Die Hilfetexte von <code>claude --help</code> und der Unterbefehle sind zeichengleich.</li>
<li>Neu ist nur der Versionsstand.</li>
</ul>
"""

EN = """
<p>Compared with {vorg}: <b>Nothing in the reference has changed in substance.</b></p>
<ul>
<li>No slash command was added, removed or changed in substance – there are still 143.</li>
<li>The help texts of <code>claude --help</code> and of the subcommands are character-for-character identical.</li>
<li>Only the version number is new.</li>
</ul>
"""
