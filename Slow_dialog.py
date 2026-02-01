import tkinter as tk
from tkinter import simpledialog, messagebox
import json
from bias_dialog import ArgumentDialog

class SlowerDialog(simpledialog.Dialog):
    def __init__(self, master, initial_values=None):
        if not initial_values:
            initial_values = [0,0,0]
        self.initial_values = initial_values
        super().__init__(master, title="Slow")

    def body(self, master):
        tk.Label(master, text="X center in slow area").grid(row=0)
        tk.Label(master, text="Y center in slow area").grid(row=1)
        tk.Label(master, text="Radius for slow area").grid(row=2)


        self.e1 = tk.Entry(master)
        self.e2 = tk.Entry(master)
        self.e3 = tk.Entry(master)


        # Initialize with existing data
        self.e1.insert(0, str(self.initial_values[0]))  # Accessing the first element of the first list
        self.e2.insert(0, str(self.initial_values[1]))  # Accessing the first element of the second list
        self.e3.insert(0, str(self.initial_values[2]))  # Accessing the second element of the second list

        self.e1.grid(row=0, column=1)
        self.e2.grid(row=1, column=1)
        self.e3.grid(row=2, column=1)
        return self.e1

    def apply(self):
        try:
            x = float(self.e1.get())
            y = float(self.e2.get())
            radius = float(self.e3.get())
            self.result = [x,y,radius]
            if radius <= 0:
                messagebox.showwarning("Warning", "Radius should be positive.")
                self.result = None
        except ValueError:
            messagebox.showwarning("Warning", "step must be integer, else should be float.")
            self.result = None
