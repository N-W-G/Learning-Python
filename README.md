# Python Path 🐍

A free, browser-based Python course for beginners: short lessons, exercises that check your code instantly, hints, and a progress system with XP, achievements and streaks. Everything runs in the browser with [Pyodide](https://pyodide.org), so there's nothing to install and no account.

Built with [Quarto](https://quarto.org) and local copies of the [Erasmus-CTM](https://github.com/Erasmus-CTM) extensions `py-exercise` and `ctm-libs`.

## Run locally

```bash
pip install pyyaml
quarto preview
```

## Writing a lesson

Lessons live in `learn/<NN-module>/<NN-lesson>.qmd`, practice exercises in `practice/<N-level>/`. The order comes from the file names. Each folder has an `index.qmd` with `title`, `short-title`, `icon` and `description`.

````markdown
---
title: "Variables"
engine: markdown        # required on every page with exercises
xp: 10                  # optional, XP per exercise on this page
---

Explanation …

```{py-exercise}
#| label: var-city         # unique across the whole course (progress key)
#| task: Create city = "Berlin".
city = ""
## TESTS ##
assert city == "Berlin", "city should be 'Berlin'."
```

::: {.hint}
First hint (unlocked immediately).
:::

::: {.hint}
Second hint (unlocked after the first one).
:::

::: {.solution}
```python
city = "Berlin"
```
:::
````

- Code above `## TESTS ##` is the starter code; the asserts below are hidden.
- `_output` in tests contains everything the learner's code printed.
- The solution unlocks after 3 failed attempts or after all hints were opened.
- Achievements are defined in `achievements.yml`.

`scripts/build_course.py` runs before every render. It builds `course.json`, the course structure used by the progress system, and stops the build if a label is duplicated or `engine: markdown` is missing.

## Licence

The CTM extensions in `_extensions/ctm-libs` and `_extensions/py-exercise` are licensed under AGPL-3.0 (see their `LICENSE` files) and were slightly adapted. The changes are marked `LOKAL ANGEPASST`.
