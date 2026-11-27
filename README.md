<div align="center">

<img src="assets/logo.svg" alt="HandWave Studio" width="480">

![HandWave Studio](https://img.shields.io/badge/HandWave%20Studio-v0.2.0-14B8A6)
![Python](https://img.shields.io/badge/python-3.10+-0D9488)
![License](https://img.shields.io/badge/license-MIT-FF8A65)

**Wave. Frame. Present.** - a virtual camera controlled by hand gestures & facial expressions.

[Quick Start](#quick-start) · [Features](#features) · [Architecture](#architecture) · [Documentation](#documentation) · [Contributing](#contributing)

</div>

---

## Overview

**HandWave Studio** turns your webcam into a smart virtual camera controlled by hand gestures and facial expressions. Built with MediaPipe and OpenCV, it works with OBS Studio, Zoom, Microsoft Teams, and other video conferencing platforms.

### Key Features

- **Hand Gesture Control**: Thumbs up/down (zoom), peace sign (pause), pinch (smooth zoom)
- **Face Tracking**: Automatic face framing with 468-landmark detection
- **Eye Blink Detection**: Quick actions via single/double blinks
- **Virtual Camera Output**: Direct OBS integration for streaming
- **AirCanvas Mode**: Draw in virtual space using hand gestures
- **Attendance System**: Facial recognition for attendance tracking
- **Dual UI**: Native desktop UI (Dear PyGui) + Web UI (NiceGUI)

---

## Quick Start

### Installation (Windows, PowerShell)

```powershell
git clone https://github.com/olivertannous/handwave-studio.git
cd handwave-studio

python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Run the Application

```powershell
# Desktop app (recommended, pywebview window)
.\.venv\Scripts\python.exe -m handwave

# Interactive launcher menu
.\.venv\Scripts\python.exe main.py

# Native Dear PyGui UI directly
.\.venv\Scripts\python.exe -c "from handwave.ui.native_ui import run_demo; run_demo()"

# Web UI (open http://localhost:8080)
.\.venv\Scripts\python.exe -m handwave.ui.web_ui

# CLI mode
.\.venv\Scripts\python.exe -m handwave --cli
```

On macOS/Linux use `python3 -m venv .venv`, `source .venv/bin/activate` and `python3 main.py`.

### First launch

1. HandWave Studio detects your camera automatically
2. MediaPipe models download on first run (stored in `~/.handwave/`)
3. The control overlay appears
4. Enable the virtual camera for OBS integration

---

## Features

### Gesture Controls

| Gesture | Action | Description |
|---------|--------|-------------|
| Thumbs Up | Zoom In | Increase zoom level |
| Thumbs Down | Zoom Out | Decrease zoom level |
| Peace Sign | Pause/Resume | Toggle gesture detection |
| Wink | Quick Zoom Burst | Temporary zoom in |
| Pinch (2 hands) | Smooth Zoom | Precise continuous zoom |

### Framing Modes

- **Manual**: Full control, no auto-tracking
- **Face Follow**: Smooth automatic face tracking
- **Headshot**: Frame on face/head area
- **Shirt-Up**: Frame from chest up

### Application Suite

1. **AI Camera Mode** - Main virtual camera with gesture control
2. **AirCanvas Mode** - Digital whiteboard controlled by hand gestures
3. **Attendance System** - Facial recognition for attendance tracking
4. **Benchmark Tool** - Performance testing and optimization

---

## Brand & Design

HandWave Studio uses the **Aqua Night** palette:

| Role | Color |
|------|-------|
| Primary (Wave Teal) | `#14B8A6` / light `#2DD4BF` / dark `#0D9488` |
| Accent (Coral) | `#FF8A65` |
| Background | `#060D12` / elevated `#0C161E` |

Logo and icon: [`assets/logo.svg`](./assets/logo.svg), [`assets/icon.svg`](./assets/icon.svg).

---

## Architecture

```
Frontend/UI:      Dear PyGui (native), NiceGUI (web)
Computer Vision:  MediaPipe, OpenCV, NumPy
Virtual Camera:   pyvirtualcam (OBS)
Core Logic:       Python 3.10+
```

### Project Structure

```
handwave-studio/            # repository root
  handwave/                 # Python package
    camera/                 # Camera abstraction & virtual camera
    core/                   # Zoom, pipeline, framing
    vision/                 # MediaPipe wrappers (hands, face mesh, gestures)
    ui/                     # native_ui.py, web_ui.py, theme.py, window.py
    interactions/           # AirCanvas drawing
    apps/                   # air_canvas.py and other apps
    config.py, constants.py
  attendance_system/        # Facial recognition attendance
  assets/                   # Logo and icon
  tests/                    # Test suite
  docs/                     # Documentation
  main.py                   # Application launcher
```

### Pipeline

```
Raw Camera Frame -> MediaPipe (Hands/Face Mesh) -> Gesture Recognition
  -> Framing & Zoom Logic -> Virtual Camera Output (OBS/Zoom/Teams)
```

---

## Documentation

- [Architecture](./docs/ARCHITECTURE.md)
- [Features](./docs/FEATURES.md)
- [Contributing](./CONTRIBUTING.md)

---

## Testing

```powershell
python -m pytest tests/test_core.py tests/test_vision.py
python -m pytest --cov=handwave tests/
python tests/benchmark_performance.py
```

## Development

```powershell
pip install -r requirements-dev.txt
pre-commit install
ruff check handwave/
black handwave/
```

---

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md).

## License

MIT - see [LICENSE](./LICENSE). The license file retains the original copyright notice of the MIT-licensed work this project builds on, alongside the HandWave Studio copyright.

## Acknowledgments

- **MediaPipe** by Google, **OpenCV**, **Dear PyGui**, **NiceGUI**, **pywebview**

---

<div align="center">

HandWave Studio - made with a wave.

[Back to Top](#)

</div>
