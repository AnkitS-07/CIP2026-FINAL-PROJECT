"""
STELLAR MINDS — A Space Quiz Adventure

A polished, animated space exploration quiz game where players
travel through 5 galaxies, answering science & space questions
to collect stars and unlock new worlds. Features procedural
star-field animations, multiple screens, file-based high scores,
dynamic difficulty, and smooth Tkinter UI.
"""

import tkinter as tk
from tkinter import font as tkfont
import random
import math
import time
import json
import os
import sys


# CONSTANTS & CONFIGURATION
WINDOW_W = 900
WINDOW_H = 650

# Color Palette — Deep Space Theme
C_BG         = "#050a1a"   # near-black navy
C_PANEL      = "#0d1b36"   # dark navy panel
C_ACCENT1    = "#7b61ff"   # electric violet
C_ACCENT2    = "#00e5ff"   # cyan glow
C_GOLD       = "#ffd700"   # star gold
C_GREEN      = "#39ff14"   # neon green (correct)
C_RED        = "#ff4444"   # neon red (wrong)
C_TEXT       = "#e8eaf6"   # soft white text
C_SUBTEXT    = "#90a4ae"   # muted blue-grey
C_PLANET     = ["#ff6b6b", "#ffa07a", "#48dbfb", "#ff9ff3", "#54a0ff"]

SCORES_FILE  = "scores/high_scores.json"
FONT_TITLE   = ("Courier New", 32, "bold")
FONT_LARGE   = ("Courier New", 18, "bold")
FONT_MED     = ("Courier New", 13)
FONT_SMALL   = ("Courier New", 11)
FONT_MONO    = ("Courier New", 14, "bold")

# Galaxy / Level names
GALAXIES = [
    {"name": "Andromeda",    "color": "#7b61ff", "emoji": "🌌"},
    {"name": "Triangulum",   "color": "#00e5ff", "emoji": "🔷"},
    {"name": "Whirlpool",    "color": "#ff9ff3", "emoji": "🌀"},
    {"name": "Sombrero",     "color": "#ffd700", "emoji": "🎩"},
    {"name": "Black Eye",    "color": "#ff4444", "emoji": "👁️"},
]

