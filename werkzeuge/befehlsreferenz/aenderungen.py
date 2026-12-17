# -*- coding: utf-8 -*-
"""Der Kasten „Was sich seit der letzten Fassung geändert hat" — je Sprache.

Wird bei jeder neuen Programmfassung neu geschrieben (siehe bin/refcheck.sh).
BEIDE Sprachen beschreiben denselben Sachverhalt; wenn Du eine änderst, ändere
die andere mit. Reines HTML, wie es im Kasten steht (<p>…</p>).
"""

DE = """
<p>Gegenüber {vorg}: <b>drei Design-Befehle sind weggefallen, und <code>/voice</code> kann jetzt telefonieren.</b></p>
<ul>
<li>Weggefallen: <code>/design-consent</code>, <code>/design-login</code> und <code>/design-revoke</code>. Sie waren schon vorher ausgeblendet; ihre Texte stehen nicht mehr im Programm. Im Changelog ist der Wegfall nicht erwähnt. <code>/design</code> und <code>/design-sync</code> bleiben.</li>
<li><code>/voice</code> heißt jetzt „Sprachmodus umschalten oder Claude anrufen“. Zu <code>hold</code>, <code>tap</code> und <code>off</code> kommen die Argumente <code>call</code>, <code>hangup</code>, <code>mute</code> und <code>unmute</code>.</li>
<li><code>claude mcp list</code> nimmt laut Hilfe jetzt Optionen an (<code>list [options]</code>). Welche das sind, verrät die Übersichtshilfe nicht.</li>
<li>Startoptionen unverändert, keine neuen Slash-Befehle – jetzt 142 statt 145.</li>
</ul>
"""

EN = """
<p>Compared with {vorg}: <b>three design commands are gone, and <code>/voice</code> can now make calls.</b></p>
<ul>
<li>Removed: <code>/design-consent</code>, <code>/design-login</code> and <code>/design-revoke</code>. They were already hidden before; their texts are no longer in the program. The changelog does not mention the removal. <code>/design</code> and <code>/design-sync</code> remain.</li>
<li><code>/voice</code> now reads “Toggle voice mode, or call Claude”. Besides <code>hold</code>, <code>tap</code> and <code>off</code> it takes the arguments <code>call</code>, <code>hangup</code>, <code>mute</code> and <code>unmute</code>.</li>
<li><code>claude mcp list</code> now accepts options according to the help (<code>list [options]</code>). The overview help does not say which.</li>
<li>Startup options unchanged, no new slash commands – now 142 instead of 145.</li>
</ul>
"""
