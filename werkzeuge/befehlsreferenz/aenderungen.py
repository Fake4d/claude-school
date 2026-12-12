# -*- coding: utf-8 -*-
"""Der Kasten „Was sich seit der letzten Fassung geändert hat" — je Sprache.

Wird bei jeder neuen Programmfassung neu geschrieben (siehe bin/refcheck.sh).
BEIDE Sprachen beschreiben denselben Sachverhalt; wenn Du eine änderst, ändere
die andere mit. Reines HTML, wie es im Kasten steht (<p>…</p>).
"""

DE = """
<p>Gegenüber {vorg}: <b>kleine Runde – ein Befehl umbenannt.</b></p>
<ul>
<li><code>/release-notes</code> heißt jetzt <code>/changelog</code>. Er zeigt, was seit dem eigenen letzten Update neu ist, und lässt sich durchsuchen. Der alte Name funktioniert weiterhin.</li>
<li>Kommandozeilen-Optionen und Unterbefehle unverändert. Alle übrigen Slash-Befehle unverändert – weiterhin 144, davon 3 abgeschaltet.</li>
</ul>
"""

EN = """
<p>Compared with {vorg}: <b>a small round – one command renamed.</b></p>
<ul>
<li><code>/release-notes</code> is now <code>/changelog</code>. It shows what is new since your last update and can be searched. The old name still works.</li>
<li>Command-line options and subcommands unchanged. All other slash commands unchanged – still 144, of which 3 are switched off.</li>
</ul>
"""
