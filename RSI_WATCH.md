# RSI web watch – rekursive Selbstverbesserung und automatisierte KI-Forschung

Tägliche Google-Websuche nach Beiträgen zum Thema der Schätzaufgabe
[„RSI soon beliefs“ (tooSoonRSI)](https://app.highinteg.com/src/entries/tooSoonRSI.html):
Wann automatisieren KI-Systeme die KI-Forschung selbst („rekursive
Selbstverbesserung“, RSI), vor allem bei großen KI-Firmen wie OpenAI, Anthropic
und Google DeepMind? Und wie wahrscheinlich ist das in den nächsten Jahren?

Gesucht werden Nachrichten, Ankündigungen und Blogposts der Firmen,
unabhängige Blogposts und Essays (Substack, LessWrong, Alignment Forum …),
Papers sowie Prognosen und Zeitlinien dazu. Alle neuen Treffer eines Laufs
kommen in **einer Sammelmail und damit einem Pushover-Alarm**. Ohne neue
Treffer wird keine Mail versendet.

## Einrichtung

Verwendet dasselbe Secret wie der [Pythia Google watch](PYTHIA_GOOGLE_WATCH.md):
`SERPAPI_API_KEY` (oder `SERPAPI_KEY`) sowie die vorhandenen SMTP-Secrets.
Wenn der Pythia-Watch schon läuft, ist nichts weiter einzurichten.

Manueller Start:
[Actions → RSI web watch](https://github.com/Erikiss/Universal-Web-Monitoring-Agent/actions/workflows/rsi-watch.yml)
→ **Run workflow**. `dry_run=true` sucht nur, ohne Mail oder Zustandsänderung.

## Suchen

Täglich **07:17 UTC** (08:17 MEZ / 09:17 MESZ), jeweils für die letzten drei
Tage. Nach einem Ausfall wird bis zur letzten erfolgreichen Suche plus zwei
Tage zurückgesucht.

| Suche | Inhalt |
| --- | --- |
| RSI bei KI-Laboren | „recursive self-improvement“ mit KI-/Firmenbezug |
| Automatisierte KI-Forschung | „automated AI research(er)“, „AI R&D automation“, „automated alignment researcher“ |
| Intelligenzexplosion | „intelligence explosion“ mit Takeoff/Zeitlinien |
| Prognosen/Zeitlinien | RSI/Intelligenzexplosion/AI 2027 mit Prognose, Wahrscheinlichkeit, P(doom), Metaculus |
| Selbstverbessernde KI großer Firmen | „self-improving AI“, „AI building AI“ mit OpenAI, Anthropic, DeepMind, Meta, xAI, Microsoft |
| Deutschsprachig | „rekursive Selbstverbesserung“, „selbstverbessernde KI“, „Intelligenzexplosion“, „automatisierte KI-Forschung“ |

Je Suche werden die **ersten zwei Ergebnisseiten** gelesen (Google-Ranking),
also bis zu zwölf SerpApi-Abrufe pro Tag (rund 360 im Monat), zusätzlich zum
Pythia-Watch. Das SerpApi-Kontingent muss dafür reichen. Die Repository-Variable
`RSI_MAX_PAGES` (1–10) ändert die Seitenzahl. Anders als beim Pythia-Watch ist
das kein vollständiger Abruf: Es sind breite Themensuchen, Treffer jenseits der
gelesenen Seiten werden nicht gemeldet.

## Relevanz und Markierungen

Ein Treffer zählt nur, wenn Titel, Suchauszug oder URL einen der Themenbegriffe
enthält; die Suchbegriffe selbst zählen nicht als Beleg. Außer bei
„intelligence explosion“ muss zusätzlich ein KI-Bezug erkennbar sein. So fallen
etwa „RSI“-Trading-Indikatoren oder Selbsthilfe-Texte heraus. Unklare Treffer
stehen im Prüfbericht, werden aber nicht gemeldet.

Jeder Treffer bekommt Markierungen: die genannten Firmen und Organisationen
(OpenAI, Anthropic, Google DeepMind, Meta, xAI, Microsoft, Sakana, METR,
Epoch AI, AI Futures Project), **Blog**, **Paper** und **Prognose**. In der Mail
stehen Treffer mit Firmenbezug zuerst, dann Blogs und Papers.

## Speicherung und Zustellung

Wie beim Pythia-Watch: Warteschlange in `seen_rsi_watch.json`, Prüfbericht
`reports/rsi_watch_latest.md`, Laufarchiv `reports/rsi-watch/`. Der Zustand wird
**vor** dem Mailversand gepusht; erst nach SMTP-Annahme gelten Treffer als
gemeldet. Bei Versandfehlern bleibt die Warteschlange erhalten. Die Mail bleibt
unter 1024 Zeichen; alles Weitere steht im Prüfbericht. Bekannte URLs werden
nicht erneut gemeldet.

## Tests

```bash
python -m unittest test_rsi_watch -v
```

Offline geprüft: Relevanz, Markierungen, Lesen nur der ersten Seiten,
Ausfälle, eine Sammelmail ohne Doppelversand, Pushover-Längenlimit und
fehlgeschlagener Versand. Ein Live-Abruf ist damit nicht getestet.
