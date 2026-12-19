# -*- coding: utf-8 -*-
"""Der Kasten „Was sich seit der letzten Fassung geändert hat" — je Sprache.

Wird bei jeder neuen Programmfassung neu geschrieben (siehe bin/refcheck.sh).
BEIDE Sprachen beschreiben denselben Sachverhalt; wenn Du eine änderst, ändere
die andere mit. Reines HTML, wie es im Kasten steht (<p>…</p>).
"""

DE = """
<p>Gegenüber {vorg}: <b><code>/ultraplan</code> ist weggefallen, und <code>/code-review</code> zeigt einen kürzeren Hinweis.</b></p>
<ul>
<li>Weggefallen: <code>/ultraplan</code>. Sein Text steht nicht mehr im Programm, nur noch interne Reste. Im Changelog ist der Wegfall nicht erwähnt.</li>
<li><code>/code-review</code> zeigt beim Tippen nur noch Stufe und Ziel an (<code>[low|…|ultra] [&lt;pr#&gt;|&lt;branch&gt;|&lt;path&gt;]</code>). Die Schalter <code>--fix</code>, <code>--comment</code>, <code>--include-nits</code>, <code>--include-pre-existing</code> und <code>--max-findings</code> stehen weiter im Programm. Neu ist <code>--stack</code>: Es prüft einen Branch zusammen mit den Branches, auf denen er aufbaut.</li>
<li><code>--strict-mcp-config</code> lässt jetzt auch die eingebauten MCP-Server zu, nicht nur die aus <code>--mcp-config</code>.</li>
<li>Keine neuen Slash-Befehle – jetzt 141 statt 142.</li>
</ul>
"""

EN = """
<p>Compared with {vorg}: <b><code>/ultraplan</code> is gone, and <code>/code-review</code> shows a shorter hint.</b></p>
<ul>
<li>Removed: <code>/ultraplan</code>. Its text is no longer in the program, only internal leftovers. The changelog does not mention the removal.</li>
<li><code>/code-review</code> now only shows level and target while typing (<code>[low|…|ultra] [&lt;pr#&gt;|&lt;branch&gt;|&lt;path&gt;]</code>). The switches <code>--fix</code>, <code>--comment</code>, <code>--include-nits</code>, <code>--include-pre-existing</code> and <code>--max-findings</code> are still in the program. New is <code>--stack</code>: it reviews a branch together with the branches it is stacked on.</li>
<li><code>--strict-mcp-config</code> now also allows the built-in MCP servers, not only those from <code>--mcp-config</code>.</li>
<li>No new slash commands – now 141 instead of 142.</li>
</ul>
"""
