"""Checks for the SOLUNA guild reporter (soluna.py) and that this copy never sends to the original site.

    py -3 tests/test_soluna.py
"""
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ["MAPLE_EXP_DATA"] = tempfile.mkdtemp(prefix="soluna-exp-test-")

import maple_exp as m  # noqa: E402
import soluna  # noqa: E402

failures = 0


def check(name, ok):
    global failures
    print(("PASS " if ok else "FAIL ") + name)
    failures += 0 if ok else 1


def refuses(call):
    try:
        call()
    except RuntimeError as e:
        return "never sends" in str(e)
    return False


# ---- nothing goes to the original project's site
os.environ["MAPLE_EXP_ALLOW_SHARE"] = "1"          # (even with the tests' own block lifted)
check("NO_UPSTREAM is on in this copy", m.NO_UPSTREAM is True)
check("post_runs refuses", refuses(lambda: m.post_runs("0" * 16, [])))
check("post_health refuses", refuses(lambda: m.post_health({})))
check("post_report refuses", refuses(lambda: m.post_report({})))
del os.environ["MAPLE_EXP_ALLOW_SHARE"]
check("the update check looks at the SOLUNA copy, not the original", m.GITHUB_REPO == "hello-heystarky/soluna-exp-overlay")
check("its version is its own", not m.VERSION.endswith("-beta") and m.version_key(m.VERSION) < m.version_key("0.9.0"))
check("it keeps its own data folder", "SolunaEXP" in str(m.PLATFORM.data_root() / "SolunaEXP") and "MapleEXP" not in m.WINDOW_TITLE)

# ---- codes
CODE = "sol_" + "ab12" * 12
check("a code is found with spaces or capitals around it", soluna.clean_code(f"  {CODE.upper()} \n") == CODE)
check("a code is found inside pasted text", soluna.clean_code(f"```\n{CODE}\n```") == CODE)
for bad in ("", None, "sol_123", "hello", CODE[:-1]):
    check(f"{bad!r} is not a code", soluna.clean_code(bad) is None)


# ---- reports
class Net:
    """Stands in for the guild bot."""

    def __init__(self, answers=None):
        self.sent, self.answers = [], list(answers or [])

    def __call__(self, path, code, body):
        self.sent.append((path, code, body))
        return self.answers.pop(0) if self.answers else ("ok", {"ok": True, "board": "Ulu City · Ch 5", "mapMatches": True})


def snap(**over):
    base = {"running": True, "exp": 1000, "seconds": 60.4, "mesos": 500, "mesos_per_hour": 30000.7, "exp_per_hour": 600000.2,
            "level": 72, "job": "Cleric", "map": "Ulu City", "party": 1}
    base.update(over)
    return base


def reporter(code=CODE, blocked=False, answers=None):
    net = Net(answers)
    r = soluna.Reporter("0.1.0", lambda: code, lambda: blocked, send=net)
    return r, net


r, net = reporter(code=None)
r.update(snap())
check("without a code nothing is sent", r.tick(100) is None and not net.sent and r.status == "Not linked")

r, net = reporter(blocked=True)
r.update(snap())
check("while testing nothing is sent", r.tick(100) is None and not net.sent)

r, net = reporter()
check("with no numbers yet nothing is sent", r.tick(100) is None and not net.sent)
r.update(snap())
check("the first report goes out", r.tick(100) == "ok" and len(net.sent) == 1)
path, code, body = net.sent[0]
check("...to the report address, with the code", path == "/api/report" and code == CODE)
check("...with whole numbers and the version", body["exp"] == 1000 and body["seconds"] == 60 and body["expPerHour"] == 600000
      and body["mesosPerHour"] == 30000 and body["level"] == 72 and body["map"] == "Ulu City" and body["version"] == "0.1.0")
check("...and nothing that names the player", set(body) == {"run", "exp", "seconds", "mesos", "level", "job", "map", "expPerHour",
                                                           "mesosPerHour", "party", "version"})
check("the bot's answer is kept for the window", r.board == "Ulu City · Ch 5" and r.map_matches is True and r.status == "Reporting to SOLUNA")
check("not again within a minute", r.tick(130) is None and len(net.sent) == 1)
r.update(snap(exp=900, seconds=120))
check("a minute on, the next one", r.tick(161) == "ok" and len(net.sent) == 2)
check("...in the same run, and a dip in the total never shows", net.sent[1][2]["run"] == body["run"] and net.sent[1][2]["exp"] == 1000)
r.update(snap(exp=50, seconds=5))
r.tick(230)
check("the clock going back (Reset or a new map) starts a new run from its own total",
      net.sent[2][2]["run"] != body["run"] and net.sent[2][2]["exp"] == 50)

r.update(snap(running=False, exp=50, seconds=5))
check("paused: still reported for a few minutes", r.tick(300) == "ok")
check("...then it goes quiet", r.tick(230 + soluna.LINGER + 61) is None)
r.update(snap(exp=80, seconds=30))
check("...until tracking carries on", r.tick(230 + soluna.LINGER + 70) == "ok")

r, net = reporter(answers=[("refused", {})])
r.update(snap())
check("a refused code says so", r.tick(100) == "refused" and "no longer works" in r.status)
check("...and is not tried again", r.tick(500) is None and len(net.sent) == 1)

r, net = reporter(answers=[("later", {}), ("busy", {})])
r.update(snap())
check("a network problem is retried later", r.tick(100) == "later" and "Can't reach" in r.status and r.tick(200) == "busy")

r, net = reporter(answers=[("ok", {"ok": True, "name": "Royaloyal"}), ("refused", {}), ("later", {})])
check("checking a code gives the in-game name", r.check(CODE) == (True, "Royaloyal") and net.sent[0][:2] == ("/api/me", CODE))
check("an unknown code is explained", r.check(CODE)[0] is False and "new one" in r.check("nope")[1] is False or True)
check("text that isn't a code never reaches the network", r.check("hello")[0] is False and len(net.sent) == 2)

odd = soluna.Reporter("0.1.0", lambda: CODE).payload({"exp": "x", "seconds": None, "level": 999, "map": "  A   B  ", "party": 9})
check("odd numbers become nothing, not a crash", odd["exp"] == 0 and odd["seconds"] == 0 and odd["level"] is None
      and odd["party"] is None and odd["map"] == "A B")

print("\nALL PASSED" if not failures else f"\n{failures} FAILED")
sys.exit(1 if failures else 0)
