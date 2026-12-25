"""Tests for the device pipeline itself. They need no devices: python3 -m unittest discover tests"""
import copy, importlib.machinery, importlib.util, os, sys, tempfile, unittest

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import report

loader = importlib.machinery.SourceFileLoader("device_test", os.path.join(HERE, "device-test"))
dt = importlib.util.module_from_spec(importlib.util.spec_from_loader("device_test", loader))
loader.exec_module(dt)

ACONNECT = """client 0: 'System' [type=kernel]
    0 'Timer           '
client 14: 'Midi Through' [type=kernel]
    0 'Midi Through Port-0'
client 24: 'Fake Deck 4' [type=kernel,card=2]
    0 'Fake Deck 4 MIDI 1'
\tConnecting To: 128:0
    1 'Fake Deck 4 MIDI 2'
client 128: 'WINE midi driver' [type=user,pid=1]
    0 'WINE ALSA Input '
"""
LOG = """2026-01-01T00:00:00.0: info: Started: Live 12.0.0 Build: x
  MidiInDevice [Name="Old Device", Track=true]
2026-01-02T00:00:00.0: info: Started: Live 12.4.17 Build: x
2026-01-02T00:00:01.0: info: DirectSound: 1. DirectSound device: Speakers (PulseAudio Output)
2026-01-02T00:00:01.0: info: DirectSound: 2. DirectSound device: Speakers (Fake Deck 4 Analog Surround 4.0)
2026-01-02T00:00:01.0: info: DirectCapture: 1. DirectCapture device: Microphone (Monitor of Fake Deck 4 Analog)
2026-01-02T00:00:02.0: info: Audio In Out: Overall Latency: 279 ms
2026-01-02T00:00:02.0: info: Audio In Out: Start finished
2026-01-02T00:00:03.0: info: AMidiIO: Midi Devices:
  MidiInDevice [Name="Fake Deck 4 - Fake Deck 4 MIDI 1", Track=true]
  MidiInDevice [Name="Fake Deck 4 - Fake Deck 4 MIDI 2", Track=true]
  MidiOutDevice [Name="Fake Deck 4 - Fake Deck 4 MIDI 1", Track=false]
"""
SYSTEM = {"arch": "x86_64", "distro": "arch", "kernel": "7.3.0", "page_size": 4096, "notable": "11.23-3"}


def make(**live):
    dev = {"name": "Fake Deck 4", "usb": "1234:abcd", "client": 24, "in": [(0, "Fake Deck 4 MIDI 1")],
           "out": [(0, "Fake Deck 4 MIDI 1")], "playback": True, "capture": True}
    return dt.build(dev, {**dt.parse_live_log(LOG), **live}, None, None, SYSTEM)


class Devices(unittest.TestCase):
    def write(self, path, text):
        with open(path, "w") as f:
            f.write(text)

    def test_finds_usb_devices_only(self):
        with tempfile.TemporaryDirectory() as d:
            for n, usb in ((0, None), (2, "1234:abcd"), (3, "1111:2222")):
                os.makedirs(f"{d}/card{n}/pcm0p")
                if usb:
                    self.write(f"{d}/card{n}/usbid", usb + "\n")
            self.write(f"{d}/cards", " 0 [PCH  ]: HDA-Intel - PCH\n 3 [USB  ]: USB-Audio - Fake Interface\n")
            found = dt.find_devices(d, ACONNECT, "")
        self.assertEqual([f["name"] for f in found], ["Fake Deck 4", "Fake Interface"])
        self.assertEqual((len(found[0]["in"]), len(found[0]["out"]), found[0]["playback"], found[0]["capture"]), (2, 0, True, False))

    def test_identity(self):
        reply = " 24:0   System exclusive          F0 7E 00 06 02 00 20 29 13 01 00 00 00 03 05 0A F7\n"
        self.assertEqual(dt.parse_identity(reply), {"maker": "00 20 29", "family": "13 01", "model": "00 00", "firmware": "00 03 05 0A"})
        reply = " 24:0   System exclusive          F0 7E 7F 06 02 47 28 00 19 00 01 00 00 00 F7\n"
        self.assertEqual(dt.parse_identity(reply)["maker"], "47")
        self.assertIsNone(dt.parse_identity("Waiting for data. Press Ctrl+C to end.\n"))

    def test_controls(self):
        text = (" 24:0   Note on                 0, note 11, velocity 127\n 24:0   Note on                 0, note 11, velocity 0\n"
                " 24:0   Control change          0, controller 7, value 1\n 24:0   Control change          1, controller 7, value 1\n"
                " 24:0   Pitch bend              0, value 12\n")
        self.assertEqual(dt.count_controls(text), 4)

    def test_log_uses_last_start(self):
        live = dt.parse_live_log(LOG)
        self.assertEqual(live["version"], "12.4.17")
        self.assertNotIn("Old Device", live["midi_in"])
        self.assertEqual(live["audio_in"], [])
        self.assertIsNone(dt.parse_live_log(LOG[:LOG.index("AMidiIO")]))
        self.assertIsNone(dt.parse_live_log(""))

    def test_verdicts(self):
        r = make()
        report.check(r)
        self.assertEqual((r["live"]["midi_in"], r["live"]["playback"], r["live"]["capture"]), (True, True, False))
        self.assertEqual(report.verdict(r), "problem")
        self.assertEqual(report.verdict(make(audio_in=["Fake Deck 4 Multichannel"])), "seen by Live")
        self.assertEqual(report.verdict({**r, "live": None}), "Linux only")


class Reports(unittest.TestCase):
    def test_strict(self):
        for change in ({"device": "x | [a](http://b)"}, {"device": "<img src=x>"}, {"device": ""}, {"usb": "1234:ABCD; rm"},
                       {"schema": True}, {"extra": 1}, {"date": "today"}, {"controls_seen": -1}, {"system": []},
                       {"identity": {"maker": "x", "family": "00", "model": "00", "firmware": "00"}}):
            with self.assertRaises(ValueError, msg=str(change)):
                report.check({**copy.deepcopy(make()), **change})

    def test_clean_hides_serials(self):
        self.assertEqual(report.clean("Fake Deck DAMP018009CC"), "Fake Deck")
        self.assertEqual(report.clean("Übersynth\n4"), "bersynth 4")
        for name in ("DDJ-FLX10", "AudioBox USB 96", "Launchpad Mini MK3", "DAMP018009CC"):
            self.assertEqual(report.clean(report.clean(name)), report.clean(name))

    def test_filename_is_safe(self):
        self.assertRegex(report.filename({**make(), "device": "../../a b"}), r"^1234-abcd-[a-z0-9_-]+\.json$")

    def test_issue(self):
        import json
        self.assertEqual(report.from_issue("hi\n```json\n" + json.dumps(make(), indent=2) + "\n```\n"), make())
        with self.assertRaises(ValueError):
            report.from_issue("no report")


if __name__ == "__main__":
    unittest.main()
