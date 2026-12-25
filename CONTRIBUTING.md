# Contributing

Test reports are the most useful thing right now, including "it just worked".

## Reporting

Open an issue with:

- Live edition and version, for example Live 12 Standard 12.4.17
- graphics card and driver, desktop, and audio interface
- what you did, what happened, and the last lines of the log

Remove personal details first. Never post `ableton://` links, license files or crash report zips.

## Testing a device

Controllers, decks, keyboards, instruments and audio interfaces are where help is needed most: we own
very few of them. You need notable with Live installed, and `alsa-utils`. Live does not have to be
authorized. Plug the device in, close Live, then run this from a copy of this repository:

```bash
tests/device-test --submit
```

It finds every USB MIDI and audio device, asks each for its model with a standard MIDI message, starts
Live, reads from Live's log which devices it sees, closes Live and writes a report. That takes a minute
or two without any clicks. Before anything is sent, it shows the text and asks. Reports contain the
device name, USB ID, Linux and Live versions, and no user name, computer name or serial number.

- `--touch 30` also counts the knobs, faders and pads that respond while you move them for 30 seconds.
- `--hidden` runs Live on an invisible desktop (package `sway`), so you can keep working.
- `--hidden --submit --yes` needs nobody at the computer, for example in a scheduled job.

Sending uses the GitHub command line (`github-cli`). Without `--submit`, the report stays in
`device-reports/` and you can open an issue with it yourself. Results are listed in
[docs/DEVICES.md](docs/DEVICES.md). "Seen by Live" is the first step only: please open an issue if
lights, displays or controls misbehave.

Maintainers add a report with
`gh issue view NUMBER --json body --jq .body | tests/report.py import -`.

## Changing things

1. Fork, make a branch, and keep each pull request to one change.
2. Run `bash -n` on scripts you touch, and `shellcheck` if you have it. For the device test, run
   `python3 -m unittest discover tests`. GitHub repeats these checks on every pull request.
3. If you change a file listed in `source=()`, update its checksum with `updpkgsums` (package
   `pacman-contrib`).
4. Build with `makepkg -f` and say what you tested, on what hardware.
5. For a Wine patch, explain the cause and show a measurement before and after.

Contributions are accepted under the project's license, LGPL-2.1-or-later. Sign off your commits
(`git commit -s`) to confirm you have the right to submit them under it
([Developer Certificate of Origin](https://developercertificate.org/)).

## What cannot go in

- Anything from Ableton: program files, samples, presets, logos or icons
- Anything that bypasses authorization
- Anything learned by disassembling or decompiling Live, which its license forbids
- "Ableton" or "Live" in the name of a tool or package.
  [Their guidelines](https://www.ableton.com/en/legal/branding-trademark-guidelines/) allow phrases
  like "for Ableton Live"

## AI-assisted work

Allowed here; say so in the pull request. Wine itself does not accept AI-generated code, so do not
send patches from this repository to Wine.
