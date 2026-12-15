# -*- coding: utf-8 -*-
"""Der Kasten „Was sich seit der letzten Fassung geändert hat" — je Sprache.

Wird bei jeder neuen Programmfassung neu geschrieben (siehe bin/refcheck.sh).
BEIDE Sprachen beschreiben denselben Sachverhalt; wenn Du eine änderst, ändere
die andere mit. Reines HTML, wie es im Kasten steht (<p>…</p>).
"""

DE = """
<p>Gegenüber {vorg}: <b>kleine Runde – ein Befehl versteht ein neues Argument.</b></p>
<ul>
<li><code>/remote-control</code> nimmt jetzt eine Nachricht statt eines Sitzungsnamens: <code>/remote-control &lt;Nachricht&gt;</code> schaltet Remote Control ein und schickt die Nachricht an Claude, <code>/remote-control off</code> schaltet es ab. Umbenennen geht über <code>/rename</code>.</li>
<li>Kommandozeilen-Optionen und Unterbefehle unverändert. Alle übrigen Slash-Befehle unverändert – weiterhin 144, davon 3 abgeschaltet.</li>
</ul>
"""

EN = """
<p>Compared with {vorg}: <b>a small round – one command takes a new argument.</b></p>
<ul>
<li><code>/remote-control</code> now takes a message instead of a session name: <code>/remote-control &lt;message&gt;</code> turns Remote Control on and sends the message to Claude, <code>/remote-control off</code> turns it off. To rename the session, use <code>/rename</code>.</li>
<li>Command-line options and subcommands unchanged. All other slash commands unchanged – still 144, of which 3 are switched off.</li>
</ul>
"""
