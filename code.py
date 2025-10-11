# simple_calc_ru.py
import tkinter as tk

APP_NAME = "る 電卓"

# ===== カラー設定 =====
BG           = "#E6F4FF"  # 背景（水色）
PANEL        = "#D5EEFF"  # 電卓パネル
BTN          = "#CBE7FF"  # 通常ボタン
BTN_OP       = "#BDE0FE"  # 演算子ボタン
BTN_EQ       = "#8ECDF7"  # =ボタン
BTN_ACCENT   = "#A7DBFF"  # 機能ボタン（AC, CE, ±, %）
BTN_TXT      = "#0F172A"
DISPLAY_TXT  = "#0B1220"
BORDER       = "#9BD2FF"

FONT_MAIN = ("Segoe UI", 13)
FONT_OP   = ("Segoe UI", 13, "bold")
FONT_DISP = ("Consolas", 24)

# ===== 安全な評価関数 =====
def sanitize(expr: str) -> str:
    expr = expr.replace("×", "*").replace("÷", "/")
    return "".join("/100" if ch == "%" else ch for ch in expr)

def safe_eval(expr: str) -> str:
    if not expr.strip(): return ""
    try:
        expr = sanitize(expr)
        for ch in expr:
            if ch not in "0123456789+-*/().%×÷ ":
                raise ValueError
        val = eval(expr, {"__builtins__": {}}, {})
        if isinstance(val, float):
            val = round(val, 12)
        s = f"{val}"
        return s[:-2] if s.endswith(".0") else s
    except ZeroDivisionError:
        return "Error(0で割れない)"
    except Exception:
        return "Error"

