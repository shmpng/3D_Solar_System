# ─── config.py ────────────────────────────────────────────────────────────────
# Central configuration for the 3D Solar System Simulator
# Edit these values to customize the simulation behaviour.

# ── Window ────────────────────────────────────────────────────────────────────
WINDOW_WIDTH  = 1280
WINDOW_HEIGHT = 720
FPS           = 60
WINDOW_TITLE  = "☀  3D Solar System Simulator"

# ── Simulation ────────────────────────────────────────────────────────────────
BASE_SPEED      = 0.008   # orbital speed multiplier for a 1-year period planet
DEFAULT_SPEED   = 1.0     # starting simulation speed
MAX_SPEED       = 20.0
MIN_SPEED       = 0.0

# ── Camera ────────────────────────────────────────────────────────────────────
CAM_THETA_DEFAULT = 0.4
CAM_PHI_DEFAULT   = 0.85
CAM_DIST_DEFAULT  = 220.0
CAM_DIST_MIN      = 20.0
CAM_DIST_MAX      = 600.0
CAM_ROTATE_SENS   = 0.006   # mouse drag sensitivity
CAM_ZOOM_FACTOR   = 0.08    # scroll wheel zoom factor

# ── Stars ─────────────────────────────────────────────────────────────────────
STAR_COUNT      = 3000
STAR_RADIUS_MIN = 450
STAR_RADIUS_MAX = 500

# ── Defaults ──────────────────────────────────────────────────────────────────
SHOW_ORBITS_DEFAULT = True
SHOW_LABELS_DEFAULT = True
