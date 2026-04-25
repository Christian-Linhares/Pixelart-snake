# 🐍 Snake — Pixel Art Edition

A classic Snake game built from scratch in Python using **Pygame**, with original pixel art assets made by me.

---

## 🎮 About

This is a handcrafted remake of the classic Snake game. Every sprite — the snake's head, body, tail and the apple — as well as the grass background, was drawn pixel by pixel by hand. The game includes sound effects, also made by me, a persistent high score system, and smooth directional animation for the full snake (head, body segments, and tail all rotate to match movement direction).

---

## 📸 Preview

<img width="864" height="864" alt="Diseño sin título" src="https://github.com/user-attachments/assets/382f8ca1-e220-45b7-918f-c42eec2a5530" />

---

## 🕹️ How to Play

| Key | Action |
|-----|--------|
| `W` or `↑` | Move Up |
| `S` or `↓` | Move Down |
| `A` or `←` | Move Left |
| `D` or `→` | Move Right |
| `Enter` | Restart after Game Over |

**Goal:** Eat as many apples as you can without hitting a wall or your own body.  
Each apple you eat makes the snake grow longer — and the challenge greater.

---

## 🏆 High Score

Your best score is automatically saved to `highscore.json` and loaded every time you launch the game. Beat your record!

---

## 📦 Requirements

- Python 3.x
- Pygame

Install Pygame with:

```bash
pip install pygame
```

---

## ▶️ Running the Game

Make sure all files are in the same directory, then run:

```bash
python snake.py
```

The following files must be present alongside `snake.py`:

```
snake.py
snake_head.png
snake_body.png
snake_tail.png
apple.png
pixilart-drawing.png   ← grass background (A bit ugly, and don't worry about the dark spots, they're not walls)
powerUp.wav
hitHurt.wav
highscore.json         ← auto-created on first high score
```

---

## 🎨 Assets

All art and code was made entirely by the developer. No external libraries, asset packs, or frameworks were used beyond Pygame itself.

| Asset | Description |
|-------|-------------|
| `snake_head.png` | Snake head sprite (rotated per direction) |
| `snake_body.png` | Snake body segment sprite |
| `snake_tail.png` | Snake tail sprite (rotated per direction) |
| `apple.png` | Collectible fruit |
| `pixilart-drawing.png` | Tiled grass background |
| `powerUp.wav` | Sound on eating an apple |
| `hitHurt.wav` | Sound on game over |

---

## 📁 Project Structure

```
📂 snake-game/
├── snake.py
├── snake_head.png
├── snake_body.png
├── snake_tail.png
├── apple.png
├── pixilart-drawing.png
├── powerUp.wav
├── hitHurt.wav
├── highscore.json
└── README.md
```

---

## 📜 License

This project is open source and free to use for learning purposes. Art assets are original creations — please credit the author if reused.
This project is open source and free to use for learning purposes. Art assets are original creations — please credit the author if reused.
