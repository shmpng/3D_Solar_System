"""
3D Solar System Simulator
=========================
Requirements:
    pip install pygame PyOpenGL PyOpenGL_accelerate

Controls:
    Mouse drag       → rotate camera
    Scroll wheel     → zoom in / out
    LEFT / RIGHT     → increase / decrease simulation speed
    P                → pause / resume
    O                → toggle orbit rings
    L                → toggle planet labels
    R                → reset camera
    Click planet     → show info
    ESC              → quit
"""

import sys
import math
import random
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# ─── Window ──────────────────────────────────────────────────────────────────
WIDTH, HEIGHT = 1280, 720
FPS = 60

# ─── Planet Data ─────────────────────────────────────────────────────────────
#   name, radius, distance, period(yrs), color(RGB 0-1), axial_tilt(deg),
#   rot_speed, has_rings, moons list, real-world info
PLANETS = [
    {
        "name": "Mercury",
        "radius": 0.9,
        "distance": 18,
        "period": 0.24,
        "color": (0.72, 0.72, 0.72),
        "tilt": 0.03,
        "rot_speed": 0.3,
        "rings": False,
        "moons": [],
        "info": "Dist: 0.39 AU  |  Period: 88 days  |  R: 2,439 km  |  Moons: 0",
    },
    {
        "name": "Venus",
        "radius": 1.6,
        "distance": 28,
        "period": 0.615,
        "color": (0.91, 0.80, 0.63),
        "tilt": 177.4,
        "rot_speed": 0.1,
        "rings": False,
        "moons": [],
        "info": "Dist: 0.72 AU  |  Period: 225 days  |  R: 6,052 km  |  Moons: 0",
    },
    {
        "name": "Earth",
        "radius": 1.8,
        "distance": 40,
        "period": 1.0,
        "color": (0.29, 0.56, 0.85),
        "tilt": 23.4,
        "rot_speed": 1.0,
        "rings": False,
        "moons": [
            {"radius": 0.5, "distance": 3.5, "period": 0.0748, "color": (0.8, 0.8, 0.8)},
        ],
        "info": "Dist: 1.00 AU  |  Period: 365 days  |  R: 6,371 km  |  Moons: 1",
    },
    {
        "name": "Mars",
        "radius": 1.2,
        "distance": 56,
        "period": 1.88,
        "color": (0.76, 0.27, 0.06),
        "tilt": 25.2,
        "rot_speed": 0.97,
        "rings": False,
        "moons": [
            {"radius": 0.22, "distance": 2.4, "period": 0.030, "color": (0.65, 0.60, 0.55)},
            {"radius": 0.16, "distance": 3.6, "period": 0.087, "color": (0.60, 0.58, 0.52)},
        ],
        "info": "Dist: 1.52 AU  |  Period: 687 days  |  R: 3,390 km  |  Moons: 2",
    },
    {
        "name": "Jupiter",
        "radius": 6.5,
        "distance": 90,
        "period": 11.86,
        "color": (0.78, 0.55, 0.23),
        "tilt": 3.1,
        "rot_speed": 2.4,
        "rings": False,
        "moons": [
            {"radius": 0.42, "distance": 9,  "period": 0.0048, "color": (0.90, 0.85, 0.63)},
            {"radius": 0.60, "distance": 12, "period": 0.0097, "color": (0.83, 0.67, 0.42)},
            {"radius": 0.52, "distance": 16, "period": 0.0194, "color": (0.75, 0.60, 0.42)},
            {"radius": 0.50, "distance": 22, "period": 0.0453, "color": (0.63, 0.50, 0.38)},
        ],
        "info": "Dist: 5.20 AU  |  Period: 11.9 yrs  |  R: 71,492 km  |  Moons: 95",
    },
    {
        "name": "Saturn",
        "radius": 5.5,
        "distance": 130,
        "period": 29.46,
        "color": (0.89, 0.82, 0.57),
        "tilt": 26.7,
        "rot_speed": 2.2,
        "rings": True,
        "ring_color": (0.80, 0.72, 0.50),
        "ring_inner": 1.25,
        "ring_outer": 2.4,
        "moons": [
            {"radius": 0.55, "distance": 12, "period": 0.0218, "color": (0.87, 0.87, 0.87)},
            {"radius": 0.35, "distance": 18, "period": 0.037,  "color": (0.78, 0.78, 0.78)},
            {"radius": 0.28, "distance": 26, "period": 0.058,  "color": (0.70, 0.68, 0.65)},
        ],
        "info": "Dist: 9.58 AU  |  Period: 29.5 yrs  |  R: 58,232 km  |  Moons: 146",
    },
    {
        "name": "Uranus",
        "radius": 3.2,
        "distance": 170,
        "period": 84.0,
        "color": (0.49, 0.91, 0.91),
        "tilt": 97.8,
        "rot_speed": 1.4,
        "rings": True,
        "ring_color": (0.49, 0.85, 0.85),
        "ring_inner": 1.3,
        "ring_outer": 1.85,
        "moons": [
            {"radius": 0.30, "distance": 6,  "period": 0.030, "color": (0.67, 0.67, 0.67)},
            {"radius": 0.38, "distance": 9,  "period": 0.050, "color": (0.72, 0.72, 0.72)},
        ],
        "info": "Dist: 19.2 AU  |  Period: 84 yrs  |  R: 25,362 km  |  Moons: 28",
    },
    {
        "name": "Neptune",
        "radius": 3.0,
        "distance": 210,
        "period": 164.8,
        "color": (0.25, 0.33, 0.73),
        "tilt": 28.3,
        "rot_speed": 1.5,
        "rings": False,
        "moons": [
            {"radius": 0.45, "distance": 7, "period": 0.085, "color": (0.87, 0.87, 0.87)},
        ],
        "info": "Dist: 30.1 AU  |  Period: 165 yrs  |  R: 24,622 km  |  Moons: 16",
    },
]

