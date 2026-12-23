# -*- coding: utf-8 -*-
"""Der Kasten „Was sich seit der letzten Fassung geändert hat" — je Sprache.

Wird bei jeder neuen Programmfassung neu geschrieben (siehe bin/refcheck.sh).
BEIDE Sprachen beschreiben denselben Sachverhalt; wenn Du eine änderst, ändere
die andere mit. Reines HTML, wie es im Kasten steht (<p>…</p>).
"""

DE = """
<p>Gegenüber {vorg}: <b>Neu ist <code>/snow</code>. Sonst hat sich in der Referenz nichts geändert.</b></p>
<ul>
<li>Neu: <code>/snow</code> schaltet den Schnee aus oder ein. Im Changelog ist der Befehl nicht erwähnt – er nennt nur Fehlerbehebungen und Verbesserungen der Zuverlässigkeit.</li>
<li>Kein Befehl ist weggefallen, keine Beschreibung wurde geändert.</li>
<li>Optionen und Unterbefehle sind unverändert – jetzt 143 statt 142 Slash-Befehle.</li>
</ul>
"""

EN = """
<p>Compared with {vorg}: <b><code>/snow</code> is new. Nothing else in the reference has changed.</b></p>
<ul>
<li>New: <code>/snow</code> turns the snow off or on. The changelog does not mention the command – it only lists bug fixes and reliability improvements.</li>
<li>No command was removed and no description was changed.</li>
<li>Options and subcommands are unchanged – now 143 slash commands instead of 142.</li>
</ul>
"""
