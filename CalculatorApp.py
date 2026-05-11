import tkinter as tk

# ── Colour Palette ──────────────────────────────────────────────
BG          = "#0d0d0d"
DISPLAY_BG  = "#1a1a1a"
HIST_BG     = "#111111"
HIST_FG     = "#888888"
EXPR_FG     = "#555555"

NUM_BG      = "#1e1e2e"   # dark-blue for number keys
NUM_FG      = "#e0e0ff"
NUM_HOVER   = "#2e2e4e"

OP_BG       = "#ff6b35"   # vivid orange for operators
OP_FG       = "#ffffff"
OP_HOVER    = "#ff8c5a"

EQ_BG       = "#06d6a0"   # neon teal for equals
EQ_FG       = "#0d0d0d"
EQ_HOVER    = "#09edb3"

CLR_BG      = "#ef233c"   # red for clear
CLR_FG      = "#ffffff"
CLR_HOVER   = "#ff4d63"

BACK_BG     = "#f77f00"   # amber for backspace
BACK_FG     = "#ffffff"
BACK_HOVER  = "#ffa040"

SPEC_BG     = "#7b2d8b"   # purple for special (%, .)
SPEC_FG     = "#ffffff"
SPEC_HOVER  = "#9b3dab"
# ────────────────────────────────────────────────────────────────


