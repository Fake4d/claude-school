# -*- coding: utf-8 -*-
"""English wording for the Claude Code comic.

Key = the German text exactly as it ends up in the built page, value = its
English counterpart. The keys are produced by i18n.einheiten(); if the German
side changes, the build stops and prints the new key, so nothing can silently
stay German.

Keep the inline markup (<b>, <code>, <kbd>, <span class="chip-sub">) identical
on both sides — it carries the layout. Soft hyphens (&shy;) are German
line-break hints and are usually not needed in English.
"""

TEXTE = {

# --- 31.12.2026: Ergaenzungen nach Boris Chernys Tipps vom 23.12.2026 ---
'Und wer behält bei so vielen Sitzungen den&nbsp;Überblick?':
    'And who keeps track of that many&nbsp;sessions?',
'Das kann Claude übernehmen, in einem <b>Projekt</b>. Du gibst ein ganzes Vorhaben ab, Claude verteilt es auf Sitzungen in der Cloud und zeigt Dir, wo es Dich&nbsp;braucht.':
    'Claude can do that, in a <b>project</b>. You hand over a whole undertaking, Claude spreads it across sessions in the cloud and shows you where it needs&nbsp;you.',
'Zu finden unter <code>claude.ai/code</code> und in der App, nicht im Terminal. Noch Beta: nicht in jedem Konto freigeschaltet, und Dein Kontingent ist schneller&nbsp;aufgebraucht.':
    'Find them at <code>claude.ai/code</code> and in the app, not in the terminal. Still in beta: not switched on for every account, and your plan is used up&nbsp;faster.',
'Dein ganzes Vorhaben':
    'Your whole undertaking',
'Claude koordiniert':
    'Claude coordinates',
'Sitzung 1<span class="chip-sub">ist fertig</span>':
    'Session 1<span class="chip-sub">is done</span>',
'Sitzung 2<span class="chip-sub">arbeitet noch</span>':
    'Session 2<span class="chip-sub">still working</span>',
'Sitzung 3<span class="chip-sub">wartet auf Dich</span>':
    'Session 3<span class="chip-sub">waiting for you</span>',
'Projekte im Chat sind etwas anderes: Sie sammeln Gespräche und Unterlagen':
    'projects in chat are something else: they collect conversations and files',
'Und wie bringe ich Claude das Prüfen&nbsp;bei?':
    'And how do I teach Claude to&nbsp;check?',
'Für Programme ist es eingebaut: <code>/verify</code> startet Deine Anwendung und schaut nach, ob die Änderung wirklich tut, was sie soll. Den Weg dorthin merkt sich Claude als&nbsp;Skill.':
    'For software it’s built in: <code>/verify</code> starts your app and looks at whether the change really does what it should. Claude remembers how it got there as a&nbsp;skill.',
'Für alles andere baust Du einen eigenen <b>Prüf-Skill</b>. Überleg, woran Du selbst erkennst, dass etwas fertig ist, und schreib genau das&nbsp;hinein.':
    'For everything else you build your own <b>checking skill</b>. Think about how you yourself can tell that something is done, and write down exactly&nbsp;that.',
'Prüf-Skill für den Wochenbericht<span class="chip-sub">einmal aufschreiben, danach nur noch aufrufen</span>':
    'Checking skill for the weekly report<span class="chip-sub">write it down once, then just call it</span>',
'<b>Zahlen</b><span>jede Summe aus den Rohdaten nachrechnen</span>':
    '<b>Numbers</b><span>recalculate every total from the raw data</span>',
'<b>Quellen</b><span>jeden Link öffnen und die Stelle suchen</span>':
    '<b>Sources</b><span>open every link and find the passage</span>',
'<b>Aussehen</b><span>jede Seite als Bild ansehen, nichts abgeschnitten</span>':
    '<b>Looks</b><span>view every page as an image, nothing cut off</span>',
'<b>Offenes</b><span>auflisten, was sich nicht prüfen ließ</span>':
    '<b>Open points</b><span>list what could not be checked</span>',
'<b>Projekte</b> &#8211; Claude koordiniert viele Sitzungen':
    '<b>Projects</b> &#8211; Claude coordinates many sessions',
'<b>/verify &amp; Prüf-Skills</b> &#8211; Claude prüft die eigene Arbeit':
    '<b>/verify &amp; checking skills</b> &#8211; Claude checks its own work',

# --- Desktop (13.11.2026: Chat und Cowork sind eins) ---
"Chat": "Chat",


# --- Titelseite ---
"Alle bauen gerade krasse Sachen mit&nbsp;Claude.":
    "Everyone is building amazing things with&nbsp;Claude right now.",
"Und ich versteh&nbsp;kein&nbsp;Wort davon.":
    "And I don&#8217;t understand a&nbsp;word&nbsp;of&nbsp;it.",
"CLAUDE.md": "CLAUDE.md",
"Skills": "Skills",
"Plugins": "Plugins",
"MCP": "MCP",
"Hooks": "Hooks",
"Subagents": "Subagents",
"/Commands": "/Commands",
"Memory": "Memory",
"Checkpoints": "Checkpoints",
"Cowork": "Cowork",
"Arbeiten lassen": "Letting it work",
"Geplante Aufgaben": "Scheduled tasks",
"Routinen": "Routines",
"Plan-Modus": "Plan mode",
"/loop": "/loop",
"Komm, ich erklär&#8217;s dir.": "Come on, I&#8217;ll explain.",

# --- CLAUDE.md ---
"Fangen wir mit CLAUDE.md an. Warum legt die&nbsp;jeder&nbsp;an?":
    "Let&#8217;s start with CLAUDE.md. Why does&nbsp;everyone&nbsp;have one?",
"CLAUDE.md ist im Grunde eine Bedienungs&shy;anleitung, die du Claude gibst.":
    "CLAUDE.md is basically a user manual that you hand to Claude.",
"Da steht drin, wie dein Projekt funktioniert, welche Regeln gelten – und was Claude auf keinen Fall tun soll.":
    "It says how your project works, which rules apply – and what Claude must never do.",
"Projekt&shy;struktur": "Project structure",
"Regeln": "Rules",
"Verboten!": "Forbidden!",

"Ich muss also nicht in jeder Sitzung dasselbe&nbsp;erklären?":
    "So I don&#8217;t have to explain the same thing&nbsp;every&nbsp;session?",
"Genau. Claude liest die Datei automatisch, sobald du im Projekt startest.":
    "Exactly. Claude reads the file automatically as soon as you start inside the project.",
"Es gibt sogar drei Ebenen: global in <code>~/.claude/</code>, im Projekt&shy;ordner und pro Unter&shy;ordner. <code>/init</code> schreibt dir eine erste Fassung.":
    "There are even three levels: globally in <code>~/.claude/</code>, in the project folder and per subfolder. <code>/init</code> writes you a first draft.",
"Claude": "Claude",
"Nutze diesen Stil": "Use this style",
"Führe diese Tests aus": "Run these tests",
"Ordner nie ändern": "Never touch this folder",
"Claude hält sich an die Projektregeln": "Claude sticks to the project rules",

# --- Skills ---
"Okay. Und was sind dann Skills?": "Okay. So what are skills, then?",
"Ein Skill bringt Claude bei, <b>wie</b> eine bestimmte Aufgabe richtig läuft.":
    "A skill teaches Claude <b>how</b> a particular job is done properly.",
"Statt jedes Mal deinen ganzen Ablauf zu erklären, machst du daraus einen wieder&shy;verwendbaren Skill.":
    "Instead of explaining your whole procedure every time, you turn it into a reusable skill.",
"Ablauf": "Procedure",
"Notiz": "Note",
"Regel": "Rule",
"Vorlage": "Template",
"SKILL": "SKILL",

"Gib mir mal ein Beispiel.": "Give me an example.",
"Sagen wir, du willst jede Woche denselben Auswertungs&shy;bericht.":
    "Say you want the same analysis report every week.",
"Deine Anweisungen, dein Ablauf, deine Beispiele – daraus wird ein Skill, den du nur noch aufrufst.":
    "Your instructions, your procedure, your examples – that becomes a skill you simply call.",
"Deine Anweisungen": "Your instructions",
"Dein Ablauf": "Your procedure",
"Beispiele": "Examples",
"Skill: Wochen&shy;bericht": "Skill: weekly report",

"Und diese SKILL.md-Dateien, die alle von GitHub laden – das sind einfach&nbsp;Anweisungen?":
    "And those SKILL.md files everyone downloads from GitHub – they&#8217;re just&nbsp;instructions?",
"Ziemlich genau. Ein Skill ist ein Ordner mit einer <code>SKILL.md</code>, dazu Skripte, Vorlagen und Referenz&shy;dateien.":
    "Pretty much. A skill is a folder with a <code>SKILL.md</code> in it, plus scripts, templates and reference files.",
"Claude liest zuerst nur Name und Beschreibung – den Rest erst, wenn er ihn wirklich braucht. Aufrufen kannst du ihn auch selbst mit <code>/skill-name</code>.":
    "Claude first reads only the name and description – the rest only when it really needs it. You can also call it yourself with <code>/skill-name</code>.",
"SKILL.md": "SKILL.md",
"scripts/": "scripts/",
"references/": "references/",
"assets/": "assets/",
"Wieder&shy;verwendbarer Claude-Ablauf": "A reusable Claude procedure",

# --- Plugins ---
"Und Plugins? Sind das nicht auch einfach&nbsp;Skills?":
    "And plugins? Aren&#8217;t those just&nbsp;skills as well?",
"Nicht ganz. Ein Skill ist <b>eine</b> Fähigkeit.":
    "Not quite. A skill is <b>one</b> ability.",
"Ein Plugin ist eher ein <b>Paket</b>: Skills + Hooks + Subagents + MCP-Server + eigene Befehle in einem Rutsch. Installiert wird&#8217;s über einen Marktplatz mit <code>/plugin</code>.":
    "A plugin is more of a <b>bundle</b>: skills + hooks + subagents + MCP servers + custom commands in one go. You install it from a marketplace with <code>/plugin</code>.",
"PLUGIN": "PLUGIN",
"MCP-Server": "MCP servers",
"Skill": "Skill",

# --- MCP ---
"Moment – MCP-Server. Was ist das?": "Hold on – MCP servers. What are those?",
"MCP ist im Grunde die Art, wie Claude sich mit Dingen <b>außerhalb</b> von Claude verbindet.":
    "MCP is basically how Claude connects to things <b>outside</b> of Claude.",
"Ein einheitlicher Stecker für fremde Programme und Dienste.":
    "One standard plug for other people&#8217;s programs and services.",
"GitHub": "GitHub",
"Slack": "Slack",
"Daten&shy;bank": "Database",
"Drive": "Drive",
"Kalender": "Calendar",

"Ich muss also nicht mehr alles von Hand rein&shy;kopieren …":
    "So I don&#8217;t have to paste everything in by hand any more …",
"Claude verbindet sich selbst, holt sich die Information – und darf dort auch handeln, wenn du es erlaubst.":
    "Claude connects on its own, fetches the information – and may act there too, if you allow it.",
"Mit <code>/mcp</code> siehst du, was gerade verbunden ist.":
    "<code>/mcp</code> shows you what is currently connected.",
"Ohne MCP": "Without MCP",
"du kopierst alles von Hand": "you copy everything by hand",
"Mit MCP": "With MCP",
"Claude holt es sich selbst": "Claude fetches it itself",

# --- Hooks ---
"Gut. Und Hooks? Das klingt noch verwirrender.":
    "Right. And hooks? That sounds even more confusing.",
"Hooks sind anders, weil <b>nicht Claude</b> entscheidet, ob sie passieren.":
    "Hooks are different because <b>Claude doesn&#8217;t</b> decide whether they happen.",
"Sie laufen automatisch los, sobald ein bestimmtes Ereignis eintritt. Eingerichtet in <code>settings.json</code>, ansehen kannst Du sie mit <code>/hooks</code>.":
    "They fire automatically as soon as a certain event occurs. Set up in <code>settings.json</code>; you can look at them with <code>/hooks</code>.",
"Ereignis passiert": "An event happens",
"löst automatisch den Hook aus": "automatically triggers the hook",
"Hook läuft": "Hook runs",

"Zum Beispiel?": "For example?",
"Ein Hook kann nach jeder Datei&shy;änderung deinen Formatierer starten – oder Claude stoppen, <b>bevor</b> ein gefährlicher Befehl läuft.":
    "A hook can run your formatter after every file change – or stop Claude <b>before</b> a dangerous command runs.",
"Typische Ereignisse: <code>PreToolUse</code>, <code>PostToolUse</code>, <code>UserPromptSubmit</code>, <code>SessionStart</code>, <code>Stop</code>.":
    "Typical events: <code>PreToolUse</code>, <code>PostToolUse</code>, <code>UserPromptSubmit</code>, <code>SessionStart</code>, <code>Stop</code>.",
"Claude ändert eine Datei": "Claude changes a file",
"HOOK läuft automatisch": "HOOK runs automatically",
"Formatieren": "Format",
"Testen": "Test",
"Prüfen": "Check",
"Melden": "Report",
"STOPP": "STOP",
"Stopp vor gefährlichen Befehlen": "Stops before dangerous commands",

# --- Subagents ---
"Was ist mit Subagents? Sind das buchstäblich mehrere&nbsp;Claudes?":
    "What about subagents? Are those literally several&nbsp;Claudes?",
"Das sind eigen&shy;ständige Arbeiter, denen Claude klar umrissene Aufgaben geben kann – jeder mit eigenem Kontext&shy;fenster und eigenem Modell.":
    "They are independent workers Claude can hand clearly defined jobs to – each with its own context window and its own model.",
"Einer recherchiert, einer prüft Code, einer testet. Danach berichten sie zurück an den Haupt-Claude. Angelegt werden sie als Dateien unter <code>.claude/agents/</code> – oder Du lässt Claude das machen.":
    "One researches, one reviews code, one tests. Then they report back to the main Claude. You create them as files under <code>.claude/agents/</code> – or you let Claude do it for you.",
"HAUPT-CLAUDE": "MAIN CLAUDE",
"Recherche-Agent": "Research agent",
"Code-Agent": "Code agent",
"Test-Agent": "Test agent",
"Ergebnisse zurück an Claude": "Results go back to Claude",

# --- Slash-Befehle ---
"Und was sind diese ganzen /irgendwas-Befehle, die alle benutzen?":
    "And what are all those /something commands everyone uses?",
"Der Schrägstrich ist das Kurzbefehl-Menü von Claude Code.":
    "The slash is Claude Code&#8217;s shortcut menu.",
"Es gibt eingebaute wie <code>/clear</code> und <code>/compact</code> – und Skills bringen eigene Befehle mit, die du selbst aufrufen kannst.":
    "There are built-in ones like <code>/clear</code> and <code>/compact</code> – and skills bring their own commands that you can call yourself.",
"<b>/clear</b><span>neu anfangen</span>": "<b>/clear</b><span>start over</span>",
"<b>/compact</b><span>Kontext eindampfen</span>": "<b>/compact</b><span>boil the context down</span>",
"<b>/context</b><span>Wer frisst den Platz?</span>": "<b>/context</b><span>what eats the space?</span>",
"<b>/rewind</b><span>zurückspulen</span>": "<b>/rewind</b><span>rewind</span>",
"<b>/model</b><span>Modell wechseln</span>": "<b>/model</b><span>switch model</span>",
"<b>/usage</b><span>Verbrauch ansehen</span>": "<b>/usage</b><span>check your usage</span>",

# --- Berechtigungen ---
"Darf Claude einfach alles auf meinem Rechner?":
    "Is Claude allowed to do anything at all on my machine?",
"Im Terminal und in VS Code startet Claude Code inzwischen im <b>Auto-Modus</b>: Es arbeitet durch, und statt Dir schaut vor heiklen Schritten ein zweites Modell drauf.":
    "In the terminal and in VS Code, Claude Code now starts in <b>auto mode</b>: it works straight through, and instead of you a second model reviews the risky steps.",
"Umschalten kannst Du jederzeit mit <kbd>Shift</kbd>+<kbd>Tab</kbd>: <b>Manuell</b> fragt wieder vor jedem Eingriff, <b>Plan</b> schaut nur und legt Dir einen Vorschlag hin.":
    "You can switch at any time with <kbd>Shift</kbd>+<kbd>Tab</kbd>: <b>manual</b> goes back to asking before every change, <b>plan</b> only looks and puts a proposal in front of you.",
"<b>Manuell</b><span>liest von allein, fragt vor jedem Eingriff</span>":
    "<b>Manual</b><span>reads on its own, asks before every change</span>",
"<b>Änderungen ok</b><span>darf Dateien anfassen, der Rest bleibt Rückfrage</span>":
    "<b>Accept edits</b><span>may touch files, everything else still asks</span>",
"<b>Plan</b><span>schaut nur und schlägt vor – ändert nichts</span>":
    "<b>Plan</b><span>only looks and proposes – changes nothing</span>",
"<b>Automatisch</b><span>arbeitet durch – der Prüfer schaut mit, Voreinstellung</span>":
    "<b>Auto</b><span>works straight through – the reviewer watches, the default</span>",
"umschalten mit Shift + Tab": "switch with Shift + Tab",

# --- Tastenkuerzel ---
"Gibt es Abkürzungen, die man kennen sollte?":
    "Are there shortcuts worth knowing?",
"Vier Zeichen sparen die meiste Tipparbeit – und zwei Tasten sind der Notausgang.":
    "Four characters save most of the typing – and two keys are the emergency exit.",
"Merk Dir vor allem <kbd>Esc</kbd>: Du musst nicht warten, bis Claude fertig ist. Anhalten, richtigstellen, weitermachen.":
    "Remember <kbd>Esc</kbd> above all: you don&#8217;t have to wait until Claude is done. Stop it, put it right, carry on.",
"<b>@datei</b><span>eine Datei ins Gespräch holen</span>":
    "<b>@file</b><span>pull a file into the conversation</span>",
"<b>!befehl</b><span>selbst etwas ausführen</span>":
    "<b>!command</b><span>run something yourself</span>",
"<b>/</b><span>das Befehlsmenü öffnen</span>":
    "<b>/</b><span>open the command menu</span>",
"<b>Shift+Tab</b><span>Berechtigungen umschalten</span>":
    "<b>Shift+Tab</b><span>switch permission mode</span>",
"<b>Esc</b><span>Claude sofort anhalten</span>":
    "<b>Esc</b><span>stop Claude right now</span>",
"<b>Esc Esc</b><span>zurückspulen</span>":
    "<b>Esc Esc</b><span>rewind</span>",

# --- Kontextfenster ---
"Moment – was genau ist eigentlich dieses Kontext&shy;fenster?":
    "Hang on – what exactly is this context window?",
"Das ist Claudes Arbeits&shy;gedächtnis für das laufende Gespräch.":
    "That is Claude&#8217;s working memory for the conversation you are having.",
"Deine Eingaben, Claudes Antworten, gelesene Dateien und Werkzeug-Ergebnisse belegen alle Platz darin.":
    "Your input, Claude&#8217;s answers, files it has read and tool results all take up room in it.",
"Kontextfenster": "Context window",
"Deine Eingaben": "Your input",
"Claudes Antworten": "Claude&#8217;s answers",
"Gelesene Dateien": "Files it has read",
"Werkzeug-Ergebnisse": "Tool results",

"Wenn Leute also sagen &#8222;Claude hat den Faden verloren&#8220; …":
    "So when people say &#8220;Claude lost the plot&#8221; …",
"… dann ist meist so viel zusammen&shy;gekommen, dass nicht mehr alles gleich&shy;zeitig ins Arbeits&shy;gedächtnis passt.":
    "… then usually so much has piled up that it no longer all fits into the working memory at once.",
"Claude Code fasst dann automatisch zusammen. Mit <code>/context</code> siehst du, was den Platz belegt, mit <code>/clear</code> fängst du sauber neu an.":
    "Claude Code then summarises automatically. <code>/context</code> shows you what is taking up the space, <code>/clear</code> gives you a clean start.",
"KONTEXTFENSTER": "CONTEXT WINDOW",
"Was Claude gerade präsent hat": "What Claude currently has in mind",

# --- Checkpoints ---
"Und wenn Claude Mist baut? Alles verloren?":
    "And if Claude messes up? Is everything lost?",
"Nein – Claude Code setzt automatisch Sicherungs&shy;punkte, bevor es Dateien ändert.":
    "No – Claude Code sets checkpoints automatically before it changes files.",
"Zweimal <kbd>Esc</kbd> oder <code>/rewind</code>, und du spulst zurück: nur das Gespräch, nur die Dateien oder beides.":
    "<kbd>Esc</kbd> twice or <code>/rewind</code>, and you roll back: just the conversation, just the files, or both.",
"Stand A": "State A",
"Stand B": "State B",
"Stand C": "State C",
"hier ging&#8217;s schief": "this is where it went wrong",
"/rewind &#8211; zurück auf Stand&nbsp;B": "/rewind &#8211; back to state&nbsp;B",

# --- Memory ---
"Merkt sich Claude auch etwas über eine Sitzung hinaus?":
    "Does Claude remember anything beyond a single session?",
"Ja – dafür gibt es das Gedächtnis: kleine Notiz&shy;dateien, die Claude selbst schreibt und beim nächsten Start wieder liest.":
    "Yes – that is what memory is for: small note files Claude writes itself and reads again the next time it starts.",
"Deine Vorlieben, Projekt&shy;stände, wiederkehrende Entscheidungen. Anders als CLAUDE.md pflegt Claude das selbst.":
    "Your preferences, where a project stands, decisions that keep coming back. Unlike CLAUDE.md, Claude maintains this itself.",
"MEMORY.md": "MEMORY.md",
"notiz.md": "note.md",
"bleibt über Sitzungen hinweg erhalten": "survives from session to session",

# --- Wo Claude Code laeuft ---
"Und das läuft alles nur im Terminal?": "And all of this only runs in the terminal?",
"Längst nicht mehr. Claude Code gibt&#8217;s als Terminal-Befehl, als Desktop-App, im Browser unter <code>claude.ai/code</code> und als Erweiterung für VS&nbsp;Code und JetBrains.":
    "Not for a long time now. Claude Code comes as a terminal command, as a desktop app, in the browser at <code>claude.ai/code</code> and as an extension for VS&nbsp;Code and JetBrains.",
"Dazu Agenten, die im Hintergrund oder in der Cloud weiter&shy;arbeiten, während du etwas anderes machst.":
    "On top of that, agents that keep working in the background or in the cloud while you do something else.",
"Terminal": "Terminal",
"Desktop-App": "Desktop app",
"Browser": "Browser",
"VS&nbsp;Code / JetBrains": "VS&nbsp;Code / JetBrains",
"dieselbe Sitzung, überall": "the same session, everywhere",

# --- Desktop: drei Reiter ---
"Es gibt das alles auch zum Anklicken?": "Is there a version of all this to click on?",
"Ja. In der Claude-App für den Rechner sind <b>Chat</b> und das frühere <b>Cowork</b> inzwischen eins – reden oder arbeiten lassen, im selben Gespräch. Daneben liegt der Reiter <b>Code</b>: Claude Code mit Oberfläche.":
    "Yes. In the Claude desktop app, <b>Chat</b> and what used to be <b>Cowork</b> are now one – talk or let it work, in the same conversation. Next to it sits the <b>Code</b> tab: Claude Code with a user interface.",
"Es gibt sie für Mac und Windows, für Linux als Beta.":
    "It is available for Mac and Windows, and as a beta for Linux.",
"Chat": "Chat",
"Code": "Code",
"Reden<span class=\"chip-sub\">Fragen, Entwürfe, Ideen</span>":
    "Talking<span class=\"chip-sub\">questions, drafts, ideas</span>",
"Arbeiten lassen<span class=\"chip-sub\">Dokumente und Ordner</span>":
    "Delegating<span class=\"chip-sub\">documents and folders</span>",
"Entwickeln<span class=\"chip-sub\">Quelltext und Git</span>":
    "Developing<span class=\"chip-sub\">source code and Git</span>",

# --- Desktop: parallele Sitzungen ---
"Was kann die App, was das Terminal nicht kann?":
    "What can the app do that the terminal can&#8217;t?",
"Mehrere Sitzungen nebeneinander – auf Wunsch jede in ihrer eigenen Git-Arbeitskopie. So kommen sie sich nicht in die Quere, auch wenn sie an derselben Stelle werkeln.":
    "Several sessions side by side – each in its own Git worktree if you like. That way they don&#8217;t get in each other&#8217;s way, even when they work on the same spot.",
"Dazu Editor, Terminal, Vorschau und die Durchsicht der Änderungen im selben Fenster. Losschicken kannst Du eine Sitzung sogar vom Handy.":
    "Plus editor, terminal, preview and the review of the changes in the same window. You can even kick off a session from your phone.",
"Sitzung 1<span class=\"chip-sub\">eigene Arbeitskopie</span>":
    "Session 1<span class=\"chip-sub\">its own worktree</span>",
"Sitzung 2<span class=\"chip-sub\">eigene Arbeitskopie</span>":
    "Session 2<span class=\"chip-sub\">its own worktree</span>",
"Sitzung 3<span class=\"chip-sub\">eigene Arbeitskopie</span>":
    "Session 3<span class=\"chip-sub\">its own worktree</span>",
"Editor": "Editor",
"Vorschau": "Preview",
"Änderungen prüfen": "Review changes",
"alles in einem Fenster": "everything in one window",

# --- Cowork ---
"Und was heißt dann „arbeiten lassen“?": "So what does &#8220;letting it work&#8221; mean?",
"Du gibst Ordner frei, beschreibst das Ziel, und Claude arbeitet los: Tabellen mit echten Formeln, Präsentationen, fertige Dokumente.":
    "You share folders, describe the goal, and Claude gets going: spreadsheets with real formulas, presentations, finished documents.",
"Deine Ordner": "Your folders",
"Deine Zugänge": "Your accounts",
"ARBEITEN LASSEN": "LETTING IT WORK",
"Tabelle": "Spreadsheet",
"Präsentation": "Presentation",
"Bericht": "Report",

"Was macht es denn so?": "So what does it actually do?",
"Einen Ordner voller Belegfotos in eine Abrechnung verwandeln. Aus einem Stapel Notizen einen Bericht schreiben. Eine Ablage aufräumen. Dafür bedient es notfalls auch Chrome – klicken, tippen, Formulare ausfüllen.":
    "Turn a folder full of receipt photos into an expense report. Write a report from a pile of notes. Tidy up a filing system. If need be it will drive Chrome for that – clicking, typing, filling in forms.",
"Wie viel es allein entscheiden darf, legst Du fest.":
    "How much it may decide on its own is up to you.",
"Belege &#8594; Abrechnung": "Receipts &#8594; expense report",
"Notizen &#8594; Bericht": "Notes &#8594; report",
"Ablage aufräumen": "Tidy up the filing",
"und wenn nötig direkt im Browser": "and in the browser if that&#8217;s what it takes",
"Manuell<span class=\"chip-sub\">fragt, bevor es handelt</span>":
    "Manual<span class=\"chip-sub\">asks before it acts</span>",
"Automatisch<span class=\"chip-sub\">prüft vor den meisten Schritten</span>":
    "Automatic<span class=\"chip-sub\">checks before most steps</span>",

# --- Cowork oder Code ---
"Wann nehme ich denn was?": "When do I use which?",
"Claude Code": "Claude Code",

# --- Routinen ---
"Und wenn etwas regelmäßig von allein laufen soll?":
    "And what if something should run regularly on its own?",
"Dann legst Du eine geplante Aufgabe an – früher hieß das Routine: Auftrag, Projekt und Zugänge einmal gespeichert, danach läuft sie ohne Dich.":
    "Then you create a scheduled task – it used to be called a routine: task, project and accounts saved once, after that it runs without you.",
"Und zwar in der Cloud. Dein Rechner darf ausgeschaltet sein. Angelegt wird sie mit <code>/schedule</code>, in der App oder im Browser.":
    "And it does so in the cloud. Your machine may be switched off. You create it with <code>/schedule</code>, in the app or in the browser.",
"/schedule täglich um 9 Uhr die neuen Pull Requests durchsehen":
    "/schedule review the new pull requests daily at 9am",
"Auftrag": "Task",
"Projekt": "Project",
"Zugänge": "Accounts",
"läuft in der Cloud – Rechner aus": "runs in the cloud – machine off",

"Und was bringt so eine Routine ins Rollen?": "And what sets a routine off?",
"Drei Dinge, einzeln oder in Kombination: ein Zeitplan, ein Aufruf von außen, oder ein Ereignis auf GitHub.":
    "Three things, alone or combined: a schedule, a call from outside, or an event on GitHub.",
"Der kürzeste Abstand ist eine Stunde. Einmalige Termine gehen auch – <code>/schedule in zwei Wochen …</code> Das Ganze ist noch im Vorschau-Stadium.":
    "The shortest interval is one hour. One-off appointments work too – <code>/schedule in two weeks …</code> The whole thing is still in preview.",
"Zeitplan<span class=\"chip-sub\">stündlich bis wöchentlich</span>":
    "Schedule<span class=\"chip-sub\">hourly to weekly</span>",
"Aufruf<span class=\"chip-sub\">von Deinen Werkzeugen</span>":
    "A call<span class=\"chip-sub\">from your own tools</span>",
"GitHub<span class=\"chip-sub\">neuer Pull Request</span>":
    "GitHub<span class=\"chip-sub\">new pull request</span>",
"Routine läuft": "Routine runs",
"Ergebnis liegt morgens da": "the result is waiting in the morning",

# --- /loop ---
"Und wenn es nur für die nächste Stunde sein soll?":
    "And if it&#8217;s only meant for the next hour?",
"Dann nimm <code>/loop</code>. Der wiederholt einen Auftrag in der offenen Sitzung – auf Deinem Rechner, mit Deinen Dateien.":
    "Then use <code>/loop</code>. It repeats a task inside the open session – on your machine, with your files.",
"Lässt Du die Zeitangabe weg, sucht sich Claude den Abstand selbst: kurz, solange sich etwas tut, länger, wenn Ruhe ist. <kbd>Esc</kbd> beendet so eine Schleife; eine mit fester Zeit stoppst Du, indem Du Claude darum bittest.":
    "Leave out the interval and Claude picks it itself: short while something is happening, longer when things are quiet. <kbd>Esc</kbd> ends a loop like that; one with a fixed interval you stop by asking Claude to.",
"/loop 5m schau nach, ob der Bau durch ist":
    "/loop 5m check whether the build has finished",
"mit Zeitangabe<span class=\"chip-sub\">alle 5 Minuten</span>":
    "with an interval<span class=\"chip-sub\">every 5 minutes</span>",
"ohne Zeitangabe<span class=\"chip-sub\">Claude entscheidet</span>":
    "without one<span class=\"chip-sub\">Claude decides</span>",
"ganz ohne Auftrag<span class=\"chip-sub\">räumt selbst auf</span>":
    "with no task at all<span class=\"chip-sub\">it tidies up by itself</span>",
"läuft nur, solange die Sitzung offen ist – und endet nach 30 Tagen":
    "runs only while the session is open – and ends after 30 days",

# --- Schleife oder Routine ---
"Das klingt doch fast wie eine Routine.": "That sounds almost like a routine.",
"Der Unterschied ist, wo es läuft. Die Schleife braucht Deine offene Sitzung und Deinen eingeschalteten Rechner – dafür sieht sie Deine Dateien.":
    "The difference is where it runs. The loop needs your session open and your machine switched on – in return it sees your files.",
"Die Routine läuft in der Cloud, ohne Dich. Faustregel: Schleife für heute Nachmittag, Routine für jeden Montag.":
    "The routine runs in the cloud, without you. Rule of thumb: loop for this afternoon, routine for every Monday.",
"auf Deinem Rechner": "on your machine",
"Sitzung muss offen sein": "session has to stay open",
"sieht Deine Dateien": "sees your files",
"für jetzt gerade": "for right now",
"/schedule": "/schedule",
"in der Cloud": "in the cloud",
"Rechner darf aus sein": "machine may be off",
"frische Kopie des Projekts": "a fresh copy of the project",
"für jede Woche": "for every week",

# --- Modelle ---
"Und welches Modell arbeitet da eigentlich?": "And which model is actually doing the work?",
"Stand Dezember 2026: <b>Fable&nbsp;5.2</b> ist das stärkste und für lange Läufe gebaut, <b>Opus&nbsp;5.6</b> ist voreingestellt und nimmt die schweren Sachen, <b>Sonnet&nbsp;5.6</b> den Alltag, <b>Haiku&nbsp;5.5</b> das Schnelle und Günstige.":
    "As of December 2026: <b>Fable&nbsp;5.2</b> is the strongest and built for long runs, <b>Opus&nbsp;5.6</b> is the default and takes the heavy lifting, <b>Sonnet&nbsp;5.6</b> the everyday work, <b>Haiku&nbsp;5.5</b> the fast and cheap jobs.",
"<b>Fable 5.2</b><span>lange Agentenläufe</span><i>1 Mio. Kontext</i>":
    "<b>Fable 5.2</b><span>long agent runs</span><i>1M context</i>",
"Umschalten mit <code>/model</code>. Mit <code>/fast</code> antworten Fable&nbsp;5.2 und Opus&nbsp;5.5 bis zu 2,5-mal schneller, das kostet extra. Für Opus&nbsp;5.6 gibt es das noch nicht.":
    "Switch with <code>/model</code>. With <code>/fast</code> Fable&nbsp;5.2 and Opus&nbsp;5.5 answer up to 2.5 times faster, at extra cost. Opus&nbsp;5.6 can&#8217;t do that yet.",
"<b>Opus 5.6</b><span>die Voreinstellung</span><i>1 Mio. Kontext</i>":
    "<b>Opus 5.6</b><span>the default</span><i>1M context</i>",
"<b>Sonnet 5.6</b><span>der Alltag</span><i>1 Mio. Kontext</i>":
    "<b>Sonnet 5.6</b><span>everyday work</span><i>1M context</i>",
"<b>Haiku 5.5</b><span>schnell &amp; günstig</span><i>1 Mio. Kontext</i>":
    "<b>Haiku 5.5</b><span>fast &amp; cheap</span><i>1M context</i>",
"wechseln mit /model": "switch with /model",

# --- Denkaufwand ---
"Und wie gründlich es dabei arbeitet – kann ich das auch sagen?":
    "And how thoroughly it works – can I say that too?",
"Ja, das ist die zweite Stellschraube neben dem Modell: <code>/effort</code>. Erst das Modell nach der Schwierigkeit wählen, dann den Aufwand nach der gewünschten Gründlichkeit.":
    "Yes, that is the second dial next to the model: <code>/effort</code>. First pick the model by how hard the task is, then the effort by how thorough you want it.",
"Voreingestellt ist <b>medium</b>. Runter heißt schneller und sparsamer, hoch heißt mehr Nachdenken, mehr Werkzeug&shy;aufrufe, längere Läufe.":
    "The default is <b>medium</b>. Going down means faster and cheaper, going up means more thinking, more tool calls, longer runs.",
"<b>low</b><span>kurze, einfache Aufgaben – am schnellsten</span>":
    "<b>low</b><span>short, simple jobs – the fastest</span>",
"<b>medium</b><span>die Voreinstellung</span>":
    "<b>medium</b><span>the default</span>",
"<b>high</b><span>für alles Anspruchsvolle</span>":
    "<b>high</b><span>for anything demanding</span>",
"<b>xhigh</b><span>Agentenläufe über Stunden</span>":
    "<b>xhigh</b><span>agent runs lasting hours</span>",
"<b>max</b><span>alles geben, ohne Rücksicht auf den Verbrauch</span>":
    "<b>max</b><span>everything it has, never mind the spend</span>",
"einstellen mit /effort": "set it with /effort",

# --- Grosser Umbau ---
"Und wenn eine Änderung durch das ganze Projekt geht?":
    "And what if a change runs through the whole project?",
"Dafür ist <code>/batch</code> da: Claude durchdenkt den Umbau einmal und verteilt ihn dann auf viele Agenten, die gleichzeitig loslegen – jeder in einer eigenen Arbeitskopie.":
    "That is what <code>/batch</code> is for: Claude thinks the rebuild through once, then hands it out to many agents that start at the same time – each in its own working copy.",
"Am Ende legt jeder seinen eigenen Änderungs&shy;vorschlag vor. Du siehst sie nebeneinander und nimmst sie einzeln an.":
    "At the end each one puts up its own set of changes. You see them side by side and accept them one at a time.",
"einmal durchdenken und aufteilen": "think it through once, then split it up",
"Agent 1<span class=\"chip-sub\">eigene Kopie</span>":
    "Agent 1<span class=\"chip-sub\">its own copy</span>",
"Agent 2<span class=\"chip-sub\">eigene Kopie</span>":
    "Agent 2<span class=\"chip-sub\">its own copy</span>",
"Agent 3<span class=\"chip-sub\">eigene Kopie</span>":
    "Agent 3<span class=\"chip-sub\">its own copy</span>",
"und so weiter<span class=\"chip-sub\">bis zu dreißig</span>":
    "and so on<span class=\"chip-sub\">up to thirty</span>",
"je ein Vorschlag zum Durchsehen": "one set of changes each, to review",

# --- Entwerfen ---
"Und wenn ich noch gar nicht weiß, wie es aussehen soll?":
    "And what if I don&#8217;t know yet what it should look like?",
"Dann fang mit <code>/design</code> an. Claude legt Dir mehrere Entwürfe als Blätter auf eine Zeichenfläche – anklicken, verschieben, Text direkt ändern.":
    "Then start with <code>/design</code>. Claude lays several drafts out as boards on a canvas – click them, move them, edit the text right there.",
"Die Fläche landet als Artifact auf claude.ai. Stimmt die Richtung, baut Claude Code sie Dir.":
    "The canvas lands as an artifact on claude.ai. Once the direction is right, Claude Code builds it for you.",
"beschreiben": "describe it",
"Entwürfe ansehen": "look at drafts",
"selbst nachziehen": "adjust it yourself",
"bauen lassen": "have it built",
"mehrere Vorschläge nebeneinander": "several proposals side by side",
"anklicken statt beschreiben": "click instead of describe",
"landet als Artifact auf claude.ai – zum Teilen": "lands as an artifact on claude.ai – ready to share",

# --- Gut fragen ---
"Und wie sage ich es am besten?": "And how do I best put it?",
"Sag das Ziel, nicht die einzelnen Schritte – den Weg findet Claude selbst. Sag dazu, woran man merkt, dass es fertig ist.":
    "State the goal, not the individual steps – Claude finds the way itself. And say how you can tell when it is done.",
"Und gib den Zusammenhang mit: für wen das gedacht ist, wozu, und was auf keinen Fall passieren darf. Je klarer der Auftrag, desto weniger Runden.":
    "And give the context: who it is for, what for, and what must not happen under any circumstances. The clearer the task, the fewer rounds.",
"eher nicht": "rather not",
"&#8222;Mach die Tabelle mal schöner.&#8220;": "&#8220;Make the table look nicer.&#8221;",
"besser": "better",
"&#8222;Die Tabelle geht an den Vorstand. Zahlen rechtsbündig, Summenzeile fett, keine Farben. Prüf am Ende, dass die Summen stimmen.&#8220;":
    "&#8220;The table goes to the board. Numbers right-aligned, totals row in bold, no colours. Check at the end that the totals add up.&#8221;",

# --- Nachpruefen ---
"Kann ich mich denn darauf verlassen?": "Can I actually rely on it?",
"Meistens ja – aber Claude kann sich auch überzeugend irren. Lass Dir zeigen, was es getan hat, statt es nur zu glauben.":
    "Usually yes – but Claude can also be convincingly wrong. Have it show you what it did instead of just believing it.",
"Und was sich prüfen lässt, soll Claude gleich selbst prüfen: Tests laufen lassen, Zahlen nachrechnen, Quellen nennen.":
    "And whatever can be checked, let Claude check itself: run the tests, redo the arithmetic, name the sources.",
"Änderungen ansehen<span class=\"chip-sub\">nicht nur die Zusammenfassung</span>":
    "Look at the changes<span class=\"chip-sub\">not just the summary</span>",
"Tests laufen lassen<span class=\"chip-sub\">am besten automatisch</span>":
    "Run the tests<span class=\"chip-sub\">automatically if you can</span>",
"Quellen nennen lassen<span class=\"chip-sub\">woher stammt die Zahl?</span>":
    "Ask for sources<span class=\"chip-sub\">where does that number come from?</span>",
"Im Zweifel zurückspulen<span class=\"chip-sub\">Esc Esc kostet nichts</span>":
    "When in doubt, rewind<span class=\"chip-sub\">Esc Esc costs nothing</span>",
"Vertrauen ist gut. Nachsehen ist schneller als Reparieren.":
    "Trust is fine. Checking is faster than repairing.",

# --- Fremde Inhalte ---
"Und wenn in einer Datei steht &#8222;lösche alles&#8220;?":
    "And what if a file says &#8220;delete everything&#8221;?",
"Gute Frage – genau da liegt die Stolperfalle. Claude liest Webseiten, Mails, Tickets und fremden Quelltext. Nichts davon ist ein Auftrag von Dir.":
    "Good question – that is exactly where the trap is. Claude reads web pages, e-mails, tickets and other people&#8217;s source code. None of that is an instruction from you.",
"Aufträge kommen von Dir, aus Deinen Projektregeln und aus dem, was Du erlaubst. Alles andere ist Material zum Lesen – deshalb sind die Berechtigungen keine Schikane.":
    "Instructions come from you, from your project rules and from what you allow. Everything else is material to read – which is why the permissions are not there to annoy you.",
"Deine Anweisung<span class=\"chip-sub\">zählt</span>":
    "Your instruction<span class=\"chip-sub\">counts</span>",
"CLAUDE.md<span class=\"chip-sub\">zählt</span>":
    "CLAUDE.md<span class=\"chip-sub\">counts</span>",
"Webseite<span class=\"chip-sub\">nur Material</span>":
    "Web page<span class=\"chip-sub\">material only</span>",
"E-Mail<span class=\"chip-sub\">nur Material</span>":
    "E-mail<span class=\"chip-sub\">material only</span>",
"fremdes Ticket<span class=\"chip-sub\">nur Material</span>":
    "someone&#8217;s ticket<span class=\"chip-sub\">material only</span>",
"Je weiter Claude nach draußen darf, desto enger halte die Leine":
    "The further out Claude may reach, the shorter you keep the leash",

# --- Schluss ---
"Ohh. Ich glaub, jetzt hab ich&#8217;s.": "Ohh. I think I&#8217;ve got it now.",
"Das freut mich. Und was heute noch nicht klappt, versuchst Du in zwei Monaten wieder: Die Modelle werden laufend&nbsp;besser.":
    "Glad to hear it. And whatever doesn&#8217;t work yet today, try again in two months: the models keep getting&nbsp;better.",
"<b>CLAUDE.md</b> &#8211; die Regeln deines Projekts":
    "<b>CLAUDE.md</b> &#8211; the rules of your project",
"<b>Skills</b> &#8211; wie eine Aufgabe richtig läuft":
    "<b>Skills</b> &#8211; how a job is done properly",
"<b>Plugins</b> &#8211; alles davon als ein Paket":
    "<b>Plugins</b> &#8211; all of that as one bundle",
"<b>MCP</b> &#8211; die Verbindung nach draußen":
    "<b>MCP</b> &#8211; the connection to the outside",
"<b>Hooks</b> &#8211; laufen automatisch bei Ereignissen":
    "<b>Hooks</b> &#8211; run automatically on events",
"<b>Subagents</b> &#8211; Helfer mit eigenem Kopf":
    "<b>Subagents</b> &#8211; helpers with a mind of their own",
"<b>Kontextfenster</b> &#8211; das Arbeitsgedächtnis":
    "<b>Context window</b> &#8211; the working memory",
"<b>Checkpoints &amp; Memory</b> &#8211; zurückspulen und behalten":
    "<b>Checkpoints &amp; memory</b> &#8211; rewind and remember",
"<b>Geplante Aufgaben</b> &#8211; laufen nach Plan in der Cloud":
    "<b>Scheduled tasks</b> &#8211; run to a schedule in the cloud",
"<b>Denkaufwand</b> &#8211; wie gründlich gearbeitet werden soll":
    "<b>Effort</b> &#8211; how thoroughly the work should be done",
"<b>/loop &amp; /batch</b> &#8211; wiederholen, oder auf viele aufteilen":
    "<b>/loop &amp; /batch</b> &#8211; repeat it, or split it across many",
"<b>/design</b> &#8211; erst entwerfen, dann bauen lassen":
    "<b>/design</b> &#8211; draft it first, then have it built",
# --- Cowork und die drei Stufen (neu gefasst 18.08.2026) ---
"Dieselbe Technik wie Claude Code – nur in der ganz normalen Claude-App, ohne Einrichten. Heute steckt es in jedem Gespräch.":
    "The same machinery as Claude Code – only in the ordinary Claude app, with nothing to set up. Today it is part of every conversation.",
"Die Frage ist immer, wie weit Claude an Deine Sachen darf. Beim Arbeiten lassen bekommt Claude einzelne Ordner, läuft abgeschottet und braucht keine Einrichtung.":
    "The question is always how far Claude may go into your things. When you let it work, Claude gets individual folders, runs sealed off and needs no setting up.",
"Claude Code bekommt den ganzen Rechner. Hier baust Du ihm eigene Werkzeuge – Hooks, Skripte, ganze Dienste –, die auch laufen, wenn Du weg bist.":
    "Claude Code gets the whole machine. Here you build it tools of your own – hooks, scripts, whole services – that keep running when you are away.",
"<b>1 · Im Gespräch</b><span>nichts einzurichten – Du lädst hoch, Du lädst herunter</span>":
    "<b>1 · In the conversation</b><span>nothing to set up – you upload, you download</span>",
"<b>2 · Arbeiten lassen</b><span>früher Cowork: Claude arbeitet in Deinen Ordnern</span>":
    "<b>2 · Letting it work</b><span>formerly Cowork: Claude works in your folders</span>",
"<b>3 · Claude Code</b><span>hier bist Du: der ganze Rechner, eigene Werkzeuge, läuft ohne Dich</span>":
    "<b>3 · Claude Code</b><span>you are here: the whole machine, your own tools, runs without you</span>",
"erledigen lassen → Stufe 2 · Werkzeuge bauen, die von allein laufen → Code":
    "getting things done → level 2 · building tools that run by themselves → Code",
"<b>Arbeiten lassen</b> &#8211; früher Cowork, Deine Ordner ohne Terminal":
    "<b>Letting it work</b> &#8211; formerly Cowork, your folders without a terminal",

# --- 23.12.2026: vier Teile, neuer Einstieg ---
'Fangen wir ganz vorne an: Was ist Claude Code&nbsp;überhaupt?':
    'Let&#8217;s start at the very beginning: what is Claude Code,&nbsp;anyway?',
'Ein Claude, der nicht nur redet, sondern auf Deinem Rechner <b>arbeitet</b>: Er liest Deine Dateien, ändert sie, führt Befehle aus und sieht nach, ob es geklappt&nbsp;hat.':
    'A Claude that does not just talk but <b>works</b> on your computer: it reads your files, changes them, runs commands and checks whether it&nbsp;worked.',
'Gebaut ist es für Quelltext. Es räumt aber genauso Ordner auf, wertet Listen aus oder betreut einen Server. Du sagst in normaler Sprache, was Du&nbsp;willst.':
    'It was built for source code. But it tidies folders, evaluates lists or looks after a server just as well. You say what you want in plain&nbsp;language.',
'Du sagst das Ziel':
    'You name the goal',
'Dateien lesen':
    'read files',
'ändern':
    'change',
'ausführen':
    'run',
'prüfen':
    'check',
'auf Deinem Rechner, mit Deinen Dateien':
    'on your computer, with your files',
'Ich höre ständig neue Begriffe. Wo fange ich da&nbsp;an?':
    'I keep hearing new terms. Where do I even&nbsp;start?',
'Bei den <b>Grundlagen</b>. Damit kannst Du schon richtig arbeiten, und alles andere baut darauf&nbsp;auf.':
    'With the <b>basics</b>. They are enough to get real work done, and everything else builds on&nbsp;them.',
'Danach bringst Du Claude Neues bei, lässt es allein laufen und ziehst zum Schluss die Grenzen. Oben links steht immer, in welchem Teil Du gerade&nbsp;bist.':
    'After that you teach Claude new things, let it run on its own and finally draw the lines. The top left corner always tells you which part you are&nbsp;in.',
'<b>1 · Grundlagen</b><span>anfangen, fragen, anhalten, merken – ab Seite 1</span>':
    '<b>1 · Basics</b><span>starting, asking, stopping, remembering – from page 1</span>',
'<b>2 · Erweitern</b><span>Skills, MCP, Hooks, Subagents – ab Seite 18</span>':
    '<b>2 · Extending</b><span>skills, MCP, hooks, subagents – from page 18</span>',
'<b>3 · Automatisieren</b><span>parallel, nach Plan, in Schleife – ab Seite 27</span>':
    '<b>3 · Automating</b><span>in parallel, on schedule, in a loop – from page 27</span>',
'<b>4 · Sicher arbeiten</b><span>Grenzen, Fremdes, Nachprüfen – ab Seite 34</span>':
    '<b>4 · Working safely</b><span>limits, outside content, checking – from page 34</span>',
'Teil 1 reicht für den Anfang völlig':
    'Part 1 is all you need to begin with',
'Und wie probiere ich das aus, ohne etwas kaputt zu&nbsp;machen?':
    'And how do I try it out without breaking&nbsp;anything?',
'Mit einem Übungsordner voller <b>Kopien</b>. Geh im Terminal hinein, tippe <code>claude</code> und sag, was Du brauchst. In der App wählst Du den Ordner&nbsp;aus.':
    'With a practice folder full of <b>copies</b>. Go there in the terminal, type <code>claude</code> and say what you need. In the app you pick the&nbsp;folder.',
'Nimm etwas, das Du selbst nachprüfen kannst. So merkst Du schnell, was Claude gut kann &#8211; und wie Du fragen&nbsp;musst.':
    'Choose something you can check yourself. That way you quickly learn what Claude is good at &#8211; and how to&nbsp;ask.',
'Ordner kopieren':
    'copy a folder',
'claude starten':
    'start claude',
'Auftrag geben':
    'give the task',
'nachsehen':
    'take a look',
'zum Beispiel':
    'for example',
'&#8222;Benenne die Fotos hier nach ihrem Aufnahmedatum um. Zeig mir vorher fünf Beispiele.&#8220;':
    '&#8220;Rename the photos in here by the date they were taken. Show me five examples first.&#8221;',
'fünf Minuten, und Du hast das Prinzip verstanden':
    'five minutes, and you have got the idea',
'Wenn das alles allein läuft &#8211; wie ziehe ich dann feste&nbsp;Grenzen?':
    'If all of this runs by itself &#8211; how do I draw firm&nbsp;lines?',
'Mit Regeln, die nicht Claude einhält, sondern das Programm erzwingt: <code>/permissions</code>. Verbieten, nachfragen, erlauben &#8211; und <b>verbieten gewinnt&nbsp;immer</b>.':
    'With rules that the program enforces rather than Claude: <code>/permissions</code>. Deny, ask, allow &#8211; and <b>deny always&nbsp;wins</b>.',
'Ein Satz in CLAUDE.md ist nur eine Bitte. Was auf keinen Fall passieren darf, gehört in eine Regel oder einen Hook. <code>/sandbox</code> engt auf Mac und Linux zusätzlich ein, was Befehle&nbsp;dürfen.':
    'A sentence in CLAUDE.md is only a request. What must never happen belongs in a rule or a hook. On Mac and Linux, <code>/sandbox</code> also narrows down what commands may&nbsp;do.',
'<b>Verbieten</b><span>Read(./.env) – Zugangsdaten bleiben zu</span>':
    '<b>Deny</b><span>Read(./.env) – credentials stay closed</span>',
'<b>Nachfragen</b><span>Bash(git push *) – erst nach Deinem Ja</span>':
    '<b>Ask</b><span>Bash(git push *) – only after your yes</span>',
'<b>Erlauben</b><span>Bash(npm test *) – darf ohne Rückfrage laufen</span>':
    '<b>Allow</b><span>Bash(npm test *) – may run without asking</span>',
'geprüft wird von oben nach unten, der erste Treffer zählt':
    'checked from top to bottom, the first match counts',
'Und wo finde ich das? Nur im&nbsp;Terminal?':
    'And where do I find it? Only in the&nbsp;terminal?',
'Reden, arbeiten lassen, Code &#8211; wann nehme ich denn&nbsp;was?':
    'Talk, let it work, code &#8211; when do I use&nbsp;which?',
'zu Stufe 1 und 2 gibt es je ein eigenes Heft':
    'stages 1 and 2 each have a comic of their own',
'Muss ich dann jedes Mal alles neu&nbsp;erklären?':
    'Do I have to explain everything again each time,&nbsp;then?',
'Nein, dafür gibt es <b>CLAUDE.md</b> &#8211; die Bedienungs&shy;anleitung, die Du Claude gibst: wie Dein Projekt funktioniert, welche Regeln gelten, was es lassen&nbsp;soll.':
    'No, that is what <b>CLAUDE.md</b> is for &#8211; the manual you give Claude: how your project works, which rules apply, what to leave&nbsp;alone.',
'Claude liest sie bei jedem Start von selbst. Es gibt sie global in <code>~/.claude/</code>, im Projekt&shy;ordner und pro Unter&shy;ordner. <code>/init</code> schreibt Dir eine erste&nbsp;Fassung.':
    'Claude reads it by itself at every start. It can be global in <code>~/.claude/</code>, in the project folder and per subfolder. <code>/init</code> writes you a first&nbsp;version.',
'Nimm den Bericht, den Du jede Woche brauchst: Anweisungen, Ablauf und Beispiele einmal aufschreiben &#8211; danach rufst Du ihn nur noch&nbsp;auf.':
    'Take the report you need every week: write down instructions, procedure and examples once &#8211; from then on you just call&nbsp;it.',
'Und wie kommt Claude an GitHub, Slack oder meinen&nbsp;Kalender?':
    'And how does Claude get to GitHub, Slack or my&nbsp;calendar?',
'Über <b>MCP</b>. Das ist im Grunde die Art, wie Claude sich mit Dingen außerhalb von Claude&nbsp;verbindet.':
    'Via <b>MCP</b>. That is basically how Claude connects to things outside of&nbsp;Claude.',
'Kann ich Claude auch an mehreren Sachen gleichzeitig arbeiten&nbsp;lassen?':
    'Can I have Claude work on several things at the same&nbsp;time?',
'In der Desktop-App liegen mehrere Sitzungen nebeneinander, auf Wunsch jede in ihrer eigenen Git-Arbeitskopie. So kommen sie sich nicht in die Quere, auch wenn sie an derselben Stelle werkeln.':
    'In the desktop app several sessions sit side by side, each in its own Git working copy if you like. That way they don&#8217;t get in each other&#8217;s way, even when they tinker with the same spot.',
'<b>/permissions</b> &#8211; feste Grenzen, die das Programm durchsetzt':
    '<b>/permissions</b> &#8211; firm limits that the program enforces',
'Teil 1 &middot; Grundlagen':
    'Part 1 &middot; Basics',
'Teil 2 &middot; Erweitern':
    'Part 2 &middot; Extending',
'Teil 3 &middot; Automatisieren':
    'Part 3 &middot; Automating',
'Teil 4 &middot; Sicher arbeiten':
    'Part 4 &middot; Working safely',

# --- 23.12.2026: Nachpruefung an der Doku ---
'Nein – bevor Claude Code Dateien bearbeitet, setzt es automatisch Sicherungs&shy;punkte. Zweimal <kbd>Esc</kbd> oder <code>/rewind</code>, und Du spulst zurück: Gespräch, Dateien oder&nbsp;beides.':
    'No – before Claude Code edits files, it sets checkpoints automatically. <kbd>Esc</kbd> twice or <code>/rewind</code>, and you roll back: conversation, files or&nbsp;both.',
'Was ein Terminal-Befehl löscht oder verschiebt, holt das <b>nicht</b> zurück. Dafür brauchst Du eine Kopie oder&nbsp;Git.':
    'What a terminal command deletes or moves does <b>not</b> come back this way. For that you need a copy or&nbsp;Git.',
'<b>Verbieten</b><span>Read(./.env) – Claude öffnet die Datei nicht</span>':
    '<b>Deny</b><span>Read(./.env) – Claude does not open the file</span>',
'Claude Code bekommt den ganzen Rechner. Hier baust Du ihm eigene Werkzeuge – Befehle, Skripte, ganze Dienste –, die auch laufen, wenn Du weg bist.':
    'Claude Code gets the whole machine. Here you build it tools of your own – commands, scripts, whole services – that keep running when you are away.',
'Eingebaut sind zum Beispiel <code>/clear</code> und <code>/compact</code>. Später kommen eigene dazu, aus den Skills in Teil&nbsp;2.':
    '<code>/clear</code> and <code>/compact</code>, for example, are built in. Later you add your own, from the skills in part&nbsp;2.',
"<b>Änderungen ok</b><span>ändert und verschiebt Dateien, fragt sonst nach</span>":
    "<b>Accept edits</b><span>changes and moves files, otherwise asks</span>",
}

# Seitentitel und Sprachkennung des Dokuments.
TITEL = "Claude Code – the guide"
