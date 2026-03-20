# ─── planets.py ───────────────────────────────────────────────────────────────
# All planet data in one place. Each entry drives both the 3D simulator
# and the web dashboard.

PLANETS = [
    {
        "name": "Mercury",
        "radius": 0.9,
        "distance": 18,
        "period": 0.24,
        "color": (0.72, 0.72, 0.72),
        "hex_color": "#B8B8B8",
        "tilt": 0.03,
        "rot_speed": 0.3,
        "rings": False,
        "moons": [],
        "info": "Dist: 0.39 AU  |  Period: 88 days  |  R: 2,439 km  |  Moons: 0",
        "description": (
            "The smallest planet and closest to the Sun. Mercury has almost no "
            "atmosphere, leading to extreme temperature swings from 430 °C by day "
            "to -180 °C at night."
        ),
        "facts": {
            "distance_au": 0.39,
            "orbital_period_days": 88,
            "radius_km": 2439,
            "moons": 0,
            "surface_temp": "−180 °C to 430 °C",
        },
    },
    {
        "name": "Venus",
        "radius": 1.6,
        "distance": 28,
        "period": 0.615,
        "color": (0.91, 0.80, 0.63),
        "hex_color": "#E8CC9F",
        "tilt": 177.4,
        "rot_speed": 0.1,
        "rings": False,
        "moons": [],
        "info": "Dist: 0.72 AU  |  Period: 225 days  |  R: 6,052 km  |  Moons: 0",
        "description": (
            "Often called Earth's twin due to similar size, but with a runaway "
            "greenhouse effect making it the hottest planet at 465 °C. It rotates "
            "backwards compared to most planets."
        ),
        "facts": {
            "distance_au": 0.72,
            "orbital_period_days": 225,
            "radius_km": 6052,
            "moons": 0,
            "surface_temp": "465 °C (avg)",
        },
    },
    {
        "name": "Earth",
        "radius": 1.8,
        "distance": 40,
        "period": 1.0,
        "color": (0.29, 0.56, 0.85),
        "hex_color": "#4A8FD9",
        "tilt": 23.4,
        "rot_speed": 1.0,
        "rings": False,
        "moons": [
            {"radius": 0.5, "distance": 3.5, "period": 0.0748, "color": (0.8, 0.8, 0.8)},
        ],
        "info": "Dist: 1.00 AU  |  Period: 365 days  |  R: 6,371 km  |  Moons: 1",
        "description": (
            "Our home — the only known planet to harbour life. 71 % of its surface "
            "is covered by liquid water, and a protective magnetic field shields it "
            "from harmful solar radiation."
        ),
        "facts": {
            "distance_au": 1.00,
            "orbital_period_days": 365,
            "radius_km": 6371,
            "moons": 1,
            "surface_temp": "−88 °C to 58 °C",
        },
    },
    {
        "name": "Mars",
        "radius": 1.2,
        "distance": 56,
        "period": 1.88,
        "color": (0.76, 0.27, 0.06),
        "hex_color": "#C24510",
        "tilt": 25.2,
        "rot_speed": 0.97,
        "rings": False,
        "moons": [
            {"radius": 0.22, "distance": 2.4, "period": 0.030, "color": (0.65, 0.60, 0.55)},
            {"radius": 0.16, "distance": 3.6, "period": 0.087, "color": (0.60, 0.58, 0.52)},
        ],
        "info": "Dist: 1.52 AU  |  Period: 687 days  |  R: 3,390 km  |  Moons: 2",
        "description": (
            "The Red Planet hosts the tallest volcano in the solar system, Olympus "
            "Mons (21 km). Mars has two small irregularly shaped moons, Phobos and "
            "Deimos, likely captured asteroids."
        ),
        "facts": {
            "distance_au": 1.52,
            "orbital_period_days": 687,
            "radius_km": 3390,
            "moons": 2,
            "surface_temp": "−125 °C to 20 °C",
        },
    },
    {
        "name": "Jupiter",
        "radius": 6.5,
        "distance": 90,
        "period": 11.86,
        "color": (0.78, 0.55, 0.23),
        "hex_color": "#C78C3B",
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
        "description": (
            "The largest planet — so massive that all other planets could fit inside "
            "it. Its Great Red Spot is a storm larger than Earth that has raged for "
            "over 350 years."
        ),
        "facts": {
            "distance_au": 5.20,
            "orbital_period_days": 4333,
            "radius_km": 71492,
            "moons": 95,
            "surface_temp": "−110 °C (cloud tops)",
        },
    },
    {
        "name": "Saturn",
        "radius": 5.5,
        "distance": 130,
        "period": 29.46,
        "color": (0.89, 0.82, 0.57),
        "hex_color": "#E3D191",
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
        "description": (
            "Famous for its stunning ring system made of ice and rock. Saturn is the "
            "least dense planet — it would float on water. Its moon Titan has a thick "
            "nitrogen atmosphere and liquid methane lakes."
        ),
        "facts": {
            "distance_au": 9.58,
            "orbital_period_days": 10759,
            "radius_km": 58232,
            "moons": 146,
            "surface_temp": "−140 °C (cloud tops)",
        },
    },
    {
        "name": "Uranus",
        "radius": 3.2,
        "distance": 170,
        "period": 84.0,
        "color": (0.49, 0.91, 0.91),
        "hex_color": "#7DE8E8",
        "tilt": 97.8,
        "rot_speed": 1.4,
        "rings": True,
        "ring_color": (0.49, 0.85, 0.85),
        "ring_inner": 1.3,
        "ring_outer": 1.85,
        "moons": [
            {"radius": 0.30, "distance": 6, "period": 0.030, "color": (0.67, 0.67, 0.67)},
            {"radius": 0.38, "distance": 9, "period": 0.050, "color": (0.72, 0.72, 0.72)},
        ],
        "info": "Dist: 19.2 AU  |  Period: 84 yrs  |  R: 25,362 km  |  Moons: 28",
        "description": (
            "An ice giant that rotates on its side with an axial tilt of 97.8°, "
            "likely caused by a massive collision. Its faint rings were only "
            "discovered in 1977."
        ),
        "facts": {
            "distance_au": 19.2,
            "orbital_period_days": 30687,
            "radius_km": 25362,
            "moons": 28,
            "surface_temp": "−195 °C (avg)",
        },
    },
    {
        "name": "Neptune",
        "radius": 3.0,
        "distance": 210,
        "period": 164.8,
        "color": (0.25, 0.33, 0.73),
        "hex_color": "#4055BB",
        "tilt": 28.3,
        "rot_speed": 1.5,
        "rings": False,
        "moons": [
            {"radius": 0.45, "distance": 7, "period": 0.085, "color": (0.87, 0.87, 0.87)},
        ],
        "info": "Dist: 30.1 AU  |  Period: 165 yrs  |  R: 24,622 km  |  Moons: 16",
        "description": (
            "The windiest planet with storms reaching 2,100 km/h. Neptune was the "
            "first planet predicted mathematically before it was observed. Its moon "
            "Triton orbits in the opposite direction to Neptune's rotation."
        ),
        "facts": {
            "distance_au": 30.1,
            "orbital_period_days": 60190,
            "radius_km": 24622,
            "moons": 16,
            "surface_temp": "−200 °C (avg)",
        },
    },
]
