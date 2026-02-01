import tkinter as tk
from tkinter import simpledialog, messagebox
import json
from bias_dialog import ArgumentDialog

class ObstacleDialog(simpledialog.Dialog):
    def __init__(self, master, initial_values=None):
        if not initial_values:
            initial_values = [0,0,0,1]
        self.initial_values = initial_values
        super().__init__(master, title="Add Obstacle")

    def body(self, master):
        tk.Label(master, text="Step that the obstacle will appear in:").grid(row=0)
        tk.Label(master, text="X center:").grid(row=1)
        tk.Label(master, text="Y center:").grid(row=2)
        tk.Label(master, text="R:").grid(row=3)

        self.e1 = tk.Entry(master)
        self.e2 = tk.Entry(master)
        self.e3 = tk.Entry(master)
        self.e4 = tk.Entry(master)

        # Initialize with existing data
        self.e1.insert(0, str(self.initial_values[0]))
        self.e2.insert(0, str(self.initial_values[1]))
        self.e3.insert(0, str(self.initial_values[2]))
        self.e4.insert(0, str(self.initial_values[3]))

        self.e1.grid(row=0, column=1)
        self.e2.grid(row=1, column=1)
        self.e3.grid(row=2, column=1)
        self.e4.grid(row=3, column=1)
        return self.e1

    def apply(self):
        try:
            step = int(self.e1.get())
            x = float(self.e2.get())
            y = float(self.e3.get())
            r = float(self.e4.get())
            self.result = [step, x, y, r]
            if step < 0:
                messagebox.showwarning("Warning", "step should be positive or 0.")
                self.result = None
            if r <= 0:
                messagebox.showwarning("Warning", "radius should be positive.")
                self.result = None
        except ValueError:
            messagebox.showwarning("Warning", "step must be integer, else should be float.")
            self.result = None
