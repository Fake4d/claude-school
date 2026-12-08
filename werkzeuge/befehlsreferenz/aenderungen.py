# -*- coding: utf-8 -*-
"""Der Kasten „Was sich seit der letzten Fassung geändert hat" — je Sprache.

Wird bei jeder neuen Programmfassung neu geschrieben (siehe bin/refcheck.sh).
BEIDE Sprachen beschreiben denselben Sachverhalt; wenn Du eine änderst, ändere
die andere mit. Reines HTML, wie es im Kasten steht (<p>…</p>).
"""

DE = """
<p>Gegenüber {vorg}: <b>ein Slash-Befehl entfallen, ein Beschreibungstext geändert, sechs Befehle nachgetragen.</b></p>
<ul>
<li>Entfallen: <code>/low-priority</code> – mit niedrigerer Priorität weiterarbeiten, nachdem das 5-Stunden-Limit erreicht ist. Der Befehl stand nur einem Teil der Konten zur Verfügung und ist im Programm nicht mehr enthalten.</li>
<li><code>/daemon</code> heißt jetzt „Den Hintergrunddienst verwalten“ statt „Hintergrunddienste und Routinen verwalten“.</li>
<li>Nachgetragen: <code>/security-review</code>, <code>/ship</code>, <code>/slides</code>, <code>/steward</code>, <code>/update-config</code> und <code>/whiteboard</code>. Es gab sie schon in {vorg}, sie fehlten aber hier, weil das bisherige Ausleseverfahren sie nicht erkannte. Das neue liest das Befehlsmenü selbst und findet sie.</li>
<li>Hilfe zu <code>claude attach</code>: nur umformuliert, wie man zur Agentenansicht zurück- oder in die Shell wechselt.</li>
<li>Hinter den Kulissen: Ab dieser Fassung liefert Anthropic das Programm vorkompiliert aus. Die Befehle werden deshalb nicht mehr aus dem Programmcode gelesen, sondern aus der laufenden Oberfläche und mit der Vorfassung abgeglichen.</li>
<li>Alle übrigen Slash-Befehle unverändert – jetzt 144, davon 3 abgeschaltet.</li>
</ul>
"""

EN = """
<p>Compared with {vorg}: <b>one slash command removed, one description changed, six commands added to the reference.</b></p>
<ul>
<li>Removed: <code>/low-priority</code> – keep working at lower priority after hitting the 5-hour limit. It was only offered to some accounts and is no longer in the program.</li>
<li><code>/daemon</code> now reads “Manage the background service” instead of “Manage background services and routines”.</li>
<li>Added to the reference: <code>/security-review</code>, <code>/ship</code>, <code>/slides</code>, <code>/steward</code>, <code>/update-config</code> and <code>/whiteboard</code>. They already existed in {vorg} but were missing here, because the old extraction did not recognise them. The new one reads the command menu itself and finds them.</li>
<li>Help for <code>claude attach</code>: only reworded how to return to agent view or drop back to your shell.</li>
<li>Behind the scenes: from this version on, Anthropic ships the program precompiled. The commands are therefore no longer read from the program code but from the running interface, and compared with the previous version.</li>
<li>All other slash commands unchanged – now 144, of which 3 are switched off.</li>
</ul>
"""
