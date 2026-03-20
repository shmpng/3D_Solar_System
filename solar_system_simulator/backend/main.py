"""
3D Solar System Simulator — main entry point
=============================================
Run:
    python main.py

Controls:
    Mouse drag       → rotate camera
    Scroll wheel     → zoom in / out
    LEFT / RIGHT     → decrease / increase simulation speed
    P                → pause / resume
    O                → toggle orbit rings
    L                → toggle planet labels
    R                → reset camera
    Click planet     → show info panel
    ESC              → quit
"""

import sys
import math
import random

import pygame
from pygame.locals import *
from OpenGL.GL  import *
from OpenGL.GLU import *

from config  import *
from planets import PLANETS
from renderer import (
    gen_stars, draw_stars, draw_sun_glow,
    draw_sphere, draw_ring, draw_orbit_circle,
)
from hud import draw_hud, draw_label_2d


# ─── Screen → world helper ────────────────────────────────────────────────────
def world_to_screen(pos, modelview, projection, viewport):
    result = gluProject(*pos, modelview, projection, viewport)
    return (result[0], result[1]) if result else None


# ─── Main ─────────────────────────────────────────────────────────────────────
def main():
    pygame.init()
    screen = pygame.display.set_mode(
        (WINDOW_WIDTH, WINDOW_HEIGHT), DOUBLEBUF | OPENGL | RESIZABLE
    )
    pygame.display.set_caption(WINDOW_TITLE)
    clock = pygame.time.Clock()

    font_small = pygame.font.SysFont("Courier New", 13, bold=False)
    font_big   = pygame.font.SysFont("Courier New", 15, bold=True)

    # ── OpenGL setup ──────────────────────────────────────────────────────────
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
    gluPerspective(55, WINDOW_WIDTH / WINDOW_HEIGHT, 0.5, 2000)
    glMatrixMode(GL_MODELVIEW)

    # ── State ─────────────────────────────────────────────────────────────────
    W, H = WINDOW_WIDTH, WINDOW_HEIGHT

    cam_theta = CAM_THETA_DEFAULT
    cam_phi   = CAM_PHI_DEFAULT
    cam_dist  = CAM_DIST_DEFAULT

    planet_angles   = [random.uniform(0, 2 * math.pi) for _ in PLANETS]
    moon_angles     = [[random.uniform(0, 2 * math.pi) for _ in p["moons"]] for p in PLANETS]
    planet_self_rot = [0.0] * len(PLANETS)
    planet_orbit_dir = [1]  * len(PLANETS)   # +1 CCW, -1 CW
    planet_spin_dir  = [1]  * len(PLANETS)

    speed       = DEFAULT_SPEED
    paused      = False
    show_orbits = SHOW_ORBITS_DEFAULT
    show_labels = SHOW_LABELS_DEFAULT
    selected    = None

    dragging   = False
    last_mouse = (0, 0)
    mouse_pos  = (0, 0)
    hud_buttons = {}

    STARS = gen_stars(STAR_COUNT, STAR_RADIUS_MIN, STAR_RADIUS_MAX)

    running = True
    while running:
        dt = clock.tick(FPS) / 16.67

        # ── Events ────────────────────────────────────────────────────────────
        for event in pygame.event.get():
            if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                running = False

            elif event.type == KEYDOWN:
                if   event.key == K_p: paused = not paused
                elif event.key == K_o: show_orbits = not show_orbits
                elif event.key == K_l: show_labels = not show_labels
                elif event.key == K_r:
                    cam_theta, cam_phi, cam_dist = (
                        CAM_THETA_DEFAULT, CAM_PHI_DEFAULT, CAM_DIST_DEFAULT
                    )
                elif event.key == K_RIGHT: speed = min(speed + 0.5, MAX_SPEED)
                elif event.key == K_LEFT:  speed = max(speed - 0.5, MIN_SPEED)

            elif event.type == MOUSEBUTTONDOWN:
                if event.button == 1:
                    mx, my      = event.pos
                    clicked_hud = False
                    if hud_buttons:
                        if hud_buttons.get("pause_btn") and hud_buttons["pause_btn"].collidepoint(mx, my):
                            paused = not paused; clicked_hud = True
                        elif hud_buttons.get("slower_btn") and hud_buttons["slower_btn"].collidepoint(mx, my):
                            speed = max(MIN_SPEED, speed - 0.5); clicked_hud = True
                        elif hud_buttons.get("faster_btn") and hud_buttons["faster_btn"].collidepoint(mx, my):
                            speed = min(MAX_SPEED, speed + 0.5); clicked_hud = True
                        elif hud_buttons.get("orbits_btn") and hud_buttons["orbits_btn"].collidepoint(mx, my):
                            show_orbits = not show_orbits; clicked_hud = True
                        elif hud_buttons.get("labels_btn") and hud_buttons["labels_btn"].collidepoint(mx, my):
                            show_labels = not show_labels; clicked_hud = True
                        elif hud_buttons.get("reset_btn") and hud_buttons["reset_btn"].collidepoint(mx, my):
                            cam_theta, cam_phi, cam_dist = (
                                CAM_THETA_DEFAULT, CAM_PHI_DEFAULT, CAM_DIST_DEFAULT
                            )
                            clicked_hud = True
                        elif hud_buttons.get("all_cw") and hud_buttons["all_cw"].collidepoint(mx, my):
                            planet_orbit_dir = [-1] * len(PLANETS)
                            planet_spin_dir  = [-1] * len(PLANETS)
                            clicked_hud = True
                        elif hud_buttons.get("all_ccw") and hud_buttons["all_ccw"].collidepoint(mx, my):
                            planet_orbit_dir = [1] * len(PLANETS)
                            planet_spin_dir  = [1] * len(PLANETS)
                            clicked_hud = True
                        else:
                            for pi in range(len(PLANETS)):
                                ok = f"orbit_dir_{pi}"
                                sk = f"spin_dir_{pi}"
                                if hud_buttons.get(ok) and hud_buttons[ok].collidepoint(mx, my):
                                    planet_orbit_dir[pi] *= -1; clicked_hud = True; break
                                if hud_buttons.get(sk) and hud_buttons[sk].collidepoint(mx, my):
                                    planet_spin_dir[pi]  *= -1; clicked_hud = True; break

                    if clicked_hud:
                        continue

                    dragging   = True
                    last_mouse = event.pos

                    # Planet picking
                    modelview  = glGetDoublev(GL_MODELVIEW_MATRIX)
                    projection = glGetDoublev(GL_PROJECTION_MATRIX)
                    viewport   = glGetIntegerv(GL_VIEWPORT)
                    best_d, best_i = 999, None
                    for i, p in enumerate(PLANETS):
                        a  = planet_angles[i]
                        px = math.cos(a) * p["distance"]
                        pz = math.sin(a) * p["distance"]
                        sp = world_to_screen((px, 0, pz), modelview, projection, viewport)
                        if sp:
                            d = math.hypot(sp[0] - mx, (H - sp[1]) - my)
                            if d < 30 and d < best_d:
                                best_d, best_i = d, i
                    selected = best_i

                elif event.button == 4:
                    cam_dist = max(CAM_DIST_MIN, cam_dist - cam_dist * CAM_ZOOM_FACTOR)
                elif event.button == 5:
                    cam_dist = min(CAM_DIST_MAX, cam_dist + cam_dist * CAM_ZOOM_FACTOR)

            elif event.type == MOUSEBUTTONUP:
                if event.button == 1: dragging = False

            elif event.type == MOUSEMOTION:
                mouse_pos = event.pos
                if dragging:
                    dx = event.pos[0] - last_mouse[0]
                    dy = event.pos[1] - last_mouse[1]
                    cam_theta -= dx * CAM_ROTATE_SENS
                    cam_phi    = max(0.05, min(math.pi - 0.05,
                                               cam_phi + dy * CAM_ROTATE_SENS))
                    last_mouse = event.pos

            elif event.type == VIDEORESIZE:
                W, H = event.w, event.h
                glMatrixMode(GL_PROJECTION)
                glLoadIdentity()
                gluPerspective(55, W / H, 0.5, 2000)
                glMatrixMode(GL_MODELVIEW)

        # ── Simulation update ─────────────────────────────────────────────────
        if not paused:
            for i, p in enumerate(PLANETS):
                planet_angles[i]   += planet_orbit_dir[i] * (BASE_SPEED / p["period"]) * speed * dt
                planet_self_rot[i] += planet_spin_dir[i]  * p["rot_speed"] * speed * dt * 0.3
                for j in range(len(p["moons"])):
                    moon_angles[i][j] += planet_orbit_dir[i] * (BASE_SPEED / p["moons"][j]["period"]) * speed * dt * 10

        # ── Camera ────────────────────────────────────────────────────────────
        cx = cam_dist * math.sin(cam_phi) * math.sin(cam_theta)
        cy = cam_dist * math.cos(cam_phi)
        cz = cam_dist * math.sin(cam_phi) * math.cos(cam_theta)

        # ── Render ────────────────────────────────────────────────────────────
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()
        gluLookAt(cx, cy, cz, 0, 0, 0, 0, 1, 0)

        draw_stars(STARS)

        if show_orbits:
            glColor4f(0.20, 0.30, 0.40, 0.5)
            for p in PLANETS:
                draw_orbit_circle(p["distance"])

        glPushMatrix()
        draw_sun_glow(8)
        glPopMatrix()

        glDisable(GL_LIGHTING)
        glPushMatrix()
        glColor3f(1.0, 0.88, 0.35)
        glMaterialfv(GL_FRONT, GL_EMISSION, [1.0, 0.88, 0.35, 1.0])
        draw_sphere(8, 48, 48)
        glMaterialfv(GL_FRONT, GL_EMISSION, [0, 0, 0, 1])
        glPopMatrix()
        glEnable(GL_LIGHTING)

        label_draws = []
        modelview  = glGetDoublev(GL_MODELVIEW_MATRIX)
        projection = glGetDoublev(GL_PROJECTION_MATRIX)
        viewport   = glGetIntegerv(GL_VIEWPORT)

        for i, p in enumerate(PLANETS):
            a  = planet_angles[i]
            px_ = math.cos(a) * p["distance"]
            pz_ = math.sin(a) * p["distance"]

            glPushMatrix()
            glTranslatef(px_, 0, pz_)

            if selected == i:
                glDisable(GL_LIGHTING)
                glColor4f(0.4, 0.8, 1.0, 0.25)
                glEnable(GL_BLEND)
                glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
                draw_sphere(p["radius"] * 1.35, 24, 24)
                glDisable(GL_BLEND)
                glEnable(GL_LIGHTING)

            glRotatef(p["tilt"], 0, 0, 1)
            glRotatef(planet_self_rot[i], 0, 1, 0)

            r, g, b = p["color"]
            glColor3f(r, g, b)
            glMaterialfv(GL_FRONT, GL_SPECULAR,  [0.3, 0.3, 0.3, 1.0])
            glMaterialf (GL_FRONT, GL_SHININESS, 30)
            draw_sphere(p["radius"], 40, 40)

            if p["rings"]:
                rc = p.get("ring_color", (0.75, 0.70, 0.55))
                ri = p["ring_inner"] * p["radius"]
                ro = p["ring_outer"] * p["radius"]
                draw_ring(ri, ro, rc, 0.75 if p["name"] == "Saturn" else 0.35)

            for j, m in enumerate(p["moons"]):
                ma  = moon_angles[i][j]
                mx_ = math.cos(ma) * m["distance"]
                mz_ = math.sin(ma) * m["distance"]
                glPushMatrix()
                glRotatef(-p["tilt"], 0, 0, 1)
                glRotatef(-planet_self_rot[i], 0, 1, 0)
                glTranslatef(mx_, 0, mz_)
                glColor3f(*m["color"])
                draw_sphere(m["radius"], 16, 16)
                glPopMatrix()

            glPopMatrix()

            if show_labels:
                sp = world_to_screen((px_, p["radius"] + 2.0, pz_),
                                     modelview, projection, viewport)
                if sp:
                    col    = (255, 220, 80) if selected == i else (160, 210, 255)
                    result = draw_label_2d(font_small, p["name"].upper(),
                                          sp, (W, H), col)
                    if result:
                        label_draws.append(result)

        # ── 2D label overlay ──────────────────────────────────────────────────
        glMatrixMode(GL_PROJECTION); glPushMatrix(); glLoadIdentity()
        glOrtho(0, W, 0, H, -1, 1)
        glMatrixMode(GL_MODELVIEW);  glPushMatrix(); glLoadIdentity()
        glDisable(GL_DEPTH_TEST); glDisable(GL_LIGHTING)

        if show_labels:
            for surf, pos in label_draws:
                data = pygame.image.tostring(surf, "RGBA", True)
                glEnable(GL_BLEND)
                glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
                glRasterPos2f(pos[0], H - pos[1] - surf.get_height())
                glDrawPixels(surf.get_width(), surf.get_height(),
                             GL_RGBA, GL_UNSIGNED_BYTE, data)
                glDisable(GL_BLEND)

        glMatrixMode(GL_PROJECTION); glPopMatrix()
        glMatrixMode(GL_MODELVIEW);  glPopMatrix()
        glEnable(GL_DEPTH_TEST); glEnable(GL_LIGHTING)

        # ── HUD overlay ───────────────────────────────────────────────────────
        hud = pygame.Surface((W, H), pygame.SRCALPHA)
        sel_info = (PLANETS[selected]["name"], PLANETS[selected]["info"]) if selected is not None else None

        hud_buttons = draw_hud(
            hud, font_small, font_big, speed, paused, sel_info,
            show_orbits, show_labels, mouse_pos, W, H,
            planet_orbit_dir, planet_spin_dir, selected,
        )

        hud_str = pygame.image.tostring(hud, "RGBA", True)
        glMatrixMode(GL_PROJECTION); glPushMatrix(); glLoadIdentity()
        glOrtho(0, W, 0, H, -1, 1)
        glMatrixMode(GL_MODELVIEW);  glPushMatrix(); glLoadIdentity()
        glDisable(GL_DEPTH_TEST)
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
        glRasterPos2f(0, 0)
        glDrawPixels(W, H, GL_RGBA, GL_UNSIGNED_BYTE, hud_str)
        glDisable(GL_BLEND)
        glEnable(GL_DEPTH_TEST)
        glMatrixMode(GL_PROJECTION); glPopMatrix()
        glMatrixMode(GL_MODELVIEW);  glPopMatrix()

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
