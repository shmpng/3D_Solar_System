# ☀ Solar System Simulator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)
![PyOpenGL](https://img.shields.io/badge/PyOpenGL-3.1%2B-orange?style=flat-square)
![Pygame](https://img.shields.io/badge/Pygame-2.5%2B-green?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

A real-time **3D Solar System Simulator** built with Python, PyOpenGL, and Pygame.  
Explore all 8 planets with physically-inspired orbits, moons, ring systems, axial tilt, and full rotation control — all running at 60 FPS.

---

## 🌌 Features

| Feature | Description |
|---|---|
| 🪐 **8 Planets** | Mercury through Neptune with accurate colors, sizes & tilt |
| 🌙 **Moon Orbits** | All major moons orbit with correct relative periods |
| 💫 **Ring Systems** | Translucent rings for Saturn & Uranus |
| 🔄 **Rotation Control** | Toggle CW/CCW orbit & spin per planet individually |
| ⚡ **Speed Control** | Real-time speed adjustment from 0× to 20× |
| 🌟 **3000+ Stars** | Color-temperature-accurate background skybox |
| 🎥 **Free Camera** | Orbit, zoom & tilt freely with mouse |
| 🖥 **Web Dashboard** | Companion HTML/CSS/JS site with planet info |

---

## 📁 Project Structure

```
solar_system_simulator/
│
├── backend/                  # Python simulation
│   ├── main.py               # Entry point — run this
│   ├── config.py             # All tunable constants
│   ├── planets.py            # Planet data (orbits, colors, moons)
│   ├── renderer.py           # OpenGL drawing helpers
│   └── hud.py                # Pygame 2D HUD & buttons
│
├── frontend/                 # Web dashboard
│   ├── index.html            # Main page
│   ├── css/
│   │   └── style.css         # Full stylesheet
│   └── js/
│       ├── planets-data.js   # Planet data for the web
│       └── app.js            # Starfield, orrery, cards, modal
│
├── docs/                     # Documentation & assets
├── requirements.txt          # Python dependencies
├── CHANGELOG.md              # Version history
└── LICENSE                   # MIT
```

---

## 🚀 Quick Start

### 1 — Clone the repo
```bash
git clone https://github.com/shmpng/solar_system_simulator.git
cd solar_system_simulator
```

### 2 — Install dependencies
```bash
pip install -r requirements.txt
```

### 3 — Run the simulator
```bash
cd backend
python main.py
```

### 4 — Open the web dashboard
Just open `frontend/index.html` in any browser — no server needed.

---

## 🎮 Controls

| Input | Action |
|---|---|
| `Mouse Drag` | Rotate camera |
| `Scroll Wheel` | Zoom in / out |
| `← →` | Decrease / increase speed |
| `P` | Pause / Resume |
| `O` | Toggle orbit rings |
| `L` | Toggle planet labels |
| `R` | Reset camera |
| `Click planet` | Show info panel |
| `ESC` | Quit |

### Rotation Direction Panel (top-right HUD)
Each planet has two toggle buttons:
- **ORBIT** — direction the planet travels around the Sun (↺ CCW / ↻ CW)
- **SPIN**  — direction the planet rotates on its own axis (↺ CCW / ↻ CW)

Use **↻ ALL CW** or **↺ ALL CCW** to flip all planets at once.

---

## 🛠 Tech Stack

- **Python 3.8+**
- **Pygame 2.5+** — window management, events, 2D HUD overlay
- **PyOpenGL / GLU** — 3D rendering, lighting, spheres, rings
- **HTML5 / CSS3 / Vanilla JS** — web dashboard

---

## 📄 License

[MIT](LICENSE) © 2025 shmpng
