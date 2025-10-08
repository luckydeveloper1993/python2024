import tkinter as tk

oyna = tk.Tk()
oyna.title("🧮 Kalkulyator")

ekran = tk.Entry(oyna, width=25, borderwidth=5, font=("Arial",16))
ekran.grid(row=0, columnspan=4,padx=10,pady=10)