class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.configure(bg=BG)
        self.root.geometry("360x620")
        self.root.resizable(False, False)

        self.num1           = 0.0
        self.operator       = ""
        self.start_new_num  = True
        self.just_evaluated = False

        self._build_ui()
        self._bind_keys()

    # ── UI Construction ─────────────────────────────────────────

    def _build_ui(self):
        # ── History panel ──
        hist_frame = tk.Frame(self.root, bg=HIST_BG, pady=4)
        hist_frame.pack(fill="x", padx=12, pady=(12, 0))

        tk.Label(
            hist_frame, text="HISTORY", bg=HIST_BG, fg="#444444",
            font=("Courier", 8, "bold")
        ).pack(anchor="w", padx=6)

        self.history_box = tk.Listbox(
            hist_frame, height=3, bg=HIST_BG, fg=HIST_FG,
            font=("Courier", 10), bd=0, highlightthickness=0,
            selectbackground="#2a2a2a", activestyle="none", relief="flat"
        )
        self.history_box.pack(fill="x", padx=6, pady=(2, 4))

        # ── Expression label ──
        self.expr_var = tk.StringVar(value="")
        tk.Label(
            self.root, textvariable=self.expr_var,
            bg=BG, fg=EXPR_FG, font=("Courier", 12), anchor="e"
        ).pack(fill="x", padx=16, pady=(10, 0))

        # ── Main display ──
        self.display = tk.Entry(
            self.root, font=("Courier", 28, "bold"),
            bd=0, relief="flat", justify="right",
            bg=DISPLAY_BG, fg="#ffffff",
            insertbackground="#ffffff", readonlybackground=DISPLAY_BG
        )
        self.display.pack(fill="x", padx=12, pady=(2, 10), ipady=12)
        self.display.insert(0, "0")

        # ── Buttons ──
        btn_frame = tk.Frame(self.root, bg=BG)
        btn_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        #   (label,  row, col, bg,       fg,       hover)
        layout = [
            ("C",   0, 0, CLR_BG,  CLR_FG,  CLR_HOVER),
            ("⌫",   0, 1, BACK_BG, BACK_FG, BACK_HOVER),
            ("%",   0, 2, SPEC_BG, SPEC_FG, SPEC_HOVER),
            ("/",   0, 3, OP_BG,   OP_FG,   OP_HOVER),
            ("7",   1, 0, NUM_BG,  NUM_FG,  NUM_HOVER),
            ("8",   1, 1, NUM_BG,  NUM_FG,  NUM_HOVER),
            ("9",   1, 2, NUM_BG,  NUM_FG,  NUM_HOVER),
            ("*",   1, 3, OP_BG,   OP_FG,   OP_HOVER),
            ("4",   2, 0, NUM_BG,  NUM_FG,  NUM_HOVER),
            ("5",   2, 1, NUM_BG,  NUM_FG,  NUM_HOVER),
            ("6",   2, 2, NUM_BG,  NUM_FG,  NUM_HOVER),
            ("-",   2, 3, OP_BG,   OP_FG,   OP_HOVER),
            ("1",   3, 0, NUM_BG,  NUM_FG,  NUM_HOVER),
            ("2",   3, 1, NUM_BG,  NUM_FG,  NUM_HOVER),
            ("3",   3, 2, NUM_BG,  NUM_FG,  NUM_HOVER),
            ("+",   3, 3, OP_BG,   OP_FG,   OP_HOVER),
            (".",   4, 0, SPEC_BG, SPEC_FG, SPEC_HOVER),
            ("0",   4, 1, NUM_BG,  NUM_FG,  NUM_HOVER),
            ("00",  4, 2, NUM_BG,  NUM_FG,  NUM_HOVER),
            ("=",   4, 3, EQ_BG,   EQ_FG,   EQ_HOVER),
        ]

        for (text, row, col, bg, fg, hover) in layout:
            btn = tk.Button(
                btn_frame, text=text, font=("Courier", 15, "bold"),
                bg=bg, fg=fg, activebackground=hover, activeforeground=fg,
                relief="flat", bd=0, cursor="hand2",
                command=lambda t=text: self.handle_input(t)
            )
            btn.grid(row=row, column=col, padx=4, pady=4, sticky="nsew")
            # Hover effect
            btn.bind("<Enter>", lambda e, b=btn, h=hover: b.config(bg=h))
            btn.bind("<Leave>", lambda e, b=btn, c=bg:   b.config(bg=c))

        for i in range(5):
            btn_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            btn_frame.grid_columnconfigure(i, weight=1)

    # ── Keyboard Bindings ────────────────────────────────────────

    def _bind_keys(self):
        self.root.bind("<Key>", self._on_key)

    def _on_key(self, event):
        key    = event.char
        keysym = event.keysym

        if keysym in ("Return", "KP_Enter"):
            self.handle_input("=")
        elif keysym == "BackSpace":
            self.handle_input("⌫")
        elif keysym == "Escape":
            self.handle_input("C")
        elif key in "0123456789":
            self.handle_input(key)
        elif key in "+-*/.%":
            self.handle_input(key)

    # ── Input Handler ────────────────────────────────────────────

    def handle_input(self, text):
        current = self.display.get()

        # ── Clear ──
        if text == "C":
            self._set_display("0")
            self.num1           = 0.0
            self.operator       = ""
            self.start_new_num  = True
            self.just_evaluated = False
            self.expr_var.set("")

        # ── Backspace ──
        elif text == "⌫":
            if current == "Error":
                self._set_display("0")
                return
            new = current[:-1]
            self._set_display(new if new and new not in ("-", "") else "0")

        # ── Percentage ──
        elif text == "%":
            try:
                self._set_display(self._fmt(float(current) / 100))
            except ValueError:
                pass

        # ── Operators ──
        elif text in "+-*/":
            if current == "Error":
                return
            try:
                # Chain operations: if there's a pending operator, evaluate first
                if self.operator and not self.start_new_num:
                    self._evaluate(update_display=True)
                    current = self.display.get()
                self.num1          = float(current)
                self.operator      = text
                self.start_new_num = True
                self.just_evaluated = False
                self.expr_var.set(f"{self._fmt(self.num1)} {text}")
            except ValueError:
                pass

        # ── Equals ──
        elif text == "=":
            self._evaluate(update_display=True)
            self.start_new_num  = True
            self.just_evaluated = True

        # ── Digits / Decimal / "00" ──
        else:
            if current == "Error" or self.start_new_num:
                # Start fresh
                self.start_new_num = False
                if text == ".":
                    self._set_display("0.")
                elif text == "00":
                    self._set_display("0")
                else:
                    self._set_display(text)
                return

            if text == "." and "." in current:
                return  # already has a decimal point

            if text == "00":
                if current == "0":
                    return  # don't allow "000"
                self._set_display(current + "00")
            elif current == "0" and text != ".":
                self._set_display(text)     # replace leading zero
            else:
                self._set_display(current + text)

    # ── Calculation ──────────────────────────────────────────────

    def _evaluate(self, update_display=False):
        if not self.operator:
            return
        current = self.display.get()
        if not current or current == "Error":
            return

        try:
            num2   = float(current)
            op     = self.operator
            result = None

            if op == "+":
                result = self.num1 + num2
            elif op == "-":
                result = self.num1 - num2
            elif op == "*":
                result = self.num1 * num2
            elif op == "/":
                if num2 == 0:
                    self._set_display("Error")
                    self.expr_var.set("")
                    self.operator = ""
                    return
                result = self.num1 / num2

            fmt_result = self._fmt(result)
            expr_str   = f"{self._fmt(self.num1)} {op} {self._fmt(num2)} ="

            # Add to history
            entry = f"{expr_str} {fmt_result}"
            self.history_box.insert(tk.END, entry)
            self.history_box.yview(tk.END)

            self.expr_var.set(expr_str)

            if update_display:
                self._set_display(fmt_result)

            self.operator = ""
            self.num1     = result

        except ValueError:
            self._set_display("Error")

    # ── Helpers ──────────────────────────────────────────────────

    def _set_display(self, value):
        self.display.delete(0, tk.END)
        self.display.insert(0, str(value))

    @staticmethod
    def _fmt(num):
        """Return int string if whole number, else float string."""
        if num is None:
            return "0"
        try:
            if num == int(num) and abs(num) < 1e15:
                return str(int(num))
        except (OverflowError, ValueError):
            pass
        return str(num)


if __name__ == "__main__":
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()