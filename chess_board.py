import tkinter as tk
from tkinter import font as tkFont

def short_number(num):
    thresholds = [
        (1_000_000_000_000_000_000, "Qi"),
        (1_000_000_000_000_000, "Q"),
        (1_000_000_000_000, "T"),
        (1_000_000_000, "B"),
        (1_000_000, "M"),
        (1_000, "K")
    ]
    for thresh, suffix in thresholds:
        if num >= thresh:
            return f"{round(num / thresh, 1)}{suffix}"
    return str(num)

def get_magnitude(num):
    if num >= 1_000_000_000_000_000_000:
        return "Qi"
    elif num >= 1_000_000_000_000_000:
        return "Q"
    elif num >= 1_000_000_000_000:
        return "T"
    elif num >= 1_000_000_000:
        return "B"
    elif num >= 1_000_000:
        return "M"
    elif num >= 1_000:
        return "K"
    return ""

class RiceGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Rice and Chessboard Game")
        self.square = 1
        self.grains = [2**i for i in range(64)]
        self.current_magnitude = get_magnitude(self.grains[self.square - 1])

        # Layout with grid
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)  # Canvas gets all extra space
        self.root.grid_columnconfigure(1, weight=0)  # Legend fixed width

        # Canvas for chessboard
        self.canvas = tk.Canvas(root, bg="white", highlightthickness=0)
        self.canvas.grid(row=0, column=0, sticky="nsew")

        # Legend frame fixed width
        self.legend_frame = tk.Frame(root, bg="lightblue", width=200)
        self.legend_frame.grid(row=0, column=1, sticky="ns")
        self.legend_frame.grid_propagate(False)  # Fix width

        self.legend_font = tkFont.Font(family="Arial", size=14, weight="bold")
        self.legend_label = tk.Label(
            self.legend_frame,
            justify=tk.LEFT,
            bg="lightblue",
            font=self.legend_font
        )
        self.legend_label.pack(padx=10, pady=10, anchor="n")

        self.squares = []
        self.resize_after_id = None

        self.create_board()
        self.update_legend()

        self.canvas.bind("<Configure>", self.debounce_resize)
        self.root.bind("<Key>", self.next_square)

    def get_legend_text(self):
        return [
            ("1K = 1,000 grains", "K"),
            ("1M = 1,000,000 grains", "M"),
            ("1B = 1,000,000,000 grains", "B"),
            ("1T = 1,000,000,000,000 grains", "T"),
            ("1Q = 1,000,000,000,000,000 grains", "Q"),
            ("1Qi = 1,000,000,000,000,000,000 grains", "Qi")
        ]

    def magnitude_threshold(self, mag):
        thresholds = {
            "K": 1_000,
            "M": 1_000_000,
            "B": 1_000_000_000,
            "T": 1_000_000_000_000,
            "Q": 1_000_000_000_000_000,
            "Qi": 1_000_000_000_000_000_000
        }
        return thresholds.get(mag, 0)

    def update_legend(self):
        magnitude = get_magnitude(self.grains[self.square - 1])
        self.current_magnitude = magnitude
        text_parts = []

        for line, mag in self.get_legend_text():
            if self.grains[self.square - 1] >= self.magnitude_threshold(mag):
                prefix = "▶" if mag == magnitude else "   "
                text_parts.append(f"{prefix} {line}")

        # Add final weight note and global rice comparison if last square is reached
        if self.square == 64:
            text_parts.append("\n≈ 369 trillion kilograms of rice")
            text_parts.append("≈ 500 years of rice production worldwide")

        self.legend_label.config(text="\n".join(text_parts))

    def resize_legend_font(self):
        height = self.legend_frame.winfo_height()
        new_size = min(max(int(height / 25), 10), 20)  # Gentle scaling
        if self.legend_font['size'] != new_size:
            self.legend_font.configure(size=new_size)

    def create_board(self):
        rows, cols = 8, 8
        for row in range(rows):
            row_items = []
            for col in range(cols):
                rect_id = self.canvas.create_rectangle(0, 0, 0, 0, fill="white", outline="black")
                text_id = self.canvas.create_text(0, 0, text="", fill="red", font=("Arial", 12, "bold"))
                row_items.append((rect_id, text_id))
            self.squares.append(row_items)
        self.redraw_board()

    def redraw_board(self):
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()
        if width <= 0 or height <= 0:
            return

        rows, cols = 8, 8
        cell_size = min(width, height) / rows
        colors = ["white", "black"]

        for row in range(rows):
            for col in range(cols):
                square_num = row * cols + col + 1
                rect_id, text_id = self.squares[row][col]
                x1 = col * cell_size
                y1 = row * cell_size
                x2 = x1 + cell_size
                y2 = y1 + cell_size
                color = colors[(row + col) % 2]
                if square_num == self.square:
                    color = "gold"
                self.canvas.coords(rect_id, x1, y1, x2, y2)
                self.canvas.itemconfig(rect_id, fill=color)
                if square_num == self.square:
                    font_size = max(int(cell_size / 6), 8)
                    self.canvas.coords(text_id, (x1 + x2) / 2, (y1 + y2) / 2)
                    self.canvas.itemconfig(text_id, text=short_number(self.grains[square_num-1]),
                                            font=("Arial", font_size, "bold"), fill="red")
                else:
                    self.canvas.itemconfig(text_id, text="")

    def debounce_resize(self, event):
        if self.resize_after_id:
            self.canvas.after_cancel(self.resize_after_id)
        self.resize_after_id = self.canvas.after(200, self.resize_all)

    def resize_all(self):
        self.redraw_board()
        self.resize_legend_font()

    def next_square(self, event):
        if self.square < 64:
            self.square += 1
            self.update_legend()
            self.redraw_board()

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("1000x700")
    game = RiceGame(root)
    root.mainloop()
