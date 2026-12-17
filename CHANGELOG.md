# Changelog

All notable changes to **BlueFalcon Windows NetAdapter** will be documented in this file.

> **Note:** Detailed changelog tracking begins from v9.3. Previous history tracked via release filenames.

## [v9.7] - 2026-12-17
### Added
- Added **Part of BlueFalcon Windows Suite** README badge linking to `bluefalcon-windows-suite`.
### Changed
- Updated `.agents/AGENTS.md` to reference the new `d:\Dev\Github\BlueFalcon\00- Project Rules\AGENTS.md` path.
- Bumped version to `v9.7` across source files, `build.bat`, PyInstaller `.spec`, and README badge.

## [v9.6] - 2026-12-15
### Changed
- Renamed project from **BlueFalcon Network Adapter** to **BlueFalcon Windows NetAdapter** (`bluefalcon-windows-netadapter`) to standardize the BlueFalcon Windows suite naming.
- Updated window titles, About dialog repository link, README badge, build script, and PyInstaller `.spec` file.

## [v9.5] - 2026-08-23
### Fixed
- Fixed missing window icons on the Preferences Hub and Mini window popups.
- Standardized UI text to consistently say 'Network Adapter' instead of just 'Adapter'.
- Fixed outdated version string in the Preferences About tab.

## [v9.4] - 2026-08-23
### Changed
- Standardized project name, README, and common files structure.

## [v9.3] - 2026-08-16
### Notes
- Changelog file created retroactively. Current stable release.
- Windows network adapter management utility.
- MVC pattern: main.py (UAC + entry), core.py (PowerShell/JSON), gui.py (CustomTkinter).

## [v9.2] - (Historical)
### Notes
- Previous stable release. Tracked via release filename only.
