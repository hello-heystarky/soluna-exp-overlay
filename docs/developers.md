# For developers

This is a changed copy of [Maple Classic Exp Overlay](https://github.com/beanguri/Maple-Classic-Exp-Overlay) by beanguri ([MIT](../LICENSE)). All the screen reading is theirs.

## What this copy changes

- **Nothing is sent to mcwo.app**, as the original's author asks of changed copies. `NO_UPSTREAM = True` in `maple_exp.py` makes `post_runs`, `post_health` and `post_report` refuse, hides the two sharing switches and skips the questions about them. `tests/test_soluna.py` checks this.
- **Guild reporting** is in `soluna.py`: a small thread that posts the run's numbers to the SOLUNA bot (`POST /api/report`, `Authorization: Bearer <code>`) once a minute, only when a code from `/overlay link` is saved. Settings > Link to SOLUNA checks a code with `GET /api/me`. The bot is a separate project.
- **Its own name, version, data folder and update check**: `SOLUNA EXP Overlay`, versions from 0.1.0, `%APPDATA%\SolunaEXP`, and `GITHUB_REPO` points at this repository.
- **Windows only.** The Mac build files and the original's website code are not in this copy.

## Run from source

You need Python 3.10 or newer, and [Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki) for map names.

```
py -3 -m pip install -r requirements.txt
run.bat
```

## Tests

```
py -3 tests/test_soluna.py
py -3 tests/test_soluna_ui.py   # opens the real window
py -3 tests/test_logic.py
py -3 tests/test_screen.py
py -3 tests/test_health.py
py -3 tests/test_report.py
py -3 tests/test_v2.py
py -3 tests/test_ocr.py
py -3 tests/test_ui.py     # opens the real window for a little while
```

With `MAPLE_EXP_DATA` set (the tests set it) the overlay sends nothing at all, to the guild bot included.

## Build the download

```
py -3 -m pip install --require-hashes -r requirements-build.txt
py -3 build.py
```

This puts `SOLUNA-EXP-Overlay-v<version>.zip` in `release/`. On GitHub, the **Build** workflow does the same on a Windows machine (Actions tab, **Build**, **Run workflow**); pushing a tag like `v0.1.0` that matches `VERSION` in `maple_exp.py` also makes a draft release with the zip.

## Taking changes from the original

`git remote add upstream https://github.com/beanguri/Maple-Classic-Exp-Overlay.git`, then merge. Keep `VERSION` on this copy's own numbers: the original's website tells copies apart only by version.
