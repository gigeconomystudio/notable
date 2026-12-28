# Changelog

What changed for people who use notable. Numbers in brackets are pull requests. Measurements are in
[docs/NOTES.md](docs/NOTES.md). Version 1.0 is reserved for when everything in Live works.

## Unreleased

Nothing yet.

## [0.2.0] - 2026-12-28

Package 11.23-22.

### Added

- ARM64 support, tested on an M1 MacBook Air ([#1])
- ARM64: an ASIO driver that connects Live to PipeWire, and `notable-setup --buffer` to change its buffer size ([#15])
- ARM64: Learn View, after `notable-setup --learn-view` ([#10])
- `notable-setup --plug-in` runs a plug-in's Windows installer ([#11])
- A device test that writes a report for the list of tested devices ([#2])

### Changed

- ARM64: Live stays on the fast processor cores ([#3]), its sound threads get a higher priority ([#18]), and it gets its
  own share of the processor while the desktop is busy ([#24])
- ARM64: the package uses GE-Proton 11-20 ([#8])
- ARM64: large libraries are shared between processes, which saves memory ([#12])

### Fixed

- ARM64: sound dropouts in large sets ([#7])
- ARM64: Live's memory grew quickly while it played. It still grows by about 2.6 MB a minute ([#9], [#25], [#31])
- ARM64: MIDI devices can be plugged in and unplugged while Live runs ([#20], [#21])
- ARM64: notes no longer keep sounding when MIDI devices change ([#23])
- ARM64: drop-down lists follow the mouse on Sway ([#14]), and the keyboard keeps working after a list closes ([#23])
- ARM64: processor time wasted while waiting for the screen ([#29])
- ARM64: a memory error in Wine's web downloads ([#5])

## [0.1.0] - 2026-12-24

First version, for x86_64.

- Installs and starts Live 12, with online authorization through the browser
- A steady main window with a working menu bar
- Sound output and input through a chosen audio interface

[0.2.0]: https://github.com/gigeconomystudio/notable/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/gigeconomystudio/notable/releases/tag/v0.1.0
[#1]: https://github.com/gigeconomystudio/notable/pull/1
[#2]: https://github.com/gigeconomystudio/notable/pull/2
[#3]: https://github.com/gigeconomystudio/notable/pull/3
[#5]: https://github.com/gigeconomystudio/notable/pull/5
[#7]: https://github.com/gigeconomystudio/notable/pull/7
[#8]: https://github.com/gigeconomystudio/notable/pull/8
[#9]: https://github.com/gigeconomystudio/notable/pull/9
[#10]: https://github.com/gigeconomystudio/notable/pull/10
[#11]: https://github.com/gigeconomystudio/notable/pull/11
[#12]: https://github.com/gigeconomystudio/notable/pull/12
[#14]: https://github.com/gigeconomystudio/notable/pull/14
[#15]: https://github.com/gigeconomystudio/notable/pull/15
[#18]: https://github.com/gigeconomystudio/notable/pull/18
[#20]: https://github.com/gigeconomystudio/notable/pull/20
[#21]: https://github.com/gigeconomystudio/notable/pull/21
[#23]: https://github.com/gigeconomystudio/notable/pull/23
[#24]: https://github.com/gigeconomystudio/notable/pull/24
[#25]: https://github.com/gigeconomystudio/notable/pull/25
[#29]: https://github.com/gigeconomystudio/notable/pull/29
[#31]: https://github.com/gigeconomystudio/notable/pull/31
