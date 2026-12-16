# -*- coding: utf-8 -*-
"""Der Kasten „Was sich seit der letzten Fassung geändert hat" — je Sprache.

Wird bei jeder neuen Programmfassung neu geschrieben (siehe bin/refcheck.sh).
BEIDE Sprachen beschreiben denselben Sachverhalt; wenn Du eine änderst, ändere
die andere mit. Reines HTML, wie es im Kasten steht (<p>…</p>).
"""

DE = """
<p>Gegenüber {vorg}: <b>kleine Runde – ein neuer Slash-Befehl und ein umformulierter Optionstext.</b></p>
<ul>
<li>Neu: <code>/buddy</code>. Die Referenz führt ihn jetzt mit auf.</li>
<li>Die Beschreibung von <code>--allow-account-switch</code> ist umformuliert: Beim Fortsetzen darf nun „deine aktuelle Anmeldung“ statt „dein claude.ai-Konto“ eine Sitzung weiterführen, die mit einem anderen Konto oder einem API-Schlüssel begonnen wurde (gilt weiterhin nur mit <code>--print</code>).</li>
<li>Unterbefehle unverändert. Alle übrigen Slash-Befehle unverändert, keiner weggefallen – jetzt 145 statt 144.</li>
</ul>
"""

EN = """
<p>Compared with {vorg}: <b>a small round – one new slash command and a reworded option text.</b></p>
<ul>
<li>New: <code>/buddy</code>. The reference now lists it.</li>
<li>The description of <code>--allow-account-switch</code> is reworded: when resuming, “your current sign-in” rather than “your claude.ai account” can now continue a session started with another account or an API key (still only works with <code>--print</code>).</li>
<li>Subcommands unchanged. All other slash commands unchanged, none removed – now 145 instead of 144.</li>
</ul>
"""
