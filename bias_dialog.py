import tkinter as tk
from tkinter import simpledialog, messagebox
import json
class ArgumentDialog(simpledialog.Dialog):
    def __init__(self, master, initial_value=None):
        # Ensure the default values are used if none are provided
        if initial_value is None or not all(initial_value.values()):
            initial_value = {"R": 1, "L": 1, "U": 1,
                             "D": 1, "C": 1}
        self.initial_value = initial_value
        super(ArgumentDialog, self).__init__(master, title="Edit directions probabilities (will be normalized)")

    def body(self, master):
        tk.Label(master, text="Right probability:").grid(row=0)
        tk.Label(master, text="Left probability:").grid(row=1)
        tk.Label(master, text="Up probability:").grid(row=2)
        tk.Label(master, text="Down probability:").grid(row=3)
        tk.Label(master, text="Center (0,0):").grid(row=4)

        self.r_entry = tk.Entry(master)
        self.l_entry = tk.Entry(master)
        self.u_entry = tk.Entry(master)
        self.d_entry = tk.Entry(master)
        self.c_entry = tk.Entry(master)


        # Initialize with provided values
        self.r_entry.insert(0, str(self.initial_value["R"]))
        self.l_entry.insert(0, str(self.initial_value["L"]))
        self.u_entry.insert(0, str(self.initial_value["U"]))
        self.d_entry.insert(0, str(self.initial_value["D"]))
        self.c_entry.insert(0, str(self.initial_value["C"]))


        self.r_entry.grid(row=0, column=1)
        self.l_entry.grid(row=1, column=1)
        self.u_entry.grid(row=2, column=1)
        self.d_entry.grid(row=3, column=1)
        self.c_entry.grid(row=4, column=1)

        return self.r_entry  # Set focus on the first input field

    def apply(self):
        try:
            # Validate and collect all entries as floats
            right = float(self.r_entry.get().strip())
            left = float(self.l_entry.get().strip())
            up = float(self.u_entry.get().strip())
            down = float(self.d_entry.get().strip())
            center = float(self.c_entry.get().strip())

            if right<0 or left<0 or up<0 or down<0 or center<0:
                messagebox.showerror("Error", "All inputs must be positive numbers.")
                self.result = None  # Ensure dialog doesn't close on validation failure
                return False  # Returning False keeps the dialog open

            # Save results as strings if you wish or keep as floats for JSON serialization
            self.result = {
                "R": right,
                "L": left,
                "U": up,
                "D": down,
                "C": center
            }
        except ValueError:
            messagebox.showerror("Error", "All inputs must be numbers.")
            self.result = None  # Ensure dialog doesn't close on validation failure
            return False  # Returning False keeps the dialog open
