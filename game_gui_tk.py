import tkinter as tk
from tkinter import messagebox
import random


class Game2048Tk:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("2048 (Tkinter)")
        self.root.resizable(False, False)

        self.current_score = 0
        self.best_score = 0
        self.grid_values: list[list[int]] = []
        self.is_game_over = False

        self.tile_colors = {
            0: "#cdc1b4",
            2: "#eee4da",
            4: "#ede0c8",
            8: "#f2b179",
            16: "#f59563",
            32: "#f67c5f",
            64: "#f65e3b",
            128: "#edcf72",
            256: "#edcc61",
            512: "#edc850",
            1024: "#edc53f",
            2048: "#edc22e",
        }

        self._build_ui()
        self.start_new_game()
        self.root.bind("<Key>", self._handle_key_press)

    # ----- UI -----
    def _build_ui(self) -> None:
        container = tk.Frame(self.root, bg="#faf8ef", padx=16, pady=16)
        container.pack()

        title_row = tk.Frame(container, bg="#faf8ef")
        title_row.pack(fill="x")

        title = tk.Label(
            title_row,
            text="2048",
            font=("Helvetica", 40, "bold"),
            fg="#776e65",
            bg="#faf8ef",
        )
        title.pack(side="left")

        stats = tk.Frame(title_row, bg="#faf8ef")
        stats.pack(side="right")

        self.score_label = tk.Label(
            stats, text="Score: 0", font=("Helvetica", 14, "bold"), fg="#f9f6f2", bg="#8f7a66", padx=8, pady=4
        )
        self.score_label.grid(row=0, column=0, padx=6)

        self.best_label = tk.Label(
            stats, text="Best: 0", font=("Helvetica", 14, "bold"), fg="#f9f6f2", bg="#8f7a66", padx=8, pady=4
        )
        self.best_label.grid(row=0, column=1, padx=6)

        controls = tk.Frame(container, bg="#faf8ef")
        controls.pack(fill="x", pady=(10, 10))

        new_btn = tk.Button(controls, text="New Game", command=self.start_new_game, bg="#8f7a66", fg="#f9f6f2")
        new_btn.pack(side="left")

        self.board = tk.Frame(container, bg="#bbada0", bd=0, relief="flat")
        self.board.pack()

        self.tiles: list[list[tk.Label]] = []
        for r in range(4):
            row_widgets: list[tk.Label] = []
            for c in range(4):
                tile = tk.Label(
                    self.board,
                    text="",
                    width=4,
                    height=2,
                    font=("Helvetica", 28, "bold"),
                    bg="#cdc1b4",
                    fg="#776e65",
                    bd=0,
                    relief="ridge",
                )
                tile.grid(row=r, column=c, padx=6, pady=6, ipadx=16, ipady=16)
                row_widgets.append(tile)
            self.tiles.append(row_widgets)

        hint = tk.Label(container, text="Use arrow keys or WASD", font=("Helvetica", 12), fg="#776e65", bg="#faf8ef")
        hint.pack(pady=(8, 0))

    # ----- Game control -----
    def start_new_game(self) -> None:
        self.current_score = 0
        self.is_game_over = False
        self.grid_values = [[0 for _ in range(4)] for _ in range(4)]
        self._add_random_tile()
        self._add_random_tile()
        self._refresh_grid()
        self._refresh_score()

    def _add_random_tile(self) -> None:
        empty = [(r, c) for r in range(4) for c in range(4) if self.grid_values[r][c] == 0]
        if not empty:
            return
        r, c = random.choice(empty)
        self.grid_values[r][c] = 2 if random.random() < 0.9 else 4

    def _refresh_grid(self) -> None:
        for r in range(4):
            for c in range(4):
                v = self.grid_values[r][c]
                tile = self.tiles[r][c]
                if v == 0:
                    tile.configure(text="", bg="#cdc1b4")
                else:
                    tile.configure(text=str(v), bg=self.tile_colors.get(v, "#edc22e"))
                    if v < 100:
                        tile.configure(font=("Helvetica", 28, "bold"))
                    elif v < 1000:
                        tile.configure(font=("Helvetica", 24, "bold"))
                    else:
                        tile.configure(font=("Helvetica", 20, "bold"))

    def _refresh_score(self) -> None:
        self.score_label.configure(text=f"Score: {self.current_score}")
        if self.current_score > self.best_score:
            self.best_score = self.current_score
        self.best_label.configure(text=f"Best: {self.best_score}")

    # ----- Mechanics -----
    def _compress_left(self, mat: list[list[int]]):
        changed = False
        res = [[0] * 4 for _ in range(4)]
        for r in range(4):
            pos = 0
            for c in range(4):
                if mat[r][c] != 0:
                    res[r][pos] = mat[r][c]
                    if c != pos:
                        changed = True
                    pos += 1
        return res, changed

    def _merge_left(self, mat: list[list[int]]):
        changed = False
        for r in range(4):
            for c in range(3):
                if mat[r][c] != 0 and mat[r][c] == mat[r][c + 1]:
                    mat[r][c] *= 2
                    self.current_score += mat[r][c]
                    mat[r][c + 1] = 0
                    changed = True
        return mat, changed

    def _rev_rows(self, mat: list[list[int]]):
        return [row[::-1] for row in mat]

    def _transpose(self, mat: list[list[int]]):
        return [[mat[r][c] for r in range(4)] for c in range(4)]

    def _move_left(self, mat: list[list[int]]):
        mat, c1 = self._compress_left(mat)
        mat, c2 = self._merge_left(mat)
        mat, _ = self._compress_left(mat)
        return mat, (c1 or c2)

    def _move_right(self, mat: list[list[int]]):
        mat = self._rev_rows(mat)
        mat, ch = self._move_left(mat)
        mat = self._rev_rows(mat)
        return mat, ch

    def _move_up(self, mat: list[list[int]]):
        mat = self._transpose(mat)
        mat, ch = self._move_left(mat)
        mat = self._transpose(mat)
        return mat, ch

    def _move_down(self, mat: list[list[int]]):
        mat = self._transpose(mat)
        mat, ch = self._move_right(mat)
        mat = self._transpose(mat)
        return mat, ch

    def _state(self) -> str:
        for r in range(4):
            for c in range(4):
                if self.grid_values[r][c] == 2048:
                    return "WON"
        for r in range(4):
            for c in range(4):
                if self.grid_values[r][c] == 0:
                    return "GAME NOT OVER"
        for r in range(4):
            for c in range(3):
                if self.grid_values[r][c] == self.grid_values[r][c + 1]:
                    return "GAME NOT OVER"
        for r in range(3):
            for c in range(4):
                if self.grid_values[r][c] == self.grid_values[r + 1][c]:
                    return "GAME NOT OVER"
        return "LOST"

    # ----- Input -----
    def _handle_key_press(self, event: tk.Event) -> None:
        if self.is_game_over:
            return
        key = event.keysym.lower()
        changed = False
        if key in ("left", "a"):
            self.grid_values, changed = self._move_left(self.grid_values)
        elif key in ("right", "d"):
            self.grid_values, changed = self._move_right(self.grid_values)
        elif key in ("up", "w"):
            self.grid_values, changed = self._move_up(self.grid_values)
        elif key in ("down", "s"):
            self.grid_values, changed = self._move_down(self.grid_values)
        else:
            return

        if changed:
            self._add_random_tile()
            self._refresh_grid()
            self._refresh_score()
            s = self._state()
            if s == "WON":
                messagebox.showinfo("Congratulations!", "You reached 2048! 🎉")
                self.is_game_over = True
            elif s == "LOST":
                messagebox.showinfo("Game Over", f"No more moves. Final score: {self.current_score}")
                self.is_game_over = True

    def run(self) -> None:
        self.root.mainloop()


if __name__ == "__main__":
    Game2048Tk().run()


