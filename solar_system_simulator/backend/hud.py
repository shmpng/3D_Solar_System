# ─── hud.py ───────────────────────────────────────────────────────────────────
# All Pygame 2-D HUD drawing helpers (buttons, labels, panels).

import pygame
from planets import PLANETS


# ── Generic button ────────────────────────────────────────────────────────────
def draw_button(surface, font, text, rect, active=False, hover=False):
    bg     = (30, 70, 110, 220) if active else (15, 35, 60, 200)
    border = (80, 180, 255)     if active else (50, 100, 150)
    if hover:
        bg = (40, 90, 140, 230)
        border = (120, 210, 255)
    s = pygame.Surface((rect[2], rect[3]), pygame.SRCALPHA)
    s.fill(bg)
    pygame.draw.rect(s, border, s.get_rect(), 1)
    label = font.render(text, True, (200, 230, 255))
    s.blit(label, (rect[2] // 2 - label.get_width() // 2,
                   rect[3] // 2 - label.get_height() // 2))
    surface.blit(s, (rect[0], rect[1]))
    return pygame.Rect(rect)


# ── Rotation direction button ─────────────────────────────────────────────────
def draw_rot_button(surface, font, text, rect, active=False, hover=False,
                    color=None):
    if color is None:
        color = (80, 160, 220)
    r, g, b = color
    if active:
        bg = (max(0, r - 50), max(0, g - 80), max(0, b - 100), 230)
        border = (r, g, b)
    else:
        bg     = (10, 25, 45, 200)
        border = (40, 80, 120)
    if hover:
        bg     = (r // 3, g // 3, b // 3, 230)
        border = (r, g, b)
    s = pygame.Surface((rect[2], rect[3]), pygame.SRCALPHA)
    s.fill(bg)
    pygame.draw.rect(s, border, s.get_rect(), 1)
    lc    = (r, g, b) if active else (160, 210, 255)
    label = font.render(text, True, lc)
    s.blit(label, (rect[2] // 2 - label.get_width() // 2,
                   rect[3] // 2 - label.get_height() // 2))
    surface.blit(s, (rect[0], rect[1]))
    return pygame.Rect(rect)


# ── 2-D planet label ──────────────────────────────────────────────────────────
def draw_label_2d(font, text, screen_pos, screen_size, color=(180, 220, 255)):
    surf = font.render(text, True, color)
    x = int(screen_pos[0] - surf.get_width() / 2)
    y = int(screen_size[1] - screen_pos[1] - surf.get_height() / 2 - 20)
    if 0 < x < screen_size[0] and 0 < y < screen_size[1]:
        return (surf, (x, y))
    return None


# ── Full HUD overlay ──────────────────────────────────────────────────────────
def draw_hud(screen, font_small, font_big, speed, paused, selected_info,
             show_orbits, show_labels, mouse_pos, width, height,
             planet_orbit_dir=None, planet_spin_dir=None, selected=None):
    buttons = {}

    screen.blit(
        font_small.render(f"SPEED: {speed:.1f}x", True, (120, 190, 230)),
        (16, 16),
    )

    # ── Bottom bar ────────────────────────────────────────────────────────────
    bar_y = height - 52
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
    start_x = width // 2 - total_w // 2
    for idx, (key, lbl, active) in enumerate(btn_defs):
        x     = start_x + idx * (bw + gap)
        hover = pygame.Rect(x, bar_y, bw, bh).collidepoint(mouse_pos)
        buttons[key] = draw_button(screen, font_small, lbl,
                                   (x, bar_y, bw, bh), active, hover)

    # Hints
    for i, h in enumerate(["Drag: Rotate   Scroll: Zoom   R: Reset",
                            "Click a planet to inspect   ESC: Quit"]):
        screen.blit(font_small.render(h, True, (60, 90, 120)),
                    (16, height - 20 - (2 - i) * 16))

    # ── Rotation panel ────────────────────────────────────────────────────────
    if planet_orbit_dir is not None:
        pw    = 310
        ph    = 32 + len(PLANETS) * 36 + 50
        px    = width - pw - 12
        py    = 12

        ps = pygame.Surface((pw, ph), pygame.SRCALPHA)
        ps.fill((0, 10, 24, 215))
        pygame.draw.rect(ps, (40, 90, 150, 200), ps.get_rect(), 1)
        screen.blit(ps, (px, py))

        title = font_big.render("ROTATION DIRECTION", True, (120, 190, 240))
        screen.blit(title, (px + pw // 2 - title.get_width() // 2, py + 8))

        oh = font_small.render("ORBIT", True, (80, 140, 200))
        sh = font_small.render("SPIN",  True, (80, 140, 200))
        screen.blit(oh, (px + 105 + 20, py + 18))
        screen.blit(sh, (px + 194 + 24, py + 18))

        for i, p in enumerate(PLANETS):
            ry     = py + 30 + i * 36
            is_sel = (selected == i)
            nc     = (255, 220, 80) if is_sel else (160, 210, 255)
            screen.blit(font_small.render(p["name"], True, nc),
                        (px + 10, ry + 10))

            ob_label  = "↻ CW"  if planet_orbit_dir[i] == -1 else "↺ CCW"
            ob_active = planet_orbit_dir[i] == -1
            ob_rect   = (px + 105, ry + 4, 80, 26)
            buttons[f"orbit_dir_{i}"] = draw_rot_button(
                screen, font_small, ob_label, ob_rect,
                ob_active, pygame.Rect(*ob_rect).collidepoint(mouse_pos))

            sp_label  = "↻ CW"  if planet_spin_dir[i] == -1 else "↺ CCW"
            sp_active = planet_spin_dir[i] == -1
            sp_rect   = (px + 194, ry + 4, 80, 26)
            buttons[f"spin_dir_{i}"] = draw_rot_button(
                screen, font_small, sp_label, sp_rect,
                sp_active, pygame.Rect(*sp_rect).collidepoint(mouse_pos))

        gy = py + 30 + len(PLANETS) * 36 + 6
        acw_r  = (px + 10,  gy, 135, 26)
        accw_r = (px + 155, gy, 145, 26)
        buttons["all_cw"]  = draw_rot_button(
            screen, font_small, "↻ ALL CW",  acw_r,  False,
            pygame.Rect(*acw_r).collidepoint(mouse_pos),  color=(180, 80, 80))
        buttons["all_ccw"] = draw_rot_button(
            screen, font_small, "↺ ALL CCW", accw_r, False,
            pygame.Rect(*accw_r).collidepoint(mouse_pos), color=(80, 160, 80))

    # ── Selected planet info strip ────────────────────────────────────────────
    if selected_info:
        name, info_str = selected_info
        pw2, ph2 = 500, 52
        px2 = width  // 2 - pw2 // 2
        py2 = bar_y - ph2 - 8
        ps2 = pygame.Surface((pw2, ph2), pygame.SRCALPHA)
        ps2.fill((0, 12, 28, 210))
        pygame.draw.rect(ps2, (50, 110, 170, 180), ps2.get_rect(), 1)
        screen.blit(ps2, (px2, py2))
        screen.blit(font_big.render(name.upper(), True, (220, 240, 255)),
                    (px2 + 12, py2 + 6))
        screen.blit(font_small.render(info_str, True, (140, 190, 220)),
                    (px2 + 12, py2 + 28))

    return buttons
