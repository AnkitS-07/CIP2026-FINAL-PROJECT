# 🌌 STELLAR MINDS — A Space Quiz Adventure

---

## 📋 Project Description

**Stellar Minds** is a polished, animated space-exploration quiz game built entirely in Python with Tkinter. Players take on the role of a cosmic explorer, travelling through **5 progressively difficult galaxies** — each with 8 science & space trivia questions. The game rewards speed, accuracy, and streaks with a dynamic scoring system, and saves your best scores locally between sessions.

---

## ✨ Why It's Unique

| Feature | What Makes It Special |
|---|---|
| 🎨 Procedural Graphics | All visuals (star fields, planets, glows) drawn with Python math — no image files needed |
| 🌌 5-Galaxy Progression | Questions scale from beginner to expert across named galaxies |
| 🔥 Streak Multiplier | Consecutive correct answers compound your score |
| ⏱ Timed Questions | 15-second countdown per question, with speed bonus points |
| 💡 Fun Facts | Learn a real space fact after every answer |
| 🏆 Persistent Leaderboard | Top 10 scores saved to JSON between sessions |
| ✨ Particle Effects | Particle burst animations on correct/wrong answers |
| 🪐 Animated Planets | Pulsing glow planets procedurally rendered per galaxy |

---

## 🚀 How to Run

### Requirements
- Python 3.8+
- Tkinter (comes built-in with Python)
- No external libraries required!

### Steps
```bash
# 1. Navigate to the project folder
cd stellar_minds

# 2. Run the game
python stellar_minds.py
```

---

## 🎮 How to Play

1. **Launch** — Enter your call sign (player name)
2. **Answer** — Click the correct answer (A/B/C/D) within 15 seconds
3. **Score** — Points = Base × Galaxy Level × Streak Multiplier + Speed Bonus
4. **Lives** — You have 3 lives; wrong answers cost one
5. **Progress** — Complete all 5 galaxies (40 questions) to win
6. **Learn** — Read a cool space fact after every question!

### Scoring Formula
```
Points = (Base × Galaxy_Level + Speed_Bonus) × Streak_Multiplier

Base       = 100 pts
Galaxy     = ×1 to ×5 multiplier
Speed      = Up to +150 pts (faster = more)
Streak     = ×1.0 → ×1.25 → ×1.5 → ...
```

### Rank Titles
| Score | Rank |
|---|---|
| 3000+ | 🏅 Galactic Admiral |
| 2000+ | 🌟 Star Commander |
| 1200+ | 🚀 Space Explorer |
| 600+ | 🛸 Cadet |
| <600 | 🌱 Stargazer |

---

## 📁 Folder Structure

```
stellar_minds/
│
├── stellar_minds.py      # Main game — all code in one file
├── README.md             # This file
├── requirements.txt      # (empty — standard library only)
│
└── scores/
    └── high_scores.json  # Auto-created on first run
```

---

## 🧠 Python Concepts Used

| Concept | Where Used |
|---|---|
| Variables | Game state, score, lives, timer |
| Loops | Star field animation, question shuffling, drawing |
| Functions | Every feature is in its own function |
| Lists | Star particles, questions, answer buttons |
| Dictionaries | Questions, scores, galaxy data |
| Strings | Text wrapping, formatting, name entry |
| File I/O | Saving/loading JSON high scores |
| Randomness | Star positions, question shuffling, particles |
| Graphics | Tkinter Canvas for all rendering |
| Animation | `after()` game loops for smooth 30fps animation |
| Event Handling | Mouse clicks, hover, keyboard bindings |
| OOP | `StellarMindsApp`, `StarField`, `AnimatedPlanet`, `ParticleBurst` |
| Math | `sin`, `cos` for glow pulses and particle physics |

---

## 🔮 Future Improvements

- [ ] Sound effects with `pygame` (laser sounds, correct chime, galaxy warp)
- [ ] Animated warp-speed star tunnel between galaxies
- [ ] Daily challenge mode (same questions for everyone that day)
- [ ] Multiplayer mode (two players on same keyboard)
- [ ] More question categories (Biology, Chemistry, History)
- [ ] Difficulty selector (Easy / Normal / Expert)
- [ ] Achievement badges (e.g. "Perfectionist" for no wrong answers)
- [ ] Animated character/astronaut avatar
- [ ] Background music (procedurally generated tones)
- [ ] Mobile version with touchscreen support

---

## 👤 Author

**Ankit Sarkar**  
Stanford Code in Place 2026

---

*"The cosmos is within us. We are made of star-stuff." — Carl Sagan*
