"""Checks Settings > Link to SOLUNA in the real window, with a stand-in for the guild bot.

    py -3 tests/test_soluna_ui.py
"""
import os, sys, tempfile, time
from pathlib import Path
os.environ["MAPLE_EXP_DATA"] = tempfile.mkdtemp()
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import maple_exp as m
m.save_config({**m.DEFAULTS, "hotkeys_on": False, "check_updates": False, "seen_version": m.VERSION})
root = m.tk.Tk()
app = m.App(root, m.DigitTemplates.load())
root.update()
CODE = "sol_" + "ab12" * 12
calls = []
def fake(path, code, body):
    calls.append((path, code))
    return ("ok", {"ok": True, "name": "Royaloyal"}) if code == CODE else ("refused", {})
app.soluna._send = fake
app.open_settings(); root.update()
def walk(w):
    out = [w]
    for c in w.winfo_children(): out += walk(c)
    return out
ws = walk(app.settings_win)
entry = [w for w in ws if w.winfo_class() == "Entry"]
btn = lambda t: [w for w in ws if getattr(w, "text", None) == t]
labels = lambda: [str(w.cget("text")) for w in ws if w.winfo_class() == "Label"]
def pump(sec=1.0):
    end = time.time() + sec
    while time.time() < end: root.update(); time.sleep(0.02)
ok = True
def check(name, cond):
    global ok; ok &= bool(cond); print(("PASS " if cond else "FAIL ") + name)
check("Settings has the Link to SOLUNA box with Link and Unlink", len(entry) >= 1 and btn("Link") and btn("Unlink") and any("LINK TO SOLUNA" in t for t in labels()))
check("no sharing switches for the original site", not any("Share my" in str(getattr(w, "text", "")) or "health reports" in str(getattr(w, "text", "")) for w in ws))
e = entry[0]
e.insert(0, "not a code"); btn("Link")[0].command(); pump(0.3)
check("text that isn't a code is refused without asking the bot", not calls and "soluna_code" not in app.cfg and any("isn't a SOLUNA code" in t for t in labels()))
e.delete(0, "end"); e.insert(0, "sol_" + "ff00" * 12); btn("Link")[0].command(); pump()
check("a code the bot doesn't know isn't saved", "soluna_code" not in app.cfg and any("doesn't know this code" in t for t in labels()))
e.delete(0, "end"); e.insert(0, "  " + CODE + " "); btn("Link")[0].command(); pump()
check("a good code is saved and says who", app.cfg.get("soluna_code") == CODE and any("Linked as Royaloyal" in t for t in labels()) and e.get() == "")
import json
check("...in the settings file", json.loads(m.CONFIG_PATH.read_text()).get("soluna_code") == CODE)
btn("Unlink")[0].command(); pump(0.3)
check("Unlink forgets it", "soluna_code" not in app.cfg and "soluna_code" not in json.loads(m.CONFIG_PATH.read_text()))
app.tracker.gained = 5000; app._soluna_tick()
check("the window hands numbers to the reporter", app.soluna._snap and app.soluna._snap["exp"] == 5000)
check("while testing, nothing is sent", app.soluna.tick(time.monotonic()) is None)
app.stop_evt.set(); root.destroy()
print("\nALL PASSED" if ok else "\nFAILED")
sys.exit(0 if ok else 1)
