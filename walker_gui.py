import tkinter as tk
import random
import math
import time
from threading import Thread
import json
import subprocess
# Import the Walker class and obstacle_dict
from walker import Walker

# obstacle_dict = {1: [[20, 3, 5], [100, 100, 5]], 20: [[100, 3, 10]]}
json_path = "config.json"
with open(json_path, 'r') as file:
    json_config = json.load(file)

class WalkerSimulation:
    def __init__(self, root, canvas,json_config, on_end_callback=None):
        self.root = root
        self.canvas = canvas
        self.json_config = json_config
        self.on_end_callback = on_end_callback
        self.canvas_width = canvas.winfo_reqwidth()
        self.canvas_height = canvas.winfo_reqheight()
        self.walker = Walker(json_config)
        self.center_x = self.canvas_width // 2
        self.center_y = self.canvas_height // 2
        self.path = []
        self.speed_factor = 1  # Default speed factor
        self.running = False
        self.on_end_callback = on_end_callback

        # Draw obstacles once
        self.draw_obstacles()
        self.draw_gate()
        self.draw_slower()
        self.step_label = tk.Label(self.root, text="Step: 0/1000")
        self.step_label.pack()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def on_close(self):
        self.stop_simulation()
        self.root.destroy()

    def start_simulation(self):
        self.running = True
        while self.walker.step_num <= self.walker.num_of_steps:
            if not self.running:
                break
    def start_simulation(self):
        self.running = True
        while self.walker.step_num <= self.walker.num_of_steps:
            if not self.running:
                break
            # self.step_num += 1
            self.draw_obstacles()  # Draw obstacles continuously
            self.draw_gate()
            self.draw_slower()
            # print("self.walker.step_num: ", self.walker.step_num)
            self.update_path()
            self.walker.move()
            # print("self.walker.step_num: ", self.walker.step_num)
            self.update_path()
            self.draw_walker()
            self.update_step_label()  # Update the step label
            self.root.update()
            time.sleep(2 / self.speed_factor)

    def update_step_label(self):
        self.step_label.config(text=f"Step: {self.walker.step_num}/{self.walker.num_of_steps}")
        # print(self.walker.step_num)

    def stop_simulation(self):
        self.running = False

    def update_path(self):
        self.path.append((self.walker.x + self.center_x, self.center_y - self.walker.y))

    def draw_walker(self):
        x, y = self.walker.x + self.center_x, self.center_y - self.walker.y
        self.canvas.delete("walker")
        self.canvas.create_oval(x - 2, y - 2, x + 2, y + 2, fill="blue", tags="walker")
        if len(self.path) >= 2:
            self.canvas.delete("path")
            self.canvas.create_line(self.path, fill="blue", tags="path")

    def draw_obstacles(self):
        if str(self.walker.step_num) in self.walker.obstacles_and_steps:
            for obstacle in self.walker.obstacles_and_steps[str(self.walker.step_num)]:
                x, y, side_length = obstacle  # Assuming the obstacle is represented by (x, y, side_length)
                x += self.center_x
                y = self.center_y - y
                side_length = max(side_length, 0)
                self.canvas.create_rectangle(x - side_length, y - side_length, x + side_length, y + side_length,
                                             outline="red", fill="red", tags="obstacle")


    def draw_gate(self):
        if str(self.walker.step_num) in self.walker.gates_and_steps:
            for gate in self.walker.gates_and_steps[str(self.walker.step_num)]:
                # print(type(gate))
                x, y, radius = gate[0]
                x += self.center_x
                y = self.center_y - y
                radius = max(radius, 0)
                self.canvas.create_oval(x - radius, y - radius, x + radius, y + radius, outline="blue", fill="white",
                                        tags="gate")

    def draw_slower(self):
        for slower in self.walker.slower:
            x, y, side_length = slower  # Assuming the obstacle is represented by (x, y, side_length)
            x += self.center_x
            y = self.center_y - y
            side_length = max(side_length, 0)
            self.canvas.create_rectangle(x - side_length, y - side_length, x + side_length, y + side_length,
                                         outline="grey", fill="grey", tags="slower")


    # def stop_simulation(self):
    #     self.running = False
    #     self.on_end_callback()
    def stop_simulation(self):
        self.running = False
        if self.on_end_callback:
            self.on_end_callback()

        # Launch the plots GUI script
        try:
            subprocess.run(["python", "plots_gui.py"], check=True)
        except subprocess.CalledProcessError as e:
            print(f"An error occurred while executing plots_gui.py: {e}")
        except FileNotFoundError:
            print("The file plots_gui.py was not found.")


def main():
    root = tk.Tk()
    root.title("Walker Simulation")
    canvas = tk.Canvas(root, width=800, height=600, bg="white")
    canvas.pack()

    # Pass a placeholder or a real callback function instead of False for the on_end_callback parameter
    simulation = WalkerSimulation(root, canvas, json_config, lambda: print("Simulation ended."))
    simulation_thread = Thread(target=simulation.start_simulation)
    simulation_thread.start()

    speed_scale = tk.Scale(root, from_=1, to=100, orient="horizontal", label="Speed",
                           command=lambda val: on_speed_change(val, simulation))
    speed_scale.pack()

    stop_button = tk.Button(root, text="Stop", command=simulation.stop_simulation)
    stop_button.pack()
    root.update()

    # The step_label is now part of WalkerSimulation, so you don't need to define it here

    root.mainloop()


def on_speed_change(val, simulation):
    simulation.speed_factor = int(val)  # Update the speed factor
    print("Speed factor:", simulation.speed_factor)  # Optional: Print the speed factor for debugging


if __name__ == "__main__":
    main()

