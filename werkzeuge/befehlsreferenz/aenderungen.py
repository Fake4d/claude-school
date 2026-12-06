# -*- coding: utf-8 -*-
"""Der Kasten „Was sich seit der letzten Fassung geändert hat" — je Sprache.

Wird bei jeder neuen Programmfassung neu geschrieben (siehe bin/refcheck.sh).
BEIDE Sprachen beschreiben denselben Sachverhalt; wenn Du eine änderst, ändere
die andere mit. Reines HTML, wie es im Kasten steht (<p>…</p>).
"""

DE = """
<p>Gegenüber {vorg}: <b>ein neuer Slash-Befehl, ein neuer Unterbefehl.</b></p>
<ul>
<li>Neu: <code>/eval-builder</code> – prüft, wie gut <code>/code-review</code> im eigenen Repo funktioniert. Baut aus früheren Fehlern (Vorfälle, Reverts, Fix-PRs) einen Testsatz, lässt die Prüfung darauf laufen, erklärt, was übersehen wurde, und stimmt <code>REVIEW.md</code> nach.</li>
<li>Neu: <code>claude accept-program [pfad]</code> – erlaubt Claude Code, ein verschobenes oder neu installiertes Programm (etwa git oder bwrap) auszuführen; ohne Pfad zeigt es, was sich geändert hat.</li>
<li><code>claude mcp list</code> / <code>get</code>: Die Hilfe ergänzt, dass in nicht vertrauten Ordnern Benutzer-, Plugin- und verwaltete stdio-Server nicht gestartet werden und als „Not checked“ erscheinen.</li>
<li>Nachgetragen: <code>/cd</code> (Sitzung in einen anderen Arbeitsordner umziehen) und <code>/pr</code> (Pull Request anlegen). Beide gibt es schon länger, sie fehlten aber in der Referenz, weil das Ausleseverfahren nur Namen ab drei Zeichen erkannte.</li>
<li>Alle übrigen Slash-Befehle unverändert – jetzt 139, davon 3 abgeschaltet.</li>
</ul>
"""

EN = """
<p>Compared with {vorg}: <b>one new slash command, one new subcommand.</b></p>
<ul>
<li>New: <code>/eval-builder</code> – tests how well <code>/code-review</code> works on your own repo. Builds an eval set from past bugs (incidents, reverts, fix PRs), runs the review on it, explains what was missed and tunes <code>REVIEW.md</code>.</li>
<li>New: <code>claude accept-program [path]</code> – lets Claude Code run a moved or newly installed program such as git or bwrap; with no path it lists what changed.</li>
<li><code>claude mcp list</code> / <code>get</code>: the help now adds that in a folder you have not trusted, user, plugin and managed stdio servers are not started and show “Not checked”.</li>
<li>Added to the reference: <code>/cd</code> (move the session to another working folder) and <code>/pr</code> (create a pull request). Both have existed for a while but were missing here, because the extraction only recognised names of three or more characters.</li>
<li>All other slash commands unchanged – now 139, of which 3 are switched off.</li>
</ul>
"""
