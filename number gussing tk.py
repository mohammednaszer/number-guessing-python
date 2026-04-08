
import random
import tkinter as tk
from tkinter import font as tkfont

# ══════════════════════════════════════════
#  إعدادات الألوان
# ══════════════════════════════════════════
BG       = "#0a0a0a"
CARD     = "#111111"
BORDER   = "#222222"
WHITE    = "#ffffff"
GRAY     = "#666666"
GREEN    = "#4ade80"
YELLOW   = "#facc15"
RED      = "#f87171"
BLUE     = "#60a5fa"
ORANGE   = "#fb923c"

DIFFICULTY = {
    "سهل":   {"max": 10, "color": GREEN,  "emoji": "😊"},
    "متوسط": {"max": 7,  "color": YELLOW, "emoji": "😤"},
    "صعب":   {"max": 4,  "color": RED,    "emoji": "💀"},
}

# ══════════════════════════════════════════
#  منطق اللعبة
# ══════════════════════════════════════════
class Game:
    high_score = 0

    def __init__(self, difficulty):
        d = DIFFICULTY[difficulty]
        self.secret      = random.randint(1, 100)
        self.max_att     = d["max"]
        self.attempts    = 0
        self.color       = d["color"]
        self.active      = True

    def guess(self, number):
        self.attempts += 1
        remaining = self.max_att - self.attempts
        diff = abs(number - self.secret)
        temp  = "🧊 بعيد جداً" if diff > 30 else ("🌡️ قريب شوية" if diff > 10 else "🔥 قريب جداً")
        parity = "زوجي" if self.secret % 2 == 0 else "فردي"

        if number == self.secret:
            score = max(100 - (self.attempts - 1) * 10, 10)
            if score > Game.high_score:
                Game.high_score = score
            self.active = False
            return ("correct", f"✅  صح! الرقم كان {self.secret}", score)
        elif self.attempts >= self.max_att:
            self.active = False
            return ("over", f"💀  خلصت المحاولات! الرقم كان {self.secret}", 0)
        else:
            direction = "⬇️  كبير أوي!" if number > self.secret else "⬆️  صغير أوي!"
            return ("cont", f"{direction}  •  {temp}  •  الرقم {parity}  •  متبقي: {remaining}", None)

