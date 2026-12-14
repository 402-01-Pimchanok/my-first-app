import tkinter as tk

class MatchingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("เกมลากเส้นจับคู่")
        self.canvas = tk.Canvas(root, width=500, height=350, bg="white")
        self.canvas.pack()

        self.score = 0
        self.score_text = self.canvas.create_text(250, 30, text="คะแนน: 0", font=("Arial", 16, "bold"))

        # ข้อมูลฝั่งซ้ายและขวา (ข้อความ, pair_id, ตำแหน่ง x, y)
        left_items = [
            ("แมว", "cat", 100, 100),
            ("สุนัข", "dog", 100, 180),
            ("นก", "bird", 100, 260),
        ]
        right_items = [
            ("Bark", "dog", 400, 100),
            ("Meow", "cat", 400, 180),
            ("Chirp", "bird", 400, 260),
        ]

        self.boxes = {}  # เก็บข้อมูลกล่องทั้งหมด
        self.matched_pairs = set()

        for text, pair_id, x, y in left_items + right_items:
            rect = self.canvas.create_rectangle(x - 45, y - 22, x + 45, y + 22, fill="#e3f2fd", outline="#1976d2", width=2)
            label = self.canvas.create_text(x, y, text=text, font=("Arial", 13))
            self.boxes[rect] = {"pair_id": pair_id, "x": x, "y": y, "side": "left" if x < 250 else "right"}
            self.boxes[label] = self.boxes[rect]
            self.boxes[label]["rect"] = rect

        self.start_box = None
        self.temp_line = None

        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)

    def get_box_at(self, x, y):
        for item in self.canvas.find_overlapping(x, y, x, y):
            if item in self.boxes:
                info = self.boxes[item]
                return info.get("rect", item), info
        return None, None

    def on_press(self, event):
        rect, info = self.get_box_at(event.x, event.y)
        if rect and info["pair_id"] not in self.matched_pairs:
            self.start_box = (rect, info)
            self.temp_line = self.canvas.create_line(info["x"], info["y"], event.x, event.y, width=3, fill="#666")

    def on_drag(self, event):
        if self.temp_line and self.start_box:
            _, info = self.start_box
            self.canvas.coords(self.temp_line, info["x"], info["y"], event.x, event.y)

    def on_release(self, event):
        if not self.temp_line or not self.start_box:
            return

        start_rect, start_info = self.start_box
        end_rect, end_info = self.get_box_at(event.x, event.y)

        if (
            end_rect
            and start_rect != end_rect
            and start_info["side"] != end_info["side"]
            and start_info["pair_id"] == end_info["pair_id"]
            and start_info["pair_id"] not in self.matched_pairs
        ):
            # จับคู่สำเร็จ: ล็อกเส้นสีเขียวและอัปเดตคะแนน
            self.canvas.coords(self.temp_line, start_info["x"], start_info["y"], end_info["x"], end_info["y"])
            self.canvas.itemconfig(self.temp_line, fill="#2e7d32", width=4)
            self.canvas.itemconfig(start_rect, fill="#c8e6c9")
            self.canvas.itemconfig(end_rect, fill="#c8e6c9")
            self.matched_pairs.add(start_info["pair_id"])
            self.score += 1
            self.canvas.itemconfig(self.score_text, text=f"คะแนน: {self.score}")
        else:
            # จับคู่ไม่สำเร็จ: ลบเส้นทิ้ง
            self.canvas.delete(self.temp_line)

        self.start_box = None
        self.temp_line = None

if __name__ == "__main__":
    root = tk.Tk()
    MatchingGame(root)
    root.mainloop()