# QUESTION BANK  (40 questions across 5 difficulty tiers)
QUESTIONS = [
    # --- Galaxy 1: Andromeda (Easy) ---
    {"q": "What is the closest star to Earth (besides the Sun)?",
     "opts": ["Proxima Centauri", "Betelgeuse", "Sirius", "Vega"],
     "ans": 0, "galaxy": 0, "fact": "Proxima Centauri is just 4.24 light-years away!"},

    {"q": "How many planets are in our Solar System?",
     "opts": ["7", "8", "9", "10"],
     "ans": 1, "galaxy": 0, "fact": "Pluto was reclassified as a dwarf planet in 2006."},

    {"q": "What is the largest planet in the Solar System?",
     "opts": ["Saturn", "Neptune", "Uranus", "Jupiter"],
     "ans": 3, "galaxy": 0, "fact": "Jupiter's Great Red Spot is a storm larger than Earth!"},

    {"q": "What type of star is our Sun?",
     "opts": ["Red Dwarf", "Blue Giant", "Yellow Dwarf", "White Dwarf"],
     "ans": 2, "galaxy": 0, "fact": "Our Sun is a G-type main-sequence star (G2V)."},

    {"q": "Which planet is known as the Red Planet?",
     "opts": ["Venus", "Mars", "Mercury", "Jupiter"],
     "ans": 1, "galaxy": 0, "fact": "Mars gets its red color from iron oxide (rust) on its surface."},

    {"q": "What is the name of Earth's natural satellite?",
     "opts": ["Europa", "Titan", "The Moon", "Phobos"],
     "ans": 2, "galaxy": 0, "fact": "The Moon is about 384,400 km from Earth on average."},

    {"q": "What force keeps planets in orbit around the Sun?",
     "opts": ["Magnetism", "Friction", "Gravity", "Electricity"],
     "ans": 2, "galaxy": 0, "fact": "Gravity is described by Newton's Law of Universal Gravitation."},

    {"q": "What is a light-year?",
     "opts": ["Time light takes to reach Earth", "Distance light travels in one year",
               "Speed of light", "A year on a distant planet"],
     "ans": 1, "galaxy": 0, "fact": "One light-year equals about 9.46 trillion kilometres!"},

    # --- Galaxy 2: Triangulum (Medium-Easy) ---
    {"q": "Which planet has the most moons in our Solar System?",
     "opts": ["Jupiter", "Saturn", "Uranus", "Neptune"],
     "ans": 1, "galaxy": 1, "fact": "Saturn has over 140 confirmed moons as of 2023!"},

    {"q": "What is the name of the galaxy we live in?",
     "opts": ["Andromeda", "Triangulum", "Milky Way", "Sombrero"],
     "ans": 2, "galaxy": 1, "fact": "The Milky Way is a barred spiral galaxy containing 200–400 billion stars."},

    {"q": "What is a neutron star?",
     "opts": ["A star with no protons", "The collapsed core of a massive star",
               "A planet made of neutrons", "A star in a binary system"],
     "ans": 1, "galaxy": 1, "fact": "Neutron stars are so dense a teaspoon would weigh ~1 billion tons!"},

    {"q": "Which space telescope was launched in 1990 and revolutionized astronomy?",
     "opts": ["James Webb", "Chandra", "Hubble", "Spitzer"],
     "ans": 2, "galaxy": 1, "fact": "Hubble has made over 1.5 million observations in its lifetime."},

    {"q": "What is the asteroid belt?",
     "opts": ["A ring around Saturn", "A region between Mars and Jupiter",
               "A belt of comets", "A magnetic field around Earth"],
     "ans": 1, "galaxy": 1, "fact": "The asteroid belt contains millions of rocky objects orbiting the Sun."},

    {"q": "What phenomenon causes a solar eclipse?",
     "opts": ["The Moon passes between the Sun and Earth",
               "Earth passes between the Sun and Moon",
               "A planet blocks the Sun", "Sunspots"],
     "ans": 0, "galaxy": 1, "fact": "A total solar eclipse can last up to about 7 minutes 32 seconds."},

    {"q": "What is the speed of light in a vacuum?",
     "opts": ["200,000 km/s", "300,000 km/s", "150,000 km/s", "500,000 km/s"],
     "ans": 1, "galaxy": 1, "fact": "Light travels at exactly 299,792,458 metres per second."},

    {"q": "What is the Kuiper Belt?",
     "opts": ["A region of asteroids near Mars", "A ring around Jupiter",
               "A region of icy bodies beyond Neptune", "A belt of gas clouds"],
     "ans": 2, "galaxy": 1, "fact": "Pluto is one of the largest known Kuiper Belt objects."},

    # --- Galaxy 3: Whirlpool (Medium) ---
    {"q": "What is a pulsar?",
     "opts": ["A pulsating quasar", "A rapidly rotating neutron star emitting radiation",
               "A type of black hole", "A variable star"],
     "ans": 1, "galaxy": 2, "fact": "Pulsars were first thought to be alien signals — nicknamed 'LGM-1'!"},

    {"q": "What spacecraft first reached interstellar space?",
     "opts": ["Pioneer 10", "New Horizons", "Voyager 1", "Cassini"],
     "ans": 2, "galaxy": 2, "fact": "Voyager 1 left the heliosphere in 2012, over 35 years after launch."},

    {"q": "What causes the Northern Lights (Aurora Borealis)?",
     "opts": ["Moonlight reflecting off ice", "Solar wind interacting with Earth's magnetic field",
               "Light from the Milky Way", "Volcanic gases"],
     "ans": 1, "galaxy": 2, "fact": "Auroras also occur on Jupiter and Saturn!"},

    {"q": "What is the Chandrasekhar limit?",
     "opts": ["Max speed a spacecraft can reach", "Max mass of a white dwarf star (~1.4 solar masses)",
               "Min mass to form a black hole", "Distance light travels in a year"],
     "ans": 1, "galaxy": 2, "fact": "Beyond this limit, a white dwarf collapses into a neutron star."},

    {"q": "Which moon of Jupiter is thought to have a subsurface ocean?",
     "opts": ["Io", "Ganymede", "Callisto", "Europa"],
     "ans": 3, "galaxy": 2, "fact": "Europa is one of the best candidates for extraterrestrial life!"},

    {"q": "What is a supernova?",
     "opts": ["A very bright comet", "The explosion of a massive star at end of life",
               "Two galaxies colliding", "A solar flare"],
     "ans": 1, "galaxy": 2, "fact": "A supernova can outshine an entire galaxy for weeks!"},

    {"q": "What is dark matter?",
     "opts": ["Invisible black holes", "Matter that doesn't emit light but exerts gravity",
               "Anti-matter", "Compressed gas clouds"],
     "ans": 1, "galaxy": 2, "fact": "Dark matter makes up ~27% of the universe — but we can't see it directly."},

    {"q": "What is the Oort Cloud?",
     "opts": ["A cloud of gas near the Sun", "A hypothetical sphere of icy objects far beyond Pluto",
               "A nebula in Andromeda", "Saturn's atmosphere"],
     "ans": 1, "galaxy": 2, "fact": "Long-period comets are thought to originate in the Oort Cloud."},

    # --- Galaxy 4: Sombrero (Hard) ---
    {"q": "What is the Schwarzschild radius?",
     "opts": ["The orbit radius of Saturn", "The radius at which escape velocity equals light speed",
               "The radius of the Sun", "The event horizon of a neutron star"],
     "ans": 1, "galaxy": 3, "fact": "Earth's Schwarzschild radius is about 9 millimetres!"},

    {"q": "What does the Hertzsprung-Russell diagram plot?",
     "opts": ["Star mass vs. radius", "Star luminosity vs. surface temperature",
               "Star age vs. speed", "Orbital period vs. distance"],
     "ans": 1, "galaxy": 3, "fact": "The H-R diagram reveals stellar life cycles and evolution paths."},

    {"q": "What is gravitational lensing?",
     "opts": ["A telescope that uses gravity", "The bending of light around massive objects",
               "A type of black hole", "Saturn's ring effect"],
     "ans": 1, "galaxy": 3, "fact": "Einstein predicted gravitational lensing as part of General Relativity."},

    {"q": "What is redshift in cosmology?",
     "opts": ["Stars turning red with age", "Light stretched to longer wavelengths as objects move away",
               "Red light from Mars", "Solar flare radiation"],
     "ans": 1, "galaxy": 3, "fact": "Edwin Hubble used redshift to prove galaxies are moving apart."},

    {"q": "Which law states that planets sweep equal areas in equal times?",
     "opts": ["Newton's Second Law", "Kepler's Second Law",
               "Hubble's Law", "Einstein's Field Equations"],
     "ans": 1, "galaxy": 3, "fact": "Kepler's three laws of planetary motion revolutionised astronomy in 1609."},

    {"q": "What is the cosmic microwave background (CMB)?",
     "opts": ["Background radiation from stars", "Radiation left over from the Big Bang",
               "Radiation from black holes", "Microwave signals from pulsars"],
     "ans": 1, "galaxy": 3, "fact": "The CMB was discovered accidentally by Penzias & Wilson in 1965."},

    {"q": "What is the Fermi Paradox about?",
     "opts": ["Why Fermi left NASA", "Why we haven't found evidence of alien civilisations",
               "How nuclear fusion works", "The paradox of time travel"],
     "ans": 1, "galaxy": 3, "fact": "Enrico Fermi famously asked: 'Where is everybody?'"},

    {"q": "What is the escape velocity from Earth's surface?",
     "opts": ["7.9 km/s", "11.2 km/s", "17.8 km/s", "5.4 km/s"],
     "ans": 1, "galaxy": 3, "fact": "Rockets must reach ~11.2 km/s to break free from Earth's gravity."},

    # --- Galaxy 5: Black Eye (Expert) ---
    {"q": "What is a quasar?",
     "opts": ["A quasi-stellar radio source powered by a supermassive black hole",
               "A type of asteroid", "A binary star system", "A type of nebula"],
     "ans": 0, "galaxy": 4, "fact": "Quasars are the brightest objects in the universe, visible from billions of light-years away."},

    {"q": "What is the Big Rip theory?",
     "opts": ["Galaxies tearing apart stars", "Dark energy eventually tearing apart all matter",
               "Black holes ripping spacetime", "Neutron star collision"],
     "ans": 1, "galaxy": 4, "fact": "In the Big Rip scenario, even atomic nuclei could eventually be torn apart."},

    {"q": "What does the Drake Equation estimate?",
     "opts": ["Drake's Law of Motion", "Number of communicating civilisations in the galaxy",
               "Distance to the edge of the universe", "Mass of a neutron star"],
     "ans": 1, "galaxy": 4, "fact": "Frank Drake formulated this equation in 1961 at the first SETI conference."},

    {"q": "What is Hawking Radiation?",
     "opts": ["Radiation from Stephen Hawking's telescope",
               "Thermal radiation theorised to be emitted by black holes",
               "Radiation from the Sun's corona", "Pulsar emissions"],
     "ans": 1, "galaxy": 4, "fact": "If Hawking Radiation is real, black holes slowly evaporate over trillions of years."},

    {"q": "What is the holographic principle?",
     "opts": ["Projecting star maps in 3D", "The idea that 3D space may be encoded on a 2D surface",
               "A telescope imaging technique", "A theory about mirror galaxies"],
     "ans": 1, "galaxy": 4, "fact": "The holographic principle connects gravity, quantum mechanics, and information theory."},

    {"q": "What was the first direct image of a black hole?",
     "opts": ["Sagittarius A* in the Milky Way", "M87* in the Virgo Galaxy",
               "Cygnus X-1", "GW150914"],
     "ans": 1, "galaxy": 4, "fact": "The Event Horizon Telescope captured M87*'s image in 2019. Katie Bouman led the algorithm!"},

    {"q": "What is spacetime curvature caused by, in General Relativity?",
     "opts": ["Electric charge", "Mass-energy content", "Magnetic fields", "Temperature"],
     "ans": 1, "galaxy": 4, "fact": "Einstein's field equations link spacetime geometry to the distribution of mass and energy."},

    {"q": "What is the Planck length?",
     "opts": ["The length of Max Planck's telescope", "The smallest meaningful length (~1.6 × 10⁻³⁵ m)",
               "The wavelength of gamma rays", "The radius of a proton"],
     "ans": 1, "galaxy": 4, "fact": "At the Planck scale, quantum gravity effects become dominant — our physics breaks down."},
]

