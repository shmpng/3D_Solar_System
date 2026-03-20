// planets-data.js — mirrors backend/planets.py for the web dashboard

const PLANETS_DATA = [
  {
    name: "Mercury", color: "#B8B8B8",
    info: "0.39 AU  |  88 days  |  2,439 km radius",
    description: "The smallest planet and closest to the Sun. Mercury has almost no atmosphere, leading to extreme temperature swings from 430 °C by day to −180 °C at night.",
    facts: { "Distance": "0.39 AU", "Period": "88 days", "Radius": "2,439 km", "Moons": "0", "Temp": "−180 °C to 430 °C" },
    hasMoons: false, hasRings: false,
  },
  {
    name: "Venus", color: "#E8CC9F",
    info: "0.72 AU  |  225 days  |  6,052 km radius",
    description: "Often called Earth's twin due to similar size, but with a runaway greenhouse effect making it the hottest planet at 465 °C. It rotates backwards compared to most planets.",
    facts: { "Distance": "0.72 AU", "Period": "225 days", "Radius": "6,052 km", "Moons": "0", "Temp": "465 °C (avg)" },
    hasMoons: false, hasRings: false,
  },
  {
    name: "Earth", color: "#4A8FD9",
    info: "1.00 AU  |  365 days  |  6,371 km radius",
    description: "Our home — the only known planet to harbour life. 71% of its surface is covered by liquid water, and a protective magnetic field shields it from harmful solar radiation.",
    facts: { "Distance": "1.00 AU", "Period": "365 days", "Radius": "6,371 km", "Moons": "1", "Temp": "−88 °C to 58 °C" },
    hasMoons: true, hasRings: false,
  },
  {
    name: "Mars", color: "#C24510",
    info: "1.52 AU  |  687 days  |  3,390 km radius",
    description: "The Red Planet hosts the tallest volcano in the solar system, Olympus Mons (21 km). Mars has two small moons — Phobos and Deimos — likely captured asteroids.",
    facts: { "Distance": "1.52 AU", "Period": "687 days", "Radius": "3,390 km", "Moons": "2", "Temp": "−125 °C to 20 °C" },
    hasMoons: true, hasRings: false,
  },
  {
    name: "Jupiter", color: "#C78C3B",
    info: "5.20 AU  |  11.9 yrs  |  71,492 km radius",
    description: "The largest planet — so massive that all others could fit inside it. Its Great Red Spot is a storm larger than Earth that has raged for over 350 years.",
    facts: { "Distance": "5.20 AU", "Period": "11.9 yrs", "Radius": "71,492 km", "Moons": "95", "Temp": "−110 °C (clouds)" },
    hasMoons: true, hasRings: false,
  },
  {
    name: "Saturn", color: "#E3D191",
    info: "9.58 AU  |  29.5 yrs  |  58,232 km radius",
    description: "Famous for its stunning ring system made of ice and rock. Saturn is the least dense planet — it would float on water. Its moon Titan has a thick nitrogen atmosphere.",
    facts: { "Distance": "9.58 AU", "Period": "29.5 yrs", "Radius": "58,232 km", "Moons": "146", "Temp": "−140 °C (clouds)" },
    hasMoons: true, hasRings: true,
  },
  {
    name: "Uranus", color: "#7DE8E8",
    info: "19.2 AU  |  84 yrs  |  25,362 km radius",
    description: "An ice giant rotating on its side with an axial tilt of 97.8°, likely caused by a massive ancient collision. Its faint rings were only discovered in 1977.",
    facts: { "Distance": "19.2 AU", "Period": "84 yrs", "Radius": "25,362 km", "Moons": "28", "Temp": "−195 °C (avg)" },
    hasMoons: true, hasRings: true,
  },
  {
    name: "Neptune", color: "#4055BB",
    info: "30.1 AU  |  165 yrs  |  24,622 km radius",
    description: "The windiest planet with storms reaching 2,100 km/h. Neptune was the first planet predicted mathematically before observation. Its moon Triton orbits in reverse.",
    facts: { "Distance": "30.1 AU", "Period": "165 yrs", "Radius": "24,622 km", "Moons": "16", "Temp": "−200 °C (avg)" },
    hasMoons: true, hasRings: false,
  },
];
