# -*- coding: utf-8 -*-
"""Der Kasten „Was sich seit der letzten Fassung geändert hat" — je Sprache.

Wird bei jeder neuen Programmfassung neu geschrieben (siehe bin/refcheck.sh).
BEIDE Sprachen beschreiben denselben Sachverhalt; wenn Du eine änderst, ändere
die andere mit. Reines HTML, wie es im Kasten steht (<p>…</p>).
"""

DE = """
<p>Gegenüber {vorg}: <b>fast eine Nullrunde – nur <code>/code-review</code> hat zwei neue Optionen.</b></p>
<ul>
<li><code>/code-review</code> kennt jetzt <code>--include-nits</code> und <code>--include-pre-existing</code>. Auf Opus 5.5 und Fable lässt die Durchsicht auf allen Stufen außer <code>max</code> Kleinkram und Fehler weg, die schon vor der Änderung da waren. Mit diesen beiden Optionen holt man sie zurück in den Bericht.</li>
<li>Kein Befehl dazugekommen, keiner entfallen. Auch die Hilfe zu Kommandozeilen-Optionen und Unterbefehlen ist unverändert.</li>
<li>Alle übrigen Slash-Befehle unverändert – weiterhin 144, davon 3 abgeschaltet.</li>
</ul>
"""

EN = """
<p>Compared with {vorg}: <b>almost no changes – only <code>/code-review</code> gained two new options.</b></p>
<ul>
<li><code>/code-review</code> now accepts <code>--include-nits</code> and <code>--include-pre-existing</code>. On Opus 5.5 and Fable, every level except <code>max</code> leaves out nits and bugs that were already there before the change. These two options bring them back into the report.</li>
<li>No commands added, none removed. The help for command-line options and subcommands is unchanged as well.</li>
<li>All other slash commands unchanged – still 144, of which 3 are switched off.</li>
</ul>
"""