# HIGH SCORE UTILITIES
def ensure_scores_dir():
    """Create the scores directory if it doesn't exist."""
    os.makedirs("scores", exist_ok=True)

def load_high_scores():
    """Load high scores from JSON file. Returns a list of dicts."""
    ensure_scores_dir()
    if not os.path.exists(SCORES_FILE):
        return []
    try:
        with open(SCORES_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

def save_high_score(name, score, galaxy_reached):
    """Append a new score entry and keep only top 10."""
    scores = load_high_scores()
    entry = {
        "name": name.strip() or "Explorer",
        "score": score,
        "galaxy": galaxy_reached,
        "date": time.strftime("%Y-%m-%d")
    }
    scores.append(entry)
    scores.sort(key=lambda x: x["score"], reverse=True)
    scores = scores[:10]  # Keep top 10
    ensure_scores_dir()
    with open(SCORES_FILE, "w") as f:
        json.dump(scores, f, indent=2)


# STAR FIELD — Procedural animated background
class StarField:
    """Generates and animates a parallax star field on a Canvas."""

    def __init__(self, canvas, width, height, num_stars=180):
        self.canvas = canvas
        self.width  = width
        self.height = height
        self.stars  = []
        self._create_stars(num_stars)

    def _create_stars(self, n):
        """Initialise stars with random positions, sizes, speeds, brightness."""
        for _ in range(n):
            x     = random.uniform(0, self.width)
            y     = random.uniform(0, self.height)
            size  = random.choice([1, 1, 1, 2, 2, 3])
            speed = size * 0.15 + random.uniform(0, 0.1)
            alpha = random.randint(150, 255)
            color = random.choice(["#ffffff", "#cceeff", "#ffeebb", "#e0e0ff"])
            oid   = self.canvas.create_oval(
                x - size, y - size, x + size, y + size,
                fill=color, outline="")
            self.stars.append({
                "id": oid, "x": x, "y": y,
                "size": size, "speed": speed, "color": color
            })

    def update(self):
        """Drift stars downward (parallax scroll); wrap at bottom."""
        for s in self.stars:
            s["y"] += s["speed"]
            if s["y"] > self.height + 4:
                s["y"] = random.uniform(-10, 0)
                s["x"] = random.uniform(0, self.width)
            sz = s["size"]
            self.canvas.coords(s["id"],
                s["x"] - sz, s["y"] - sz,
                s["x"] + sz, s["y"] + sz)

# ANIMATED PLANET — drawn procedurally
class AnimatedPlanet:
    """Draws a glowing planet with a ring, orbiting a point."""

    def __init__(self, canvas, cx, cy, radius, color, has_ring=False):
        self.canvas   = canvas
        self.cx       = cx
        self.cy       = cy
        self.radius   = radius
        self.color    = color
        self.has_ring = has_ring
        self.angle    = 0
        self.items    = []
        self._draw()

    def _glow_color(self, base, step):
        """Return a slightly transparent outer glow color."""
        return base

    def _draw(self):
        """Initial draw of planet, glow, and optional ring."""
        r = self.radius
        cx, cy = self.cx, self.cy

        # Glow layers
        for i in range(4, 0, -1):
            gr = r + i * 5
            glow = self.canvas.create_oval(
                cx - gr, cy - gr, cx + gr, cy + gr,
                fill="", outline=self.color,
                width=1)
            self.items.append(glow)

        # Ring (behind planet)
        if self.has_ring:
            rw = r * 1.8
            rh = r * 0.35
            ring = self.canvas.create_oval(
                cx - rw, cy - rh, cx + rw, cy + rh,
                outline=self.color, width=3, fill="")
            self.items.append(ring)

        # Planet body
        body = self.canvas.create_oval(
            cx - r, cy - r, cx + r, cy + r,
            fill=self.color, outline="#ffffff", width=1)
        self.items.append(body)

        # Highlight spot
        hr = r // 4
        hl = self.canvas.create_oval(
            cx - r//2 - hr, cy - r//2 - hr,
            cx - r//2 + hr, cy - r//2 + hr,
            fill="#ffffff", outline="", stipple="gray50")
        self.items.append(hl)

    def pulse(self):
        """Subtly resize glow to create a breathing effect."""
        self.angle = (self.angle + 2) % 360
        scale = 1 + 0.04 * math.sin(math.radians(self.angle))
        r  = self.radius * scale
        cx, cy = self.cx, self.cy
        # Update glow rings (first 4 items)
        for i, item in enumerate(self.items[:4]):
            gr = r + (4 - i) * 5
            self.canvas.coords(item,
                cx - gr, cy - gr, cx + gr, cy + gr)


# PARTICLE BURST — for correct/wrong answer feedback
class ParticleBurst:
    """Spawns animated particles at (cx, cy) for visual feedback."""

    def __init__(self, canvas, cx, cy, color, n=20):
        self.canvas = canvas
        self.particles = []
        for _ in range(n):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(2, 7)
            size  = random.randint(3, 7)
            life  = random.randint(18, 32)
            oid   = canvas.create_oval(
                cx - size, cy - size, cx + size, cy + size,
                fill=color, outline="")
            self.particles.append({
                "id": oid,
                "vx": math.cos(angle) * speed,
                "vy": math.sin(angle) * speed,
                "life": life, "max_life": life,
                "size": size, "cx": cx, "cy": cy
            })

    def update(self):
        """Move and fade particles. Returns True while still alive."""
        alive = False
        for p in self.particles:
            if p["life"] <= 0:
                self.canvas.delete(p["id"])
                continue
            p["cx"] += p["vx"]
            p["cy"] += p["vy"]
            p["vy"] += 0.3  # gravity
            p["life"] -= 1
            alive = True
            alpha = p["life"] / p["max_life"]
            s = max(1, int(p["size"] * alpha))
            self.canvas.coords(p["id"],
                p["cx"] - s, p["cy"] - s,
                p["cx"] + s, p["cy"] + s)
        return alive

    def destroy(self):
        for p in self.particles:
            self.canvas.delete(p["id"])


# MAIN APPLICATION CLASS
class StellarMindsApp:
    """
    Main application controller.
    Manages screens: Home → Name Entry → Game → Results → Leaderboard
    """

    def __init__(self, root):
        self.root  = root
        self.root.title("🌌 Stellar Minds — Space Quiz Adventure")
        self.root.geometry(f"{WINDOW_W}x{WINDOW_H}")
        self.root.resizable(False, False)
        self.root.configure(bg=C_BG)

        # Game state
        self.player_name     = "Explorer"
        self.score           = 0
        self.lives           = 3
        self.current_q_idx   = 0
        self.galaxy_idx      = 0
        self.q_in_galaxy     = 0    # questions answered in this galaxy
        self.questions       = []   # shuffled question pool
        self.selected_answer = None
        self.answered        = False
        self.streak          = 0
        self.time_bonus      = 0
        self.q_start_time    = 0

        # UI state
        self.particles       = []
        self.star_field      = None
        self.planet          = None
        self.anim_id         = None
        self.timer_id        = None
        self.time_left       = 15
        self.timer_arc_id    = None

        # Canvas (full-window drawing surface)
        self.canvas = tk.Canvas(
            root, width=WINDOW_W, height=WINDOW_H,
            bg=C_BG, highlightthickness=0)
        self.canvas.pack()

        self._prepare_questions()
        self._show_home_screen()

    # QUESTION MANAGEMENT
    def _prepare_questions(self):
        """Shuffle questions within each galaxy tier."""
        by_galaxy = [[] for _ in range(5)]
        for q in QUESTIONS:
            by_galaxy[q["galaxy"]].append(q)
        for tier in by_galaxy:
            random.shuffle(tier)
        # 8 questions per galaxy, flattened
        self.questions = []
        for tier in by_galaxy:
            self.questions.extend(tier[:8])

    def _get_current_question(self):
        """Return the current question dict, or None if game over."""
        if self.current_q_idx < len(self.questions):
            return self.questions[self.current_q_idx]
        return None

    # SCREEN MANAGEMENT
    def _clear_canvas(self):
        """Remove all canvas items and stop animations."""
        if self.anim_id:
            self.root.after_cancel(self.anim_id)
            self.anim_id = None
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None
        self.canvas.delete("all")
        self.star_field = None
        self.planet = None
        self.particles = []

    def _start_starfield(self, num_stars=150):
        """Initialise the animated star field."""
        self.star_field = StarField(self.canvas, WINDOW_W, WINDOW_H, num_stars)


    #  HOME SCREEN

    def _show_home_screen(self):
        """Draw the animated home / title screen."""
        self._clear_canvas()
        self._start_starfield(200)

        # Planet decoration
        self.planet = AnimatedPlanet(
            self.canvas, WINDOW_W - 180, 200, 90,
            random.choice(C_PLANET), has_ring=True)

        # Title
        self.canvas.create_text(
            WINDOW_W // 2, 120,
            text="✦ STELLAR MINDS ✦",
            font=("Courier New", 38, "bold"),
            fill=C_ACCENT1)
        self.canvas.create_text(
            WINDOW_W // 2, 168,
            text="— A Space Quiz Adventure —",
            font=FONT_MED, fill=C_ACCENT2)

        # Tagline
        self.canvas.create_text(
            WINDOW_W // 2, 218,
            text="Journey through 5 galaxies. Answer 40 cosmic questions.",
            font=FONT_SMALL, fill=C_SUBTEXT)

        # Galaxy map preview
        self._draw_galaxy_map_preview(280)

        # Buttons
        self._draw_button(WINDOW_W // 2, 490, "▶  START EXPEDITION",
                          C_ACCENT1, self._show_name_entry)
        self._draw_button(WINDOW_W // 2, 550, "🏆  LEADERBOARD",
                          C_ACCENT2, self._show_leaderboard)
        self._draw_button(WINDOW_W // 2, 608, "❓  HOW TO PLAY",
                          C_SUBTEXT, self._show_instructions)

        # Version / footer
        self.canvas.create_text(
            WINDOW_W - 12, WINDOW_H - 10,
            text="v1.0 | Code in Place 2025",
            font=("Courier New", 9), fill=C_SUBTEXT, anchor="se")

        self._animate_home()

    def _draw_galaxy_map_preview(self, y_start):
        """Draw 5 galaxy nodes connected by a dotted path."""
        spacing = WINDOW_W // 6
        for i, gal in enumerate(GALAXIES):
            x = spacing + i * spacing
            y = y_start + (20 if i % 2 == 0 else -20)
            r = 22
            self.canvas.create_oval(
                x - r, y - r, x + r, y + r,
                fill=C_PANEL, outline=gal["color"], width=2)
            self.canvas.create_text(x, y, text=str(i + 1),
                font=("Courier New", 12, "bold"), fill=gal["color"])
            self.canvas.create_text(x, y + r + 14,
                text=gal["name"], font=("Courier New", 9), fill=C_SUBTEXT)
            # Dashed connector line
            if i < 4:
                nx = spacing + (i + 1) * spacing
                ny = y_start + (20 if (i + 1) % 2 == 0 else -20)
                for t in [0.2, 0.4, 0.6, 0.8]:
                    px = x + (nx - x) * t
                    py = y + (ny - y) * t
                    self.canvas.create_oval(
                        px - 2, py - 2, px + 2, py + 2,
                        fill=C_SUBTEXT, outline="")

    def _animate_home(self):
        """Main animation loop for home screen."""
        if self.star_field:
            self.star_field.update()
        if self.planet:
            self.planet.pulse()
        self.anim_id = self.root.after(30, self._animate_home)

    #  NAME ENTRY SCREEN

    def _show_name_entry(self):
        """Simple name entry before starting the game."""
        self._clear_canvas()
        self._start_starfield(120)

        self.canvas.create_text(WINDOW_W // 2, 180,
            text="ENTER YOUR CALL SIGN", font=FONT_LARGE, fill=C_ACCENT2)
        self.canvas.create_text(WINDOW_W // 2, 220,
            text="What shall the cosmos call you?",
            font=FONT_SMALL, fill=C_SUBTEXT)

        # Name entry box (using a Tkinter Entry widget overlaid)
        self._name_var = tk.StringVar(value="")
        entry_frame = tk.Frame(self.root, bg=C_PANEL,
                               highlightbackground=C_ACCENT1, highlightthickness=2)
        entry_frame.place(x=WINDOW_W//2 - 150, y=270, width=300, height=46)
        entry = tk.Entry(entry_frame, textvariable=self._name_var,
                         font=FONT_LARGE, bg=C_PANEL, fg=C_TEXT,
                         insertbackground=C_ACCENT1, bd=0,
                         justify="center")
        entry.pack(fill="both", expand=True, padx=8, pady=6)
        entry.focus_set()
        entry.bind("<Return>", lambda e: self._start_game())
        self._entry_widget = entry_frame

        self.canvas.create_text(WINDOW_W // 2, 345,
            text="(press Enter or click Launch)", font=FONT_SMALL, fill=C_SUBTEXT)

        self._draw_button(WINDOW_W // 2, 420, "🚀  LAUNCH MISSION",
                          C_ACCENT1, self._start_game)
        self._draw_button(WINDOW_W // 2, 480, "← BACK",
                          C_SUBTEXT, lambda: [entry_frame.destroy(), self._show_home_screen()])

        self._animate_name_entry()

    def _animate_name_entry(self):
        if self.star_field:
            self.star_field.update()
        self.anim_id = self.root.after(30, self._animate_name_entry)

    def _start_game(self):
        """Initialise game state and show first question."""
        name = self._name_var.get().strip()
        self.player_name = name if name else "Explorer"
        if hasattr(self, "_entry_widget"):
            self._entry_widget.destroy()

        # Reset state
        self.score         = 0
        self.lives         = 3
        self.current_q_idx = 0
        self.galaxy_idx    = 0
        self.q_in_galaxy   = 0
        self.streak        = 0
        self._prepare_questions()
        self._show_game_screen()

    #  GAME SCREEN
    def _show_game_screen(self):
        """Render the main quiz gameplay screen."""
        self._clear_canvas()
        self._start_starfield(80)

        q = self._get_current_question()
        if q is None:
            self._show_results_screen(won=True)
            return

        # Update galaxy index
        self.galaxy_idx  = q["galaxy"]
        self.answered    = False
        self.selected_answer = None

        gal  = GALAXIES[self.galaxy_idx]

        # ── Header bar ──
        self.canvas.create_rectangle(0, 0, WINDOW_W, 70, fill=C_PANEL, outline="")
        self.canvas.create_text(20, 35, text=f"🌌 Galaxy: {gal['name']}",
            font=FONT_MED, fill=gal["color"], anchor="w")

        # Score
        self._score_text = self.canvas.create_text(
            WINDOW_W // 2, 35,
            text=f"⭐ {self.score}  pts",
            font=FONT_MONO, fill=C_GOLD)

        # Lives
        lives_str = "❤️ " * self.lives + "🖤 " * (3 - self.lives)
        self.canvas.create_text(WINDOW_W - 20, 22,
            text=lives_str, font=("Courier New", 14), fill=C_RED, anchor="e")

        # Streak indicator
        if self.streak >= 2:
            self.canvas.create_text(WINDOW_W - 20, 52,
                text=f"🔥 ×{self.streak} streak!",
                font=FONT_SMALL, fill=C_GOLD, anchor="e")

        # Progress bar (questions in galaxy)
        qig_total = 8
        pct = self.q_in_galaxy / qig_total
        bw = 200
        bh = 8
        bx = WINDOW_W - 240
        by = 62
        self.canvas.create_rectangle(bx, by, bx + bw, by + bh, fill=C_PANEL)
        self.canvas.create_rectangle(bx, by, bx + int(bw * pct), by + bh,
                                     fill=gal["color"])
        self.canvas.create_text(bx - 5, by + 4,
            text=f"Q{self.q_in_galaxy + 1}/{qig_total}",
            font=FONT_SMALL, fill=C_SUBTEXT, anchor="e")

        # ── Planet decoration ──
        planet_color = gal["color"]
        self.planet = AnimatedPlanet(
            self.canvas, 80, 200, 48, planet_color,
            has_ring=(self.galaxy_idx in [1, 3]))

        # ── Question card ──
        qx, qy, qw, qh = 140, 90, 720, 140
        self._draw_panel(qx, qy, qw, qh, gal["color"])

        # Galaxy label
        self.canvas.create_text(qx + 10, qy + 10,
            text=f"✦ {gal['name'].upper()} GALAXY",
            font=("Courier New", 10, "bold"), fill=gal["color"], anchor="nw")

        # Question text (wrapped)
        wrapped = self._wrap_text(q["q"], 68)
        self.canvas.create_text(qx + qw // 2, qy + qh // 2 + 12,
            text=wrapped, font=("Courier New", 14, "bold"),
            fill=C_TEXT, width=qw - 20, justify="center")

        # ── Answer buttons ──
        opts = q["opts"]
        self._answer_buttons = []
        bstartx = 140
        bw_ans  = 335
        bh_ans  = 65
        pad     = 12
        positions = [
            (bstartx,           250),
            (bstartx + bw_ans + pad, 250),
            (bstartx,           250 + bh_ans + pad),
            (bstartx + bw_ans + pad, 250 + bh_ans + pad),
        ]
        for i, (ox, oy) in enumerate(positions):
            self._draw_answer_btn(ox, oy, bw_ans, bh_ans, i, opts[i])

        # ── Fun Fact zone (shown after answering) ──
        self._fact_panel = None
        self._fact_id    = None

        # ── Timer arc ──
        self._draw_timer_arc()
        self.time_left   = 15
        self.q_start_time = time.time()
        self._tick_timer()

        # Navigation: Next button (hidden until answered)
        self._next_btn = None

        # Start animation loop
        self._animate_game()

    def _draw_panel(self, x, y, w, h, border_color="#7b61ff", radius=12):
        """Draw a rounded-ish panel with gradient border."""
        # Shadow
        self.canvas.create_rectangle(
            x + 4, y + 4, x + w + 4, y + h + 4,
            fill="#000000", outline="")
        # Body
        self.canvas.create_rectangle(
            x, y, x + w, y + h, fill=C_PANEL, outline=border_color, width=2)

    def _draw_answer_btn(self, x, y, w, h, idx, text):
        """Draw an answer option button, binds click."""
        labels = ["A", "B", "C", "D"]
        color  = C_ACCENT2 if idx % 2 == 0 else C_ACCENT1

        # Panel
        panel = self.canvas.create_rectangle(
            x, y, x + w, y + h, fill=C_PANEL, outline=color, width=2)
        # Label badge
        badge = self.canvas.create_rectangle(
            x + 8, y + 10, x + 34, y + h - 10,
            fill=color, outline="")
        label = self.canvas.create_text(
            x + 21, y + h // 2, text=labels[idx],
            font=FONT_MONO, fill=C_BG)
        # Option text
        wrapped = self._wrap_text(text, 30)
        txt = self.canvas.create_text(
            x + 50, y + h // 2, text=wrapped,
            font=FONT_SMALL, fill=C_TEXT, anchor="w", width=w - 60)

        ids = (panel, badge, label, txt)
        self._answer_buttons.append(ids)

        # Hover effect
        for item_id in [panel, badge, label, txt]:
            self.canvas.tag_bind(item_id, "<Enter>",
                lambda e, i=idx: self._btn_hover(i, True))
            self.canvas.tag_bind(item_id, "<Leave>",
                lambda e, i=idx: self._btn_hover(i, False))
            self.canvas.tag_bind(item_id, "<Button-1>",
                lambda e, i=idx: self._select_answer(i))

    def _btn_hover(self, idx, entering):
        """Visual hover feedback."""
        if self.answered:
            return
        panel, badge, label, txt = self._answer_buttons[idx]
        color = C_ACCENT2 if idx % 2 == 0 else C_ACCENT1
        if entering:
            self.canvas.itemconfig(panel, fill="#1a2a4a")
        else:
            self.canvas.itemconfig(panel, fill=C_PANEL)

    def _draw_timer_arc(self):
        """Draw the countdown timer arc in bottom-left."""
        self._timer_cx  = 60
        self._timer_cy  = 580
        self._timer_r   = 40
        self.canvas.create_oval(
            self._timer_cx - self._timer_r, self._timer_cy - self._timer_r,
            self._timer_cx + self._timer_r, self._timer_cy + self._timer_r,
            fill=C_PANEL, outline=C_SUBTEXT, width=2)
        self._timer_arc = self.canvas.create_arc(
            self._timer_cx - self._timer_r, self._timer_cy - self._timer_r,
            self._timer_cx + self._timer_r, self._timer_cy + self._timer_r,
            start=90, extent=360, outline=C_ACCENT2, width=4, style="arc")
        self._timer_label = self.canvas.create_text(
            self._timer_cx, self._timer_cy,
            text="15", font=FONT_MONO, fill=C_ACCENT2)

    def _tick_timer(self):
        """Count down timer; auto-submit on timeout."""
        if self.answered:
            return
        frac    = self.time_left / 15
        extent  = int(360 * frac)
        color   = C_GREEN if frac > 0.5 else (C_GOLD if frac > 0.25 else C_RED)
        self.canvas.itemconfig(self._timer_arc, extent=extent, outline=color)
        self.canvas.itemconfig(self._timer_label,
                               text=str(self.time_left), fill=color)

        if self.time_left <= 0:
            self._select_answer(-1)  # -1 = timeout
            return
        self.time_left -= 1
        self.timer_id = self.root.after(1000, self._tick_timer)

    def _select_answer(self, idx):
        """Handle an answer selection (idx == -1 means timeout)."""
        if self.answered:
            return
        self.answered = True
        if self.timer_id:
            self.root.after_cancel(self.timer_id)

        q        = self._get_current_question()
        correct  = q["ans"]
        elapsed  = time.time() - self.q_start_time
        time_bonus = max(0, int((15 - elapsed) * 10))  # up to +150 pts

        if idx == correct:
            # ── CORRECT ──
            self.streak   += 1
            streak_mult    = 1 + (self.streak - 1) * 0.25  # 1.0, 1.25, 1.5, ...
            base           = 100 * (self.galaxy_idx + 1)
            pts            = int((base + time_bonus) * streak_mult)
            self.score    += pts
            self.canvas.itemconfig(self._score_text, text=f"⭐ {self.score}  pts")
            self._flash_answer(correct, True)
            self._burst_particles(correct, True)
            self._show_feedback(True, q["fact"], pts)
        else:
            # ── WRONG / TIMEOUT ──
            self.streak = 0
            self.lives -= 1
            self._flash_answer(correct, False)
            if idx >= 0:
                self._flash_answer(idx, None)   # highlight wrong choice
            label = "⏰  Time's up!" if idx == -1 else "✗  Incorrect"
            self._show_feedback(False, q["fact"], 0, label)

        # Show Next / Game-over button
        self.root.after(500, self._show_next_button)

    def _flash_answer(self, idx, is_correct):
        """Color the answer button green (correct) or red (wrong)."""
        if idx < 0 or idx >= len(self._answer_buttons):
            return
        panel, badge, label, txt = self._answer_buttons[idx]
        if is_correct is True:
            color = C_GREEN
        elif is_correct is False:
            color = C_RED
        else:
            color = "#ff8800"
        self.canvas.itemconfig(panel, outline=color, width=4)
        self.canvas.itemconfig(badge, fill=color)

    def _burst_particles(self, ans_idx, correct):
        """Emit particles from the chosen answer button position."""
        if ans_idx < 0:
            return
        positions = [
            (307, 282), (640, 282), (307, 359), (640, 359)
        ]
        if ans_idx < len(positions):
            cx, cy = positions[ans_idx]
            color  = C_GREEN if correct else C_RED
            burst  = ParticleBurst(self.canvas, cx, cy, color)
            self.particles.append(burst)

    def _show_feedback(self, correct, fact, pts, label=None):
        """Show fact panel and points popup."""
        # Points popup
        if pts > 0:
            popup = self.canvas.create_text(
                WINDOW_W // 2, 430,
                text=f"+{pts}",
                font=("Courier New", 24, "bold"), fill=C_GREEN)
            self.root.after(1200, lambda: self.canvas.delete(popup))

        # Fact panel
        fy = 450
        self._draw_panel(140, fy, 720, 80, C_ACCENT2)
        head = label if label else "✓  Correct!"
        head_color = C_GREEN if correct else C_RED
        self.canvas.create_text(150, fy + 12, text=head,
            font=("Courier New", 11, "bold"), fill=head_color, anchor="w")
        self.canvas.create_text(
            WINDOW_W // 2, fy + 50,
            text=f"💡 {fact}",
            font=FONT_SMALL, fill=C_TEXT, width=700, justify="center")

    def _show_next_button(self):
        """Show the Next Question / Continue button."""
        if self.lives <= 0:
            self._draw_button(WINDOW_W // 2, 570,
                              "💀  GAME OVER — SEE RESULTS",
                              C_RED, self._end_game)
        else:
            label = "→  NEXT QUESTION"
            if (self.current_q_idx + 1) % 8 == 0:
                label = "🌌  ENTER NEXT GALAXY"
            self._draw_button(WINDOW_W // 2, 570, label,
                              C_ACCENT1, self._advance_question)

    def _advance_question(self):
        """Move to the next question or show results if done."""
        self.current_q_idx += 1
        self.q_in_galaxy    = self.current_q_idx % 8

        if self.current_q_idx >= len(self.questions):
            self._show_results_screen(won=True)
        elif self.lives <= 0:
            self._end_game()
        else:
            # Galaxy transition?
            if self.q_in_galaxy == 0:
                self._show_galaxy_transition()
            else:
                self._show_game_screen()

    def _end_game(self):
        """Trigger game over → results."""
        self._show_results_screen(won=False)

    def _animate_game(self):
        """Animation loop for the game screen."""
        if self.star_field:
            self.star_field.update()
        if self.planet:
            self.planet.pulse()

        # Update particles
        still_alive = []
        for burst in self.particles:
            if burst.update():
                still_alive.append(burst)
            else:
                burst.destroy()
        self.particles = still_alive

        self.anim_id = self.root.after(30, self._animate_game)

    #  GALAXY TRANSITION SCREEN
    def _show_galaxy_transition(self):
        """Brief cinematic screen between galaxies."""
        self._clear_canvas()
        self._start_starfield(250)

        gal = GALAXIES[self.galaxy_idx]
        self.canvas.create_text(WINDOW_W // 2, 220,
            text="GALAXY UNLOCKED!", font=FONT_LARGE, fill=C_GOLD)
        self.canvas.create_text(WINDOW_W // 2, 280,
            text=f"✦ {gal['name'].upper()} GALAXY ✦",
            font=("Courier New", 30, "bold"), fill=gal["color"])
        self.canvas.create_text(WINDOW_W // 2, 340,
            text=f"Difficulty increases. Stay sharp, {self.player_name}!",
            font=FONT_MED, fill=C_SUBTEXT)
        self.canvas.create_text(WINDOW_W // 2, 400,
            text=f"Current Score: ⭐ {self.score}",
            font=FONT_LARGE, fill=C_TEXT)

        # Animated planet
        self.planet = AnimatedPlanet(
            self.canvas, WINDOW_W // 2, 160, 60, gal["color"], has_ring=True)

        self._draw_button(WINDOW_W // 2, 480, "🚀  WARP INTO GALAXY",
                          gal["color"], self._show_game_screen)
        self._animate_transition()

    def _animate_transition(self):
        if self.star_field:
            self.star_field.update()
        if self.planet:
            self.planet.pulse()
        self.anim_id = self.root.after(30, self._animate_transition)

    # RESULTS SCREEN
    def _show_results_screen(self, won=True):
        """Display end-of-game summary and save score."""
        self._clear_canvas()
        self._start_starfield(180)

        save_high_score(self.player_name, self.score, self.galaxy_idx + 1)

        gal_reached = GALAXIES[min(self.galaxy_idx, 4)]

        if won:
            headline   = "🎉  MISSION COMPLETE!"
            head_color = C_GOLD
        else:
            headline   = "💀  MISSION FAILED"
            head_color = C_RED

        self.canvas.create_text(WINDOW_W // 2, 100,
            text=headline, font=("Courier New", 28, "bold"), fill=head_color)

        # Explorer name
        self.canvas.create_text(WINDOW_W // 2, 155,
            text=f"Commander  {self.player_name}",
            font=FONT_LARGE, fill=C_ACCENT2)

        # Stats panel
        sx, sy, sw, sh = 200, 195, 500, 230
        self._draw_panel(sx, sy, sw, sh, C_ACCENT1)

        stats = [
            ("⭐  Final Score",     str(self.score)),
            ("🌌  Galaxies Explored", str(self.galaxy_idx + 1) + " / 5"),
            ("✅  Questions Done",   str(self.current_q_idx) + f" / {len(self.questions)}"),
            ("❤️   Lives Remaining",  str(max(0, self.lives)) + " / 3"),
            ("🔥  Best Streak",       str(self.streak)),
        ]
        for i, (label, val) in enumerate(stats):
            row_y = sy + 30 + i * 38
            self.canvas.create_text(sx + 20, row_y, text=label,
                font=FONT_MED, fill=C_SUBTEXT, anchor="w")
            self.canvas.create_text(sx + sw - 20, row_y, text=val,
                font=FONT_MONO, fill=C_TEXT, anchor="e")

        # Rank badge
        rank = self._get_rank()
        self.canvas.create_text(WINDOW_W // 2, 455,
            text=rank, font=("Courier New", 14, "bold"), fill=C_GOLD)

        # Buttons
        self._draw_button(300, 520, "🔄  PLAY AGAIN",
                          C_ACCENT1, self._show_name_entry)
        self._draw_button(600, 520, "🏠  HOME",
                          C_ACCENT2, self._show_home_screen)
        self._draw_button(WINDOW_W // 2, 578, "🏆  LEADERBOARD",
                          C_GOLD, self._show_leaderboard)

        # Particle celebration if won
        if won:
            for _ in range(6):
                x = random.randint(100, WINDOW_W - 100)
                y = random.randint(50, 300)
                burst = ParticleBurst(self.canvas, x, y, C_GOLD, n=15)
                self.particles.append(burst)

        self._animate_results()

    def _get_rank(self):
        """Return a rank title based on final score."""
        if self.score >= 3000:
            return "🏅  RANK: Galactic Admiral"
        elif self.score >= 2000:
            return "🌟  RANK: Star Commander"
        elif self.score >= 1200:
            return "🚀  RANK: Space Explorer"
        elif self.score >= 600:
            return "🛸  RANK: Cadet"
        else:
            return "🌱  RANK: Stargazer"

    def _animate_results(self):
        if self.star_field:
            self.star_field.update()
        still_alive = []
        for b in self.particles:
            if b.update():
                still_alive.append(b)
            else:
                b.destroy()
        self.particles = still_alive
        self.anim_id = self.root.after(30, self._animate_results)

    #  LEADERBOARD SCREEN
    def _show_leaderboard(self):
        """Display top 10 high scores from file."""
        self._clear_canvas()
        self._start_starfield(100)

        self.canvas.create_text(WINDOW_W // 2, 60,
            text="🏆  HALL OF LEGENDS", font=FONT_TITLE, fill=C_GOLD)
        self.canvas.create_text(WINDOW_W // 2, 100,
            text="Top Explorers of the Cosmos",
            font=FONT_SMALL, fill=C_SUBTEXT)

        scores = load_high_scores()

        # Header
        self.canvas.create_rectangle(100, 118, WINDOW_W - 100, 145,
                                     fill=C_ACCENT1, outline="")
        cols = [130, 310, 520, 680, 820]
        hdrs = ["#", "Name", "Score", "Galaxy", "Date"]
        for hdr, cx in zip(hdrs, cols):
            self.canvas.create_text(cx, 131, text=hdr,
                font=("Courier New", 11, "bold"), fill=C_BG)

        if not scores:
            self.canvas.create_text(WINDOW_W // 2, 340,
                text="No scores yet — be the first explorer!",
                font=FONT_MED, fill=C_SUBTEXT)
        else:
            medals = ["🥇", "🥈", "🥉"]
            for i, entry in enumerate(scores[:10]):
                ry = 155 + i * 38
                row_bg = C_PANEL if i % 2 == 0 else "#101e38"
                self.canvas.create_rectangle(
                    100, ry - 14, WINDOW_W - 100, ry + 20,
                    fill=row_bg, outline="")
                rank_str = medals[i] if i < 3 else str(i + 1)
                gal_name = GALAXIES[min(entry.get("galaxy", 1) - 1, 4)]["name"]
                row_data = [
                    rank_str,
                    entry.get("name", "?")[:14],
                    str(entry.get("score", 0)),
                    gal_name[:11],
                    entry.get("date", "—")
                ]
                row_color = [C_GOLD, C_TEXT, C_ACCENT2, C_ACCENT1, C_SUBTEXT]
                for val, cx, fc in zip(row_data, cols, row_color):
                    self.canvas.create_text(cx, ry + 3, text=val,
                        font=FONT_SMALL, fill=fc)

        self._draw_button(WINDOW_W // 2, 600, "← BACK",
                          C_SUBTEXT, self._show_home_screen)
        self._animate_leaderboard()

    def _animate_leaderboard(self):
        if self.star_field:
            self.star_field.update()
        self.anim_id = self.root.after(30, self._animate_leaderboard)


    #  HOW TO PLAY SCREEN
    def _show_instructions(self):
        """Display rules and controls."""
        self._clear_canvas()
        self._start_starfield(80)

        self.canvas.create_text(WINDOW_W // 2, 60,
            text="❓  HOW TO PLAY", font=FONT_LARGE, fill=C_ACCENT2)

        instructions = [
            ("🌌  Journey",   "Travel through 5 galaxies, each with 8 questions."),
            ("🖱  Answer",    "Click the correct answer button (A / B / C / D)."),
            ("⏱  Timer",     "15 seconds per question. Faster = more bonus points!"),
            ("⭐  Scoring",   "Base pts × Galaxy level × Streak multiplier."),
            ("🔥  Streaks",   "Consecutive correct answers multiply your score."),
            ("❤️  Lives",     "You have 3 lives. Wrong answers cost one life."),
            ("💡  Facts",     "Learn a cool space fact after every question!"),
            ("🏆  Leaderboard", "Top 10 scores saved locally between sessions."),
        ]

        ix, iy = 100, 110
        for icon_label, desc in instructions:
            self._draw_panel(ix, iy, WINDOW_W - 200, 48, C_ACCENT1)
            self.canvas.create_text(ix + 10, iy + 24, text=icon_label,
                font=("Courier New", 12, "bold"), fill=C_ACCENT2, anchor="w")
            self.canvas.create_text(ix + 180, iy + 24, text=desc,
                font=FONT_SMALL, fill=C_TEXT, anchor="w")
            iy += 58

        self._draw_button(WINDOW_W // 2, 600, "← BACK",
                          C_SUBTEXT, self._show_home_screen)
        self._animate_instructions()

    def _animate_instructions(self):
        if self.star_field:
            self.star_field.update()
        self.anim_id = self.root.after(30, self._animate_instructions)

    # SHARED UI HELPERS
    def _draw_button(self, cx, cy, text, color, command, w=280, h=40):
        """Draw a clickable button centered at (cx, cy)."""
        x1, y1 = cx - w // 2, cy - h // 2
        x2, y2 = cx + w // 2, cy + h // 2

        btn_bg = self.canvas.create_rectangle(
            x1 + 3, y1 + 3, x2 + 3, y2 + 3,
            fill="#000000", outline="")
        btn    = self.canvas.create_rectangle(
            x1, y1, x2, y2, fill=C_PANEL, outline=color, width=2)
        lbl    = self.canvas.create_text(
            cx, cy, text=text, font=FONT_MED, fill=color)

        def on_enter(e):
            self.canvas.itemconfig(btn, fill=color)
            self.canvas.itemconfig(lbl, fill=C_BG)

        def on_leave(e):
            self.canvas.itemconfig(btn, fill=C_PANEL)
            self.canvas.itemconfig(lbl, fill=color)

        def on_click(e):
            command()

        for item in (btn, lbl):
            self.canvas.tag_bind(item, "<Enter>", on_enter)
            self.canvas.tag_bind(item, "<Leave>", on_leave)
            self.canvas.tag_bind(item, "<Button-1>", on_click)

    def _wrap_text(self, text, width):
        """Simple word-wrap at `width` characters."""
        words  = text.split()
        lines  = []
        line   = ""
        for word in words:
            if len(line) + len(word) + 1 <= width:
                line += (" " if line else "") + word
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
        return "\n".join(lines)


# ENTRY POINT
def main():
    root = tk.Tk()

    # Try to set a nice icon (ignore if not found)
    try:
        root.iconbitmap("assets/icon.ico")
    except Exception:
        pass

    # Keyboard bindings for accessibility
    root.bind("<Escape>", lambda e: root.destroy())

    app = StellarMindsApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()