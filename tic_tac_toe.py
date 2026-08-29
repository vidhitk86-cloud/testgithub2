#!/usr/bin/env python3
"""Tic Tac Toe with a Tkinter GUI. Run with: python3 tic_tac_toe.py"""

import tkinter as tk
from tkinter import font

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]

BG = "#1e1f29"
CELL_BG = "#2a2c3a"
CELL_HOVER = "#35374a"
X_COLOR = "#5fd0ff"
O_COLOR = "#ff8a8a"
TEXT_COLOR = "#eef0f7"


class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)

        self.board = [None] * 9
        self.current = "X"
        self.game_over = False
        self.vs_computer = False
        self.scores = {"X": 0, "O": 0, "D": 0}

        self._build_ui()

    def _build_ui(self):
        title_font = font.Font(family="Helvetica", size=22, weight="bold")
        status_font = font.Font(family="Helvetica", size=14)
        cell_font = font.Font(family="Helvetica", size=36, weight="bold")
        button_font = font.Font(family="Helvetica", size=11, weight="bold")

        tk.Label(
            self.root, text="TIC · TAC · TOE", font=title_font,
            bg=BG, fg=TEXT_COLOR, pady=16,
        ).pack()

        mode_frame = tk.Frame(self.root, bg=BG)
        mode_frame.pack(pady=(0, 10))

        self.pvp_btn = tk.Button(
            mode_frame, text="2 Players", font=button_font, relief="flat",
            command=lambda: self.set_mode(False),
        )
        self.pvp_btn.grid(row=0, column=0, padx=4)

        self.pvc_btn = tk.Button(
            mode_frame, text="Vs Computer", font=button_font, relief="flat",
            command=lambda: self.set_mode(True),
        )
        self.pvc_btn.grid(row=0, column=1, padx=4)

        self.status_label = tk.Label(
            self.root, text="X's turn", font=status_font, bg=BG, fg=TEXT_COLOR,
        )
        self.status_label.pack(pady=(0, 10))

        board_frame = tk.Frame(self.root, bg=BG)
        board_frame.pack(padx=20)

        self.cell_buttons = []
        for i in range(9):
            btn = tk.Button(
                board_frame, text="", font=cell_font, width=3, height=1,
                bg=CELL_BG, fg=TEXT_COLOR, activebackground=CELL_HOVER,
                relief="flat", bd=0,
                command=lambda i=i: self.handle_move(i),
            )
            btn.grid(row=i // 3, column=i % 3, padx=4, pady=4)
            self.cell_buttons.append(btn)

        self.score_label = tk.Label(
            self.root, text="", font=status_font, bg=BG, fg=TEXT_COLOR, pady=14,
        )
        self.score_label.pack()

        tk.Button(
            self.root, text="Restart", font=button_font, relief="flat",
            bg=CELL_BG, fg=TEXT_COLOR, activebackground=CELL_HOVER,
            command=self.reset_game,
        ).pack(pady=(0, 16))

        self.update_scoreboard()
        self.update_mode_buttons()

    def set_mode(self, vs_computer):
        self.vs_computer = vs_computer
        self.update_mode_buttons()
        self.reset_game()

    def update_mode_buttons(self):
        active_bg, active_fg = X_COLOR, "#111111"
        for btn, is_active in (
            (self.pvp_btn, not self.vs_computer),
            (self.pvc_btn, self.vs_computer),
        ):
            if is_active:
                btn.configure(bg=active_bg, fg=active_fg)
            else:
                btn.configure(bg=CELL_BG, fg=TEXT_COLOR)

    def handle_move(self, i):
        if self.game_over or self.board[i]:
            return
        if self.vs_computer and self.current == "O":
            return
        self.make_move(i, self.current)
        if not self.game_over and self.vs_computer and self.current == "O":
            self.status_label.config(text="Computer's turn...")
            self.root.after(400, self.computer_move)

    def make_move(self, i, player):
        self.board[i] = player
        color = X_COLOR if player == "X" else O_COLOR
        self.cell_buttons[i].config(text=player, fg=color, state="disabled", disabledforeground=color)

        win = self.check_win(player)
        if win:
            for idx in win:
                self.cell_buttons[idx].config(bg="#3a3d52")
            self.status_label.config(text=f"{player} wins!")
            self.scores[player] += 1
            self.update_scoreboard()
            self.game_over = True
            return

        if all(self.board):
            self.status_label.config(text="It's a draw!")
            self.scores["D"] += 1
            self.update_scoreboard()
            self.game_over = True
            return

        self.current = "O" if self.current == "X" else "X"
        self.status_label.config(text=f"{self.current}'s turn")

    def check_win(self, player):
        for line in WIN_LINES:
            if all(self.board[idx] == player for idx in line):
                return line
        return None

    def update_scoreboard(self):
        self.score_label.config(
            text=f"X wins: {self.scores['X']}    "
                 f"O wins: {self.scores['O']}    "
                 f"Draws: {self.scores['D']}"
        )

    def computer_move(self):
        if self.game_over:
            return
        i = self.best_move()
        self.make_move(i, "O")

    def best_move(self):
        best_score, best_index = -float("inf"), -1
        for i in range(9):
            if not self.board[i]:
                self.board[i] = "O"
                score = self.minimax(0, False)
                self.board[i] = None
                if score > best_score:
                    best_score, best_index = score, i
        return best_index

    def minimax(self, depth, maximizing):
        if self.check_win("O"):
            return 10 - depth
        if self.check_win("X"):
            return depth - 10
        if all(self.board):
            return 0

        if maximizing:
            best = -float("inf")
            for i in range(9):
                if not self.board[i]:
                    self.board[i] = "O"
                    best = max(best, self.minimax(depth + 1, False))
                    self.board[i] = None
            return best
        else:
            best = float("inf")
            for i in range(9):
                if not self.board[i]:
                    self.board[i] = "X"
                    best = min(best, self.minimax(depth + 1, True))
                    self.board[i] = None
            return best

    def reset_game(self):
        self.board = [None] * 9
        self.current = "X"
        self.game_over = False
        for btn in self.cell_buttons:
            btn.config(text="", bg=CELL_BG, fg=TEXT_COLOR, state="normal")
        self.status_label.config(text="X's turn")


if __name__ == "__main__":
    root = tk.Tk()
    TicTacToe(root)
    root.mainloop()