# ─── Stars ────────────────────────────────────────────────────────────────────
def gen_stars(count=3000):
    stars = []
    for _ in range(count):
        theta = random.uniform(0, 2 * math.pi)
        phi   = math.acos(random.uniform(-1, 1))
        r     = random.uniform(450, 500)
        x = r * math.sin(phi) * math.cos(theta)
        y = r * math.sin(phi) * math.sin(theta)
        z = r * math.cos(phi)
        size  = random.uniform(0.8, 2.5)
        # Realistic color temperatures
        t = random.random()
        if   t < 0.10: col = (0.65, 0.75, 1.00)   # blue-white
        elif t < 0.25: col = (0.95, 0.95, 1.00)   # white
        elif t < 0.65: col = (1.00, 1.00, 0.95)   # yellow-white
        elif t < 0.85: col = (1.00, 0.90, 0.70)   # yellow-orange
        else:          col = (1.00, 0.65, 0.45)   # orange-red
        stars.append((x, y, z, size, col))
    return stars

STARS = gen_stars()

# ─── OpenGL sphere helper ─────────────────────────────────────────────────────
def draw_sphere(radius, slices=40, stacks=40):
    quad = gluNewQuadric()
    gluQuadricNormals(quad, GLU_SMOOTH)
    gluQuadricTexture(quad, GL_TRUE)
    gluSphere(quad, radius, slices, stacks)
    gluDeleteQuadric(quad)

# ─── Draw ring (flat torus using triangle strip) ──────────────────────────────
def draw_ring(inner_r, outer_r, color, alpha=0.75, segments=120):
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    glDisable(GL_LIGHTING)
    glBegin(GL_TRIANGLE_STRIP)
    for i in range(segments + 1):
        angle = 2 * math.pi * i / segments
        cos_a, sin_a = math.cos(angle), math.sin(angle)
        glColor4f(*color, alpha * 0.5)
        glVertex3f(inner_r * cos_a, 0, inner_r * sin_a)
        glColor4f(*color, alpha)
        glVertex3f(outer_r * cos_a, 0, outer_r * sin_a)
    glEnd()
    glEnable(GL_LIGHTING)
    glDisable(GL_BLEND)

