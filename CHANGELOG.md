# Changelog

All notable changes to HandWave Studio will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.2.0] - Initial HandWave Studio release

### Added
- HandWave Studio: a virtual camera controlled by hand gestures and facial expressions
- Python package `handwave` with `handwave`, `handwave-ui` and `handwave-web` commands
- "Aqua Night" visual identity: teal primary, coral accent, deep navy-teal backgrounds (native UI, web UI, desktop window screens, video overlays)
- Logo and icon assets in `assets/` (`logo.svg`, `icon.svg`)
- Multi-gesture support (thumbs up/down, peace sign, pinch, wink)
- Face mesh detection with 468 landmarks and automatic face framing modes
- Virtual camera output for OBS integration
- Dual UI: native desktop (Dear PyGui) and web (NiceGUI), plus a pywebview desktop window
- AirCanvas drawing application and attendance system with facial recognition
- JSON configuration persistence, calibration profiles and a performance benchmark tool
- Windows setup and run instructions in the README

---

## Version Classification

- **Major**: Breaking changes, API modifications
- **Minor**: New features, backward-compatible
- **Patch**: Bug fixes, documentation updates
