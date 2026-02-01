import tkinter as tk
from tkinter import simpledialog, messagebox
import json
from bias_dialog import ArgumentDialog
from Obstcle_dialog import ObstacleDialog
from Gate_dialog import GateDialog
from Slow_dialog import SlowerDialog
import subprocess



class ConfigGUI:
    def __init__(self, root):
        self.root = root

        self.last_argument_values = {"R": 1, "L": 1, "U": 1,
                                     "D": 1, "C": 1}
        self.config_data = {
            "walker_type": "",
            "num_of_steps": 1000,
            "slow_by": 1,
            "obstacles_and_steps": {},
            "gates_and_steps": {},
            "slower": [],
            "biased_walker": self.last_argument_values,
            "center_prob": 0,
            "step": 1,
            "num_of_iterations": 1000
        }

        self.walker_type_map = {
            "Random 360°": 1,
            "Random 360° + Random size (Between 0.5 to 1.5)": 2,
            "Random 90° (up, right, down, left)": 3,
            "Biased walker": 4
        }

        self.walker_types = list(self.walker_type_map.keys())  # Get walker names
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(padx=10, pady=10)

        self.walker_type_var = tk.StringVar(self.root)
        self.walker_type_var.set(self.walker_types[0])  # default value
        self.walker_type_var.trace('w', self.update_biased_info_button_state)  # Track changes
        tk.OptionMenu(self.main_frame, self.walker_type_var, *self.walker_types).pack()


        tk.Label(self.main_frame, text="Number of iterations (amount of walkers):").pack()
        self.num_of_iterations_var = tk.StringVar(self.root, value="1000")  # Set default value here
        vcmd = (self.root.register(self.validate_integer), '%P')
        self.num_of_iterations_entry = tk.Entry(self.main_frame, textvariable=self.num_of_iterations_var, validate='key',
                                           validatecommand=vcmd)
        self.num_of_iterations_entry.pack()

        tk.Label(self.main_frame, text="Number of Steps:").pack()
        self.num_of_steps_var = tk.StringVar(self.root, value="1000")  # Set default value here
        vcmd = (self.root.register(self.validate_integer), '%P')
        self.num_of_steps_entry = tk.Entry(self.main_frame, textvariable=self.num_of_steps_var, validate='key',
                                           validatecommand=vcmd)
        self.num_of_steps_entry.pack()

        tk.Label(self.main_frame, text="Steps size:").pack()
        self.steps_var = tk.StringVar(self.root, value="30")  # Set default value here
        vcmd = (self.root.register(self.validate_float), '%P')
        self.steps_entry = tk.Entry(self.main_frame, textvariable=self.steps_var, validate='key',
                                           validatecommand=vcmd)
        self.steps_entry.pack()

        tk.Label(self.main_frame, text="slow_by:").pack()
        self.slow_by_var = tk.StringVar(self.root, value="")  # Set default value here
        vcmd = (self.root.register(self.validate_float), '%P')
        self.slow_by_entry = tk.Entry(self.main_frame, textvariable=self.slow_by_var, validate='key',
                                           validatecommand=vcmd)
        self.slow_by_entry.pack()

        tk.Label(self.main_frame, text="probability to get back to center between 0 to 1:").pack()
        self.center_prob_var = tk.StringVar(self.root, value="")  # Set default value here
        vcmd = (self.root.register(self.validate_center_prob), '%P')
        self.center_prob_entry = tk.Entry(self.main_frame, textvariable=self.center_prob_var, validate='key',
                                      validatecommand=vcmd)
        self.center_prob_entry.pack()

        tk.Button(self.main_frame, text="Add Obstacle", command=self.add_obstacle).pack()
        tk.Button(self.main_frame, text="Add Gate", command=self.add_gate).pack()
        tk.Button(self.main_frame, text="Add Slower", command=self.add_slower).pack()

        self.change_biased_info_btn = tk.Button(self.main_frame, text="Add Biased Info", command=self.change_biased_info, state="disabled")
        self.change_biased_info_btn.pack()
        tk.Button(self.main_frame, text="Finish", command=self.finish).pack()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)



    def stop_simulation(self):
        self.running = False
    def on_close(self):
        self.stop_simulation()  # Stop the simulation
        self.root.destroy()
    def update_biased_info_button_state(self, *args):
        walker_type = self.walker_type_var.get()
        if walker_type == "Biased walker":
            self.change_biased_info_btn.config(state="normal")
        else:
            self.change_biased_info_btn.config(state="disabled")
            # self.config_data["arguments"] = []  # Clear arguments if not Type 4

    def add_obstacle(self):
        result = ObstacleDialog(self.root).result
        if result:
            step = result[0]
            x = result[1]
            y = result[2]
            r = result[3]
            # print(type(step))
            if step in self.config_data["obstacles_and_steps"]:
                self.config_data["obstacles_and_steps"][step].append([x,y,r])
            else:
                self.config_data["obstacles_and_steps"][step] = [[x,y,r]]

    def add_gate(self):
        result = GateDialog(self.root).result
        if result:
            step = result[0][0]
            x_in = result[1][0]
            y_in = result[1][1]
            r = result[1][2]
            x_out = result[2][0]
            y_out = result[2][1]
            # print(type(step))
            if step in self.config_data["gates_and_steps"]:
                self.config_data["gates_and_steps"][step].append([[x_in,y_in,r],[x_out, y_out]])
            else:
                self.config_data["gates_and_steps"][step] = [[[x_in,y_in,r],[x_out, y_out]]]

    def add_slower(self):
        result = SlowerDialog(self.root).result
        if result:
            x = result[0]
            y = result[1]
            radius = result[2]
            self.config_data["slower"].append([x, y, radius])
    def change_biased_info(self):
        dialog = ArgumentDialog(self.root, initial_value=self.last_argument_values)
        if dialog.result:
            # Update the arguments in the config data
            # We need to ensure we're updating the specific values, not replacing the dictionary
            for key, value in dialog.result.items():
                try:
                    # Try to convert value to float if possible, otherwise keep as string
                    self.config_data["biased_walker"][key] = float(value)
                except ValueError:
                    self.config_data["biased_walker"][key] = value

            # Update last_argument_values with the entire set of current argument values
            self.last_argument_values = self.config_data["biased_walker"]

    def validate_integer(self, P):
        if not P or P.isdigit():
            return True  # Allow empty string or a string that's only digits
        return False  # Reject anything else

    def validate_positive_float(self, P):
        if not P:
            return True
        try:
            p = float(P)
            if 0 <= p <= 1:
                return True
            else:
                return False
        except ValueError:
            return False

    def validate_center_prob(self, P):
        if not P:
            return True
        try:
            p = float(P)
            if 0 <= p <= 1:
                return True
            else:
                return False
        except ValueError:
            return False
    def validate_float(self, P):
        if not P:
            return True
        try:
            if float(P) >= 0:
                return True
            else:
                return False
        except ValueError:
            return False
    def finish(self):
        # Get the selected walker name
        walker_type_name = self.walker_type_var.get()

        # Map the walker name to its corresponding integer value
        walker_type_value = self.walker_type_map.get(walker_type_name)

        # Save the integer value instead of the name in the config data
        self.config_data["walker_type"] = walker_type_value

        try:
            num_of_iterations = int(self.num_of_iterations_var.get())
            self.config_data["num_of_iterations"] = num_of_iterations
            if num_of_iterations <= 0:
                messagebox.showerror("Error", "Number of iterations must be an integer bigger than 0.")
                return  # Prevent finishing if num_of_steps is not valid

        except ValueError:
            messagebox.showerror("Error", "Number of iterations must be an integer.")
            return  # Prevent finishing if num_of_steps is not valid

        # Validate and save "Number of Steps" as an integer
        try:
            num_of_steps = int(self.num_of_steps_var.get())
            self.config_data["num_of_steps"] = num_of_steps
            if num_of_steps <= 0:
                messagebox.showerror("Error", "Number of Steps must be an integer bigger than 0.")
                return  # Prevent finishing if num_of_steps is not valid
        except ValueError:
            messagebox.showerror("Error", "Number of Steps must be an integer.")
            return  # Prevent finishing if num_of_steps is not valid

        try:
            steps = float(self.steps_var.get())
            if steps == 0:
                messagebox.showerror("Error", "Step size must be bigger than 0.")
                return
            self.config_data["step"] = steps

        except ValueError:
            messagebox.showerror("Error", "Step size must be positive float.")
            return  # Prevent finishing if num_of_steps is not valid

        # try:
        #     if self.slow_by_var.get() == 0:
        #         messagebox.showerror("Error", "slow_by must be a positive float.")
        #         return
        #     if self.slow_by_var.get() == '':
        #         slow_by = 1
        #     else:
        #         slow_by = float(self.slow_by_var.get())
        #     self.config_data["slow_by"] = slow_by
        # except ValueError:
        #     messagebox.showerror("Error", "slow_by must be a positive float.")
        #     return  # Prevent finishing if num_of_steps is not valid
        try:
            # Attempt to convert the input to a float if it's not an empty string
            if self.slow_by_var.get() != '':
                slow_by = float(self.slow_by_var.get())

                # Check if the converted value is 0
                if slow_by == 0:
                    messagebox.showerror("Error", "slow_by must be a positive float.")
                    return
            else:
                # Default value if the input is an empty string
                slow_by = 1

            # Update the configuration data if all checks pass
            self.config_data["slow_by"] = slow_by
        except ValueError:
            # Handle the case where the input cannot be converted to a float
            messagebox.showerror("Error", "slow_by must be a positive float.")
            return  # Prevent finishing if slow_by is not valid

        try:
            if self.center_prob_var.get() == '':
                center_prob = 0
            else:
                center_prob = float(self.center_prob_var.get())
            self.config_data["center_prob"] = center_prob
        except ValueError:
            messagebox.showerror("Error", "center_prob must be a float between 0 to 1.")
            return  # Prevent finishing if num_of_steps is not valid

        try:
            # Save the rest of the configuration data
            with open('config.json', 'w') as config_file:
                json.dump(self.config_data, config_file, indent=4)
            messagebox.showinfo("Info", "Configuration Saved.")
        except:
            messagebox.showinfo("ERROR", "An error has occurd during saving the file.")
            return


        try:
            subprocess.run(["python", "walker_gui.py"], check=True)
            messagebox.showinfo("Success", "walker_gui.py executed successfully.")
        except subprocess.CalledProcessError as e:
            pass
            # messagebox.showerror("Execution Error", f"An error occurred while executing walker_gui.py: {e}")
        except FileNotFoundError:
            # pass
            messagebox.showerror("Execution Error", "The file walker_gui.py was not found.")
            self.root.quit()
            return  # Exit the function here to prevent further execution

            # No need to call subprocess.run again here, as it was already called above
            # Completed process is not used here
        # self.root.quit()

        self.root.quit()
