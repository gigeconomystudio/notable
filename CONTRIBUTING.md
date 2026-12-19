# Contributing

Test reports are the most useful thing right now, including "it just worked".

## Reporting

Open an issue with:

- Live edition and version, for example Live 12 Standard 12.4.17
- graphics card and driver, desktop, and audio interface
- what you did, what happened, and the last lines of the log

Remove personal details first. Never post `ableton://` links, license files or crash report zips.

## Changing things

1. Fork, make a branch, and keep each pull request to one change.
2. Run `bash -n` on scripts you touch, and `shellcheck` if you have it.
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

Allowed here; say so in the pull request. The first version was written with Claude. Wine itself does
not accept AI-generated code, so do not send patches from this repository to Wine.
