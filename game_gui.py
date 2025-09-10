import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
import random


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class Game2048GUI:
    def __init__(self) -> None:
        self.window = ctk.CTk()
        self.window.title("2048 Game")
        self.window.geometry("520x680")
        self.window.resizable(False, False)

        self.current_score: int = 0
        self.best_score: int = 0
        self.grid_values: list[list[int]] = []
        self.is_game_over: bool = False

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
        self.window.bind("<Key>", self._handle_key_press)
        self.window.focus_set()

    # ----- UI -----
    def _build_ui(self) -> None:
        header_frame = ctk.CTkFrame(self.window, fg_color="transparent")
        header_frame.pack(pady=16)

        title = ctk.CTkLabel(
            header_frame,
            text="2048",
            font=ctk.CTkFont(size=48, weight="bold"),
            text_color="#776e65",
        )
        title.grid(row=0, column=0, padx=(0, 24))

        stats_frame = ctk.CTkFrame(header_frame)
        stats_frame.grid(row=0, column=1)

        self.score_label = ctk.CTkLabel(
            stats_frame, text="Score: 0", font=ctk.CTkFont(size=18), text_color="#f9f6f2"
        )
        self.score_label.grid(row=0, column=0, padx=8, pady=6)

        self.best_label = ctk.CTkLabel(
            stats_frame, text="Best: 0", font=ctk.CTkFont(size=18), text_color="#f9f6f2"
        )
        self.best_label.grid(row=0, column=1, padx=8, pady=6)

        controls_frame = ctk.CTkFrame(self.window, fg_color="transparent")
        controls_frame.pack(pady=(0, 8))

        new_game_btn = ctk.CTkButton(
            controls_frame,
            text="New Game",
            command=self.start_new_game,
            fg_color="#8f7a66",
            hover_color="#7f6a56",
        )
        new_game_btn.grid(row=0, column=0, padx=8)

        self.grid_frame = ctk.CTkFrame(self.window, fg_color="#bbada0")
        self.grid_frame.pack(pady=12)

        self.tiles: list[list[ctk.CTkLabel]] = []
        for row_index in range(4):
            row_widgets: list[ctk.CTkLabel] = []
            for col_index in range(4):
                tile = ctk.CTkLabel(
                    self.grid_frame,
                    text="",
                    width=110,
                    height=110,
                    corner_radius=8,
                    font=ctk.CTkFont(size=34, weight="bold"),
                    fg_color="#cdc1b4",
                    text_color="#776e65",
                    anchor="center",
                )
                tile.grid(row=row_index, column=col_index, padx=6, pady=6)
                row_widgets.append(tile)
            self.tiles.append(row_widgets)

        hint = ctk.CTkLabel(
            self.window,
            text="Use arrow keys or WASD",
            font=ctk.CTkFont(size=14),
            text_color="#776e65",
        )
        hint.pack(pady=8)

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
        empty_positions = [
            (r, c)
            for r in range(4)
            for c in range(4)
            if self.grid_values[r][c] == 0
        ]
        if not empty_positions:
            return
        r, c = random.choice(empty_positions)
        self.grid_values[r][c] = 2 if random.random() < 0.9 else 4

    def _refresh_grid(self) -> None:
        for r in range(4):
            for c in range(4):
                value = self.grid_values[r][c]
                tile = self.tiles[r][c]
                if value == 0:
                    tile.configure(text="", fg_color="#cdc1b4")
                else:
                    tile.configure(text=str(value), fg_color=self.tile_colors.get(value, "#edc22e"))
                    if value < 100:
                        tile.configure(font=ctk.CTkFont(size=34, weight="bold"))
                    elif value < 1000:
                        tile.configure(font=ctk.CTkFont(size=28, weight="bold"))
                    else:
                        tile.configure(font=ctk.CTkFont(size=22, weight="bold"))

    def _refresh_score(self) -> None:
        self.score_label.configure(text=f"Score: {self.current_score}")
        if self.current_score > self.best_score:
            self.best_score = self.current_score
        self.best_label.configure(text=f"Best: {self.best_score}")

    # ----- Core mechanics (left-first approach) -----
    def _compress_left(self, matrix: list[list[int]]) -> tuple[list[list[int]], bool]:
        changed = False
        result = [[0 for _ in range(4)] for _ in range(4)]
        for r in range(4):
            insert_at = 0
            for c in range(4):
                if matrix[r][c] != 0:
                    result[r][insert_at] = matrix[r][c]
                    if c != insert_at:
                        changed = True
                    insert_at += 1
        return result, changed

    def _merge_left(self, matrix: list[list[int]]) -> tuple[list[list[int]], bool]:
        changed = False
        for r in range(4):
            for c in range(3):
                if matrix[r][c] != 0 and matrix[r][c] == matrix[r][c + 1]:
                    matrix[r][c] *= 2
                    self.current_score += matrix[r][c]
                    matrix[r][c + 1] = 0
                    changed = True
        return matrix, changed

    def _reverse_rows(self, matrix: list[list[int]]) -> list[list[int]]:
        return [row[::-1] for row in matrix]

    def _transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        return [[matrix[r][c] for r in range(4)] for c in range(4)]

    def _move_left(self, matrix: list[list[int]]) -> tuple[list[list[int]], bool]:
        matrix, changed_compress = self._compress_left(matrix)
        matrix, changed_merge = self._merge_left(matrix)
        matrix, _ = self._compress_left(matrix)
        return matrix, (changed_compress or changed_merge)

    def _move_right(self, matrix: list[list[int]]) -> tuple[list[list[int]], bool]:
        matrix = self._reverse_rows(matrix)
        matrix, changed = self._move_left(matrix)
        matrix = self._reverse_rows(matrix)
        return matrix, changed

    def _move_up(self, matrix: list[list[int]]) -> tuple[list[list[int]], bool]:
        matrix = self._transpose(matrix)
        matrix, changed = self._move_left(matrix)
        matrix = self._transpose(matrix)
        return matrix, changed

    def _move_down(self, matrix: list[list[int]]) -> tuple[list[list[int]], bool]:
        matrix = self._transpose(matrix)
        matrix, changed = self._move_right(matrix)
        matrix = self._transpose(matrix)
        return matrix, changed

    def _current_state(self) -> str:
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

    # ----- Input handling -----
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

            state = self._current_state()
            if state == "WON":
                messagebox.showinfo("Congratulations!", "You reached 2048! 🎉")
                self.is_game_over = True
            elif state == "LOST":
                messagebox.showinfo("Game Over", f"No more moves. Final score: {self.current_score}")
                self.is_game_over = True

    def run(self) -> None:
        self.window.mainloop()


