# -*- coding: utf-8 -*-
"""Der Kasten „Was sich seit der letzten Fassung geändert hat" — je Sprache.

Wird bei jeder neuen Programmfassung neu geschrieben (siehe bin/refcheck.sh).
BEIDE Sprachen beschreiben denselben Sachverhalt; wenn Du eine änderst, ändere
die andere mit. Reines HTML, wie es im Kasten steht (<p>…</p>).
"""

DE = """
<p>Gegenüber {vorg}: <b>Nullrunde – inhaltlich hat sich nichts geändert.</b></p>
<ul>
<li>Kommandozeilen-Hilfe (<code>claude --help</code>) und die Hilfe der Unterbefehle: unverändert.</li>
<li>Slash-Befehle: weiterhin 136 – keiner neu, keiner weg. Beim Hinweis zu <code>/mcp</code> wurde <code>reconnect (&lt;server&gt;|all)</code> zu <code>reconnect</code> gekürzt.</li>
</ul>
"""

EN = """
<p>Compared with {vorg}: <b>a zero round – nothing has changed in substance.</b></p>
<ul>
<li>Command-line help (<code>claude --help</code>) and the help of the subcommands: unchanged.</li>
<li>Slash commands: still 136 – none new, none removed. The only difference is the argument hint of <code>/mcp</code>, where <code>reconnect (&lt;server&gt;|all)</code> was shortened to <code>reconnect</code>.</li>
</ul>
"""
