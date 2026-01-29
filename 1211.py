import tkinter as tk
from tkinter import messagebox
from typing import Tuple

MAX_VAL = 9_999_999
FONT_LABEL = ("Arial", 11)
FONT_ENTRY = ("Arial", 11)
FONT_NAME  = ("Arial", 9)


def parse_positive_int(s: str) -> int:
    """Parsol egy pozitív egész számot (>=1) és ellenőrzi a felső korlátot."""
    s = s.strip()
    value = int(s)  
    if value <= 0:
        raise ValueError("csak pozitív egész (>= 1)")
    if value > MAX_VAL:
        raise ValueError(f"legfeljebb {MAX_VAL}")
    return value


def beolvas_pont_from_entries(ex: tk.Entry, ey: tk.Entry, nev: str) -> Tuple[int, int]:
    """Beolvassa egy pont x,y értékét két Entry-ből és validálja."""
    try:
        x = parse_positive_int(ex.get())
        y = parse_positive_int(ey.get())
        return x, y
    except ValueError as e:
        raise ValueError(f"{nev} pont hibás: {e}.")


def haromszog_terulet_shoelace(A: Tuple[int, int],
                               B: Tuple[int, int],
                               C: Tuple[int, int]) -> float:
    """Háromszög területe a shoelace (Gauss) képlettel."""
    xA, yA = A
    xB, yB = B
    xC, yC = C
    if (A == B) or (B == C) or (A == C):
        return 0.0
    det = (xA * yB + xB * yC + xC * yA) - (yA * xB + yB * xC + yC * xA)
    return abs(det) / 2.0


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Háromszög területszámítás – GUI")
        self._build_ui()

    def _build_ui(self):
        labels = [
            "A pont X koordináta (1–9 999 999):",
            "A pont Y koordináta (1–9 999 999):",
            "B pont X koordináta (1–9 999 999):",
            "B pont Y koordináta (1–9 999 999):",
            "C pont X koordináta (1–9 999 999):",
            "C pont Y koordináta (1–9 999 999):",
        ]
        self.entries = []
        for i, text in enumerate(labels):
            tk.Label(self, text=text, font=FONT_LABEL).grid(row=i, column=0, padx=8, pady=4, sticky="w")
            e = tk.Entry(self, font=FONT_ENTRY)
            e.grid(row=i, column=1, padx=8, pady=4)
            self.entries.append(e)

        btn_frame = tk.Frame(self)
        btn_frame.grid(row=len(labels), column=0, columnspan=2, pady=(8, 4))
        tk.Button(btn_frame, text="Számítás", command=self.on_calc).grid(row=0, column=0, padx=6)
        tk.Button(btn_frame, text="Törlés", command=self.on_clear).grid(row=0, column=1, padx=6)

        self.msg_var = tk.StringVar(value="")
        tk.Label(self, textvariable=self.msg_var, font=FONT_LABEL, fg="#004085").grid(
            row=len(labels)+1, column=0, columnspan=2, padx=8, pady=6, sticky="w"
        )

        tk.Label(self, text="Készítette: Berecz Ákos", font=FONT_NAME).grid(
            row=len(labels)+2, column=1, sticky="e", pady=6
        )

    def on_clear(self):
        for e in self.entries:
            e.delete(0, tk.END)
        self.msg_var.set("")

    def on_calc(self):
        try:
            A = beolvas_pont_from_entries(self.entries[0], self.entries[1], "A")
            B = beolvas_pont_from_entries(self.entries[2], self.entries[3], "B")
            C = beolvas_pont_from_entries(self.entries[4], self.entries[5], "C")
        except ValueError as err:
            messagebox.showerror("Beviteli hiba", str(err))
            self.msg_var.set(str(err))
            return

        area = haromszog_terulet_shoelace(A, B, C)
        if area == 0.0:
            self.msg_var.set(
                f"A megadott pontok: A={A}, B={B}, C={C}. Figyelem: a pontok egy egyenesbe esnek, vagy két pont azonos → a terület 0."
            )
        else:
            self.msg_var.set(
                f"A megadott pontok: A={A}, B={B}, C={C}. Háromszög területe: {area}"
            )


if __name__ == "__main__":
    app = App()
    app.mainloop()
