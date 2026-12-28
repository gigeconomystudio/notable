# Changelog

What changed for people who use notable. Measurements are in
[docs/NOTES.md](docs/NOTES.md). Version 1.0 is reserved for when everything in Live works.

## Unreleased

Nothing yet.

## [0.2.0] - 2026-12-28

Package 11.23-22.

### Added

- ARM64 support, tested on an M1 MacBook Air
- ARM64: an ASIO driver that connects Live to PipeWire, and `notable-setup --buffer` to change its buffer size
- ARM64: Learn View, after `notable-setup --learn-view`
- `notable-setup --plug-in` runs a plug-in's Windows installer
- A device test that writes a report for the list of tested devices

### Changed

- ARM64: Live stays on the fast processor cores, its sound threads get a higher priority, and it gets its
  own share of the processor while the desktop is busy
- ARM64: the package uses GE-Proton 11-20
- ARM64: large libraries are shared between processes, which saves memory

### Fixed

- ARM64: sound dropouts in large sets
- ARM64: Live's memory grew quickly while it played. It still grows by about 2.6 MB a minute
- ARM64: MIDI devices can be plugged in and unplugged while Live runs
- ARM64: notes no longer keep sounding when MIDI devices change
- ARM64: drop-down lists follow the mouse on Sway, and the keyboard keeps working after a list closes
- ARM64: processor time wasted while waiting for the screen
- ARM64: a memory error in Wine's web downloads

## [0.1.0] - 2026-12-24

First version, for x86_64.

- Installs and starts Live 12, with online authorization through the browser
- A steady main window with a working menu bar
- Sound output and input through a chosen audio interface

[0.2.0]: https://github.com/gigeconomystudio/notable/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/gigeconomystudio/notable/releases/tag/v0.1.0
