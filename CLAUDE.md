# Python Path – Lern-Webseite

Quarto-**Website** (GitHub Pages), die Python für deutliche Anfänger lehrt, aufgebaut wie
das Repo `Husseinabdulameer11/wire`: Lektionen in Modulen (leicht → schwer) plus ein
Übungs-Pool in Stufen. Inhalte zuerst **Englisch**, Deutsch kommt später (UI-Texte in
`lernpfad.js` sind schon zweisprachig, gesteuert über `lang`).

## Aufbau

| Pfad | Inhalt |
|---|---|
| `learn/NN-modul/` | Lektionen; `index.qmd` = Modul (title, short-title, icon, description) |
| `practice/N-stufe/` | Übungs-Pool (easy/medium/hard), mehr XP |
| `achievements.yml` | Erfolge (Regel-Typen siehe Kopf der Datei) |
| `scripts/build_course.py` | pre-render: erzeugt `course.json`, prüft Labels + `engine: markdown` |
| `_extensions/lernpfad/` | **eigene** Extension: Fortschritt, XP, Erfolge, Streak, Hinweise/Lösung, Toasts. `lernpfad.js/.lua/.css` sind identisch mit `../latex` – Änderungen in beiden Repos übernehmen (nur `_extension.yml` unterscheidet sich) |
| `_extensions/ctm-assessment/`, `ctm-libs/`, `py-exercise/`, … | **CTM-Assessment-Paket** (AGPL), unverändert installiert per `quarto add https://erasmus-ctm.github.io/ctm-assessment/ctm-assessment.zip` (Version in `ctm-assessment/resolved-repos.json`), bis auf den Patch unten |
| `_extensions/lernbausteine/` | **eigene** Extension, Dateien identisch mit `../mathe` (dort weiterentwickeln, dann kopieren): 📖-Leiste mit „This chapter so far“ (alles vor der ersten Aufgabe der früheren Lektionen des Moduls), Cheat Sheet + Glossary aus `reference.qmd` (`##` Reiter, `###` Eintrag, `{ab="N"}` ab Modul N), `[term]{.begriff}`; außerdem `.schrittweise`. Doku im Kopf von `lernbausteine.lua` |
| `feedback.yml` | KI-Feedback-Policy `python-path` (Fehler: erst Fragen/Tipps; gelöst: Tipps für eleganteren Code) |
| `../_ctm-referenz/` | unveränderte Git-Klone der CTM-Repos (nur zum Nachschlagen/Updaten, nicht Teil der Seite) |

## Wichtige Fakten

- Jede Seite mit `{py-exercise}` braucht `engine: markdown` im Front-Matter (Quarto ≥1.10
  schickt sie sonst an Jupyter; `_quarto.yml` wirkt dafür nicht). Das Build-Skript bricht sonst ab.
- Aufgaben-`label` muss kursweit eindeutig sein – es ist der Schlüssel im Fortschritt.
- Fortschritt: `localStorage` Schlüssel `lernpfad:python-path:v1`, gespeist über das Event
  `ctm:result` ({component, id, status, score}) aus `ctm-libs/ui/ctm-store.js`.
- `.solution` wird von Quarto vorab zum *Proof*-Knoten → `lernpfad.lua` fängt `Proof` ab.
  `lernpfad.lua` muss **vor** `ctm-libs` laufen (sonst macht ctm-libs eigene Reveal-Blöcke daraus).
- Filter in `_quarto.yml`: `[lernpfad, ctm-assessment]` – lernpfad **muss zuerst** laufen.
- Lokaler Patch am Paket, markiert mit `LOKAL ANGEPASST`:
  - `py-exercise/py-exercise.js`: Tests sehen die print-Ausgabe als `_output`
  - `py-exercise/py-exercise.js` (Ende): `globalThis.PyExerciseLocal = {ready, setup, run}` für „Neue Aufgabe“
  - `ctm-libs/feedback/ai-feedback.js` (`attach` → `run`): Antworten als Tabs „Hint n“, ↻ erzeugt neue Version
    auf derselben Stufe (`run(level)` zählt nicht weiter), Ladetext vor „Cancel“. CSS dazu in `lernpfad.css`.
  Nach jedem Paket-Update (`quarto add …zip`) alle drei erneut einsetzen.
- Feedback-Knopf ist gesperrt, solange nur Startcode im Editor steht (`lernpfad.js`, Capture-Listener).
- „Neue Aufgabe: Leichter/Ähnlich/Schwerer“ (`lernpfad.js`, Abschnitt *Ähnliche Aufgabe*): KI erzeugt Aufgabe +
  Tests + Musterlösung, die Seite prüft per `PyExerciseLocal.run`, dass die Lösung besteht und der Startcode nicht
  (sonst ein Korrekturversuch). Erzeugte Aufgaben haben IDs `gen:…` und zählen nicht für XP/Fortschritt.
- KI-Feedback (`ai-feedback:` in `_quarto.yml`): Modus `api`, vorausgefüllt Anthropic + `claude-haiku-5-5`;
  Lernende tragen den Schlüssel im Zahnrad ein (liegt nur in ihrem Browser). Nie einen Schlüssel ins Projekt.
- Ausgeblendet per CSS (`lernpfad.css`): JSON-Download, „Copy answer“.
- Layout: ab 1200px ersetzt `lernpfad.css` Quartos Raster (`body.docked .page-columns`) – Breite über
  `--lp-sb`, `--lp-max`, `--lp-toc`; Klapp-Buttons setzen `body.lp-hide-sidebar`/`lp-hide-toc`
  (Zustand in localStorage `lernpfad:layout`). Übersichtsseiten nutzen `page-layout: full`
  (Raster in `theme/custom.scss`, Selektor `#quarto-content.page-layout-full`).
- Theme: Bootswatch **Morph** + `theme/custom.scss` (dunklere Schrift, Farben als `--lp-*`-Variablen).
- Lektionstexte, die Python-`del` zusammen mit einem Sternchen enthalten, lösen den Schutz-Hook bei
  Bash-Heredocs aus → solche Dateien mit dem Write-Tool schreiben.
- Inhalte prüfen: `python tools/check_solutions.py` (läuft auch in der GitHub Action).

## Befehle

```bash
quarto preview            # lokal ansehen
quarto render             # baut nach _site/
```

Headless-Test ohne Chrome-Erweiterung: `node tools/headless-check.mjs <url> <skript.js> [screenshot.png]`
(lokales Chrome per DevTools-Protokoll, Node ≥22, keine npm-Pakete; Beispiel-Skript
`tools/beispiel-test-lektion1.js`). Vorher `_site` mit `python -m http.server 8765 -d _site` servieren
(nicht *aus* `_site` heraus, sonst sperrt der Server den Ordner beim Neu-Rendern).