# ─── Draw orbit circle ────────────────────────────────────────────────────────
def draw_orbit_circle(distance, segments=200):
    glDisable(GL_LIGHTING)
    glLineWidth(0.8)
    glBegin(GL_LINE_LOOP)
    for i in range(segments):
        a = 2 * math.pi * i / segments
        glVertex3f(math.cos(a) * distance, 0, math.sin(a) * distance)
    glEnd()
    glEnable(GL_LIGHTING)

# ─── Draw stars ───────────────────────────────────────────────────────────────
def draw_stars():
    glDisable(GL_LIGHTING)
    glDisable(GL_DEPTH_TEST)
    glPointSize(1.5)
    glBegin(GL_POINTS)
    for (x, y, z, size, col) in STARS:
        glColor3f(*col)
        glVertex3f(x, y, z)
    glEnd()
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_LIGHTING)

# ─── Sun glow (billboard quad) ───────────────────────────────────────────────
def draw_sun_glow(radius):
    glDisable(GL_LIGHTING)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE)
    r = radius * 1.6
    steps = 60
    # Concentric glowing rings
    for layer in range(6):
        t = layer / 5
        alpha = (1 - t) * 0.18
        lr = r * (1 + t * 0.6)
        glBegin(GL_TRIANGLE_FAN)
        glColor4f(1.0, 0.75 - t * 0.2, 0.1, alpha)
        glVertex3f(0, 0, 0)
        for i in range(steps + 1):
            a = 2 * math.pi * i / steps
            glVertex3f(math.cos(a) * lr, math.sin(a) * lr, 0)
        glEnd()
    glDisable(GL_BLEND)
    glEnable(GL_LIGHTING)

# ─── Pygame font label ────────────────────────────────────────────────────────
def draw_label_2d(font, text, screen_pos, screen_size, color=(180, 220, 255)):
    surf = font.render(text, True, color)
    x = int(screen_pos[0] - surf.get_width() / 2)
    y = int(screen_size[1] - screen_pos[1] - surf.get_height() / 2 - 20)
    if 0 < x < screen_size[0] and 0 < y < screen_size[1]:
        return (surf, (x, y))
    return None

def world_to_screen(pos, modelview, projection, viewport):
    wx, wy, wz = pos
    result = gluProject(wx, wy, wz, modelview, projection, viewport)
    if result:
        return (result[0], result[1])
    return None

