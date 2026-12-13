"""Prüft, ob jede Musterlösung (::: {.solution}) ihre eigenen versteckten Tests besteht.

Aufruf:  python tools/check_solutions.py
Findet Fehler in Aufgaben, bevor Lernende darüber stolpern (falsche erwartete Werte usw.).

Außerdem: Der Startcode allein darf die Tests nicht schon bestehen.
Alles läuft in einem temporären Ordner (Aufgaben zu Dateien schreiben dort ihre Testdateien hin).

Ist die Lösung nur ein Ausschnitt (z. B. `first = name[0]`), wird sie an den Startcode angehängt.
`_output` enthält – wie im Browser – alles, was der Code ausgegeben hat.
"""
from __future__ import annotations

import contextlib
import io
import re
import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLOCK = re.compile(r"^```+\{py-exercise\}\s*\n(.*?)^```+\s*$", re.S | re.M)
SOLUTION = re.compile(r"^:::\s*\{\.solution\}\s*\n.*?^```+python\s*\n(.*?)^```+\s*$", re.S | re.M)


def ausfuehren(code: str, tests: str) -> str | None:
    ns: dict = {}
    puffer = io.StringIO()
    try:
        with contextlib.redirect_stdout(puffer):
            exec(compile(code, "<loesung>", "exec"), ns)
    except Exception as e:  # noqa: BLE001
        return f"Lösung wirft {type(e).__name__}: {e}"
    ns["_output"] = puffer.getvalue()
    try:
        exec(compile(tests, "<tests>", "exec"), ns)
    except AssertionError as e:
        return f"Test schlägt fehl: {e}"
    except Exception as e:  # noqa: BLE001
        return f"Test wirft {type(e).__name__}: {e}"
    return None


def main() -> int:
    fehler = geprueft = 0
    for datei in sorted(ROOT.glob("*/**/*.qmd")):
        text = datei.read_text(encoding="utf-8")
        bloecke = list(BLOCK.finditer(text))
        for i, b in enumerate(bloecke):
            body = b.group(1)
            label = (re.search(r"^#\|\s*label:\s*(\S+)", body, re.M) or [None, "?"])[1]
            code_teil, _, tests = body.partition("## TESTS ##")
            starter = "\n".join(z for z in code_teil.splitlines() if not z.startswith("#|"))
            ende = bloecke[i + 1].start() if i + 1 < len(bloecke) else len(text)
            s = SOLUTION.search(text, b.end(), ende)
            if not s:
                print(f"  ?  {label}: keine Lösung gefunden ({datei.relative_to(ROOT)})")
                continue
            geprueft += 1
            loesung = s.group(1)
            problem = ausfuehren(loesung, tests)
            if problem:  # Ausschnitt? Dann an den Startcode anhängen
                problem2 = ausfuehren(starter + "\n" + loesung, tests)
                problem = problem2 and f"{problem} | mit Startcode: {problem2}"
            if not problem and ausfuehren(starter, tests) is None:
                problem = "Der Startcode besteht die Tests schon ohne Änderung."
            if problem:
                fehler += 1
                print(f"  ✗  {label} ({datei.relative_to(ROOT)}): {problem}")
            else:
                print(f"  ✓  {label}")
    print(f"\n{geprueft} Lösungen geprüft, {fehler} Fehler.")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    start = os.getcwd()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as ordner:
        os.chdir(ordner)
        try:
            ergebnis = main()
        finally:
            os.chdir(start)   # sonst kann Windows den Ordner nicht löschen
    sys.exit(ergebnis)
