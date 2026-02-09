import tkinter as tk


class SumApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Sum")

        self.entry1 = tk.Entry(master)
        self.entry1.pack()

        self.entry2 = tk.Entry(master)
        self.entry2.pack()

        self.button = tk.Button(master, text="Oblicz", command=self.calculate)
        self.button.pack()

        self.result_label = tk.Label(master, text="")
        self.result_label.pack()

    def calculate(self):
        try:
            a = float(self.entry1.get())
            b = float(self.entry2.get())
            self.result_label.config(text=str(a + b))
        except (ValueError, TypeError):
            self.result_label.config(text="Błąd danych")


if __name__ == "__main__":
    root = tk.Tk()
    app = SumApp(root)
    root.mainloop()

