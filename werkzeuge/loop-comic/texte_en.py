# -*- coding: utf-8 -*-
"""English wording for the Loop Engineering special.

Key = the German text exactly as it ends up in the built page, value = its
English counterpart. The keys are produced by i18n.einheiten(); if the German
side changes, the build stops and prints the new key, so nothing can silently
stay German.

Keep the inline markup (<b>, <code>, <span class="chip-sub">) identical on
both sides — it carries the layout.
"""

TITEL = "Loop Engineering"

TEXTE = {

# --- 31.12.2026: Ergaenzungen nach Boris Chernys Tipps vom 23.12.2026 ---
'Und wenn meine App einfach nur <b>schneller</b> werden&nbsp;soll?':
    'And what if I just want my app to get&nbsp;<b>faster</b>?',
'Dann gib dem Ziel eine <b>Zahl</b>. &#8222;Mach sie schneller&#8220; ist nie fertig, &#8222;lädt in unter 500&nbsp;Millisekunden&#8220; schon. Claude misst, ändert und misst wieder, bis der Wert&nbsp;stimmt.':
    'Then give the goal a <b>number</b>. “Make it faster” is never done, “loads in under 500&nbsp;milliseconds” is. Claude measures, changes and measures again until the value is&nbsp;right.',
'Denk an den Prüfer von <code>/goal</code>: Er liest nur mit. Also muss Claude den Messwert nach jeder Runde <b>zeigen</b>. Und die Bremse bleibt&nbsp;drin.':
    'Remember the checker in <code>/goal</code>: it only reads along. So Claude has to <b>show</b> the measured value after every round. And the brake stays&nbsp;in.',
'/goal die Startseite lädt in unter 500 ms<span class="chip-sub">miss nach jeder Änderung, zeig den Wert, nach 20 Runden Schluss</span>':
    '/goal the home page loads in under 500 ms<span class="chip-sub">measure after every change, show the value, stop after 20 rounds</span>',
'Start<span class="chip-sub">1900 ms</span>':
    'Start<span class="chip-sub">1900 ms</span>',
'Runde 3<span class="chip-sub">1100 ms</span>':
    'Round 3<span class="chip-sub">1100 ms</span>',
'Runde 7<span class="chip-sub">640 ms</span>':
    'Round 7<span class="chip-sub">640 ms</span>',
'Runde 9<span class="chip-sub">480 ms</span>':
    'Round 9<span class="chip-sub">480 ms</span>',
'Beispielwerte &#8211; immer unter gleichen Bedingungen messen':
    'sample values &#8211; always measure under the same conditions',
'und die Tests müssen weiter laufen, sonst ist die App schnell, aber kaputt':
    'and the tests must keep passing, or the app ends up fast but broken',
'<b>Ziel mit Zahl</b> &#8211; messen, ändern, wieder messen':
    '<b>A goal with a number</b> &#8211; measure, change, measure again',

"Claude": "Claude",

# --- Titelseite ---
"Ich hab jetzt kapiert, was <code>/loop</code>&nbsp;macht.":
    "I get what <code>/loop</code>&nbsp;does now.",
"Aber Boris lässt Claude damit ja seine <b>ganze</b> App&nbsp;warten&nbsp;&#8211; wie&nbsp;geht&nbsp;das?":
    "But Boris uses it to have Claude maintain his <b>whole</b> app&nbsp;&#8211; how&nbsp;does&nbsp;that&nbsp;work?",
"Auto-Pacing": "Auto-pacing",
"Crash-Fuzzer": "Crash fuzzer",
"Verifikation": "Verification",
"Worktrees": "Worktrees",
"Tuning": "Tuning",
"Dup-Unifier": "Dup unifier",
"Routinen-Werkstatt": "Routine workshop",
"Ralph-Loop": "Ralph loop",
"Squad": "Squad",
"Harness": "Harness",
"Das nennt man <b>Loop&nbsp;Engineering</b>. Komm&#8217;, ich zeig&#8217;s&nbsp;dir.":
    "That&#8217;s called <b>Loop&nbsp;Engineering</b>. Come on, I&#8217;ll show&nbsp;you.",

# --- Mehr als /loop ---
"Moment &#8211; <code>/loop</code> kenn ich doch schon. Was soll <b>Loop&nbsp;Engineering</b> dann&nbsp;sein?":
    "Hold on &#8211; I already know <code>/loop</code>. So what is <b>Loop&nbsp;Engineering</b>&nbsp;then?",
"<code>/loop</code> ist nur der Baustein: eine Schleife, die einen Auftrag wiederholt.":
    "<code>/loop</code> is just the building block: a loop that repeats a task.",
"Loop Engineering ist das Handwerk drumherum &#8211; dafür sorgen, dass die Schleife <b>tagelang unbeaufsichtigt</b> laufen darf, ohne Schaden anzurichten.":
    "Loop Engineering is the craft around it &#8211; making sure the loop can run <b>unattended for days</b> without causing harm.",
"/loop": "/loop",
"der Baustein": "the building block",
"Auto-Pacing + Verifikation + Tuning + Isolation": "Auto-pacing + verification + tuning + isolation",
"das Handwerk drumherum": "the craft around it",

# --- Ein Beispiel ---
"Gib mir mal ein Beispiel, wie das konkret&nbsp;aussieht.":
    "Give me an example of what that looks&nbsp;like in practice.",
"Boris Cherny lässt in einem Slack-Kanal mehrere Routinen täglich über die eigenen Apps&nbsp;laufen.":
    "Boris Cherny runs several routines daily over his own apps, in a Slack&nbsp;channel.",
"Ein Crash-Fuzzer tippt in der App herum und behebt Abstürze, ein Dup-Unifier findet doppelten Code, ein Dead-Code-Entferner räumt auf &#8211; jede Routine mit ihrem eigenen Auftrag.":
    "A crash fuzzer taps around the app and fixes crashes, a dup unifier finds duplicate code, a dead-code remover cleans up &#8211; each routine with its own job.",
"Dead-Code-Entferner": "Dead-code remover",
"Abstraktions-Polizei": "Abstraction police",
"388 Pull Requests in wenigen Wochen": "388 pull requests in a few weeks",
"180 davon nach Code-Review + Mensch gemerged": "180 of them merged after code review + human review",

# --- Selbst-Pacing ---
"Muss ich der Schleife jedes Mal sagen, wie oft sie&nbsp;laufen&nbsp;soll?":
    "Do I have to tell the loop every time how often it should&nbsp;run?",
"Nicht zwingend. Ohne Zeitangabe wählt Claude den Abstand&nbsp;selbst.":
    "Not necessarily. Without a time given, Claude picks the interval&nbsp;itself.",
"Kurz, solange sich gerade etwas tut &#8211; länger, wenn Ruhe ist. Genau das macht tagelanges Weiterlaufen erst praktikabel: niemand muss ständig ein Intervall nachjustieren.":
    "Short while things are actually happening &#8211; longer during quiet stretches. That&#8217;s exactly what makes running for days practical: nobody has to keep adjusting an interval.",
"viel los<span class=\"chip-sub\">kurzer Abstand</span>":
    "busy<span class=\"chip-sub\">short interval</span>",
"Ruhephase<span class=\"chip-sub\">langer Abstand</span>":
    "quiet stretch<span class=\"chip-sub\">long interval</span>",
"blockiert<span class=\"chip-sub\">Fallback-Weckruf</span>":
    "blocked<span class=\"chip-sub\">fallback wake-up</span>",
"Claude wählt selbst, wann der nächste Durchlauf sich lohnt":
    "Claude decides for itself when the next run is worth it",

# --- Ralph-Loop ---
"Diese Schleife, die einfach immer wieder plant, macht, prüft &#8211; hat das auch einen&nbsp;Namen?":
    "This loop that just keeps planning, doing, checking &#8211; does that have a&nbsp;name&nbsp;too?",
"Ja &#8211; das nennt man einen <b>Ralph&#8209;Loop</b>: planen, ausführen, prüfen, von&nbsp;vorn.":
    "Yes &#8211; that&#8217;s called a <b>Ralph&#8209;loop</b>: plan, execute, check, from the&nbsp;top.",
"Robust, aber roh &#8211; ohne Bremse frisst er Token weiter, auch wenn er längst am&nbsp;Ziel&nbsp;ist. Genau dafür gibt's Auto-Pacing, und die Verifikation, die als Nächstes&nbsp;kommt.":
    "Robust, but crude &#8211; without a brake it keeps burning tokens even after it&#8217;s long since done. That&#8217;s exactly what auto-pacing is for, and the verification that comes&nbsp;next.",
"Planen": "Plan",
"Ausführen": "Execute",
"Prüfen": "Check",
"&#8635; von vorn, bis fertig": "&#8635; from the top, until done",
"robust, aber ohne Bremse teuer im Token-Verbrauch":
    "robust, but expensive in tokens without a brake",

# --- Verifikation ---
"Und wenn dabei niemand zuschaut &#8211; wie soll ich der Schleife dann&nbsp;trauen?":
    "But if nobody&#8217;s watching &#8211; how am I supposed to trust the&nbsp;loop?",
"Genau da steht oder fällt Loop Engineering: die Schleife muss ihre eigene Arbeit <b>selbst</b> prüfen können, end&#8209;to&#8209;end.":
    "That&#8217;s exactly where Loop Engineering stands or falls: the loop has to be able to verify its own work <b>itself</b>, end&#8209;to&#8209;end.",
"Tests laufen lassen, ein zweites Modell gegenlesen &#8211; automatisches Code-Review und Sicherheits-Review &#8211; und erst danach den Vorschlag als Pull Request&nbsp;anbieten. Wie geprüft wird, hältst du in eigenen Prüf-Skills&nbsp;fest.":
    "Run the tests, have a second model review it &#8211; automated code review and security review &#8211; and only then offer the change as a pull&nbsp;request. You spell out how to check in your own verification&nbsp;skills.",
"Änderung": "Change",
"Tests": "Tests",
"Code-Review": "Code review",
"Sicherheits-Review": "Security review",
"Pull Request": "Pull request",
"fällt eine Prüfung durch, gibt es keinen Vorschlag &#8211; kein Mensch muss vorher draufschauen":
    "if a check fails, there is no proposal &#8211; no human has to look at it beforehand",

# --- Tuning ---
"Und wenn die Schleife am Anfang noch Mist&nbsp;baut?":
    "And what if the loop makes a mess of it at&nbsp;first?",
"Dann justierst du die Routine nach &#8211; oder bittest Claude direkt darum, sie selbst zu&nbsp;verbessern.":
    "Then you adjust the routine &#8211; or just ask Claude to improve it&nbsp;itself.",
"Manchmal reicht ein Tag, manchmal braucht es mehrere Anläufe, bis der Ablauf zuverlässig sitzt. Das ist eingeplant, kein Fehlschlag.":
    "Sometimes one day is enough, sometimes it takes several attempts before the routine sits reliably. That&#8217;s expected, not a failure.",
"Tag 1<span class=\"chip-sub\">trifft oft daneben</span>":
    "Day 1<span class=\"chip-sub\">often misses</span>",
"Routine schärfen": "Sharpen the routine",
"Tag 2<span class=\"chip-sub\">schon besser</span>":
    "Day 2<span class=\"chip-sub\">already better</span>",
"Tag 3+<span class=\"chip-sub\">sitzt zuverlässig</span>":
    "Day 3+<span class=\"chip-sub\">reliably solid</span>",
"Claude bekommt Rückmeldung und tunt den eigenen Ablauf nach":
    "Claude gets feedback and tunes its own routine",

# --- Hill Climbing ---
"Ist das Nachjustieren von eben auch mit der Zeit systematisch, oder rät man da nur&nbsp;rum?":
    "Is that tuning from before systematic over time, or is it just guesswork?",
"Systematisch heißt <b>Hill&nbsp;Climbing</b>: man misst die Qualität mit einer festen Prüfliste &#8211; einem&nbsp;Eval &#8211; und schraubt gezielt an der Routine.":
    "The systematic version is called <b>hill&nbsp;climbing</b>: you measure quality with a fixed checklist &#8211; an&nbsp;eval &#8211; and adjust the routine on purpose.",
"Kein Rätselraten: jede Änderung wird gegen den Eval getestet, nur was wirklich besser abschneidet bleibt&nbsp;drin.":
    "No guesswork: every change gets tested against the eval, only what actually scores better stays&nbsp;in.",
"Eval definieren": "Define eval",
"Routine anpassen": "Adjust routine",
"gegen Eval testen": "Test against eval",
"&#8599; Schritt für Schritt bergauf": "&#8599; step by step, uphill",
"nur behalten, was der Eval bestätigt &#8211; das ist Hill Climbing":
    "keep only what the eval confirms &#8211; that&#8217;s hill climbing",

# --- Isolation ---
"Laufen da nicht mehrere Schleifen im selben Ordner&nbsp;durcheinander?":
    "Don&#8217;t several loops in the same folder get in each other&#8217;s&nbsp;way?",
"Nein &#8211; jede Routine arbeitet in ihrer eigenen Arbeitskopie, einem <b>Worktree</b>.":
    "No &#8211; each routine works in its own copy of the project, a <b>worktree</b>.",
"So stören sich parallele Läufe nicht gegenseitig, und ein missratener Versuch reißt nicht den Hauptstand mit&nbsp;runter.":
    "That way parallel runs don&#8217;t interfere with each other, and a failed attempt doesn&#8217;t drag the main branch down with&nbsp;it.",
"Hauptprojekt": "Main project",
"Worktree A": "Worktree A",
"Worktree B": "Worktree B",
"Worktree C": "Worktree C",
"jede Schleife für sich, nichts überschreibt sich gegenseitig":
    "each loop on its own, nothing overwrites anything else",

# --- Squads & Fleets ---
"Die Worktrees von eben &#8211; laufen die dann alle als eigene, einzelne&nbsp;Claudes?":
    "The worktrees from before &#8211; do they each run as their own, separate&nbsp;Claude?",
"Meistens ja: jede Routine ihr eigener Claude &#8211; viele davon gleichzeitig nennt man eine <b>Fleet</b>.":
    "Mostly yes: each routine its own Claude &#8211; many of them at once is called a <b>fleet</b>.",
"Manchmal arbeiten mehrere Claudes aber auch <b>zusammen</b> an einer einzigen Aufgabe, mit verteilten Rollen &#8211; das ist ein <b>Squad</b>: einer plant, einer baut, einer&nbsp;prüft. Fertig eingebaut gibt es Ähnliches als <b>Projekt</b> (Beta): Ein Claude koordiniert die&nbsp;anderen.":
    "But sometimes several Claudes work <b>together</b> on a single task, with roles split up &#8211; that&#8217;s a <b>squad</b>: one plans, one builds, one&nbsp;reviews. Something similar comes built in as a <b>project</b> (beta): one Claude coordinates the&nbsp;others.",
"Fleet": "Fleet",
"viele, unabhängig, parallel": "many, independent, parallel",
"Planer": "Planner",
"Bauer": "Builder",
"Prüfer": "Reviewer",
"wenige, mit verteilten Rollen, an einer Aufgabe": "a few, with split roles, on one task",

# --- Harnesses ---
"Auto-Pacing, Verifikation, Tuning, Isolation &#8211; hat dieses ganze Gerüst auch einen&nbsp;Namen?":
    "Auto-pacing, verification, tuning, isolation &#8211; does this whole scaffolding have a&nbsp;name&nbsp;too?",
"Ja &#8211; die Summe aus Werkzeugen, Rechten, Gedächtnis und Ablaufsteuerung um das Modell herum heißt <b>Harness</b>.":
    "Yes &#8211; the sum of tools, permissions, memory, and orchestration around the model is called a <b>harness</b>.",
"Loop Engineering ist genau das: einen Harness bauen, in dem Claude tagelang unbeaufsichtigt arbeiten&nbsp;darf.":
    "Loop Engineering is exactly that: building a harness Claude can work in, unattended, for&nbsp;days.",
"Werkzeuge": "Tools",
"Rechte": "Permissions",
"Gedächtnis": "Memory",
"Ablaufsteuerung": "Orchestration",
"alles zusammen: der <b>Harness</b>": "all of it together: the <b>harness</b>",

# --- Die Leiter ---
"Wann lohnt sich das ganze Handwerk dann &#8211; reicht <code>/loop</code> nicht&nbsp;meistens?":
    "So when is all this craft actually worth it &#8211; isn&#8217;t <code>/loop</code> enough most of the&nbsp;time?",
"Für einen einzelnen Nachmittag reicht <code>/loop</code> tatsächlich völlig.":
    "For a single afternoon, <code>/loop</code> really is completely enough.",
"Loop Engineering lohnt sich, sobald mehrere solcher Routinen dauerhaft nebeneinander laufen sollen &#8211; dann wird aus einzelnen Schleifen eine kleine Werkstatt, die sich selbst instand&nbsp;hält.":
    "Loop Engineering pays off once several such routines are meant to run alongside each other permanently &#8211; then individual loops turn into a small workshop that maintains&nbsp;itself.",
"eine Schleife": "one loop",
"für heute Nachmittag": "for this afternoon",
"reicht meistens": "usually enough",
"Loop Engineering": "Loop Engineering",
"mehrere abgestimmte Routinen": "several coordinated routines",
"mit Verifikation, Tuning, Isolation": "with verification, tuning, isolation",
"für Dauerbetrieb": "for permanent operation",

# --- Fazit ---
"Jetzt macht der Slack-Kanal von Boris endlich&nbsp;Sinn.":
    "Now Boris&#8217; Slack channel finally makes&nbsp;sense.",
"Genau darum geht's.": "That&#8217;s exactly the point.",
"<b>/loop</b> &#8211; der Baustein, wiederholt einen Auftrag":
    "<b>/loop</b> &#8211; the building block, repeats a task",
"<b>Ralph-Loop</b> &#8211; planen, ausführen, prüfen, von vorn":
    "<b>Ralph loop</b> &#8211; plan, execute, check, from the top",
"<b>Auto-Pacing</b> &#8211; Claude wählt den Abstand selbst":
    "<b>Auto-pacing</b> &#8211; Claude picks the interval itself",
"<b>Verifikation</b> &#8211; Tests, Review, erst dann ein Vorschlag":
    "<b>Verification</b> &#8211; tests, review, only then a proposal",
"<b>Hill Climbing</b> &#8211; Tuning mit Eval statt Rätselraten":
    "<b>Hill climbing</b> &#8211; tuning with an eval instead of guesswork",
"<b>Worktree-Isolation</b> &#8211; jede Schleife für sich":
    "<b>Worktree isolation</b> &#8211; each loop on its own",
"<b>Squad / Fleet</b> &#8211; verteilte Rollen oder viele parallel":
    "<b>Squad / fleet</b> &#8211; split roles, or many in parallel",
"<b>Harness</b> &#8211; Werkzeuge, Rechte, Gedächtnis, Ablaufsteuerung":
    "<b>Harness</b> &#8211; tools, permissions, memory, orchestration",
"<b>Loop Engineering</b> &#8211; all das als Werkstatt im Dauerbetrieb":
    "<b>Loop Engineering</b> &#8211; all of it as a workshop in permanent operation",

# --- Titelseite: neue Chips ---
"/goal": "/goal",
"/schedule": "/schedule",
"proaktive Schleife": "Proactive loop",

# --- Die vier Schleifen ---
"Ist <code>/loop</code> denn der einzige Weg, so etwas laufen zu&nbsp;lassen?":
    "Is <code>/loop</code> the only way to run something like&nbsp;that?",
"Nein &#8211; es gibt vier Arten von Schleifen. Sie unterscheiden sich darin, <b>was du aus der Hand&nbsp;gibst</b>.":
    "No &#8211; there are four kinds of loop. They differ in <b>how much you hand&nbsp;off</b>.",
"Erst nur die Prüfung, dann die Abbruchbedingung, dann den Auslöser, zuletzt den Auftrag selbst. Mit jeder Stufe schaust du&nbsp;weniger&nbsp;zu.":
    "First just the check, then the stop condition, then the trigger, finally the task itself. Each step means less&nbsp;watching&nbsp;over&nbsp;it.",
'Gespräch<span class="chip-sub">die Prüfung</span>':
    'Conversation<span class="chip-sub">the check</span>',
'/goal<span class="chip-sub">die Bedingung</span>':
    '/goal<span class="chip-sub">the condition</span>',
'/loop &middot; /schedule<span class="chip-sub">der Auslöser</span>':
    '/loop &middot; /schedule<span class="chip-sub">the trigger</span>',
'proaktiv<span class="chip-sub">der Auftrag</span>':
    'proactive<span class="chip-sub">the task</span>',
"Anthropic nennt sie <i>turn-based &middot; goal-based &middot; time-based &middot; proactive</i> &#8211; dieses Heft geht sie der Reihe nach durch":
    "Anthropic calls them <i>turn-based &middot; goal-based &middot; time-based &middot; proactive</i> &#8211; this booklet works through them in order",

# --- /goal ---
"Und diesen Ralph-Loop &#8211; muss ich den selber&nbsp;bauen?":
    "And that Ralph loop &#8211; do I have to build it&nbsp;myself?",
"Nein, der ist eingebaut: <code>/goal</code>. Du sagst nicht, <i>wie oft</i> gelaufen wird, sondern <b>woran man merkt, dass es fertig&nbsp;ist</b>.":
    "No, it&#8217;s built in: <code>/goal</code>. You don&#8217;t say <i>how often</i> it runs, you say <b>how to tell that it&#8217;s&nbsp;done</b>.",
"Nach jeder Runde liest ein zweites, kleines Modell den Verlauf und fällt ein Urteil: noch nicht, erfüllt, oder gar nicht erreichbar. Nur beim ersten geht es weiter &#8211; das ist die Bremse, die dem Ralph-Loop&nbsp;fehlte.":
    "After each round a second, small model reads the transcript and returns a verdict: not yet, met, or impossible. Only the first one keeps it going &#8211; that&#8217;s the brake the Ralph loop was&nbsp;missing.",
'/goal alle Tests laufen durch<span class="chip-sub">oder nach 20 Runden Schluss</span>':
    '/goal all tests pass<span class="chip-sub">or stop after 20 rounds</span>',
"Bedingung": "Condition",
"Claude arbeitet eine Runde": "Claude works a round",
"Prüfer-Modell urteilt": "Evaluator model judges",
"&#8635; noch nicht erfüllt": "&#8635; not met yet",
"der Prüfer liest nur, was Claude selbst gezeigt hat":
    "the evaluator only reads what Claude itself has shown",

# --- /schedule ---
"Das läuft ja alles auf meinem Rechner &#8211; und wenn ich den Laptop&nbsp;zuklappe?":
    "This all runs on my machine &#8211; so what if I close the&nbsp;laptop?",
"Dann ist Schluss. <code>/loop</code> braucht eine laufende Claude-Code-Sitzung und endet spätestens nach 30&nbsp;Tagen.":
    "Then it&#8217;s over. <code>/loop</code> needs a running Claude Code session and ends after 30 days at the&nbsp;latest.",
"Dazwischen liegen <b>Desktop-Aufgaben</b>: lokal, mit deinen Dateien, ohne offene Sitzung &#8211; solange die App läuft. Und <code>/schedule</code> schiebt die Routine in die Cloud &#8211; läuft bei zugeklapptem Laptop, dafür ohne lokale&nbsp;Dateien.":
    "In between sit <b>Desktop tasks</b>: local, with your files, no open session needed &#8211; as long as the app is running. And <code>/schedule</code> moves the routine to the cloud &#8211; it runs with the laptop closed, but without local&nbsp;files.",
"dein Rechner": "your machine",
"Sitzung läuft": "session running",
"Desktop": "Desktop",
"App statt Sitzung": "app, no session",
"mit deinen Dateien": "with your files",
"ab 1 Minute": "from 1 minute",
"zum Danebensitzen": "for sitting alongside",
"in der Cloud": "in the cloud",
"Laptop darf zu sein": "laptop may be closed",
"ab 1 Stunde": "from 1 hour",

# --- Proaktive Schleife ---
"Und die vierte Stufe &#8211; wenn niemand mehr etwas&nbsp;eintippt?":
    "And the fourth step &#8211; when nobody types anything&nbsp;anymore?",
"Dann startet die Arbeit von selbst: zur Uhrzeit, bei einem Ereignis auf GitHub, oder wenn ein anderes Programm an der Webhook-Adresse&nbsp;anklopft.":
    "Then the work starts by itself: at a set time, on a GitHub event, or when another program knocks at the webhook&nbsp;address.",
"<code>/schedule</code> liefert den Auslöser, <code>/goal</code> das Ziel, die Verifikation die Bremse, der Auto-Modus die Ruhe vor Rückfragen. Jede Aufgabe endet an ihrem Ziel &#8211; die Routine läuft, bis du sie&nbsp;abschaltest.":
    "<code>/schedule</code> supplies the trigger, <code>/goal</code> the target, verification the brake, auto mode the freedom from prompts. Each task ends at its goal &#8211; the routine runs until you switch it&nbsp;off.",
"Uhrzeit": "Set time",
"GitHub": "GitHub",
"Webhook": "Webhook",
"/schedule + /goal + Verifikation + Auto-Modus":
    "/schedule + /goal + verification + auto mode",
"niemand tippt mehr etwas ein": "nobody types anything anymore",

# --- Die Leiter (erweitert) ---
"mit /goal und /schedule": "with /goal and /schedule",
"Verifikation, Tuning, Isolation": "verification, tuning, isolation",

# --- Fazit: neue Zeilen ---
"<b>Vier Schleifen</b> &#8211; Prüfung, Bedingung, Auslöser, Auftrag":
    "<b>Four loops</b> &#8211; check, condition, trigger, task",
"<b>/goal</b> &#8211; die Bedingung statt des Intervalls":
    "<b>/goal</b> &#8211; the condition instead of the interval",
"<b>/schedule</b> &#8211; dieselbe Routine in der Cloud":
    "<b>/schedule</b> &#8211; the same routine, in the cloud",
"<b>Proaktiv</b> &#8211; Auslöser, Ziel, Bremse &#8211; ganz ohne dich":
    "<b>Proactive</b> &#8211; trigger, target, brake &#8211; entirely without you",


# --- /loop ohne Auftrag ---
"loop.md": "loop.md",
"Und wenn ich <code>/loop</code> ganz ohne Auftrag&nbsp;tippe?":
    "And what if I type <code>/loop</code> with no task at&nbsp;all?",
"Dann greift ein eingebauter <b>Wartungsauftrag</b>: Angefangenes fertig machen, den offenen Pull Request pflegen, und wenn nichts ansteht, Fehler suchen und&nbsp;vereinfachen.":
    "Then a built-in <b>maintenance task</b> kicks in: finish what was started, tend the open pull request, and when nothing is pending, hunt bugs and&nbsp;simplify.",
"Eigene Regeln schreibst du in eine Datei <code>loop.md</code> &#8211; dann macht ein nacktes <code>/loop</code> genau das. Boris&#8217; Wartungsidee, fertig&nbsp;eingebaut.":
    "Put your own rules in a <code>loop.md</code> file &#8211; then a bare <code>/loop</code> does exactly that. Boris&#8217; maintenance idea, built&nbsp;in.",
'/loop<span class="chip-sub">ohne Auftrag</span>':
    '/loop<span class="chip-sub">no task given</span>',
"Angefangenes fertig": "Finish what&#8217;s started",
"Pull Request pflegen": "Tend the pull request",
"Fehler suchen, vereinfachen": "Hunt bugs, simplify",
"&#8635; im eigenen Takt": "&#8635; at its own pace",
"eigene Fassung: <b>.claude/loop.md</b> im Projekt":
    "your own version: <b>.claude/loop.md</b> in the project",
"<b>/loop ohne Auftrag</b> &#8211; eingebaute Wartung, eigene per loop.md":
    "<b>/loop with no task</b> &#8211; built-in maintenance, your own via loop.md",

# --- Verifikation: zweiter Weg ---
'keine Tests? Dann zwei unabhängige Wege<span class="chip-sub">so sicherte Claude 2026 eine Physik-Rechnung mit neun Schleifen ab</span>':
    'no tests? Then two independent routes<span class="chip-sub">how Claude backed up a nine-loop physics calculation in 2026</span>',


# --- 23.12.2026: vier Stufen der Reihe nach, eigener Server ---
'Anthropic nennt sie <i>turn-based &middot; goal-based &middot; time-based &middot; proactive</i> &#8211; erst gehen wir sie der Reihe nach durch, danach kommt das Handwerk':
    'Anthropic calls them <i>turn-based &middot; goal-based &middot; time-based &middot; proactive</i> &#8211; first we take them one by one, then comes the craft',
'Stufe 1 &middot; Gespräch':
    'Stage 1 &middot; Conversation',
'Dann fang vorne an. Was ist an einem Gespräch denn schon eine&nbsp;Schleife?':
    'Start at the beginning, then. What makes a conversation a&nbsp;loop?',
'Mehr, als man sieht. Du sagst: <i>Behebe den Absturz beim Speichern.</i> Claude liest, ändert, testet &#8211; und dreht noch eine Runde, wenn der Test&nbsp;scheitert.':
    'More than you can see. You say: <i>Fix the crash on save.</i> Claude reads, edits, tests &#8211; and goes round again if the test&nbsp;fails.',
'Aus der Hand gibst du hier die <b>Prüfung</b>. Je genauer du sagst, wie geprüft wird, desto seltener musst du selbst nachsehen. Den nächsten Schritt sagst weiterhin&nbsp;du.':
    'What you hand over here is the <b>check</b>. The more precisely you say how to check, the less often you have to look yourself. The next step is still up to&nbsp;you.',
'&#8222;Behebe den Absturz beim Speichern.&#8220;':
    '&#8220;Fix the crash on save.&#8221;',
'lesen':
    'read',
'ändern':
    'edit',
'testen':
    'test',
'&#8635; bis der Test durchläuft':
    '&#8635; until the test passes',
'an diesem Absturz hangeln wir uns jetzt durch alle vier Stufen':
    'this crash will now take us through all four stages',
'Stufe 2 &middot; /goal':
    'Stage 2 &middot; /goal',
'Und wenn der Absturz nach einer Runde immer noch da&nbsp;ist?':
    'And if the crash is still there after one&nbsp;round?',
'Dann schickst du Claude immer wieder los: planen, ausführen, prüfen, von&nbsp;vorn. Das hat sogar einen Namen: <b>Ralph&#8209;Loop</b>.':
    'Then you send Claude off again and again: plan, execute, check, start&nbsp;over. It even has a name: the <b>Ralph&nbsp;loop</b>.',
'Robust, aber roh &#8211; ohne Bremse frisst er Token weiter, auch wenn er längst am&nbsp;Ziel&nbsp;ist. Es fehlt jemand, der sagt: fertig.':
    'Robust but crude &#8211; without a brake it keeps burning tokens long after it has reached its&nbsp;goal. Someone has to say: done.',
'Nein, der ist eingebaut, samt Bremse: <code>/goal</code>. Du sagst nicht, <i>wie oft</i> gelaufen wird, sondern <b>woran man merkt, dass es fertig&nbsp;ist</b>.':
    'No, it is built in, brake included: <code>/goal</code>. You don&#8217;t say <i>how often</i> to run, but <b>how to tell that it is&nbsp;done</b>.',
'/goal der Absturz ist weg, alle Tests laufen<span class="chip-sub">oder nach 20 Runden Schluss</span>':
    '/goal the crash is gone, all tests pass<span class="chip-sub">or stop after 20 rounds</span>',
'Stufe 3 &middot; /loop und /schedule':
    'Stage 3 &middot; /loop and /schedule',
'Und wenn morgen der nächste Absturz gemeldet&nbsp;wird?':
    'And if the next crash is reported&nbsp;tomorrow?',
'Dann gib auch den <b>Auslöser</b> ab. <code>/loop</code> wiederholt einen Auftrag in deiner Sitzung: <i>Sieh nach, ob neue Abstürze gemeldet&nbsp;sind.</i>':
    'Then hand over the <b>trigger</b> as well. <code>/loop</code> repeats a task in your session: <i>Check whether new crashes have been&nbsp;reported.</i>',
'Den Takt gibst du vor, etwa <code>/loop&nbsp;30m</code> &#8211; oder du lässt ihn weg. Dann wählt Claude selbst: kurz, solange sich etwas tut, länger, wenn Ruhe&nbsp;ist. Das heißt <b>Auto&#8209;Pacing</b>.':
    'You set the rhythm, <code>/loop&nbsp;30m</code> for instance &#8211; or leave it out. Then Claude picks it: short while things are moving, longer when it is&nbsp;quiet. That is <b>auto&#8209;pacing</b>.',
'Dann ist Schluss. <code>/loop</code> braucht eine laufende Sitzung und endet spätestens nach 30&nbsp;Tagen. <b>Desktop-Aufgaben</b> brauchen nur die offene App, <code>/schedule</code> läuft in der Cloud &#8211; dafür ohne deine lokalen&nbsp;Dateien.':
    'Then it&#8217;s over. <code>/loop</code> needs a running session and ends after 30&nbsp;days at the latest. <b>Desktop tasks</b> only need the open app, <code>/schedule</code> runs in the cloud &#8211; but without your local&nbsp;files.',
'Willst du beides, Dauerbetrieb <b>und</b> eigene Dateien, nimm einen <b>eigenen Server</b>: Ein Zeitplan startet dort <code>claude&nbsp;-p</code>. Um Rechte und Updates kümmerst du dich dann&nbsp;selbst.':
    'If you want both, round-the-clock running <b>and</b> your own files, take a <b>server of your own</b>: a schedule starts <code>claude&nbsp;-p</code> there. Permissions and updates are then your&nbsp;job.',
'App ist offen':
    'app is open',
'Laptop ist zu':
    'laptop is shut',
'ohne Aufwand':
    'no upkeep',
'Server':
    'Server',
'immer an':
    'always on',
'Cron + claude -p':
    'cron + claude -p',
'Anleitung: eigenes Heft':
    'has its own guide',
'Stufe 4 &middot; proaktiv':
    'Stage 4 &middot; proactive',
'Und die vierte Stufe &#8211; was gebe ich da noch&nbsp;ab?':
    'And the fourth stage &#8211; what is left to hand&nbsp;over?',
'Den <b>Auftrag</b> selbst. Eine Uhrzeit, ein Ereignis auf GitHub oder ein Webhook weckt die Routine, und sie sucht sich ihre Arbeit: Welche Abstürze sind neu? Jeden davon nimmt sie sich&nbsp;vor.':
    'The <b>task</b> itself. A time of day, an event on GitHub or a webhook wakes the routine, and it finds its own work: which crashes are new? It takes on each one of&nbsp;them.',
'<code>/schedule</code> liefert den Auslöser, <code>/goal</code> das Ziel, der Auto-Modus die Ruhe vor Rückfragen. Jede Aufgabe endet an ihrem Ziel &#8211; die Routine läuft, bis du sie&nbsp;abschaltest.':
    '<code>/schedule</code> supplies the trigger, <code>/goal</code> the goal, auto mode the peace from prompts. Each task ends at its goal &#8211; the routine runs until you switch it&nbsp;off.',
'/schedule + /goal + Auto-Modus':
    '/schedule + /goal + auto mode',
'findet, behebt und meldet Abstürze ohne dich':
    'finds, fixes and reports crashes without you',
'Das Handwerk':
    'The craft',
'<b>Gespräch</b> &#8211; Claude prüft sich selbst, du sagst den nächsten Schritt':
    '<b>Conversation</b> &#8211; Claude checks itself, you name the next step',
'<b>/goal</b> &#8211; die Bedingung statt des nächsten Zurufs':
    '<b>/goal</b> &#8211; the condition instead of the next prompt',
'<b>/loop</b> &#8211; wiederholt einen Auftrag, auf Wunsch im eigenen Takt':
    '<b>/loop</b> &#8211; repeats a task, at its own pace if you like',
'<b>Eigener Server</b> &#8211; Dauerbetrieb mit deinen Dateien':
    '<b>Your own server</b> &#8211; round the clock, with your files',
'<b>Proaktiv</b> &#8211; die Routine findet ihre Arbeit selbst':
    '<b>Proactive</b> &#8211; the routine finds its own work',

# --- 23.12.2026: Nachpruefung an der Doku ---
'Nicht, wenn jede ihre eigene Arbeitskopie bekommt, einen <b>Worktree</b>. In der Cloud startet jeder Lauf mit einer frischen Kopie, auf deinem Rechner stellst du es&nbsp;ein.':
    'Not if each one gets its own copy of the project, a <b>worktree</b>. In the cloud every run starts from a fresh copy, on your computer you switch it&nbsp;on.',
'Kein Rätselraten: jede Änderung wird gegen den Eval getestet, und nur was wirklich besser abschneidet, bleibt&nbsp;drin.':
    'No guesswork: every change gets tested against the eval, and only what actually scores better stays&nbsp;in.',
'Dann ist Schluss. <code>/loop</code> braucht eine laufende Sitzung und endet spätestens nach 30&nbsp;Tagen. <b>Desktop-Aufgaben</b> brauchen die offene App und einen wachen Rechner. <code>/schedule</code> läuft in der Cloud &#8211; dafür ohne deine lokalen&nbsp;Dateien.':
    'Then it&#8217;s over. <code>/loop</code> needs a running session and ends after 30&nbsp;days at the latest. <b>Desktop tasks</b> need the open app and a computer that is awake. <code>/schedule</code> runs in the cloud &#8211; but without your local&nbsp;files.',
'Manchmal reicht ein Tag, manchmal braucht es mehrere Anläufe, bis der Ablauf zuverlässig sitzt. Das ist eingeplant, kein Fehlschlag.':
    'Sometimes one day is enough, sometimes it takes several attempts before the routine works reliably. That&#8217;s expected, not a failure.',
}
