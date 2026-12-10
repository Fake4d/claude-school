# -*- coding: utf-8 -*-
"""Der Kasten „Was sich seit der letzten Fassung geändert hat" — je Sprache.

Wird bei jeder neuen Programmfassung neu geschrieben (siehe bin/refcheck.sh).
BEIDE Sprachen beschreiben denselben Sachverhalt; wenn Du eine änderst, ändere
die andere mit. Reines HTML, wie es im Kasten steht (<p>…</p>).
"""

DE = """
<p>Gegenüber {vorg}: <b>kleine Runde – eine neue Kommandozeilen-Option, <code>/eval-builder</code> kann mehr.</b></p>
<ul>
<li>Neue Option <code>--allow-account-switch</code>: Beim Fortsetzen darf das eigene claude.ai-Konto eine Sitzung übernehmen, die mit einem anderen Konto oder einem API-Schlüssel begonnen wurde. Funktioniert nur zusammen mit <code>--print</code>.</li>
<li><code>/eval-builder</code> testet und stimmt jetzt nicht mehr nur <code>/code-review</code> nach, sondern auch Klassifizierer von Claude Approvals – jeweils an der Vorgeschichte des eigenen Repos.</li>
<li><code>--teleport</code> nimmt jetzt außer einer Sitzungs-ID auch einen Link an.</li>
<li>Kein Befehl dazugekommen, keiner entfallen. Alle übrigen Slash-Befehle unverändert – weiterhin 144, davon 3 abgeschaltet.</li>
</ul>
"""

EN = """
<p>Compared with {vorg}: <b>a small round – one new command-line option, and <code>/eval-builder</code> does more.</b></p>
<ul>
<li>New option <code>--allow-account-switch</code>: when resuming, your claude.ai account may continue a session that was started with another account or an API key. Only works together with <code>--print</code>.</li>
<li><code>/eval-builder</code> now tests and tunes not only <code>/code-review</code> but also Claude Approvals classifiers – both on your own repo's past.</li>
<li><code>--teleport</code> now accepts a link as well as a session ID.</li>
<li>No commands added, none removed. All other slash commands unchanged – still 144, of which 3 are switched off.</li>
</ul>
"""
