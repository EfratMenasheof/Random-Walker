import tkinter as tk
from tkinter import simpledialog, messagebox
import json
from bias_dialog import ArgumentDialog

class GateDialog(simpledialog.Dialog):
    def __init__(self, master, initial_values=None):
        if not initial_values:
            initial_values = [[0],[0,0,1],[0,0]]
        self.initial_values = initial_values
        super().__init__(master, title="Add Gate")

    def body(self, master):
        tk.Label(master, text="Step that the Gate will appear in:").grid(row=0)
        tk.Label(master, text="X center in:").grid(row=1)
        tk.Label(master, text="Y center in:").grid(row=2)
        tk.Label(master, text="R:").grid(row=3)
        tk.Label(master, text="X center out:").grid(row=4)
        tk.Label(master, text="Y center out:").grid(row=5)

        self.e1 = tk.Entry(master)
        self.e2 = tk.Entry(master)
        self.e3 = tk.Entry(master)
        self.e4 = tk.Entry(master)
        self.e5 = tk.Entry(master)
        self.e6 = tk.Entry(master)

        # Initialize with existing data
        self.e1.insert(0, str(self.initial_values[0][0]))  # Accessing the first element of the first list
        self.e2.insert(0, str(self.initial_values[1][0]))  # Accessing the first element of the second list
        self.e3.insert(0, str(self.initial_values[1][1]))  # Accessing the second element of the second list
        self.e4.insert(0, str(self.initial_values[1][2]))  # Accessing the third element of the second list
        self.e5.insert(0, str(self.initial_values[2][0]))
        self.e6.insert(0, str(self.initial_values[2][1]))

        self.e1.grid(row=0, column=1)
        self.e2.grid(row=1, column=1)
        self.e3.grid(row=2, column=1)
        self.e4.grid(row=3, column=1)
        self.e5.grid(row=4, column=1)
        self.e6.grid(row=5, column=1)
        return self.e1

    def apply(self):
        try:
            step = int(self.e1.get())
            x_in = float(self.e2.get())
            y_in = float(self.e3.get())
            r = float(self.e4.get())
            x_out = float(self.e5.get())
            y_out = float(self.e6.get())
            self.result = [[step], [x_in, y_in, r],[x_out, y_out]]
            if step < 0:
                messagebox.showwarning("Warning", "step should be positive or 0.")
                self.result = None
            if r <= 0:
                messagebox.showwarning("Warning", "radius should be positive.")
                self.result = None
        except ValueError:
            messagebox.showwarning("Warning", "step must be integer, else should be float.")
            self.result = None
