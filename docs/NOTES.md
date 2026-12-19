# Notes

What was found while getting Live 12 Intro 12.4.17 to run, on 2026-12-19, with Arch's Wine 11.23-1.

## The main window resizes itself without end

**Cause.** The menu bar height; see `menu-bar-height.patch` and
[Wine bug 57955](https://bugs.winehq.org/show_bug.cgi?id=57955). No Wine setting helps, because Wine
raises the menu height setting to fit the menu font.

**Measured.** The size of the window's drawing area, sampled for 3 seconds. Both builds came from the
same source and differ only in the patch:

| `win32u.so` | Size changes |
|---|---|
| Rebuilt, no patch | 522 |
| Rebuilt with the patch | 0 |

**Side effect.** Every Windows program run with this Wine gets a 4 px taller menu bar. Wine's own tests
expect the original height.

## "A serious program error has occurred"

**Cause.** Live called a C++ library function that Wine's own `msvcp140.dll` lacks:
`basic_istream::operator=(basic_istream&&)`. `winetricks vcrun2022` had reported success but left
Wine's `msvcp140.dll`, `msvcp140_2.dll` and `vcruntime140_1.dll` in place.

**Fix.** `sessioncellar-setup` checks for Wine's copies and replaces them from the Microsoft package
winetricks already downloaded. That package also contains ARM64 versions of the same files, so the
script selects by exact name (`_amd64`, `_x86`).

**Checked.** Live then loaded Microsoft's files and ran for 23 minutes of normal use without the error,
ending with a clean exit. Before the fix it failed within minutes.

## Smaller findings

- `/VERYSILENT` finished Ableton's installer in under five minutes. `/SILENT` is reported to take hours
  on Hyprland (ableton-linux #360); it was not tried here.
- Live scans its working directory at startup, so the launcher starts it in its own program folder.
- `PULSE_SINK` and `PULSE_SOURCE` route only Live to a given audio interface.

## Open

- WebView2's GPU process exits repeatedly, then its browser process stops. `--disable-gpu` did not help.
- ASIO. WineASIO has not been tried. With DirectSound at its default buffer, Live reported 279 ms of
  overall latency (8192 samples in, 186 ms of that).

## Moving to a newer Wine

Change `pkgver`, `_archrel` and the first two checksums in `PKGBUILD`. The Arch package and the source
must be the same Wine version; `check()` compares the exported symbols.
