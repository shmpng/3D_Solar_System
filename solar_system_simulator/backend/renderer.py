# ─── renderer.py ──────────────────────────────────────────────────────────────
# All OpenGL / GLU drawing helpers extracted from the main simulator.

import math
import random

from OpenGL.GL  import *
from OpenGL.GLU import *


# ── Stars ─────────────────────────────────────────────────────────────────────
def gen_stars(count=3000, r_min=450, r_max=500):
    stars = []
    for _ in range(count):
        theta = random.uniform(0, 2 * math.pi)
        phi   = math.acos(random.uniform(-1, 1))
        r     = random.uniform(r_min, r_max)
        x = r * math.sin(phi) * math.cos(theta)
        y = r * math.sin(phi) * math.sin(theta)
        z = r * math.cos(phi)
        size = random.uniform(0.8, 2.5)
        t = random.random()
        if   t < 0.10: col = (0.65, 0.75, 1.00)
        elif t < 0.25: col = (0.95, 0.95, 1.00)
        elif t < 0.65: col = (1.00, 1.00, 0.95)
        elif t < 0.85: col = (1.00, 0.90, 0.70)
        else:          col = (1.00, 0.65, 0.45)
        stars.append((x, y, z, size, col))
    return stars


def draw_stars(stars):
    glDisable(GL_LIGHTING)
    glDisable(GL_DEPTH_TEST)
    glPointSize(1.5)
    glBegin(GL_POINTS)
    for (x, y, z, size, col) in stars:
        glColor3f(*col)
        glVertex3f(x, y, z)
    glEnd()
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_LIGHTING)


# ── Sun glow ──────────────────────────────────────────────────────────────────
def draw_sun_glow(radius):
    glDisable(GL_LIGHTING)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE)
    r, steps = radius * 1.6, 60
    for layer in range(6):
        t     = layer / 5
        alpha = (1 - t) * 0.18
        lr    = r * (1 + t * 0.6)
        glBegin(GL_TRIANGLE_FAN)
        glColor4f(1.0, 0.75 - t * 0.2, 0.1, alpha)
        glVertex3f(0, 0, 0)
        for i in range(steps + 1):
            a = 2 * math.pi * i / steps
            glVertex3f(math.cos(a) * lr, math.sin(a) * lr, 0)
        glEnd()
    glDisable(GL_BLEND)
    glEnable(GL_LIGHTING)


# ── Sphere ────────────────────────────────────────────────────────────────────
def draw_sphere(radius, slices=40, stacks=40):
    quad = gluNewQuadric()
    gluQuadricNormals(quad, GLU_SMOOTH)
    gluQuadricTexture(quad, GL_TRUE)
    gluSphere(quad, radius, slices, stacks)
    gluDeleteQuadric(quad)


# ── Planetary ring ────────────────────────────────────────────────────────────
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


# ── Orbit circle ──────────────────────────────────────────────────────────────
def draw_orbit_circle(distance, segments=200):
    glDisable(GL_LIGHTING)
    glLineWidth(0.8)
    glBegin(GL_LINE_LOOP)
    for i in range(segments):
        a = 2 * math.pi * i / segments
        glVertex3f(math.cos(a) * distance, 0, math.sin(a) * distance)
    glEnd()
    glEnable(GL_LIGHTING)
