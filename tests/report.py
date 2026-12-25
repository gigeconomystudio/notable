#!/usr/bin/env python3
"""Device reports: check them and turn them into docs/DEVICES.md.

Usage: tests/report.py check FILE...     check report files ("-" reads an issue text from standard input)
       tests/report.py import -          save the report in an issue text from standard input, update the table
       tests/report.py table             rewrite docs/DEVICES.md from tests/reports
       tests/report.py table --check     fail if docs/DEVICES.md is out of date
"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.realpath(__file__))
NAME = re.compile(r"[A-Za-z0-9 ._+()&/-]{1,60}")
HEX = re.compile(r"[0-9A-F]{2}( [0-9A-F]{2}){0,3}")


def clean(name):
    """Keep plain characters and hide anything that looks like a serial number."""
    name = re.sub(r"[^A-Za-z0-9 ._+()&/-]", " ", name)
    name = re.sub(r"\b(?=[A-Za-z0-9]*\d{5})[A-Za-z0-9]{8,}\b", "", name)
    return re.sub(r"\s+", " ", name).strip()[:60].strip() or "Unknown device"


def _is(value, *kinds):
    # bool is a kind of int in Python, so compare types exactly.
    return type(value) in kinds or (value is None and None in kinds)


def _keys(obj, keys, where):
    if type(obj) is not dict or set(obj) != set(keys):
        raise ValueError(f"{where}: expected exactly the fields {', '.join(keys)}")


def check(r):
    """Raise ValueError unless r is a well-formed report. Reports come from strangers, so be strict."""
    _keys(r, ["schema", "date", "device", "usb", "system", "linux", "identity", "controls_seen", "live"], "report")
    s, l, i, v = r["system"], r["linux"], r["identity"], r["live"]
    _keys(s, ["arch", "distro", "kernel", "page_size", "notable"], "system")
    _keys(l, ["midi_in", "midi_out", "playback", "capture"], "linux")
    ok = [
        ("schema", r["schema"] == 1 and _is(r["schema"], int)),
        ("date", _is(r["date"], str) and re.fullmatch(r"20\d\d-[01]\d-[0-3]\d", r["date"])),
        ("device", _is(r["device"], str) and NAME.fullmatch(r["device"]) and clean(r["device"]) == r["device"]),
        ("usb", _is(r["usb"], str) and re.fullmatch(r"[0-9a-f]{4}:[0-9a-f]{4}", r["usb"])),
        ("system.arch", s["arch"] in ("x86_64", "aarch64")),
        ("system.distro", _is(s["distro"], str) and re.fullmatch(r"[a-z0-9._-]{1,30}", s["distro"])),
        ("system.kernel", _is(s["kernel"], str) and re.fullmatch(r"[\d.]{1,20}", s["kernel"])),
        ("system.page_size", s["page_size"] in (4096, 16384, 65536) and _is(s["page_size"], int)),
        ("system.notable", _is(s["notable"], None) or (_is(s["notable"], str) and re.fullmatch(r"[0-9.:-]{1,20}", s["notable"]))),
        ("linux.midi", all(_is(l[k], int) and 0 <= l[k] <= 64 for k in ("midi_in", "midi_out"))),
        ("linux.audio", all(_is(l[k], bool) for k in ("playback", "capture"))),
        ("controls_seen", _is(r["controls_seen"], None) or (_is(r["controls_seen"], int) and 0 <= r["controls_seen"] <= 5000)),
    ]
    if i is not None:
        _keys(i, ["maker", "family", "model", "firmware"], "identity")
        ok += [("identity." + k, _is(i[k], str) and HEX.fullmatch(i[k])) for k in i]
    if v is not None:
        _keys(v, ["version", "midi_in", "midi_out", "playback", "capture", "latency_ms"], "live")
        ok += [("live.version", _is(v["version"], str) and re.fullmatch(r"[\d.]{1,20}", v["version"]))]
        ok += [("live." + k, _is(v[k], bool, None)) for k in ("midi_in", "midi_out", "playback", "capture")]
        ok += [("live.latency_ms", _is(v["latency_ms"], None) or (_is(v["latency_ms"], int, float) and 0 <= v["latency_ms"] <= 10000))]
    bad = [name for name, good in ok if not good]
    if bad:
        raise ValueError("not valid: " + ", ".join(bad))


def filename(r):
    slug = re.sub(r"[^a-z0-9]+", "-", r["device"].lower()).strip("-")[:40] or "device"
    return f"{r['usb'].replace(':', '-')}-{slug}-{r['system']['arch']}.json"


def verdict(r):
    """What the automatic test shows. It never proves that every control works."""
    if r["live"] is None:
        return "Linux only"
    seen = [r["live"][k] for k in ("midi_in", "midi_out", "playback", "capture")]
    if False in seen:
        return "problem"
    return "seen by Live" if True in seen else "nothing to test"


def details(r):
    word = {True: "yes", False: "NO", None: "-"}
    live = r["live"] or dict.fromkeys(("midi_in", "midi_out", "playback", "capture"))
    text = "in Live: " + ", ".join(f"{n} {word[live[k]]}" for n, k in
                                   (("MIDI in", "midi_in"), ("MIDI out", "midi_out"), ("sound out", "playback"), ("sound in", "capture")))
    return text + (f"; {r['controls_seen']} controls responded" if r["controls_seen"] is not None else "")


def table(folder=os.path.join(HERE, "reports")):
    word = {True: "yes", False: "**no**", None: "–"}
    rows = []
    for path in sorted(glob.glob(folder + "/*.json")):
        r = json.load(open(path))
        check(r)
        live = r["live"] or dict.fromkeys(("version", "midi_in", "midi_out", "playback", "capture"))
        rows.append((r["device"].lower(), "| " + " | ".join([
            r["device"], f"`{r['usb']}`", r["system"]["arch"], live["version"] or "not run",
            *(word[live[k]] for k in ("midi_in", "midi_out", "playback", "capture")),
            str(r["controls_seen"]) if r["controls_seen"] is not None else "not tested", r["date"]]) + " |"))
    return ("""# Tested devices

