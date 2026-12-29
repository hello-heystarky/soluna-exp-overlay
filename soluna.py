"""Reports your training numbers to the SOLUNA guild bot, if you linked a code.

What is sent, once a minute while you train: EXP and mesos gained this run, seconds tracked,
your level, class, map name, EXP/hr, mesos/hr and party size. Never your character's name,
chat or a picture. Nothing is sent without a code from /overlay link in the guild's Discord.

Nothing here reads the screen or touches the game. Only this module talks to the guild bot.
"""
import json
import re
import secrets
import threading
import urllib.error
import urllib.request

SERVER = "https://soluna-bot.fly.dev"
REPORT_EVERY = 60           # seconds between reports
LINGER = 180                # keep reporting this long after tracking pauses, so the guild sees you went idle
CHECK_EVERY = 5             # how often the sending thread looks at the clock
CODE = re.compile(r"sol_[0-9a-f]{48}")


def clean_code(text):
    """The code from /overlay link, or None if the text isn't one."""
    found = CODE.search(str(text or "").strip().lower())
    return found.group(0) if found else None


def _whole(value, top):
    """A whole number from 0 to top, or None."""
    try:
        n = int(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return n if 0 <= n <= top else None


def _text(value, limit):
    t = " ".join(str(value).split())[:limit] if value else ""
    return t or None


class Reporter:
    """Keeps the latest numbers and sends them from its own thread, so the window never waits on the network."""

    def __init__(self, version, get_code, blocked=lambda: False, server=SERVER, send=None):
        self.version = version
        self.get_code = get_code            # the saved code, read each time (it can change in Settings)
        self.blocked = blocked              # True while testing: nothing is sent
        self.server = server
        self._send = send or self._post
        self._lock = threading.Lock()
        self._snap = None
        self._run = None
        self._exp = self._seconds = 0
        self._last_sent = None
        self._last_running = None
        self._refused = None                # a code the bot turned down: not tried again
        self.status = "Not linked"
        self.board = None                   # the map board the bot says you're seated on
        self.map_matches = None
        self._thread = None
        self._stop = threading.Event()

    # ---- numbers in
    def update(self, snap):
        """The window's latest numbers (a dict, see payload)."""
        with self._lock:
            self._snap = dict(snap)

    def payload(self, snap):
        """What one report says. A new run starts whenever the tracked time goes back (Reset, or a new map)."""
        seconds = _whole(snap.get("seconds"), 30 * 24 * 3600) or 0
        exp = _whole(snap.get("exp"), 10 ** 13) or 0
        if self._run is None or seconds < self._seconds:
            self._run, self._exp = secrets.token_hex(8), 0
        # A misread taken back can make the total dip for a moment: a run's total never goes down.
        self._exp, self._seconds = max(exp, self._exp), seconds
        return {
            "run": self._run,
            "exp": self._exp,
            "seconds": seconds,
            "mesos": _whole(snap.get("mesos"), 10 ** 13),
            "level": _whole(snap.get("level"), 300),
            "job": _text(snap.get("job"), 30),
            "map": _text(snap.get("map"), 60),
            "expPerHour": _whole(snap.get("exp_per_hour"), 10 ** 13) or 0,
            "mesosPerHour": _whole(snap.get("mesos_per_hour"), 10 ** 13),
            "party": _whole(snap.get("party"), 6),
            "version": self.version,
        }

    # ---- sending
    def due(self, now):
        """The (code, report) to send now, or None."""
        if self.blocked():
            return None
        code = clean_code(self.get_code())
        if not code:
            self.status, self.board, self.map_matches = "Not linked", None, None
            return None
        if code == self._refused:
            return None
        with self._lock:
            snap = self._snap
        if not snap:
            return None
        if snap.get("running"):
            self._last_running = now
        if self._last_running is None or now - self._last_running > LINGER:
            return None
        if self._last_sent is not None and now - self._last_sent < REPORT_EVERY:
            return None
        self._last_sent = now
        return code, self.payload(snap)

    def tick(self, now):
        """Send one report if it is time. Returns what happened, for the tests."""
        job = self.due(now)
        if not job:
            return None
        code, body = job
        outcome, data = self._send("/api/report", code, body)
        if outcome == "ok":
            self.board = data.get("board") if isinstance(data.get("board"), str) else None
            self.map_matches = data.get("mapMatches") if isinstance(data.get("mapMatches"), bool) else None
            self.status = "Reporting to SOLUNA"
        elif outcome == "refused":
            self._refused = code
            self.board = self.map_matches = None
            self.status = "This code no longer works. Get a new one with /overlay link."
        elif outcome != "busy":
            self.status = "Can't reach SOLUNA right now. Trying again."
        return outcome

    def check(self, code):
        """(True, your in-game name or None) if the bot knows this code, else (False, why not)."""
        code = clean_code(code)
        if not code:
            return False, "That isn't a SOLUNA code. Copy the whole code from /overlay link."
        outcome, data = self._send("/api/me", code, None)
        if outcome == "ok":
            self._refused = None
            return True, data.get("name") if isinstance(data.get("name"), str) else None
        if outcome == "refused":
            return False, "SOLUNA doesn't know this code. Run /overlay link again for a new one."
        return False, "Couldn't reach SOLUNA. Check your internet and try again."

    def _post(self, path, code, body):
        """('ok', answer) | ('refused', {}) | ('busy', {}) | ('later', {})."""
        request = urllib.request.Request(
            self.server + path, data=None if body is None else json.dumps(body).encode(),
            method="GET" if body is None else "POST",
            headers={"Authorization": f"Bearer {code}", "content-type": "application/json",
                     "User-Agent": f"SolunaExpOverlay/{self.version}"})
        try:
            with urllib.request.urlopen(request, timeout=10) as response:
                data = json.loads(response.read(10_000).decode("utf-8"))
            return ("ok", data) if isinstance(data, dict) and data.get("ok") else ("later", {})
        except urllib.error.HTTPError as e:
            return ("refused" if e.code == 401 else "busy" if e.code == 429 else "later"), {}
        except Exception:
            return "later", {}

    def start(self, clock):
        """Start the sending thread (`clock` is time.monotonic)."""
        if self._thread:
            return

        def work():
            while not self._stop.wait(CHECK_EVERY):
                try:
                    self.tick(clock())
                except Exception:
                    self.status = "Can't reach SOLUNA right now. Trying again."
        self._thread = threading.Thread(target=work, daemon=True, name="soluna-report")
        self._thread.start()

    def stop(self):
        self._stop.set()
