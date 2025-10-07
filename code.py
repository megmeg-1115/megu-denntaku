import tkinter as tk
from tkinter import Canvas
import random
import math

# --- 計算処理群 ---
def press(ch):
    if display_var.get() == "0":
        display_var.set(str(ch))
    else:
        display_var.set(display_var.get() + str(ch))

def press_op(op):
    s = display_var.get()
    if s and s[-1] in "+-*/":
        display_var.set(s[:-1] + op)
    else:
        display_var.set(s + op)

def clear_all():
    display_var.set("0")

def backspace():
    s = display_var.get()
    if len(s) <= 1:
        display_var.set("0")
    else:
        display_var.set(s[:-1])

def calc_equal():
    expr = display_var.get()
    try:
        for ch in expr:
            if ch not in "0123456789+-*/.()":
                raise ValueError("invalid char")
        result = eval(expr)
        display_var.set(str(result))
    except ZeroDivisionError:
        display_var.set("エラー(0除算)")
    except Exception:
        display_var.set("エラー")

def on_key(e: tk.Event):
    ks = e.keysym
    ch = e.char
    if ch in "0123456789.()":
        press(ch); return "break"
    if ch == "=" or ks in ("Return", "KP_Enter"):
        calc_equal(); return "break"
    if ks == "BackSpace":
        backspace(); return "break"
    if ks == "Escape" or ch in ("c", "C"):
        clear_all(); return "break"
    if ks in ("plus", "KP_Add"):
        press_op("+"); return "break"
    if ks in ("minus", "KP_Subtract"):
        press_op("-"); return "break"
    if ks in ("asterisk", "KP_Multiply"):
        press_op("*"); return "break"
    if ks in ("slash", "KP_Divide"):
        press_op("/"); return "break"
    if ch in "+-*/":
        press_op(ch); return "break"
    return "break"

# --- UI ---
root = tk.Tk()
root.title("めぐ電卓🎀🌙")
root.geometry("320x430")
root.resizable(False, False)

# 🌌 夜空グラデーション背景
canvas = tk.Canvas(root, width=320, height=430, highlightthickness=0)
canvas.pack(fill="both", expand=True)

# グラデーション（濃紺→紫→淡青）
for i in range(430):
    r = int(15 + i * 0.1)
    g = int(15 + i * 0.15)
    b = int(50 + i * 0.25)
    color = f"#{r:02x}{g:02x}{b:02x}"
    canvas.create_line(0, i, 320, i, fill=color)

# ✨ 星だけ残す（70個ランダム配置）
import random
for _ in range(70):
    x = random.randint(0, 320)
    y = random.randint(0, 200)
    s = random.choice([1, 2])
    color = random.choice(["#FFFFFF", "#FFFACD", "#B8C7FF"])
    canvas.create_oval(x, y, x+s, y+s, fill=color, outline="")

# 🌠 流れ星
for _ in range(3):
    x = random.randint(20, 260)
    y = random.randint(30, 120)
    canvas.create_line(x, y, x + 40, y + 10, fill="#FFFFE0", width=1)

# ---- ここからウィジェット配置 ----
display_var = tk.StringVar(value="0")
display = tk.Entry(
    root,
    textvariable=display_var,
    font=("Meiryo", 24, "bold"),
    bd=4,
    relief="ridge",
    justify="right",
    state="readonly",
    readonlybackground="#E8EAF6",
    fg="#17223B"
)

# 📐 表示幅を少し短くして中央に合わせる（左右バランス）
canvas.create_window(160, 60, window=display, width=280, height=60)

# 丸っぽいボタン作成関数
def make_btn(text, cmd, bg, fg="#1C1C1C"):
    b = tk.Button(
        root,
        text=text,
        command=cmd,
        font=("Meiryo", 16, "bold"),
        bg=bg,
        fg=fg,
        activebackground="#A3BFFA",
        activeforeground="white",
        relief="flat",
        bd=0,
        highlightthickness=0
    )
    return b

# パステル夜空カラー
colors = {
    "light": "#D1E8FF",
    "mid": "#C5CAE9",
    "dark": "#B39DDB",
    "accent": "#9FA8DA",
}

# ボタン配置
btns = [
    [("C", clear_all, colors["accent"]), ("⌫", backspace, colors["accent"]), ("(", lambda: press("("), colors["light"]), (")", lambda: press(")"), colors["light"])],
    [("7", lambda: press("7"), colors["light"]), ("8", lambda: press("8"), colors["light"]), ("9", lambda: press("9"), colors["light"]), ("÷", lambda: press_op("/"), colors["mid"])],
    [("4", lambda: press("4"), colors["light"]), ("5", lambda: press("5"), colors["light"]), ("6", lambda: press("6"), colors["light"]), ("×", lambda: press_op("*"), colors["mid"])],
    [("1", lambda: press("1"), colors["light"]), ("2", lambda: press("2"), colors["light"]), ("3", lambda: press("3"), colors["light"]), ("−", lambda: press_op("-"), colors["mid"])],
    [("0", lambda: press("0"), colors["light"]), (".", lambda: press("."), colors["light"]), ("=", calc_equal, colors["dark"]), ("＋", lambda: press_op("+"), colors["mid"])],
]

# ボタン間隔
start_x, start_y = 55, 140
cell_w, cell_h = 60, 52
gap_x, gap_y = 10, 10

# キーボード入力も有効
root.bind_all("<Key>", on_key)

# Canvas上に配置
for r, row in enumerate(btns):
    for c, (label, fn, bg) in enumerate(row):
        b = make_btn(label, fn, bg)
        canvas.create_window(
            start_x + c * (cell_w + gap_x),
            start_y + r * (cell_h + gap_y),
            window=b,
            width=cell_w,
            height=cell_h
        )

# フォーカス
root.after(50, lambda: root.focus_force())
root.mainloop()