if __name__ == "__main__":
    Game2048GUI().run()

import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
import random
import time

# Set appearance mode and color theme
ctk.set_appearance_mode("dark")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

class Game2048GUI:
    def __init__(self):
        self.window = ctk.CTk()
        self.window.title("2048 Game")
        self.window.geometry("600x700")
        self.window.resizable(False, False)
        
        # Game variables
        self.score = 0
        self.best_score = 0
        self.matrix = []
        self.game_over = False
        
        # Colors for different tile values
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
            2048: "#edc22e"
        }
        
        self.setup_ui()
        self.start_new_game()
        
        # Bind keyboard events
        self.window.bind("<Key>", self.handle_keypress)
        self.window.focus_set()
        
    def setup_ui(self):
        # Title
        title_label = ctk.CTkLabel(
            self.window, 
            text="2048", 
            font=ctk.CTkFont(size=48, weight="bold"),
            text_color="#776e65"
        )
        title_label.pack(pady=20)
        
        # Score frame
        score_frame = ctk.CTkFrame(self.window)
        score_frame.pack(pady=10)
        
        # Current score
        self.score_label = ctk.CTkLabel(
            score_frame,
            text="Score: 0",
            font=ctk.CTkFont(size=20),
            text_color="#776e65"
        )
        self.score_label.pack(side="left", padx=20)
        
        # Best score
        self.best_score_label = ctk.CTkLabel(
            score_frame,
            text="Best: 0",
            font=ctk.CTkFont(size=20),
            text_color="#776e65"
        )
        self.best_score_label.pack(side="left", padx=20)
        
        # New game button
        new_game_btn = ctk.CTkButton(
            score_frame,
            text="New Game",
            command=self.start_new_game,
            font=ctk.CTkFont(size=16),
            fg_color="#8f7a66",
            hover_color="#7f6a56"
        )
        new_game_btn.pack(side="right", padx=20)
        
        # Game grid frame
        self.grid_frame = ctk.CTkFrame(self.window, fg_color="#bbada0")
        self.grid_frame.pack(pady=20)
        
        # Create grid cells
        self.cells = []
        for i in range(4):
            row = []
            for j in range(4):
                cell = ctk.CTkLabel(
                    self.grid_frame,
                    text="",
                    width=100,
                    height=100,
                    font=ctk.CTkFont(size=32, weight="bold"),
                    fg_color="#cdc1b4",
                    text_color="#776e65"
                )
                cell.grid(row=i, column=j, padx=5, pady=5)
                row.append(cell)
            self.cells.append(row)
        
        # Instructions
        instructions = ctk.CTkLabel(
            self.window,
            text="Use arrow keys or WASD to move tiles",
            font=ctk.CTkFont(size=14),
            text_color="#776e65"
        )
        instructions.pack(pady=10)
        
    def start_new_game(self):
        """Initialize a new game"""
        self.score = 0
        self.game_over = False
        
        # Initialize empty matrix
        self.matrix = []
        for i in range(4):
            self.matrix.append([0] * 4)
        
        # Add initial tiles
        self.add_new_tile()
        self.add_new_tile()
        
        self.update_display()
        self.update_score()
        
    def add_new_tile(self):
        """Add a new tile (2 or 4) to a random empty cell"""
        empty_cells = []
        for i in range(4):
            for j in range(4):
                if self.matrix[i][j] == 0:
                    empty_cells.append((i, j))
        
        if empty_cells:
            i, j = random.choice(empty_cells)
            # 90% chance for 2, 10% chance for 4
            self.matrix[i][j] = 2 if random.random() < 0.9 else 4
    
    def update_display(self):
        """Update the visual display of the game grid"""
        for i in range(4):
            for j in range(4):
                value = self.matrix[i][j]
                cell = self.cells[i][j]
                
                if value == 0:
                    cell.configure(text="", fg_color="#cdc1b4")
                else:
                    cell.configure(
                        text=str(value),
                        fg_color=self.tile_colors.get(value, "#edc22e")
                    )
                    
                    # Adjust font size based on value length
                    if value < 100:
                        cell.configure(font=ctk.CTkFont(size=32, weight="bold"))
                    elif value < 1000:
                        cell.configure(font=ctk.CTkFont(size=28, weight="bold"))
                    else:
                        cell.configure(font=ctk.CTkFont(size=24, weight="bold"))
    
    def update_score(self):
        """Update the score display"""
        self.score_label.configure(text=f"Score: {self.score}")
        if self.score > self.best_score:
            self.best_score = self.score
            self.best_score_label.configure(text=f"Best: {self.best_score}")
    
    def compress(self, matrix):
        """Compress the matrix by moving all non-zero tiles to the left"""
        changed = False
        new_matrix = []
        
        for i in range(4):
            new_matrix.append([0] * 4)
            
        for i in range(4):
            pos = 0
            for j in range(4):
                if matrix[i][j] != 0:
                    new_matrix[i][pos] = matrix[i][j]
                    if j != pos:
                        changed = True
                    pos += 1
        
        return new_matrix, changed
    
    def merge(self, matrix):
        """Merge adjacent tiles with the same value"""
        changed = False
        
        for i in range(4):
            for j in range(3):
                if matrix[i][j] == matrix[i][j + 1] and matrix[i][j] != 0:
                    matrix[i][j] *= 2
                    matrix[i][j + 1] = 0
                    self.score += matrix[i][j]
                    changed = True
        
        return matrix, changed
    
    def reverse(self, matrix):
        """Reverse each row of the matrix"""
        new_matrix = []
        for i in range(4):
            new_matrix.append(matrix[i][::-1])
        return new_matrix
    
    def transpose(self, matrix):
        """Transpose the matrix (swap rows and columns)"""
        new_matrix = []
        for i in range(4):
            new_matrix.append([])
            for j in range(4):
                new_matrix[i].append(matrix[j][i])
        return new_matrix
    
    def move_left(self, matrix):
        """Move tiles to the left"""
        new_matrix, changed1 = self.compress(matrix)
        new_matrix, changed2 = self.merge(new_matrix)
        changed = changed1 or changed2
        new_matrix, _ = self.compress(new_matrix)
        return new_matrix, changed
    
    def move_right(self, matrix):
        """Move tiles to the right"""
        new_matrix = self.reverse(matrix)
        new_matrix, changed = self.move_left(new_matrix)
        new_matrix = self.reverse(new_matrix)
        return new_matrix, changed
    
    def move_up(self, matrix):
        """Move tiles up"""
        new_matrix = self.transpose(matrix)
        new_matrix, changed = self.move_left(new_matrix)
        new_matrix = self.transpose(new_matrix)
        return new_matrix, changed
    
    def move_down(self, matrix):
        """Move tiles down"""
        new_matrix = self.transpose(matrix)
        new_matrix, changed = self.move_right(new_matrix)
        new_matrix = self.transpose(new_matrix)
        return new_matrix, changed
    
    def check_game_state(self):
        """Check if the game is won, lost, or still ongoing"""
        # Check for win
        for i in range(4):
            for j in range(4):
                if self.matrix[i][j] == 2048:
                    return "WON"
        
        # Check for empty cells
        for i in range(4):
            for j in range(4):
                if self.matrix[i][j] == 0:
                    return "GAME NOT OVER"
        
        # Check for possible merges
        for i in range(4):
            for j in range(3):
                if self.matrix[i][j] == self.matrix[i][j + 1]:
                    return "GAME NOT OVER"
        
        for i in range(3):
            for j in range(4):
                if self.matrix[i][j] == self.matrix[i + 1][j]:
                    return "GAME NOT OVER"
        
        return "LOST"
    
    def handle_keypress(self, event):
        """Handle keyboard input for game movement"""
        if self.game_over:
            return
        
        key = event.keysym.lower()
        changed = False
        
        if key in ['left', 'a']:
            self.matrix, changed = self.move_left(self.matrix)
        elif key in ['right', 'd']:
            self.matrix, changed = self.move_right(self.matrix)
        elif key in ['up', 'w']:
            self.matrix, changed = self.move_up(self.matrix)
        elif key in ['down', 's']:
            self.matrix, changed = self.move_down(self.matrix)
        
        if changed:
            self.add_new_tile()
            self.update_display()
            self.update_score()
            
            # Check game state
            state = self.check_game_state()
            if state == "WON":
                messagebox.showinfo("Congratulations!", "You've won! You reached 2048!")
                self.game_over = True
            elif state == "LOST":
                messagebox.showinfo("Game Over", f"Game Over! Final Score: {self.score}")
                self.game_over = True
    
    def run(self):
        """Start the game"""
        self.window.mainloop()

if __name__ == "__main__":
    game = Game2048GUI()
    game.run()