# ===== メインクラス =====
class SimpleCalc(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_NAME)
        self.geometry("360x520")
        self.configure(bg=BG)
        self.minsize(320, 480)

        self.expr = ""
        self.result = ""
        self.history = []

        outer = tk.Frame(self, bg=BG)
        outer.pack(fill="both", expand=True, padx=14, pady=14)

        # 表示部
        disp_frame = tk.Frame(outer, bg=PANEL, bd=0, highlightthickness=1, highlightbackground=BORDER)
        disp_frame.pack(fill="x", pady=(0, 10))

        self.lbl_history = tk.Label(
            disp_frame, text="", anchor="e",
            bg=PANEL, fg="#64748B", font=("Consolas", 12), padx=12
        )
        self.lbl_history.pack(fill="x", pady=(8, 0))

        self.lbl_expr = tk.Label(
            disp_frame, text="", anchor="e",
            bg=PANEL, fg=DISPLAY_TXT, font=FONT_DISP, padx=12
        )
        self.lbl_expr.pack(fill="x", pady=(0, 4))  # 縦を短く

        # ボタンエリア
        grid = tk.Frame(outer, bg=BG)
        grid.pack(fill="both", expand=True)

        rows = [
            [("AC", self.act_ac, BTN_ACCENT),
             ("CE", self.act_ce, BTN_ACCENT),
             ("±", self.act_sign, BTN_ACCENT),
             ("%", lambda: self.add("%"), BTN_ACCENT)],
            [("7", lambda: self.add("7"), BTN),
             ("8", lambda: self.add("8"), BTN),
             ("9", lambda: self.add("9"), BTN),
             ("÷", lambda: self.add("÷"), BTN_OP)],
            [("4", lambda: self.add("4"), BTN),
             ("5", lambda: self.add("5"), BTN),
             ("6", lambda: self.add("6"), BTN),
             ("×", lambda: self.add("×"), BTN_OP)],
            [("1", lambda: self.add("1"), BTN),
             ("2", lambda: self.add("2"), BTN),
             ("3", lambda: self.add("3"), BTN),
             ("−", lambda: self.add("-"), BTN_OP)],
            [("0", lambda: self.add("0"), BTN),
             (".", lambda: self.add("."), BTN),
             ("(", lambda: self.add("("), BTN),
             (")", lambda: self.add(")"), BTN)],
        ]

        for r, row in enumerate(rows):
            for c, (text, cmd, color) in enumerate(row):
                self.make_btn(grid, text, cmd, color).grid(row=r, column=c, sticky="nsew", padx=6, pady=6)

        self.make_btn(grid, "⌫", self.act_backspace, BTN).grid(row=5, column=0, sticky="nsew", padx=6, pady=6)
        self.make_btn(grid, "=", self.act_equal, BTN_EQ, bold=True).grid(row=5, column=1, columnspan=2, sticky="nsew", padx=6, pady=6)
        self.make_btn(grid, "+", lambda: self.add("+"), BTN_OP, bold=True).grid(row=5, column=3, sticky="nsew", padx=6, pady=6)

        for i in range(6): grid.rowconfigure(i, weight=1)
        for i in range(4): grid.columnconfigure(i, weight=1)

        # キーバインド
        for n in "0123456789": self.bind(n, lambda e, t=n: self.add(t))
        for op in "+-*/().": self.bind(op, lambda e, t=op: self.add(t))
        self.bind("<Return>", lambda e: self.act_equal())
        self.bind("<BackSpace>", lambda e: self.act_backspace())
        self.bind("<Escape>", lambda e: self.act_ac())
        self.bind("<Delete>", lambda e: self.act_ce())
        self.bind("/", lambda e: self.add("÷"))
        self.bind("x", lambda e: self.add("×"))
        self.bind("X", lambda e: self.add("×"))

        self.refresh()

    # ===== ボタン作成 =====
    def make_btn(self, parent, text, cmd, color, bold=False):
        btn = tk.Button(
            parent, text=text, command=cmd,
            bg=color, fg=BTN_TXT, bd=0, relief="flat",
            activebackground="#DDEEFF", activeforeground=BTN_TXT,
            font=(FONT_OP if bold else FONT_MAIN), cursor="hand2"
        )
        def on_enter(_): btn.config(bg="#ECF6FF")
        def on_leave(_): btn.config(bg=color)
        btn.bind("<Enter>", on_enter); btn.bind("<Leave>", on_leave)
        return btn

    # ===== 操作関数 =====
    def add(self, token: str):
        if not self.expr and token in "+*/÷×)":
            return
        if self.expr and token in "+-*/÷×" and self.expr[-1] in "+-*/÷×":
            self.expr = self.expr[:-1] + token
        else:
            self.expr += token
        self.refresh(live=True)

    def act_backspace(self):
        if self.expr:
            self.expr = self.expr[:-1]
            self.refresh(live=True)

    def act_ac(self):
        self.expr = ""
        self.result = ""
        self.refresh()

    def act_ce(self):
        if not self.expr: return
        i = len(self.expr) - 1
        while i >= 0 and (self.expr[i].isdigit() or self.expr[i] in ".%"):
            i -= 1
        self.expr = self.expr[:i+1]
        self.refresh(live=True)

    def act_sign(self):
        if not self.expr: return
        i = len(self.expr) - 1
        while i >= 0 and (self.expr[i].isdigit() or self.expr[i] in ".%"): i -= 1
        block = self.expr[i+1:]
        if not block: return
        self.expr = self.expr[:i+1] + f"(-{block})"
        self.refresh(live=True)

    def act_equal(self):
        res = safe_eval(self.expr)
        if res.startswith("Error"):
            self.result = res
        else:
            self.result = res
            if self.expr:
                self.history.append(f"{self.expr} = {res}")
                self.history = self.history[-3:]
            self.expr = res
        self.refresh()

    def refresh(self, live=False):
        self.lbl_history.config(text="   ".join(self.history))
        self.lbl_expr.config(text=(self.expr or "0") if (live or not self.result) else self.result)

if __name__ == "__main__":
    app = SimpleCalc()
    app.mainloop()
