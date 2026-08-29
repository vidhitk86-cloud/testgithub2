# Tic Tac Toe

Two versions of the same game, both with **2 Player** and **Vs Computer** (unbeatable minimax AI) modes.

| File | What it is |
|---|---|
| [`index.html`](index.html) | Runs in your web browser |
| [`tic_tac_toe.py`](tic_tac_toe.py) | Native Mac app window (Tkinter) |

## Board layout (both versions)

![Board diagram](assets/board-diagram.svg)

1. Pick a mode — **2 Players** (take turns on the same board) or **Vs Computer** (you're always X, computer plays O).
2. The board and turn indicator update after every move.
3. Click any empty square to place your mark.
4. **Restart** clears the board and starts a new round without resetting the score.
5. The scoreboard along the bottom tracks X wins, O wins, and draws across rounds.

---

## Option 1: Play in your browser

1. Open Finder and navigate to the `testgithub2` folder.
2. Double-click `index.html` — it opens directly in your default browser (Safari, Chrome, etc.), no install needed.
3. Play as described above.

Alternatively, from Terminal:

```bash
cd testgithub2
open index.html
```

## Option 2: Play as a native Mac app (Python)

Requires Python 3, which ships with macOS (or install from [python.org](https://www.python.org/downloads/macos/)). No extra packages needed — the GUI toolkit (`tkinter`) is built in.

![Running the Python version](assets/terminal-run.svg)

```bash
cd testgithub2
python3 tic_tac_toe.py
```

A game window opens on your desktop — play exactly as described above.

---

## Rules

Standard tic-tac-toe: get 3 of your marks in a row — horizontally, vertically, or diagonally — before your opponent does. If all 9 squares fill up with no winner, it's a draw.