# ─── Button helper ────────────────────────────────────────────────────────────
def draw_button(surface, font, text, rect, active=False, hover=False):
    bg     = (30, 70, 110, 220) if active else (15, 35, 60, 200)
    border = (80, 180, 255)     if active else (50, 100, 150)
    if hover:
        bg = (40, 90, 140, 230); border = (120, 210, 255)
    s = pygame.Surface((rect[2], rect[3]), pygame.SRCALPHA)
    s.fill(bg)
    pygame.draw.rect(s, border, s.get_rect(), 1)
    label = font.render(text, True, (200, 230, 255))
    s.blit(label, (rect[2]//2 - label.get_width()//2, rect[3]//2 - label.get_height()//2))
    surface.blit(s, (rect[0], rect[1]))
    return pygame.Rect(rect)

# ─── Rotation direction button helper ────────────────────────────────────────
def draw_rot_button(surface, font, text, rect, active=False, hover=False, color=None):
    if color is None:
        color = (80, 160, 220)
    r, g, b = color
    if active:
        bg = (max(0,r-50), max(0,g-80), max(0,b-100), 230)
        border = (r, g, b)
    else:
        bg = (10, 25, 45, 200)
        border = (40, 80, 120)
    if hover:
        bg = (r//3, g//3, b//3, 230)
        border = (r, g, b)
    s = pygame.Surface((rect[2], rect[3]), pygame.SRCALPHA)
    s.fill(bg)
    pygame.draw.rect(s, border, s.get_rect(), 1)
    label = font.render(text, True, (r, g, b) if active else (160, 210, 255))
    s.blit(label, (rect[2]//2 - label.get_width()//2, rect[3]//2 - label.get_height()//2))
    surface.blit(s, (rect[0], rect[1]))
    return pygame.Rect(rect)

# ─── HUD overlay ──────────────────────────────────────────────────────────────
def draw_hud(screen, font_small, font_big, speed, paused, selected_info,
             show_orbits, show_labels, mouse_pos,
             planet_orbit_dir=None, planet_spin_dir=None, selected=None):
    buttons = {}
    spd_text = font_small.render(f"SPEED: {speed:.1f}x", True, (120, 190, 230))
    screen.blit(spd_text, (16, 16))

    # ── Bottom button bar ─────────────────────────────────────────────────────
    bar_y = HEIGHT - 52
    bw, bh, gap = 110, 34, 10
    btn_defs = [
        ("pause_btn",  "⏸ PAUSE" if not paused else "▶ RESUME", paused),
        ("slower_btn", "◀ SLOWER", False),
        ("faster_btn", "FASTER ▶", False),
        ("orbits_btn", f"ORBITS {'ON' if show_orbits else 'OFF'}", show_orbits),
        ("labels_btn", f"LABELS {'ON' if show_labels else 'OFF'}", show_labels),
        ("reset_btn",  "⟳ RESET VIEW", False),
    ]
    total_w = len(btn_defs) * bw + (len(btn_defs) - 1) * gap
    start_x = WIDTH // 2 - total_w // 2
    for idx, (key, label, active) in enumerate(btn_defs):
        x = start_x + idx * (bw + gap)
        hover = pygame.Rect(x, bar_y, bw, bh).collidepoint(mouse_pos)
        buttons[key] = draw_button(screen, font_small, label, (x, bar_y, bw, bh), active, hover)

    # Bottom-left hints
    for i, h in enumerate(["Drag: Rotate   Scroll: Zoom   R: Reset",
                            "Click a planet to inspect   ESC: Quit"]):
        s = font_small.render(h, True, (60, 90, 120))
        screen.blit(s, (16, HEIGHT - 20 - (2 - i) * 16))

    # ── Rotation Direction Panel (top-right) ──────────────────────────────────
    if planet_orbit_dir is not None:
        panel_w = 310
        panel_h = 32 + len(PLANETS) * 36 + 50
        panel_x = WIDTH - panel_w - 12
        panel_y = 12

        # Panel background
        panel_surf = pygame.Surface((panel_w, panel_h), pygame.SRCALPHA)
        panel_surf.fill((0, 10, 24, 215))
        pygame.draw.rect(panel_surf, (40, 90, 150, 200), panel_surf.get_rect(), 1)
        screen.blit(panel_surf, (panel_x, panel_y))

        # Panel title
        title = font_big.render("ROTATION DIRECTION", True, (120, 190, 240))
        screen.blit(title, (panel_x + panel_w // 2 - title.get_width() // 2, panel_y + 8))

        row_h = 36
        for i, p in enumerate(PLANETS):
            ry = panel_y + 30 + i * row_h
            is_sel = (selected == i)

            # Planet name
            name_col = (255, 220, 80) if is_sel else (160, 210, 255)
            name_surf = font_small.render(p["name"], True, name_col)
            screen.blit(name_surf, (panel_x + 10, ry + 10))

            # Orbit direction button  ↻ CW / ↺ CCW
            ob_dir = planet_orbit_dir[i]
            ob_label = "↻ CW" if ob_dir == -1 else "↺ CCW"
            ob_active = (ob_dir == -1)   # highlight when CW (non-default)
            ob_rect = (panel_x + 105, ry + 4, 80, 26)
            ob_hover = pygame.Rect(*ob_rect).collidepoint(mouse_pos)
            btn_key = f"orbit_dir_{i}"
            buttons[btn_key] = draw_rot_button(screen, font_small, ob_label, ob_rect, ob_active, ob_hover)

            # Spin direction button
            sp_dir = planet_spin_dir[i]
            sp_label = "↻ CW" if sp_dir == -1 else "↺ CCW"
            sp_active = (sp_dir == -1)
            sp_rect = (panel_x + 194, ry + 4, 80, 26)
            sp_hover = pygame.Rect(*sp_rect).collidepoint(mouse_pos)
            btn_key2 = f"spin_dir_{i}"
            buttons[btn_key2] = draw_rot_button(screen, font_small, sp_label, sp_rect, sp_active, sp_hover)

        # Column headers
        oh = font_small.render("ORBIT", True, (80, 140, 200))
        sh = font_small.render("SPIN",  True, (80, 140, 200))
        screen.blit(oh, (panel_x + 105 + 20, panel_y + 18))
        screen.blit(sh, (panel_x + 194 + 24, panel_y + 18))

        # Global buttons row
        glob_y = panel_y + 30 + len(PLANETS) * row_h + 6
        all_cw_rect  = (panel_x + 10,        glob_y, 135, 26)
        all_ccw_rect = (panel_x + 155, glob_y, 145, 26)
        all_cw_h  = pygame.Rect(*all_cw_rect).collidepoint(mouse_pos)
        all_ccw_h = pygame.Rect(*all_ccw_rect).collidepoint(mouse_pos)
        buttons["all_cw"]  = draw_rot_button(screen, font_small, "↻ ALL CW",  all_cw_rect,  False, all_cw_h,  color=(180, 80, 80))
        buttons["all_ccw"] = draw_rot_button(screen, font_small, "↺ ALL CCW", all_ccw_rect, False, all_ccw_h, color=(80, 160, 80))

    # Selected planet info panel (above button bar)
    if selected_info:
        name, info_str = selected_info
        pw, ph = 500, 52
        px, py = WIDTH // 2 - pw // 2, bar_y - ph - 8
        panel_surf = pygame.Surface((pw, ph), pygame.SRCALPHA)
        panel_surf.fill((0, 12, 28, 210))
        pygame.draw.rect(panel_surf, (50, 110, 170, 180), panel_surf.get_rect(), 1)
        screen.blit(panel_surf, (px, py))
        screen.blit(font_big.render(name.upper(), True, (220, 240, 255)), (px + 12, py + 6))
        screen.blit(font_small.render(info_str, True, (140, 190, 220)), (px + 12, py + 28))

    return buttons

# ─── Main ─────────────────────────────────────────────────────────────────────
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT), DOUBLEBUF | OPENGL | RESIZABLE)
    pygame.display.set_caption("☀  3D Solar System Simulator")
    clock = pygame.time.Clock()

    font_small = pygame.font.SysFont("Courier New", 13, bold=False)
    font_big   = pygame.font.SysFont("Courier New", 15, bold=True)

    # ── OpenGL init ──────────────────────────────────────────────────────────
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glEnable(GL_COLOR_MATERIAL)
    glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)
    glShadeModel(GL_SMOOTH)

    glLightfv(GL_LIGHT0, GL_POSITION,  [0, 0, 0, 1])
    glLightfv(GL_LIGHT0, GL_DIFFUSE,   [1.0, 0.97, 0.88, 1.0])
    glLightfv(GL_LIGHT0, GL_SPECULAR,  [0.6, 0.6, 0.5,  1.0])
    glLightfv(GL_LIGHT0, GL_CONSTANT_ATTENUATION,  [0.05])
    glLightfv(GL_LIGHT0, GL_LINEAR_ATTENUATION,    [0.001])
    glLightfv(GL_LIGHT0, GL_QUADRATIC_ATTENUATION, [0.00002])
    glLightModelfv(GL_LIGHT_MODEL_AMBIENT, [0.04, 0.04, 0.08, 1.0])

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(55, WIDTH / HEIGHT, 0.5, 2000)
    glMatrixMode(GL_MODELVIEW)

    # ── Camera state ─────────────────────────────────────────────────────────
    cam_theta = 0.4          # horizontal angle
    cam_phi   = 0.85         # vertical angle (from top)
    cam_dist  = 220.0        # zoom distance
    cam_target = [0, 0, 0]

    # ── Simulation state ─────────────────────────────────────────────────────
    planet_angles = [random.uniform(0, 2 * math.pi) for _ in PLANETS]
    moon_angles   = [[random.uniform(0, 2 * math.pi) for _ in p["moons"]] for p in PLANETS]
    planet_self_rot = [0.0] * len(PLANETS)
    # +1 = counter-clockwise (default), -1 = clockwise
    planet_orbit_dir  = [1] * len(PLANETS)   # orbital direction per planet
    planet_spin_dir   = [1] * len(PLANETS)   # self-rotation direction per planet

    speed       = 1.0
    paused      = False
    show_orbits = True
    show_labels = True
    selected    = None   # index of selected planet

    dragging = False
    last_mouse = (0, 0)
    mouse_pos = (0, 0)
    hud_buttons = {}

    BASE_SPEED = 0.008   # orbital speed for period=1 yr

    running = True
    while running:
        dt = clock.tick(FPS) / 16.67  # normalized to 60fps frame

        # ── Events ───────────────────────────────────────────────────────────
        for event in pygame.event.get():
            if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                running = False

            elif event.type == KEYDOWN:
                if   event.key == K_p: paused = not paused
                elif event.key == K_o: show_orbits = not show_orbits
                elif event.key == K_l: show_labels = not show_labels
                elif event.key == K_r:
                    cam_theta, cam_phi, cam_dist = 0.4, 0.85, 220.0
                elif event.key == K_RIGHT: speed = min(speed + 0.5, 20.0)
                elif event.key == K_LEFT:  speed = max(speed - 0.5, 0.0)

            elif event.type == MOUSEBUTTONDOWN:
                if event.button == 1:
                    mx, my = event.pos
                    # ── Check HUD buttons first ───────────────────────────────
                    clicked_hud = False
                    if hud_buttons:
                        if hud_buttons.get("pause_btn")  and hud_buttons["pause_btn"].collidepoint(mx, my):
                            paused = not paused; clicked_hud = True
                        elif hud_buttons.get("slower_btn") and hud_buttons["slower_btn"].collidepoint(mx, my):
                            speed = max(0.0, speed - 0.5); clicked_hud = True
                        elif hud_buttons.get("faster_btn") and hud_buttons["faster_btn"].collidepoint(mx, my):
                            speed = min(20.0, speed + 0.5); clicked_hud = True
                        elif hud_buttons.get("orbits_btn") and hud_buttons["orbits_btn"].collidepoint(mx, my):
                            show_orbits = not show_orbits; clicked_hud = True
                        elif hud_buttons.get("labels_btn") and hud_buttons["labels_btn"].collidepoint(mx, my):
                            show_labels = not show_labels; clicked_hud = True
                        elif hud_buttons.get("reset_btn") and hud_buttons["reset_btn"].collidepoint(mx, my):
                            cam_theta, cam_phi, cam_dist = 0.4, 0.85, 220.0; clicked_hud = True
                        elif hud_buttons.get("all_cw") and hud_buttons["all_cw"].collidepoint(mx, my):
                            planet_orbit_dir = [-1] * len(PLANETS)
                            planet_spin_dir  = [-1] * len(PLANETS)
                            clicked_hud = True
                        elif hud_buttons.get("all_ccw") and hud_buttons["all_ccw"].collidepoint(mx, my):
                            planet_orbit_dir = [1] * len(PLANETS)
                            planet_spin_dir  = [1] * len(PLANETS)
                            clicked_hud = True
                        else:
                            # Per-planet orbit/spin direction buttons
                            for pi in range(len(PLANETS)):
                                ob_key = f"orbit_dir_{pi}"
                                sp_key = f"spin_dir_{pi}"
                                if hud_buttons.get(ob_key) and hud_buttons[ob_key].collidepoint(mx, my):
                                    planet_orbit_dir[pi] *= -1
                                    clicked_hud = True; break
                                if hud_buttons.get(sp_key) and hud_buttons[sp_key].collidepoint(mx, my):
                                    planet_spin_dir[pi] *= -1
                                    clicked_hud = True; break
                    if clicked_hud:
                        continue
                    dragging = True
                    last_mouse = event.pos
                    # Planet picking
                    mx, my = event.pos
                    modelview  = glGetDoublev(GL_MODELVIEW_MATRIX)
                    projection = glGetDoublev(GL_PROJECTION_MATRIX)
                    viewport   = glGetIntegerv(GL_VIEWPORT)
                    best_d, best_i = 999, None
                    for i, p in enumerate(PLANETS):
                        a = planet_angles[i]
                        px = math.cos(a) * p["distance"]
                        pz = math.sin(a) * p["distance"]
                        sp = world_to_screen((px, 0, pz), modelview, projection, viewport)
                        if sp:
                            d = math.hypot(sp[0] - mx, (HEIGHT - sp[1]) - my)
                            if d < 30 and d < best_d:
                                best_d, best_i = d, i
                    selected = best_i
                elif event.button == 4: cam_dist = max(20, cam_dist - cam_dist * 0.08)
                elif event.button == 5: cam_dist = min(600, cam_dist + cam_dist * 0.08)

            elif event.type == MOUSEBUTTONUP:
                if event.button == 1: dragging = False

            elif event.type == MOUSEMOTION:
                mouse_pos = event.pos
                if dragging:
                    dx = event.pos[0] - last_mouse[0]
                    dy = event.pos[1] - last_mouse[1]
                    cam_theta -= dx * 0.006
                    cam_phi    = max(0.05, min(math.pi - 0.05, cam_phi + dy * 0.006))
                    last_mouse = event.pos

            elif event.type == VIDEORESIZE:
                glMatrixMode(GL_PROJECTION)
                glLoadIdentity()
                gluPerspective(55, event.w / event.h, 0.5, 2000)
                glMatrixMode(GL_MODELVIEW)

        # ── Simulation update ─────────────────────────────────────────────────
        if not paused:
            for i, p in enumerate(PLANETS):
                planet_angles[i]   += planet_orbit_dir[i] * (BASE_SPEED / p["period"]) * speed * dt
                planet_self_rot[i] += planet_spin_dir[i]  * p["rot_speed"] * speed * dt * 0.3
                for j in range(len(p["moons"])):
                    moon_angles[i][j] += planet_orbit_dir[i] * (BASE_SPEED / p["moons"][j]["period"]) * speed * dt * 10

        # ── Camera position ───────────────────────────────────────────────────
        cx = cam_dist * math.sin(cam_phi) * math.sin(cam_theta)
        cy = cam_dist * math.cos(cam_phi)
        cz = cam_dist * math.sin(cam_phi) * math.cos(cam_theta)

        # ── Render ────────────────────────────────────────────────────────────
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()
        gluLookAt(cx, cy, cz, 0, 0, 0, 0, 1, 0)

        # Stars
        draw_stars()

        # Orbit circles
        if show_orbits:
            glColor4f(0.20, 0.30, 0.40, 0.5)
            for p in PLANETS:
                draw_orbit_circle(p["distance"])

        # Sun glow (billboard, face camera)
        glPushMatrix()
        glBillboard = glGetFloatv(GL_MODELVIEW_MATRIX)
        draw_sun_glow(8)
        glPopMatrix()

        # Sun
        glDisable(GL_LIGHTING)
        glPushMatrix()
        glColor3f(1.0, 0.88, 0.35)
        glMaterialfv(GL_FRONT, GL_EMISSION, [1.0, 0.88, 0.35, 1.0])
        draw_sphere(8, 48, 48)
        glMaterialfv(GL_FRONT, GL_EMISSION, [0, 0, 0, 1])
        glPopMatrix()
        glEnable(GL_LIGHTING)

        # Label surfaces collected for 2D overlay
        label_draws = []
        modelview  = glGetDoublev(GL_MODELVIEW_MATRIX)
        projection = glGetDoublev(GL_PROJECTION_MATRIX)
        viewport   = glGetIntegerv(GL_VIEWPORT)

        # Planets
        for i, p in enumerate(PLANETS):
            a = planet_angles[i]
            px = math.cos(a) * p["distance"]
            pz = math.sin(a) * p["distance"]

            glPushMatrix()
            glTranslatef(px, 0, pz)

            # Selection highlight
            if selected == i:
                glDisable(GL_LIGHTING)
                glColor4f(0.4, 0.8, 1.0, 0.25)
                glEnable(GL_BLEND)
                glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
                draw_sphere(p["radius"] * 1.35, 24, 24)
                glDisable(GL_BLEND)
                glEnable(GL_LIGHTING)

            # Axial tilt + self rotation
            glRotatef(p["tilt"], 0, 0, 1)
            glRotatef(planet_self_rot[i], 0, 1, 0)

            # Planet body
            r, g, b = p["color"]
            glColor3f(r, g, b)
            glMaterialfv(GL_FRONT, GL_SPECULAR,  [0.3, 0.3, 0.3, 1.0])
            glMaterialf (GL_FRONT, GL_SHININESS, 30)
            draw_sphere(p["radius"], 40, 40)

            # Rings
            if p["rings"]:
                rc = p.get("ring_color", (0.75, 0.70, 0.55))
                ri = p["ring_inner"] * p["radius"]
                ro = p["ring_outer"] * p["radius"]
                ring_alpha = 0.75 if p["name"] == "Saturn" else 0.35
                draw_ring(ri, ro, rc, ring_alpha)

            # Moons
            for j, m in enumerate(p["moons"]):
                ma = moon_angles[i][j]
                mx_ = math.cos(ma) * m["distance"]
                mz_ = math.sin(ma) * m["distance"]
                glPushMatrix()
                glRotatef(-p["tilt"], 0, 0, 1)   # undo planet tilt for moon orbit
                glRotatef(-planet_self_rot[i], 0, 1, 0)
                glTranslatef(mx_, 0, mz_)
                mr, mg, mb = m["color"]
                glColor3f(mr, mg, mb)
                draw_sphere(m["radius"], 16, 16)
                glPopMatrix()

            glPopMatrix()

            # Collect label position
            if show_labels:
                sp = world_to_screen((px, p["radius"] + 2.0, pz), modelview, projection, viewport)
                if sp:
                    col = (255, 220, 80) if selected == i else (160, 210, 255)
                    result = draw_label_2d(font_small, p["name"].upper(), sp, (WIDTH, HEIGHT), col)
                    if result:
                        label_draws.append(result)

        # ── Switch to 2D overlay ──────────────────────────────────────────────
        glMatrixMode(GL_PROJECTION)
        glPushMatrix()
        glLoadIdentity()
        glOrtho(0, WIDTH, 0, HEIGHT, -1, 1)
        glMatrixMode(GL_MODELVIEW)
        glPushMatrix()
        glLoadIdentity()
        glDisable(GL_DEPTH_TEST)
        glDisable(GL_LIGHTING)

        # Blit planet labels
        if show_labels:
            for surf, pos in label_draws:
                data = pygame.image.tostring(surf, "RGBA", True)
                glEnable(GL_BLEND)
                glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
                glRasterPos2f(pos[0], HEIGHT - pos[1] - surf.get_height())
                glDrawPixels(surf.get_width(), surf.get_height(), GL_RGBA, GL_UNSIGNED_BYTE, data)
                glDisable(GL_BLEND)

        glMatrixMode(GL_PROJECTION)
        glPopMatrix()
        glMatrixMode(GL_MODELVIEW)
        glPopMatrix()
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_LIGHTING)

        # ── Pygame HUD surface overlay ────────────────────────────────────────
        hud = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        sel_info = None
        if selected is not None:
            p = PLANETS[selected]
            sel_info = (p["name"], p["info"])
        hud_buttons = draw_hud(hud, font_small, font_big, speed, paused, sel_info,
                                show_orbits, show_labels, mouse_pos,
                                planet_orbit_dir, planet_spin_dir, selected)

        # Blit HUD onto OpenGL frame
        hud_str = pygame.image.tostring(hud, "RGBA", True)
        glMatrixMode(GL_PROJECTION)
        glPushMatrix(); glLoadIdentity()
        glOrtho(0, WIDTH, 0, HEIGHT, -1, 1)
        glMatrixMode(GL_MODELVIEW)
        glPushMatrix(); glLoadIdentity()
        glDisable(GL_DEPTH_TEST)
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
        glRasterPos2f(0, 0)
        glDrawPixels(WIDTH, HEIGHT, GL_RGBA, GL_UNSIGNED_BYTE, hud_str)
        glDisable(GL_BLEND)
        glEnable(GL_DEPTH_TEST)
        glMatrixMode(GL_PROJECTION); glPopMatrix()
        glMatrixMode(GL_MODELVIEW);  glPopMatrix()

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