# ══════════════════════════════════════════
#  التطبيق
# ══════════════════════════════════════════
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("لعبة التخمين 🔢")
        self.resizable(False, False)
        self.configure(bg=BG)
        self.geometry("440x580")

        self.game      = None
        self.diff_var  = tk.StringVar(value="متوسط")

        self._build_menu()

    # ── شاشة القائمة ──────────────────────
    def _build_menu(self):
        self._clear()

        outer = tk.Frame(self, bg=BG)
        outer.place(relx=.5, rely=.5, anchor="center")

        tk.Label(outer, text="🔢 لعبة التخمين", bg=BG, fg=WHITE,
                 font=("Arial", 28, "bold")).pack(pady=(0, 6))
        tk.Label(outer, text="خمّن الرقم السري قبل ما تخلص المحاولات",
                 bg=BG, fg=GRAY, font=("Arial", 12)).pack(pady=(0, 24))

        tk.Label(outer, text="اختار المستوى", bg=BG, fg=GRAY,
                 font=("Arial", 10)).pack(anchor="e", pady=(0, 8))

        btn_frame = tk.Frame(outer, bg=BG)
        btn_frame.pack(pady=(0, 20))

        for name, info in DIFFICULTY.items():
            self._diff_btn(btn_frame, name, info["color"], info["emoji"])

        if Game.high_score > 0:
            hs = tk.Frame(outer, bg="#1a1a00", bd=0, highlightthickness=1,
                          highlightbackground="#facc1555")
            hs.pack(fill="x", pady=(0, 20), ipady=6, ipadx=12)
            tk.Label(hs, text=f"🏆  أعلى نتيجة:  {Game.high_score} نقطة",
                     bg="#1a1a00", fg=YELLOW, font=("Arial", 12, "bold")).pack()

        self._styled_btn(outer, "ابدأ اللعبة ▶", YELLOW, "#000", self._start)

    def _diff_btn(self, parent, name, color, emoji):
        active = self.diff_var.get() == name
        b = tk.Button(
            parent, text=f"{emoji}\n{name}\n{DIFFICULTY[name]['max']} محاولات",
            bg=color  if active else CARD,
            fg=color if active else GRAY,
            font=("Arial", 11, "bold"),
            activebackground=color ,
            relief="flat", bd=0, cursor="hand2",
            width=8, pady=8,
            command=lambda n=name: self._select_diff(n)
        )
        b.pack(side="left", padx=6)
        b.config(highlightthickness=2,
                 highlightbackground=color if active else BORDER,
                 highlightcolor=color)

    def _select_diff(self, name):
        self.diff_var.set(name)
        self._build_menu()

    # ── شاشة اللعب ───────────────────────
    def _start(self):
        self.game = Game(self.diff_var.get())
        self._build_game()

    def _build_game(self):
        self._clear()
        g = self.game
        color = g.color

        # ── رأس الشاشة
        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=20, pady=(16, 0))
        tk.Button(header, text="← رجوع", bg=BG, fg=GRAY, relief="flat",
                  cursor="hand2", font=("Arial", 10),
                  command=self._build_menu).pack(side="left")
        tk.Label(header, text=f"{DIFFICULTY[self.diff_var.get()]['emoji']}  {self.diff_var.get()}",
                 bg=BG, fg=color, font=("Arial", 11, "bold")).pack(side="right")

        # ── progress bar
        self.prog_frame = tk.Frame(self, bg=BORDER, height=6)
        self.prog_frame.pack(fill="x", padx=20, pady=8)
        self.prog_bar = tk.Frame(self.prog_frame, bg=GREEN, height=6)
        self.prog_bar.place(x=0, y=0, relheight=1, relwidth=0)

        # ── عداد المحاولات
        self.att_label = tk.Label(self, text=f"0 / {g.max_att}",
                                  bg=BG, fg=GRAY, font=("Arial", 10))
        self.att_label.pack()

        # ── سجل الرسائل
        log_outer = tk.Frame(self, bg="#0d0d0d", bd=1,
                             highlightthickness=1, highlightbackground=BORDER)
        log_outer.pack(fill="both", expand=True, padx=20, pady=8)

        self.log_text = tk.Text(log_outer, bg="#0d0d0d", fg=GRAY,
                                font=("Arial", 11), relief="flat",
                                state="disabled", wrap="word",
                                padx=12, pady=10, cursor="arrow")
        self.log_text.pack(fill="both", expand=True)

        for tag, clr in [("info", GRAY), ("correct", GREEN), ("wrong", RED),
                         ("high", ORANGE), ("low", BLUE), ("over", RED)]:
            self.log_text.tag_config(tag, foreground=clr)

        self._log(f"🎮  خمّن رقم من 1 لـ 100", "info")

        # ── حقل الإدخال
        inp_frame = tk.Frame(self, bg=BG)
        inp_frame.pack(fill="x", padx=20, pady=(0, 20))

        self.entry = tk.Entry(inp_frame, bg="#1a1a1a", fg=WHITE, insertbackground=WHITE,
                              font=("Arial", 18, "bold"), relief="flat",
                              justify="center", bd=0)
        self.entry.pack(side="left", fill="both", expand=True,
                        ipady=10, ipadx=10)
        self.entry.bind("<Return>", lambda e: self._submit())
        self.entry.focus()

        self._styled_btn(inp_frame, "تخمين", color, "#000",
                         self._submit, side="left", padx=(8, 0))

    def _submit(self):
        g = self.game
        if not g or not g.active:
            return
        try:
            num = int(self.entry.get())
            assert 1 <= num <= 100
        except Exception:
            self._log("⚠️  أدخل رقم صحيح من 1 لـ 100", "wrong")
            self.entry.delete(0, "end")
            return

        status, msg, score = g.guess(num)

        tag = {"correct": "correct", "over": "over",
               "cont": "high" if num > g.secret else "low"}.get(status, "info")
        self._log(msg, tag)

        # ── تحديث progress bar
        pct = g.attempts / g.max_att
        bar_color = RED if pct > .7 else (YELLOW if pct > .4 else GREEN)
        w = self.prog_frame.winfo_width()
        self.prog_bar.config(bg=bar_color)
        self.prog_bar.place(x=0, y=0, relheight=1, width=int(w * pct))
        self.att_label.config(text=f"{g.attempts} / {g.max_att}")

        self.entry.delete(0, "end")

        if status in ("correct", "over"):
            self.after(800, lambda: self._build_result(status, score))

    # ── شاشة النتيجة ─────────────────────
    def _build_result(self, status, score):
        self._clear()
        won = status == "correct"

        outer = tk.Frame(self, bg=BG)
        outer.place(relx=.5, rely=.5, anchor="center")

        tk.Label(outer, text="🎉" if won else "😢",
                 bg=BG, font=("Arial", 60)).pack()
        tk.Label(outer, text="أنت جيت!" if won else "حظ أحسن!",
                 bg=BG, fg=GREEN if won else RED,
                 font=("Arial", 24, "bold")).pack(pady=(6, 16))

        if won:
            circle = tk.Frame(outer, bg=GREEN, width=90, height=90)
            circle.pack(pady=(0, 6))
            circle.pack_propagate(False)
            tk.Label(circle, text=str(score), bg=GREEN, fg="#000",
                     font=("Arial", 26, "bold")).place(relx=.5, rely=.5, anchor="center")
            tk.Label(outer, text=f"نقطة في {self.game.attempts} محاولة",
                     bg=BG, fg=GRAY, font=("Arial", 12)).pack()
            if score >= Game.high_score and score > 0:
                tk.Label(outer, text="🥇 أعلى نتيجة جديدة!",
                         bg=BG, fg=YELLOW, font=("Arial", 12)).pack(pady=4)
        else:
            tk.Label(outer, text=f"الرقم كان  {self.game.secret}",
                     bg=BG, fg=WHITE, font=("Arial", 16, "bold")).pack()

        btn_row = tk.Frame(outer, bg=BG)
        btn_row.pack(pady=20)
        self._styled_btn(btn_row, "🔄 العب تاني", DIFFICULTY[self.diff_var.get()]["color"],
                         "#000", self._start, side="left", padx=(0, 8))
        self._styled_btn(btn_row, "🏠 القائمة", "#333", WHITE,
                         self._build_menu, side="left")

    # ── مساعدات ──────────────────────────
    def _log(self, text, tag="info"):
        self.log_text.config(state="normal")
        self.log_text.insert("end", text + "\n", tag)
        self.log_text.see("end")
        self.log_text.config(state="disabled")

    def _styled_btn(self, parent, text, bg, fg, cmd, side="top", padx=0, pady=0):
        b = tk.Button(parent, text=text, bg=bg, fg=fg, relief="flat",
                      font=("Arial", 13, "bold"), cursor="hand2",
                      activebackground=bg, activeforeground=fg,
                      pady=10, padx=20, bd=0, command=cmd)
        b.pack(side=side, padx=padx, pady=pady, fill="x" if side == "top" else "none")

    def _clear(self):
        for w in self.winfo_children():
            w.destroy()


if __name__ == "__main__":
    app = App()
    app.mainloop()