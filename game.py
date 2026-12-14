import streamlit as st
import random

SYMBOLS = ["🍎", "🐶", "🚗", "⭐", "🎵", "🎈", "🍕", "⚽"] * 2
random.shuffle(SYMBOLS)

root.title("เกมจับคู่")

buttons = []
flipped = []
matched = set()
moves = 0

status_label = tk.Label(root, text="จำนวนครั้งที่เปิด: 0", font=("Arial", 14))
status_label.grid(row=4, column=0, columnspan=4, pady=8)


def hide_cards():
  for idx in flipped:
    if idx not in matched:
      buttons[idx].config(text="?", bg="#4A90E2", fg="white")
  flipped.clear()


def on_click(idx):
  global moves
  if idx in flipped or idx in matched or len(flipped) == 2:
    return

  buttons[idx].config(text=SYMBOLS[idx], bg="white", fg="black")
  flipped.append(idx)

  if len(flipped) == 2:
    moves += 1
    status_label.config(text=f"จำนวนครั้งที่เปิด: {moves}")
    i, j = flipped
    if SYMBOLS[i] == SYMBOLS[j]:
      matched.update([i, j])
      flipped.clear()
      if len(matched) == len(SYMBOLS):
        status_label.config(text=f"ชนะแล้ว! ใช้ทั้งหมด {moves} ครั้ง")
    else:
      root.after(700, hide_cards)


for idx in range(len(SYMBOLS)):
  btn = tk.Button(
      root,
      text="?",
      width=6,
      height=3,
      font=("Arial", 18, "bold"),
      bg="#4A90E2",
      fg="white",
      command=lambda i=idx: on_click(i),
  )
  btn.grid(row=idx // 4, column=idx % 4, padx=4, pady=4)
  buttons.append(btn)

root.mainloop()

if __name__ == "__main__":
    main()
