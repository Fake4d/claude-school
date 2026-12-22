# -*- coding: utf-8 -*-
"""Der Kasten „Was sich seit der letzten Fassung geändert hat" — je Sprache.

Wird bei jeder neuen Programmfassung neu geschrieben (siehe bin/refcheck.sh).
BEIDE Sprachen beschreiben denselben Sachverhalt; wenn Du eine änderst, ändere
die andere mit. Reines HTML, wie es im Kasten steht (<p>…</p>).
"""

DE = """
<p>Gegenüber {vorg}: <b>Neu ist <code>/letter</code>. Zwei Artifact-Befehle stehen nicht mehr in jedem Menü.</b></p>
<ul>
<li>Neu: <code>/letter</code> öffnet deinen Brief vom Claude-Code-Team. Im Changelog ist der Befehl nicht erwähnt.</li>
<li><code>/artifact-capabilities</code> und <code>/artifact-diagramming</code> fehlen im Menü der geprüften Installation. Das Programm verweist aber weiter auf beide, und der Changelog nennt keinen Wegfall. Deshalb bleiben sie in dieser Liste.</li>
<li>Laut Changelog sind Opus 5.6 und Sonnet 5.6 jetzt in den meisten Tarifen der Standard ihrer Modellreihe.</li>
<li>Optionen und Unterbefehle sind unverändert – jetzt 142 statt 141 Slash-Befehle.</li>
</ul>
"""

EN = """
<p>Compared with {vorg}: <b><code>/letter</code> is new. Two Artifact commands no longer appear in every menu.</b></p>
<ul>
<li>New: <code>/letter</code> opens your letter from the Claude Code team. The changelog does not mention the command.</li>
<li><code>/artifact-capabilities</code> and <code>/artifact-diagramming</code> are missing from the menu of the installation checked. The program still refers to both, though, and the changelog mentions no removal. That is why they stay in this list.</li>
<li>According to the changelog, Opus 5.6 and Sonnet 5.6 are now the default of their model family on most plans.</li>
<li>Options and subcommands are unchanged – now 142 slash commands instead of 141.</li>
</ul>
"""
