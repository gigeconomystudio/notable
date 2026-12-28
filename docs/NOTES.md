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

**Fix.** `notable-setup` checks for Wine's copies and replaces them from the Microsoft package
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

- On x86_64, WebView2's GPU process exits repeatedly, then its browser process stops. `--disable-gpu` did
  not help. ARM64 does not have this problem, see [Learn View](#arm64) there.
- ASIO on x86_64. [PipeASIO](#arm64) is only built and tested on ARM64. With DirectSound at its default buffer, Live reported 279 ms of
  overall latency (8192 samples in, 186 ms of that).

## ARM64

Found on 2026-12-24 on a MacBook Air (M1, 16K pages) with GE-Proton11-19-aarch64, started through
`userpages 4k`.

**The installer refused to run** ("This program does not support the version of Windows your computer
is running"). Live's installer (Inno Setup 6.4.0) asks `GetMachineTypeAttributes`, which this Proton
lacks, so it saw only x86 and ARM64. `arm64/machine-type-attributes.patch` adds it, together with
`IsWow64GuestMachineSupported`. The installer's log then lists `x86 x64 Arm64`, and it finished in
about 80 seconds. It also logs that it could not set permissions on Live's folder ("Helper: Response
message has wrong size"); no effect was seen.

**The window resizes without end** here too. Size of the drawing area, sampled for 3 seconds, twice
each, in the same Proton:

| `win32u.so` | Size changes |
|---|---|
| GE-Proton's own | 1181 and 1193 |
| With `menu-bar-height.patch` | 0 and 0 |

**C++ runtime.** Every copy in a new Proton folder is Wine's. Ableton's installer replaces the ones in
`system32`, but not in `syswow64`. In Microsoft's x64 package, the files marked `_arm64` are ARM64X
hybrids: x64 programs load them, without emulation. `notable-setup` uses those on ARM64. A new Proton
version puts Wine's copies back, so the launcher compares versions and repairs them first.

**Sound.** Live opens DirectSound at 44.1 kHz and reports the same 279 ms as on x86_64. A 12-second recording
of the "Quick Start Beat" template had no gaps.

**ASIO** (2026-12-26, package 11.23-13). [PipeASIO](https://github.com/M0n7y5/pipeasio) 1.10.1, built with the tools of
the same Wine as an ARM64X library: Live runs as an x64 program and only loads that form. The launcher registers it
in the Wine folder when the package has a new version. Results at 44.1 kHz with a silent virtual output:

- Overall latency shown by Live: 46.4 ms at 1024 samples, 23.2 ms at 512, 2.9 ms at 64. DirectSound: 279 ms at its default.
- Live's test tone in an empty set, 10 seconds each: no glitches at 1024, 512 and 256, 1 at 128, 2 at 64.
  DirectSound had 119 at 256.
- Demo song, 149 seconds, gaps in the recorded sound: 33 of 12 ms at 512, 398 of 6 ms at 256. At 1024, 19 plays in
  one 48-minute session: 10 without a gap, 5 with one or two of 23 ms, 4 with a dropout of 46 to 70 ms. A gap is
  one buffer that Live finished too late. DirectSound at 512, last play of a 48-minute session: 25 of up to 5 ms and
  one of 475 ms.
- Priority of Live's sound threads, same song (package 11.23-14 raises it). Live asks Windows for a high priority,
  but Wine may not grant it under the usual Linux limits. `arm64/sound-priority` asks RealtimeKit instead, while
  Live runs. Gaps per play at 512: 32 and 33 with normal priority, 19 to 22 with nice -11, 49 and 50 with real-time
  priority. The first play after a start has more,
  34 in the finished package. At 1024: 7 gaps in 8 plays with normal priority, 6 in 10 with nice -11, too few to be sure.
- Share of the processor (since 11.23-19). A priority counts only inside a control group. Omarchy gives the desktop's
  group a weight of 500 and all apps together 100, so a busy desktop came before Live's sound threads, nice -11 or
  not. The launcher now starts Live in `notable.slice` with a weight of 1000. Measured at 1024 samples with 16 busy
  programs for 1.5 s every 10 s, in a group with a weight of 500, 100 s each:

  | Weight of Live's group | Cuts | Gaps | Sound lost |
  |---|---|---|---|
  | 100 | 76, 69 | 214, 227 | 8.0, 8.1 s |
  | 1000 | 1, 0 | 92, 113 | 2.2, 2.6 s |
  | 3000 | 1 | 85 | 2.0 s |
  | 10000 | 0, 0 | 76, 77 | 1.8, 1.8 s |

  Without the load, six plays each: 15 single gaps with the group, 16 without.
  With the finished launcher and the same load: 0 cuts and 1.3 s lost, without the group 66 cuts and 7.8 s.
  Moving Live's other threads to the slow cores gave 815 gaps in one play. The computer was in performance mode.
- When Proton updates an existing Wine folder it copies `pipeasio64.dll` into system32 but does not register it. Up to
  11.23-14 the launcher only compared the file, so ASIO was missing in Live after an update from a version without it.
  It now checks the registry too.
- `asio-recovery.patch` fixes a missed wake-up in PipeASIO. Without it, one late buffer could silence Live for up to
  2 seconds: 14 long dropouts in the first 62 seconds of the song at 512 samples, none with the patch.
- From a simulated MIDI key to sound, 8 notes each, demo song open but stopped, median: DirectSound (512) 47 ms, ASIO
  1024 24 ms, 512 19 ms, 256 13 ms, 128 12 ms.
- Recording at 512 and 1024 samples: 27 and 25 seconds of a 440 Hz tone, 24 bit, exact level, no irregular places.
- Live follows a new buffer size in about a second.
- The same with 11.23-20, Sounds selected in Live's browser. Gaps per play: 1024 samples 0, 1, 1 in
  three plays right after a start, and 14, 0, 0, 1 in a row (other programs ran during the 14); 512 samples 57 (first),
  24; 2048 samples 0, 0. With Splice selected 2048 had 0, 0, 0 and one of 46 ms. From key to sound, medians of 8 notes: 2048 samples 42 and 34 ms (14 to 57), 1024 22 and 23 ms, 512 19 and 17 ms.
- Up to 11.23-20 Live needed 23 to 37% of a core more while the song played, with Splice selected in its browser or with
  WebView2 installed. See "Waiting for the screen" below. Calculating a buffer of 1024 samples, 45 to 75 s into the song,
  took 16.8 ms on average with Splice instead of 16.1. The six plays each with and without the group above, the 166 plays
  with 11.23-19 below and the long run with 11.23-20 all had Splice open, so they have more gaps than usual.
- With 8 inputs and outputs in the driver's settings, Live offers all of them. No audio interface was used for this.

**Processor load** on all cores, measured on 2026-12-25 with package 11.23-3 and a silent virtual output, at 44.1 kHz and
the default buffer:

| Set | Live's processor meter | Recording |
|---|---|---|
| "Quick Start Beat", 4 tracks | 25 to 27% | 70 s, no dropouts |
| "Patience" demo song, 15 tracks | 69 to 104% | one 0.48 s dropout in 48 s; a second pass of 61 s did not repeat it |

**Fast cores.** The launcher keeps Live on the fast cores of an ARM64 processor if there are at least
four. The same demo song from the start, meter read at 23 points in 52 seconds, two runs each:

| Cores | Average | Highest |
|---|---|---|
| All 8 | 87% and 88% | 103% and 103% |
| The 4 fast ones | 69% and 69% | 90% and 88% |

**Dropouts.** Over the whole demo song (153 s) on the fast cores with a 512-sample output buffer, two passes
had 3 cuts each, 110 to 530 ms long. Raising Live's sound threads to nice -11 through RealtimeKit left
3 and 2, so priority is not the cause.

The cause is in FEX, the emulator. It keeps all translated code in one buffer of 16 to 128 MB, and throws
every translation away whenever that buffer grows or fills up. Sound stops until the code it needs has
been translated again. The buffer fills because the JavaScript engine in Max for Live (`mozjs185-1.0.dll`)
keeps rewriting its own code: about 47,000 write faults and 182,000 new translations in one play.
`arm64/fex-code-buffer.patch` starts with a 512 MB buffer, and stops write-protecting pages that are
rewritten often: their code checks itself as it runs, and only a changed block is translated again. That
leaves about 800 faults. The patch also fixes a freeze in FEX when such a check finds changed code.

The builds took turns, with a fresh start of Live for each play of the demo song (149 s, 512 samples):

| FEX | Plays | Dropouts per play |
|---|---|---|
| GE-Proton's | 7 | 3 or 4, near 37, 90 and 117 s each time |
| 512 MB buffer only | 7 | 0 to 4, usually one when the buffer is full at 129 s |
| Whole patch | 7 | none in six plays, 2 in one (70 and 140 ms) |

In that one play all of Live's sound threads were waiting for a processor core much longer than usual, so
something else on the computer was probably busy. That can still interrupt a set this heavy.

Short runs of the finished packages had no dropouts: 4 plays on GE-Proton 11-19 (11.23-6), 6 on GE-Proton
11-20 (11.23-7). Then 11.23-7 played the song 138 times in a row, almost six hours, without restarting Live:
129 plays had no dropout, 9 had 10 in total (40 to 520 ms). Two came right after the start, the others all
near 58, 120 or 127 s in the song. None was within a minute of one of the 31 times the buffer was replaced.

**Memory.** In that run Live grew by about 140 MB an hour, not counting the buffers. FEX never frees the
table of links between blocks (about 25 MB) that belongs to each buffer. Since 11.23-8 the patch frees it:
50 plays with 23 replacements stayed level. Old buffers can still stay in memory, as a thread only moves on
to the new one when it next translates something. After six hours two old ones of 512 MB were left. A 256 MB
buffer did not help: three old ones were left after an hour and a half, and 2 of the 7 dropouts in 50 plays
came within 4 s of a replacement.

**Using translations again** (since 11.23-20). With 11.23-19 the 512 MB buffer still filled up every 11 to 12 minutes,
as Max for Live's JavaScript engine changes its code all the time and every changed block was translated again. In 166
plays in one session (seven hours) the only cut, 46 ms, came when the buffer was replaced, and one full old buffer
stayed in memory. The engine often goes back to code that it had before. The patch now keeps up to 16 translations of
each block that checks itself, and uses the one that belongs to the current code. The buffer then grew by 4 MB a minute
instead of 45, and Live used 3.0 GB at most instead of 4.0: 27 plays without a cut in the longest run. A later run played
the song 57 times in almost two and a half hours without a cut. The buffer was replaced once, after an hour and a half, and
Live then used 3.2 GB.

**Smaller translations** (since 11.23-22). Almost seven hours with 11.23-21, 160 plays without a cut, showed that memory
does not level off: the buffer was replaced three times, and all three old ones stayed, as a few threads that rarely
translate anything still used 1 to 3 MB of each. Moving those threads on would mean translating the sound code again,
with a risk of a cut, so the buffer now fills more slowly instead. The engine mostly rewrites stubs of 6 to 25 bytes,
almost always with new contents. FEX checked every single instruction in them for changes and had a full exit for each,
about 900 bytes for a 25-byte stub. A thread can't change its code without writing to memory, so the patch checks all
instructions up to and including the next one that may write at once, and the exits share the part that saves the
registers. Such a block also ends at the end of its page, because only translations of code on a single page are kept.
The same stub now takes about 330 bytes. The processor load is the same.

There was a second cause, which came in bursts. A program can invalidate the same code over and over without changing it,
in one case about 9000 blocks a minute. FEX then loaded each block from its disk cache again, and every time put another
copy into the buffer, up to 16 MB a minute. The patch now remembers where it put such a block and uses that copy again.
In a test with counters the buffer then grew by 1.4 MB a minute during such a burst.

With the finished package the buffer grew by about 2.6 MB a minute over 1 h 45 min of playing, instead of about 4.
So the growth is slower, but it hasn't stopped.

The patch also changes the version of FEX's cache on disk, as blocks from before don't work with the shared exit. Live
therefore translates everything again when it first starts after the update.

Two more test programs, one that overwrites its own next instructions and one with code across page boundaries, give the
same results before and after the change. They found an older fault that remains: after `xchg` or `lock xadd` writes to
code on a page that is still write-protected, the old code can run once more.

**Running old code.** A Windows test program that keeps changing its own code found two faults in FEX, and one in our
patch. When two threads translated code on the same page at once, one could go on before the page was write-protected,
change its code unnoticed, and run the old translation from then on. And the checksum of a block that checks itself was
taken after its code was read, so a change in between was never noticed. Since 11.23-20 the page is protected first,
one thread at a time, and a translation is not kept if its code changed meanwhile. Before, most runs of the program had
wrong results, up to several hundred thousand; after it none of 24 runs had, with about 5 billion calls.

**Waiting for the screen** (since 11.23-21). With a web panel in use, one of Live's threads waits for each refresh of the
screen while the song plays. DXVK sleeps for most of that time, but checks the clock in a loop for the last 2 ms plus a
sixth of the wait, about 5 of 16.7 ms, because sleeping is not accurate on Windows. It leaves the loop out if Windows has
no `NtQueryTimerResolution`, which was so in older Wine versions. The package alters that name in the ARM64 DXVK files, so
DXVK does not find the function and only sleeps. In the first 62 seconds of the demo song, with WebView2 installed, two
plays each, alternating:

| | That thread | Live in all | Gaps at 1024 samples |
|---|---|---|---|
| 11.23-20 | 22 s | 137, 138 s | 15, 7 |
| With the change | under 1 s | 115, 115 s | 4, 3 |

The finished package then played the song 67 times in one session of 2 hours 50 minutes, at 1024 samples without a web
panel: no dropout and 27 single gaps of 23 ms. 54 plays had none, 9 had one, and two plays had 6 and 7. The 6 came in the
second in which the desktop's bar reloaded its plugins; the cause of the 7 is not known. FEX replaced its buffer once,
after an hour and 20 minutes, without a gap. Live used 3.4 GB at most.

With WebView2 installed and Splice open it played the song 21 times in 53 minutes: no dropout, 58 single gaps of 23 ms,
2.8 per play instead of about 13 with 11.23-20. A web panel still costs a little, so 1024 samples is cleanest without one.

**Learn View.** Its browser (WebView2 159, the ARM64 build) runs in a process of its own. Three faults in
Wine, all fixed since 11.23-9:

- The picture was 23 pixels too high, so clicks missed. Only the process that owns Live's window knew the
  height of the menu bar (`arm64/other-process-window.patch`).
- Still pictures appeared one step late: the picture was copied before the new one had arrived. Same patch.
- One lesson closed the page every time. Bold text uses an Ableton web font with an empty style name, and
  `dwrite.dll` crashed on it (`arm64/web-font-names.patch`).

With the fixes all 22 lessons opened and played. Ableton puts Microsoft's installer for the browser in Live's
`Redist` folder; `notable-setup --learn-view` runs it, which took one minute. The open panel uses about
8% of one core, a video 23%.

**Memory of the browser panels.** Learn View and Splice each start a browser with several processes, and Wine
gave every one its own copy of a 335 MB library. With both panels open at the start, Live took over 7 GB. Since
11.23-11 the processes share one copy, kept in `pfx/aligned` (about 580 MB for Live and the browser;
`arm64/shared-libraries.patch`). Memory still available on a computer with 16 GB, about 8.6 GB before the start:

| Package | Available with both panels open |
|---|---|
| Without the patch | under 1.6 GB and falling, stopped after 12 s |
| With it | 4.6 GB, steady |

With the patch, Live started and closed normally 15 times out of 15. The demo song played 10 times: 8 without a
dropout, 2 with one (160 and 50 ms), at places where they also happened before.

**Smaller buffers.** Live's own test tone, 11 seconds per size, on a silent virtual output:

| Output buffer | Glitches |
|---|---|
| 4096 (default), 1024, 512 | 0 |
| 256 | 119 |

Live reports 46 ms overall with input and output at 1024 samples, and 35 ms with the output at 512. Not
yet checked on a real audio interface.

**MIDI and recording**, tested with a simulated ALSA keyboard and a silent virtual sound output:

- From a key to the sound of one of Live's instruments: 52 to 59 ms, median 55 ms, with the output at 512
  samples. All 12 notes sounded.
- From the keyboard through a MIDI track to another device: 7 to 11 ms. All 13 notes and both controls arrived.
- A 36-second recording of a 440 Hz tone had the exact level and no gaps or clicks.
- Eight notes recorded into a clip and played back.
- A knob (CC 74) mapped to a track's volume moved the fader over its whole range.
- Live's MackieControl script with a simulated controller: mute, track select, fader, play and stop work, and track
  names, fader positions and button lights come back.
- Simulated APC mini and Launchpad X with Live's own scripts: Live asks what they are, sets their lights, and the
  faders move the volume. On the Launchpad X the switch to mixer mode works too. The APC40 MkII cannot be tested
  this way: Live checks that it is a genuine device before it accepts its buttons.
- Wine looks for MIDI devices only once, so a controller plugged in later did not exist for Live, and one that was
  unplugged stayed dead until Live was restarted. With `arm64/midi-hotplug.patch` Wine watches ALSA for new ports and
  sends Windows' message about a new audio device, for which Live looks at the MIDI devices again. A new device
  appears in Live's settings after about a second. One that comes back is connected by name, also when it gets
  another address, and Live sets its lights and displays again. Tested with a simulated controller, and an Arturia
  KeyStep that was plugged in while Live ran was listed. A device that is unplugged stays in Live's list.
- For a new device Live closes and opens all its MIDI inputs. Package 11.23-17 had two faults there: a note that was
  held at that moment sounded forever, because Live does not take its end any more, and Live could crash when a note
  arrived just after an input was closed (once in 45 times with 400 notes a second). Since 11.23-18 Wine ends the
  held notes, with the same note once more at the lowest velocity a second later, and sends nothing from a closed
  input: 150 times without a crash.

**Plug-ins.** Surge XT 1.3.4 (VST3, x64) runs in Live. Its installer stopped at first, because it accepts
only x64 computers. `notable-setup --plug-in` sets `NOTABLE_REPORT_X64` for the installer, and
`arm64/installer-machine.patch` makes Wine's `IsWow64Process2` then answer x64. It finished in 22 seconds.
The effect in JackTrip 3.0.1 loads as well; it came as an `.msi` file.

With Splice showing, Live ignored the first click after its welcome window closed. The next one worked.

**Dropping a file** from another program into Live's arrangement made a new track with the clip.

On the first start after "Authorize later", or after signing in, Live sets up its library for about three
minutes. It ignores clicks until that is done.

**Keyboard after a drop-down list.** After choosing an entry with the mouse, for example in the settings, no window
had the keyboard: the desktop gave it to the list, and nobody gave it back. `arm64/list-keyboard.patch` does that.
Tested on Hyprland and Sway with arrows, Enter, Escape and the space bar.

**Drop-down lists on Sway** ignored the mouse: Sway told Wine that they were in the middle of the screen. Since
11.23-12 they place themselves (`arm64/lists-on-sway.patch`, used only when `SWAYSOCK` is set). Two lists then
opened in the right place, followed the mouse, and closed; a choice was taken.

**File drops were refused** when the button was released right after the pointer entered the window.
Dropping a file from an X11 test program on a Windows test program, on a separate desktop, twice each:

| Package | Drops accepted |
|---|---|
| Without `arm64/file-drop.patch` | 1 of 4 and 1 of 4 |
| With it | 4 of 4 and 4 of 4 |

The x86_64 package does not have this fix.

**Web downloads could corrupt memory.** When a program closes a background download while a read is still
running, this Wine writes the result into memory the program may have freed already, which can crash it at
random later. `arm64/wininet-async-read.patch` drops the result instead. No crash of Live was traced to
this; Live loads the fixed library, starts and plays with it.

**Building.** GE's ARM64 libraries are ARM64X hybrids as well, so `arm64/build-libs` needs llvm-mingw.
It applies GE's own Wine patches first, because the libraries have to match GE's wineserver, and
then checks that the exports differ from GE's only by the two new functions. GE uses a patched LLVM; the
standard one also works after `arm64/arm64ec-clang.patch`.

## Moving to a newer Wine

Change `pkgver`, `_archrel` and the first two checksums in `PKGBUILD`. The Arch package and the source
must be the same Wine version; `check()` compares the exported symbols.

For ARM64, change `_ge` and the `sha256sums_aarch64`. Take `_gewine` and `_gestaging` from the `wine` and
`wine-staging` submodules of that GE-Proton tag. `arm64/build-libs` stops if a patch no longer applies.
