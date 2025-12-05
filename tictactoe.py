import tkinter as tk
from tkinter import messagebox
import random

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")

        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        self.board = [["" for _ in range(3)] for _ in range(3)]

        self.current_player = "X"
        self.vs_computer = False  # False = Two-player mode, True = Single player mode

        self.create_widgets()

    def create_widgets(self):
        # Mode Selection Buttons
        tk.Button(self.root, text="Two Player Mode", font=("Arial", 14),
                  command=self.start_two_player).grid(row=0, column=0, columnspan=3, sticky="we")

        tk.Button(self.root, text="Play vs Computer", font=("Arial", 14),
                  command=self.start_vs_computer).grid(row=1, column=0, columnspan=3, sticky="we")

        # Game Board Buttons
        for i in range(3):
            for j in range(3):
                btn = tk.Button(self.root, text="", font=('Arial', 32), width=5, height=2,
                                command=lambda r=i, c=j: self.on_click(r, c))
                btn.grid(row=i + 2, column=j)
                self.buttons[i][j] = btn

    def start_two_player(self):
        self.reset_board()
        self.vs_computer = False
        messagebox.showinfo("Mode", "Two Player Mode Selected")

    def start_vs_computer(self):
        self.reset_board()
        self.vs_computer = True
        messagebox.showinfo("Mode", "Player vs Computer Mode Selected")

    def on_click(self, row, col):
        if self.board[row][col] != "":
            return  # Ignore already filled cells

        self.board[row][col] = self.current_player
        self.buttons[row][col].config(text=self.current_player)

        if self.check_winner(self.current_player):
            messagebox.showinfo("Game Over", f"Player {self.current_player} wins!")
            self.reset_board()
            return

        if self.is_draw():
            messagebox.showinfo("Game Over", "It's a draw!")
            self.reset_board()
            return

        # Switch player
        if self.current_player == "X":
            self.current_player = "O"
        else:
            self.current_player = "X"

        # If vs computer and now it's O's turn → computer plays
        if self.vs_computer and self.current_player == "O":
            self.root.after(300, self.computer_move)

    # Simple computer AI (random valid move)
    def computer_move(self):
        available_moves = [(i, j) for i in range(3) for j in range(3)
                           if self.board[i][j] == ""]

        if not available_moves:
            return

        row, col = random.choice(available_moves)
        self.on_click(row, col)

    def check_winner(self, player):
        # Rows, columns and diagonals
        for i in range(3):
            if all(self.board[i][j] == player for j in range(3)):
                return True
            if all(self.board[j][i] == player for j in range(3)):
                return True

        if all(self.board[i][i] == player for i in range(3)):
            return True

        if all(self.board[i][2 - i] == player for i in range(3)):
            return True

        return False

    def is_draw(self):
        return all(self.board[i][j] != "" for i in range(3) for j in range(3))

    def reset_board(self):
        self.current_player = "X"
        self.board = [["" for _ in range(3)] for _ in range(3)]
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].config(text="")


# Run the game
root = tk.Tk()
game = TicTacToe(root)
root.mainloop()