Made by `tests/report.py table` from the files in `tests/reports`. Do not edit by hand.

"Yes" means that Live lists the device under notable. It does not mean that every control, light or
display works. "Controls" counts the knobs, faders and pads that sent something while they were moved.

To add yours, see [Testing a device](../CONTRIBUTING.md#testing-a-device).

| Device | USB ID | Computer | Live | MIDI in | MIDI out | Sound out | Sound in | Controls | Date |
|---|---|---|---|---|---|---|---|---|---|
""" + "".join(row + "\n" for _, row in sorted(rows)))


def from_issue(text):
    m = re.search(r"```json\s*\n(.{1,5000}?)\n```", text, re.S)
    if not m:
        raise ValueError("no report found in the text")
    return json.loads(m[1])


def main(args):
    if args[:1] == ["check"] and len(args) > 1:
        failed = 0
        for path in args[1:]:
            try:
                r = from_issue(sys.stdin.read()) if path == "-" else json.load(open(path))
                check(r)
                if path != "-" and os.path.basename(path) != filename(r):
                    raise ValueError(f"the file should be called {filename(r)}")
                print(f"ok: {verdict(r)}: {filename(r)}")
            except (ValueError, OSError, RecursionError) as e:
                print(f"{path}: {e}")
                failed = 1
        return failed
    if args == ["import", "-"]:
        r = from_issue(sys.stdin.read())
        check(r)
        with open(os.path.join(HERE, "reports", filename(r)), "w") as f:
            f.write(json.dumps(r, indent=2) + "\n")
        print("saved " + filename(r))
        args = ["table"]
    if args[:1] == ["table"]:
        path = os.path.join(HERE, "../docs/DEVICES.md")
        if args[1:] == ["--check"]:
            if open(path).read() != table():
                print("docs/DEVICES.md is out of date. Run: tests/report.py table")
                return 1
            return 0
        with open(path, "w") as f:
            f.write(table())
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
