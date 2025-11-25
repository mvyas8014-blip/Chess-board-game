import tkinter as tk
from tkinter import messagebox

PIECES = {
    "r": "♜", "n": "♞", "b": "♝", "q": "♛",
    "k": "♚", "p": "♟",
    "R": "♖", "N": "♘", "B": "♗", "Q": "♕",
    "K": "♔", "P": "♙"
}

START_POS = [
    ["r","n","b","q","k","b","n","r"],
    ["p","p","p","p","p","p","p","p"],
    [".",".",".",".",".",".",".","."],
    [".",".",".",".",".",".",".","."],
    [".",".",".",".",".",".",".","."],
    [".",".",".",".",".",".",".","."],
    ["P","P","P","P","P","P","P","P"],
    ["R","N","B","Q","K","B","N","R"]
]

class ChessGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Chess Game")

        self.board = [row[:] for row in START_POS]
        self.selected = None
        self.turn = "white"
        self.game_over = False     
        self.buttons = [[None]*8 for _ in range(8)]

        for i in range(8):
            root.grid_rowconfigure(i, weight=1)
            root.grid_columnconfigure(i, weight=1)

        self.draw_board()

    def piece_color(self, piece):
        if piece == ".": return None
        return "white" if piece.isupper() else "black"

    
    def legal_move(self, r1, c1, r2, c2):
        board = self.board
        piece = board[r1][c1]
        target = board[r2][c2]
        color = self.piece_color(piece)

        if target != "." and self.piece_color(target) == color:
            return False

        dr, dc = r2 - r1, c2 - c1
        direction = -1 if color == "white" else 1

        
        if piece.upper() == "P":
            if dc == 0 and target == ".":
                if dr == direction: return True
                if dr == 2 * direction and ((r1 == 6 and color == "white") or (r1 == 1 and color == "black")):
                    if board[r1 + direction][c1] == ".": return True
            if abs(dc) == 1 and dr == direction and target != ".":
                return True
            return False

        
        if piece.upper() == "N":
            return (abs(dr), abs(dc)) in [(1,2), (2,1)]

        
        if piece.upper() == "K":
            return max(abs(dr), abs(dc)) == 1

        
        step_r = (dr > 0) - (dr < 0)
        step_c = (dc > 0) - (dc < 0)

        if piece.upper() == "R" and dr != 0 and dc != 0:
            return False
        if piece.upper() == "B" and abs(dr) != abs(dc):
            return False
        if piece.upper() not in ["B", "R", "Q"]:
            return False

        rr, cc = r1 + step_r, c1 + step_c
        while (rr, cc) != (r2, c2):
            if board[rr][cc] != ".": return False
            rr += step_r
            cc += step_c

        return True

    
    def check_game_over(self):
        pieces = sum(self.board, [])

        if "k" not in pieces:
            messagebox.showinfo("Game Over", "White Wins! (Black King Captured)")
            self.game_over = True
        elif "K" not in pieces:
            messagebox.showinfo("Game Over", "Black Wins! (White King Captured)")
            self.game_over = True

    
    def draw_board(self):
        for r in range(8):
            for c in range(8):
                piece = self.board[r][c]
                color = "#eee" if (r + c) % 2 == 0 else "#888"

                btn = tk.Button(
                    self.root,
                    text=PIECES.get(piece, ""),
                    font=("Arial", 40),
                    bg=color
                )
                btn.grid(row=r, column=c, sticky="nsew")
                btn.configure(command=lambda r=r, c=c: self.on_click(r, c))
                self.buttons[r][c] = btn

    
    def on_click(self, r, c):
        if self.game_over:
            return  

        piece = self.board[r][c]


        if self.selected is None:
            if piece == ".":
                return
            if self.piece_color(piece) != self.turn:
                return
            self.selected = (r, c)
            return

        
        r1, c1 = self.selected
        moving_piece = self.board[r1][c1]

        
        if piece != "." and self.piece_color(piece) == self.turn:
            return

        
        if self.legal_move(r1, c1, r, c):
            self.board[r][c] = moving_piece   
            self.board[r1][c1] = "."

            
            self.check_game_over()

            
            if not self.game_over:
                self.turn = "black" if self.turn == "white" else "white"

        self.selected = None
        self.draw_board()


root = tk.Tk()
root.state("zoomed")
ChessGUI(root)
root.mainloop()
