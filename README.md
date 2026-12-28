# notable: Ableton Live 12 on Linux, for Omarchy

Runs your own copy of the Windows version of Ableton Live 12 on Omarchy (Arch Linux + Hyprland), using a small
set of fixes to Wine.

The name is an anagram of Ableton. It has nothing to do with the note-taking app also called Notable.

- **Computers:** x86_64 PCs, and ARM64 ones such as Apple M1 Macs running Linux
- **Desktop:** Hyprland on Wayland, where Live runs through XWayland
- **Sound:** PipeWire, with a low-latency ASIO driver on ARM64
- **Other Arch Linux setups:** the package is an ordinary `PKGBUILD`, but only Omarchy has been tested

![Ableton Live 12 on Linux: the Arrangement View in a window on the Omarchy desktop, playing a song](docs/images/live-arrangement.webp)

![Live's Session View in the same window, playing](docs/images/live-session.webp)

*Live 12 Intro playing its included demo song, on an M1 MacBook Air. This copy isn't authorized, which is
why the orange bar says saving is off.*

It is a package with three parts: Wine with the fixes that Live needs, a setup command that installs
Live from the zip you download from Ableton, and a launcher for the app menu.

> **Early days.** This has been tested on two computers, one of each kind. Reports from other machines are very welcome.

**You need a Live license and the Windows download from your account on ableton.com.** Nothing from
Ableton is included here, and nothing here works around authorization.

## Install

```bash
git clone https://github.com/gigeconomystudio/notable
cd notable
./install.sh ~/Downloads/ableton_live_intro_12.4.17_64.zip
```

Use the name of your own zip, or leave it out to use the newest one in `~/Downloads`. You need about
20 GB free. Building the package takes a few minutes and asks for your password to install it;
Ableton's installer then runs for up to five minutes without showing a window. On ARM64 the package
is larger: it downloads about 1 GB and takes about 2 GB on disk.

Open **Notable** from the app menu (searching for "ableton" finds it too), click **Authorize
with ableton.com**, sign in, and allow your browser to open the link.

## What works

Tested with Live 12 Intro 12.4.17 on Omarchy, Hyprland, an RTX 3090 and a PreSonus AudioBox USB 96:

- Installing, starting, and online authorization through the browser
- A steady main window with a working menu bar
- Sound output through a chosen audio interface. Live opens the input too, but recording has not been tested on x86_64

On ARM64, tested with the same Live version on a MacBook Air (M1, 16K memory pages): installing,
starting, online authorization, a steady main window, and playing one of Live's templates through a
USB audio interface without dropouts. With simulated devices these work there too:

- Playing and recording a MIDI keyboard, sending MIDI to another device, and mapping a knob to a control
- A simulated Mackie Control as control surface: buttons, faders, lights and display text, also after unplugging
  it and plugging it back in
- Recording audio
- A third-party plug-in (the synthesizer Surge XT, VST3): its installer, window, presets and sound

## Plug-ins

Run a plug-in's Windows installer (`.exe` or `.msi`) with `notable-setup --plug-in INSTALLER`. If the
installer opens a program at the end, close it. Then turn on **Settings > Plug-Ins > Use VST3 Plug-In System
Folders** in Live. Only Surge XT and JackTrip have been tested so far, on ARM64. Plug-ins with their own copy
protection may refuse to run. An empty white window can stay behind the installer until it finishes.

## Known gaps

- **ARM64 runs Live through x86 emulation**, so expect it to handle fewer tracks and effects than
  the Mac version on the same computer. On the M1 MacBook Air, Live's 15-track demo song brings the
  processor meter to about 90%. It mostly plays without dropouts, but a short one can still happen when
  other programs are busy. A 4-track template stays around 26% and played cleanly.
- **Cannot be installed next to the Notable note-taking app** (`notable-bin`), which uses the same
  command name.
- **Learn View** needs one more command on ARM64: `notable-setup --learn-view` adds Microsoft's WebView2
  browser (about 1.2 GB on disk). Each of the panels Learn View and Splice then needs memory while it is open;
  with 8 GB, keep them closed. On x86_64 the panel can stay blank, because that browser's GPU process crashes.
  The Splice panel uses the same browser. It opens on ARM64; signing in has not been tested.
- **No ASIO driver on x86_64 yet.** Live uses DirectSound there, and reported 279 ms of latency at the default
  buffer size. Smaller buffers in Live's audio settings help. ARM64 has [an ASIO driver](#low-latency-sound-arm64).
- **Few devices tested:** see [the list](docs/DEVICES.md), and [test yours](CONTRIBUTING.md#testing-a-device)
  with one command.
- **MIDI devices on x86_64:** connect them before you start Live; Live does not notice them later. On ARM64 you can
  plug them in at any time.
- **Sway on x86_64:** Live's drop-down lists, such as "MIDI To", may ignore the mouse there. On ARM64 this is
  fixed.
- **Not tested yet:** real control surfaces, most plug-ins, Max for Live, Push, other Live editions, AMD and
  Intel graphics, other desktops.

Need Push, Max for Live or low-latency audio on x86_64 today? Look at
[ableton-linux](https://github.com/shibco/ableton-linux), a larger project with a heavily patched
Wine. This one stays small: an existing Wine build plus a few small fixes.

## Low-latency sound (ARM64)

The package includes [PipeASIO](https://github.com/M0n7y5/pipeasio), an ASIO driver that connects Live directly
to PipeWire. To use it, choose Settings > Audio > Driver Type > ASIO, then Audio Device > PipeASIO Driver.

Measured on a MacBook Air (M1) with Live's demo song open:

| Driver | Buffer | From key to sound | Playing the demo song (2.5 minutes) |
|---|---|---|---|
| DirectSound | 512 | 47 ms | Short clicks, sometimes a longer dropout |
| ASIO | 2048 | about 35 ms | 5 of 6 plays clean, one dropout of 46 ms in the other |
| ASIO | 1024 (default) | 24 ms | 54 of 67 plays clean, most others with one click of 23 ms |
| ASIO | 512 | 19 ms | 20 to 60 clicks of 12 ms, most in the first play after a start |
| ASIO | 256 | 13 ms | About 400 clicks of 6 ms |

Smaller sets can use smaller buffers: Live's test tone alone was clean down to 256 samples, with single glitches at
128 and 64. If you hear clicks, use a larger buffer; 2048 suits playing back and mixing heavy sets.
Live has no control for this, so change it in a terminal, also while Live runs:

```bash
notable-setup --buffer 512
```

Live follows after about a second.

The driver uses your default PipeWire output and input, or the device in `NOTABLE_AUDIO_DEVICE` below, with two
channels each way. For more, add `inputs = 8` or `outputs = 8` to `~/.config/pipeasio/config.ini`, restart Live,
and turn them on with Input Config and Output Config.

## Settings

Optional. Create `~/.config/notable/config`:

```bash
# Send Live's default sound to this interface. Any part of its name works;
# `pactl list short sinks` shows the names. The rest of the desktop is unaffected.
NOTABLE_AUDIO_DEVICE="AudioBox"

# Where Live is installed
NOTABLE_PREFIX="$HOME/.local/share/notable"

# ARM64 only: "no" lets Live use the slow processor cores too, which made it stutter in our tests
NOTABLE_FAST_CORES=yes

# ARM64 only: "no" leaves Live's sound threads at normal priority, which gave more clicks in our tests
NOTABLE_SOUND_PRIORITY=yes

# ARM64 only: "no" gives Live only the desktop's usual share of the processor for apps. The sound then breaks up
# more while the desktop is busy
NOTABLE_OWN_GROUP=yes
```

## If something goes wrong

| Problem | Try |
|---|---|
| "A serious program error has occurred" | Close Live, run `notable-setup --repair`, start again |
| Setup stopped | Read `~/.local/state/notable/setup.log` |
| The browser signs in but Live stays locked | Keep Live open and try again with Chrome or Chromium |
| Anything else | Start `WINEDEBUG= notable` in a terminal and open an issue with the last lines |

Check logs for personal details before posting them. Never post an `ableton://` link: it
contains your authorization.

## Remove

```bash
sudo pacman -R notable
```

This keeps Live, its settings and its authorization in `~/.local/share/notable`. Delete that
folder to remove them too. Sets saved elsewhere, such as in `~/Music`, are not touched.

## How it works

Live expects the menu bar to be 4 px taller than Wine draws it. Each layout pass therefore makes the
window 4 px taller and starts another pass, without end
([Wine bug 57955](https://bugs.winehq.org/show_bug.cgi?id=57955)). The package takes Arch's Wine
11.23, rebuilds one library with that height corrected, and installs the result in
`/opt/notable`. Your system Wine is not changed.

On ARM64 the package takes [GE-Proton](https://github.com/GloriousEggroll/proton-ge-custom) 11-20
instead, which includes the x86 emulator. It gets the same menu bar fix, two Windows functions that
Ableton's installer uses to ask whether x64 programs can run, a fix for dropping files from other
programs, which Wine often refused, and a change to the emulator that stops sound dropouts in large
sets. Apple computers use 16K memory pages where x86 programs expect 4K, so there the launcher also
needs Omarchy's `userpages` command (package `aurora-userpages`).

Measurements and the other fixes are in [docs/NOTES.md](docs/NOTES.md). What changed in each version is in the
[changelog](CHANGELOG.md).

## Contributing

Yes please, especially test reports. See [CONTRIBUTING.md](CONTRIBUTING.md).

By Gig Economy/Eric Michaud: [gigeconomy.art](https://gigeconomy.art), [X](https://x.com/gigeconomyart),
[Instagram](https://www.instagram.com/gigeconomystudio/) and [SoundCloud](https://soundcloud.com/gigeconomy).

## License and trademarks

[LGPL-2.1-or-later](LICENSE), the same license as Wine. You may use, change and share this,
commercially too; if you distribute a modified version, share its source under the same license.
[NOTICE](NOTICE) lists third-party work.

Ableton, Live and Push are trademarks of Ableton AG. This is an independent project. It is not
made, endorsed or supported by Ableton, so please do not send them support questions about it.
