import random
import streamlit as st

class LineMatchGame:
    def __init__(self, root):
        self.root = root
        self.root.title("เกมลากเส้นจับคู่")
        self.canvas = tk.Canvas(root, width=600, height=400, bg="white")
        self.canvas.pack()

        self.pairs = [
            ("แมว", "Cat"),
            ("สุนัข", "Dog"),
            ("นก", "Bird"),
            ("ปลา", "Fish"),
        ]
        self.left_items = []
        self.right_items = []
        self.start_item = None
        self.temp_line = None
        self.matched_pairs = set()

        self.setup_board()
        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)

    def setup_board(self):
        left_words = [p[0] for p in self.pairs]
        right_words = [p[1] for p in self.pairs]
        random.shuffle(right_words)

        for i, word in enumerate(left_words):
            y = 70 + i * 80
            box = self.canvas.create_rectangle(80, y - 25, 220, y + 25, fill="#E3F2FD", outline="#1976D2", width=2)
            text = self.canvas.create_text(150, y, text=word, font=("Arial", 14, "bold"))
            self.left_items.append({"word": word, "x": 220, "y": y, "box": box, "text": text})

        for i, word in enumerate(right_words):
            y = 70 + i * 80
            box = self.canvas.create_rectangle(380, y - 25, 520, y + 25, fill="#FFF3E0", outline="#F57C00", width=2)
            text = self.canvas.create_text(450, y, text=word, font=("Arial", 14, "bold"))
            self.right_items.append({"word": word, "x": 380, "y": y, "box": box, "text": text})

    def find_left(self, x, y):
        for item in self.left_items:
            if 80 <= x <= 220 and item["y"] - 25 <= y <= item["y"] + 25:
                return item
        return None

    def find_right(self, x, y):
        for item in self.right_items:
            if 380 <= x <= 520 and item["y"] - 25 <= y <= item["y"] + 25:
                return item
        return None

    def on_press(self, event):
        item = self.find_left(event.x, event.y)
        if item and item["word"] not in self.matched_pairs:
            self.start_item = item
            self.temp_line = self.canvas.create_line(item["x"], item["y"], event.x, event.y, fill="#1976D2", width=3)

    def on_drag(self, event):
        if self.start_item and self.temp_line:
            self.canvas.coords(self.temp_line, self.start_item["x"], self.start_item["y"], event.x, event.y)

    def on_release(self, event):
        if not self.start_item:
            return
        target = self.find_right(event.x, event.y)
        correct_right = dict(self.pairs)[self.start_item["word"]]

        if target and target["word"] == correct_right:
            self.canvas.coords(self.temp_line, self.start_item["x"], self.start_item["y"], target["x"], target["y"])
            self.canvas.itemconfig(self.temp_line, fill="green", width=3)
            self.canvas.itemconfig(self.start_item["box"], fill="#C8E6C9")
            self.canvas.itemconfig(target["box"], fill="#C8E6C9")
            self.matched_pairs.add(self.start_item["word"])
        elif self.temp_line:
            self.canvas.delete(self.temp_line)

        self.start_item = None
        self.temp_line = None

if __name__ == "__main__":
    root = tk.Tk()
    game = LineMatchGame(root)
    root.mainloop()
