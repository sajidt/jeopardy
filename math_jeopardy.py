import tkinter as tk
from tkinter import font as tkfont

categories = {
    "Arithmetic": [
        {"q": "A bakery sells 3/4 of a cake in the morning and 5/8 of a cake in the afternoon. "
              "How much cake was sold in total?", "a": "11/8"},
        {"q": "A farmer has a square field of side length 15 m. He removes a smaller square field "
              "of side 12 m inside it. What is the area difference?", "a": "81"},
        {"q": "Evaluate: 2^3 * 5 - 7", "a": "33"},
        {"q": "A store gives a 20% discount on an item that costs $450. How much is the discount?", "a": "90"},
        {"q": "Simplify this expression: ((8^2) × (9 − 3))/2^3", "a": "48"},
    ],
    "Algebra": [
        {"q": "Solve for x: 2x + 7 = 19", "a": "6"},
        {"q": "If 3(x − 4) = 12, what is the value of x?", "a": "8"},
        {"q": "If 2x + 3y = 12 and y = 2, find the value of x.", "a": "3"},
        {"q": "Expand the expression: (x + 5)(x − 3).", "a": "x^2 + 2x − 15"},
        {"q": "Find the value of x: x² − 9x + 20 = 0", "a": "x=5 or x=4"},
    ],
    "Geometry": [
        {"q": "A triangle has sides 7 cm, 24 cm, and 25 cm. What is its perimeter?", "a": "56"},
        {"q": "Find the area of a circle with radius 7 cm. Use π = 22/7.", "a": "154"},
        {"q": "A trapezoid has parallel sides of length 6 cm and 10 cm, with a height of 4 cm. "
              "What is its area?", "a": "32"},
        {"q": "Find the length of the diagonal of a rectangle with sides 9 cm and 12 cm.", "a": "15"},
        {"q": "Find the volume of a cylinder with radius 3 cm and height 10 cm. Use π = 3.14.", "a": "282.6"},
    ],
    "Probability": [
        {"q": "Two dice are rolled at the same time. What is the probability that the sum is 7?", "a": "6/36"},
        {"q": "A coin is flipped twice. What is the probability of getting exactly one head?", "a": "1/2"},
        {"q": "A bag contains 5 red and 3 blue marbles. Without replacement, what is the probability "
              "of drawing first a red, then a blue?", "a": "15/56"},
        {"q": "In a standard deck of 52 cards, what is the probability of selecting a face card?", "a": "12/52"},
        {"q": "A spinner is numbered 1 through 5. What is the probability of landing on a prime number?", "a": "3/5"},
    ],
    "Ratios": [
    {"q": "A recipe uses 3 cups of flour for every 2 cups of sugar. "
          "If you use 9 cups of flour, how much sugar is needed?", "a": "6 cups"},
    {"q": "The ratio of boys to girls in a class is 5:3. "
          "If there are 20 boys, how many girls are there?", "a": "12"},
    {"q": "A map scale shows 1 cm = 5 km. "
          "If two towns are 7 cm apart on the map, what is the actual distance?", "a": "35 km"},
    {"q": "The ratio of the lengths of two rectangles is 4:5. "
          "If the shorter rectangle is 12 cm long, what is the length of the longer rectangle?", "a": "15 cm"},
    {"q": "In a bag of marbles, the ratio of red to blue to green is 2:3:5. "
          "If there are 50 marbles, how many are blue?", "a": "15"},
    ],
}

values = [100, 200, 300, 400, 500]


class JeopardyGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Math Jeopardy (Grade 8)")
        self.root.configure(bg="blue")
        self.score = 0
        self.buttons = {}

        # Fonts
        self.button_font = tkfont.Font(family="Arial", weight="bold")
        self.header_font = tkfont.Font(family="Arial", weight="bold")
        self.score_font = tkfont.Font(family="Arial", weight="bold")
        self.overlay_font = tkfont.Font(family="Arial", weight="bold")

        rows = len(values) + 2
        cols = len(categories)

        for r in range(rows):
            root.rowconfigure(r, weight=1)
        for c in range(cols):
            root.columnconfigure(c, weight=1)

        # Score label
        self.score_label = tk.Label(
            root, text=f"Score: {self.score}",
            font=self.score_font,
            bg="blue", fg="white"
        )
        self.score_label.grid(row=0, column=0, columnspan=cols, sticky="nsew")

        # Category headers
        for col, cat in enumerate(categories.keys()):
            tk.Label(
                root, text=cat,
                font=self.header_font,
                bg="blue", fg="white",
                anchor="center",
                borderwidth=2, relief="ridge"
            ).grid(row=1, column=col, sticky="nsew")

        # Question buttons
        for col, (cat, qs) in enumerate(categories.items()):
            for row, val in enumerate(values):
                btn = tk.Button(
                    root, text=str(val),
                    command=lambda c=cat, r=row, v=val: self.ask_question(c, r, v),
                    font=self.button_font,
                    bg="blue", fg="white",
                    activebackground="navy", activeforeground="yellow"
                )
                btn.grid(row=row+2, column=col, sticky="nsew")
                self.buttons[(cat, row)] = btn

        # Resize font when window resizes
        self.root.bind("<Configure>", self.resize_fonts)

    def resize_fonts(self, event):
        # Avoid jitter when overlay is active
        if hasattr(self, "overlay_active") and self.overlay_active:
            return

        base_size = max(10, int(event.width / 40))
        self.button_font.configure(size=base_size)
        self.header_font.configure(size=int(base_size * 0.4))
        self.score_font.configure(size=int(base_size * 0.5))
        self.overlay_font.configure(size=max(24, int(event.width / 20 * 0.75)))  # reduced by 25%


    def ask_question(self, category, row, value):
        self.overlay_active = True
        q_data = categories[category][row]
        question, answer = q_data["q"], q_data["a"]

        self.buttons[(category, row)].config(state="disabled")

        # Full screen overlay
        overlay = tk.Frame(self.root, bg="blue")
        overlay.place(relx=0, rely=0, relwidth=1, relheight=1)

        q_label = tk.Label(
            overlay, text=question,
            font=self.overlay_font, fg="white", bg="blue",
            justify="center", wraplength=self.root.winfo_width() - 100
        )
        q_label.pack(expand=True, pady=50)

   # Button row
        button_frame = tk.Frame(overlay, bg="blue")
        button_frame.pack(pady=30, fill="x")

        def check_answer():
            q_label.config(text=f"{question}\n\nAnswer: {answer}")

        def back_to_board():
            self.overlay_active = False
            overlay.destroy()

        # Smaller buttons (about 50% reduced)
        check_btn = tk.Button(
            button_frame, text="Check Answer",
            command=check_answer,
            font=("Arial", int(self.overlay_font.cget("size") * 0.5), "bold"),
            bg="navy", fg="white",
            height=1
        )
        check_btn.pack(side="left", expand=True, fill="x", padx=20)

        back_btn = tk.Button(
            button_frame, text="Back to Board",
            command=back_to_board,
            font=("Arial", int(self.overlay_font.cget("size") * 0.5), "bold"),
            bg="navy", fg="white",
            height=1
        )
        back_btn.pack(side="right", expand=True, fill="x", padx=20)

if __name__ == "__main__":
    root = tk.Tk()
    game = JeopardyGame(root)
    root.mainloop()