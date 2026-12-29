# For developers

This is a changed copy of [Maple Classic Exp Overlay](https://github.com/beanguri/Maple-Classic-Exp-Overlay) by beanguri ([MIT](../LICENSE)). All the screen reading is theirs.

## What this copy changes

- **Nothing is sent to mcwo.app**, as the original's author asks of changed copies. `NO_UPSTREAM = True` in `maple_exp.py` makes `post_runs`, `post_health` and `post_report` refuse, hides the two sharing switches and skips the questions about them. `tests/test_soluna.py` checks this.
- **Guild reporting** is in `soluna.py`: a small thread that posts the run's numbers to the SOLUNA bot (`POST /api/report`, `Authorization: Bearer <code>`) once a minute, only when a code from `/overlay link` is saved. Settings > Link to SOLUNA checks a code with `GET /api/me`. The bot is a separate project.
- **Its own name, version, data folder and update check**: `SOLUNA EXP Overlay`, versions from 0.1.0, `%APPDATA%\SolunaEXP` (on a Mac `~/Library/Application Support/SolunaEXP`), and `GITHUB_REPO` points at this repository.
- **The original's website code is not in this copy.** The Mac build (`build_macos.py`, `check_macos.py`, `requirements-build-mac.txt`) is the original's, renamed; its bundle id is `guild.soluna.exp-overlay` and must never change, because macOS remembers the Screen Recording permission by it.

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

This puts `SOLUNA-EXP-Overlay-v<version>.zip` in `release/`.

On a Mac (Python 3.12 with tkinter, Xcode's command line tools, and CMake):

```
python3.12 -m venv .venv && .venv/bin/pip install --require-hashes -r requirements-build-mac.txt
.venv/bin/python build_macos.py tesseract /tmp/tess          # Tesseract from pinned sources, once
TESSERACT_PREFIX=/tmp/tess .venv/bin/python build_macos.py   # the .app and the .dmg, for this Mac's processor
.venv/bin/python check_macos.py "build/macos/dist/SOLUNA EXP Overlay.app" release/*.dmg
```

On GitHub, the **Build** workflow does all three (Windows, Apple Silicon, Intel) on its own machines (Actions tab, **Build**, **Run workflow**); pushing a tag like `v0.2.0` that matches `VERSION` in `maple_exp.py` also makes a draft release with the zip and both `.dmg` files. The Mac app is signed ad hoc, not by an Apple developer account, so macOS asks the player to allow it the first time.

## Taking changes from the original

`git remote add upstream https://github.com/beanguri/Maple-Classic-Exp-Overlay.git`, then merge. Keep `VERSION` on this copy's own numbers: the original's website tells copies apart only by version.
