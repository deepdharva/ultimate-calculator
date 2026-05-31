
# =====================================================
# ULTIMATE IRON-MAN / JARVIS CALCULATOR (PROJECT STARTER)
# Requires:
#   pip install customtkinter matplotlib
# =====================================================

import customtkinter as ctk
import math
from datetime import datetime

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class JarvisCalculator:

    def __init__(self):
        self.expression = ""
        self.memory = 0

        self.app = ctk.CTk()
        self.app.title("JARVIS AI Calculator Ultimate")
        self.app.geometry("1200x800")

        self.build_ui()
        self.update_clock()

    def build_ui(self):

        top = ctk.CTkFrame(self.app)
        top.pack(fill="x", padx=10, pady=10)

        self.title = ctk.CTkLabel(
            top,
            text="⚡ JARVIS AI CALCULATOR ULTIMATE",
            font=("Segoe UI", 30, "bold")
        )
        self.title.pack(side="left", padx=10)

        self.clock_lbl = ctk.CTkLabel(
            top,
            text="",
            font=("Consolas", 20)
        )
        self.clock_lbl.pack(side="right", padx=10)

        self.entry = ctk.CTkEntry(
            self.app,
            height=80,
            font=("Consolas", 32)
        )
        self.entry.pack(fill="x", padx=15, pady=10)

        body = ctk.CTkFrame(self.app)
        body.pack(fill="both", expand=True, padx=10, pady=10)

        self.left = ctk.CTkFrame(body)
        self.left.pack(side="left", fill="both", expand=True)

        self.right = ctk.CTkFrame(body, width=300)
        self.right.pack(side="right", fill="y", padx=10)

        self.history = ctk.CTkTextbox(self.right)
        self.history.pack(fill="both", expand=True, padx=10, pady=10)

        buttons = [
            ["MC","MR","M+","M-","C","⌫"],
            ["sin","cos","tan","log","√","x²"],
            ["7","8","9","/","(",")"],
            ["4","5","6","*","π","e"],
            ["1","2","3","-","%","^"],
            ["0",".","+","="]
        ]

        for r,row in enumerate(buttons):
            for c,text in enumerate(row):

                cmd = lambda t=text:self.handle(t)

                btn = ctk.CTkButton(
                    self.left,
                    text=text,
                    command=cmd,
                    height=60,
                    font=("Segoe UI",18,"bold")
                )

                btn.grid(
                    row=r,
                    column=c,
                    sticky="nsew",
                    padx=4,
                    pady=4
                )

        for i in range(6):
            self.left.rowconfigure(i, weight=1)
            self.left.columnconfigure(i, weight=1)

    def update_clock(self):
        self.clock_lbl.configure(
            text=datetime.now().strftime("%H:%M:%S")
        )
        self.app.after(1000, self.update_clock)

    def set_text(self, value):
        self.entry.delete(0, "end")
        self.entry.insert(0, value)

    def handle(self, text):

        if text == "C":
            self.expression = ""
            self.set_text("")
            return

        if text == "⌫":
            self.expression = self.expression[:-1]
            self.set_text(self.expression)
            return

        if text == "=":
            try:
                exp = self.expression.replace("^","**")
                result = str(eval(exp))

                self.history.insert(
                    "end",
                    f"{self.expression} = {result}\n"
                )

                self.expression = result
                self.set_text(result)

            except Exception:
                self.expression = ""
                self.set_text("ERROR")
            return

        if text == "π":
            self.expression += str(math.pi)

        elif text == "e":
            self.expression += str(math.e)

        elif text == "√":
            try:
                value = float(self.entry.get())
                self.expression = str(math.sqrt(value))
            except:
                self.expression = ""

        elif text == "x²":
            try:
                value = float(self.entry.get())
                self.expression = str(value ** 2)
            except:
                self.expression = ""

        elif text == "sin":
            try:
                value = float(self.entry.get())
                self.expression = str(math.sin(math.radians(value)))
            except:
                self.expression = ""

        elif text == "cos":
            try:
                value = float(self.entry.get())
                self.expression = str(math.cos(math.radians(value)))
            except:
                self.expression = ""

        elif text == "tan":
            try:
                value = float(self.entry.get())
                self.expression = str(math.tan(math.radians(value)))
            except:
                self.expression = ""

        elif text == "log":
            try:
                value = float(self.entry.get())
                self.expression = str(math.log10(value))
            except:
                self.expression = ""

        elif text == "MC":
            self.memory = 0

        elif text == "MR":
            self.expression += str(self.memory)

        elif text == "M+":
            try:
                self.memory += float(self.entry.get())
            except:
                pass

        elif text == "M-":
            try:
                self.memory -= float(self.entry.get())
            except:
                pass

        else:
            self.expression += text

        self.set_text(self.expression)

    def run(self):
        self.app.mainloop()


if __name__ == "__main__":
    JarvisCalculator().run()
