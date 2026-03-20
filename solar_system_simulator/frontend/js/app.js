// app.js — Solar System Dashboard interactions

// ── Starfield ──────────────────────────────────────────────────────────────
(function initStarfield() {
  const canvas = document.getElementById('starfield');
  const ctx    = canvas.getContext('2d');
  let stars    = [];
  let W, H;

  function resize() {
    W = canvas.width  = window.innerWidth;
    H = canvas.height = window.innerHeight;
  }

  function createStars(count = 280) {
    stars = [];
    for (let i = 0; i < count; i++) {
      const temp = Math.random();
      let color;
      if      (temp < 0.10) color = 'rgba(160,190,255,';
      else if (temp < 0.25) color = 'rgba(240,240,255,';
      else if (temp < 0.65) color = 'rgba(255,255,240,';
      else if (temp < 0.85) color = 'rgba(255,230,180,';
      else                  color = 'rgba(255,170,120,';
      stars.push({
        x: Math.random() * window.innerWidth,
        y: Math.random() * window.innerHeight,
        r: Math.random() * 1.2 + 0.2,
        alpha: Math.random() * 0.6 + 0.2,
        twinkle: Math.random() * 0.02 + 0.005,
        phase: Math.random() * Math.PI * 2,
        color,
      });
    }
  }

  let frame = 0;
  function draw() {
    ctx.clearRect(0, 0, W, H);
    frame += 0.016;
    stars.forEach(s => {
      const a = s.alpha + Math.sin(frame * s.twinkle * 60 + s.phase) * 0.15;
      ctx.beginPath();
      ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
      ctx.fillStyle = s.color + Math.max(0.05, a) + ')';
      ctx.fill();
    });
    requestAnimationFrame(draw);
  }

  window.addEventListener('resize', () => { resize(); createStars(); });
  resize();
  createStars();
  draw();
})();


// ── CSS Orrery ─────────────────────────────────────────────────────────────
(function buildOrrery() {
  const container = document.getElementById('orrery');
  if (!container) return;

  // Sun
  const sun = document.createElement('div');
  sun.className = 'orrery-sun';
  container.appendChild(sun);

  // Planets: [size_px, orbit_px, color, duration_s]
  const orbitDefs = [
    [5,  52,  '#B8B8B8', 4],
    [7,  76,  '#E8CC9F', 7],
    [8,  104, '#4A8FD9', 11],
    [6,  132, '#C24510', 18],
    [20, 178, '#C78C3B', 35],
    [17, 226, '#E3D191', 65],
    [12, 270, '#7DE8E8', 110],
    [11, 310, '#4055BB', 170],
  ];

  orbitDefs.forEach(([pSize, orbitD, color, dur]) => {
    const ring = document.createElement('div');
    ring.className = 'orbit-ring';
    const d = orbitD * 2;
    ring.style.cssText = `
      width: ${d}px; height: ${d}px;
      top:  calc(50% - ${orbitD}px);
      left: calc(50% - ${orbitD}px);
      animation-duration: ${dur}s;
    `;
    const planet = document.createElement('div');
    planet.className = 'orbit-planet';
    planet.style.cssText = `
      width: ${pSize}px; height: ${pSize}px;
      background: radial-gradient(circle at 35% 35%, white, ${color});
      box-shadow: 0 0 ${pSize * 1.5}px ${color};
      margin-left: -${pSize / 2}px;
    `;
    ring.appendChild(planet);
    container.appendChild(ring);
  });
})();


// ── Planet cards ───────────────────────────────────────────────────────────
(function buildPlanetCards() {
  const grid = document.getElementById('planetGrid');
  if (!grid) return;

  PLANETS_DATA.forEach((p, idx) => {
    const card = document.createElement('div');
    card.className = 'planet-card';
    card.style.setProperty('--card-color', p.color);

    const badges = [];
    if (p.hasMoons)  badges.push('Has Moons');
    if (p.hasRings)  badges.push('Has Rings');

    card.innerHTML = `
      <div class="card-top">
        <div class="card-dot" style="background:radial-gradient(circle at 35% 35%, white, ${p.color}); --card-color:${p.color}"></div>
        <div>
          <div class="card-name">${p.name.toUpperCase()}</div>
        </div>
      </div>
      <div class="card-info">${p.info}</div>
      ${badges.map(b => `<span class="card-badge">${b}</span>`).join(' ')}
    `;

    card.addEventListener('click', () => openModal(p));
    grid.appendChild(card);

    // Staggered fade-in
    card.style.opacity = '0';
    card.style.transform = 'translateY(20px)';
    card.style.transition = `opacity 0.5s ${idx * 0.07}s, transform 0.5s ${idx * 0.07}s`;
    setTimeout(() => {
      card.style.opacity = '1';
      card.style.transform = 'translateY(0)';
    }, 100);
  });
})();


// ── Modal ──────────────────────────────────────────────────────────────────
const overlay    = document.getElementById('modalOverlay');
const modalClose = document.getElementById('modalClose');
const modalName  = document.getElementById('modalName');
const modalDesc  = document.getElementById('modalDesc');
const modalFacts = document.getElementById('modalFacts');
const modalDot   = document.getElementById('modalDot');

function openModal(planet) {
  modalDot.style.background  = `radial-gradient(circle at 35% 35%, white, ${planet.color})`;
  modalDot.style.setProperty('--modal-color', planet.color);
  document.querySelector('.modal').style.setProperty('--modal-color', planet.color);
  modalName.textContent = planet.name.toUpperCase();
  modalDesc.textContent = planet.description;
  modalFacts.innerHTML  = Object.entries(planet.facts).map(([k, v]) => `
    <div class="fact-item">
      <div class="fact-label">${k}</div>
      <div class="fact-value">${v}</div>
    </div>
  `).join('');
  overlay.classList.add('open');
  document.body.style.overflow = 'hidden';
}

function closeModal() {
  overlay.classList.remove('open');
  document.body.style.overflow = '';
}

modalClose.addEventListener('click', closeModal);
overlay.addEventListener('click', e => { if (e.target === overlay) closeModal(); });
document.addEventListener('keydown', e => { if (e.key === 'Escape') closeModal(); });


// ── Active nav link on scroll ──────────────────────────────────────────────
const sections = document.querySelectorAll('section[id], header[id]');
const navLinks  = document.querySelectorAll('.nav-links a');

const observer = new IntersectionObserver(entries => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      navLinks.forEach(a => {
        a.classList.toggle('active', a.getAttribute('href') === '#' + entry.target.id);
      });
    }
  });
}, { threshold: 0.4 });

sections.forEach(s => observer.observe(s));
