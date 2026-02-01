import tkinter as tk
from tkinter import ttk, filedialog
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import threading
import numpy as np
from simulation import Simulation

class SimulationGUI:
    def __init__(self, simulation):
        self.simulation = simulation
        self.root = tk.Tk()
        self.root.title('Simulation Plots')

        self.progress = ttk.Progressbar(self.root, orient="horizontal", length=300, mode="determinate")
        self.progress.pack(pady=20)

        self.btn_run_simulation = tk.Button(self.root, text="Run Simulation", command=self.run_simulation_thread)
        self.btn_run_simulation.pack(pady=10)

        self.frame_plots = tk.Frame(self.root)
        self.frame_plots.pack(fill=tk.BOTH, expand=True)

    def update_progress_bar(self, current, total):
        self.progress["value"] = (current / total) * 100
        self.root.update_idletasks()

    def run_simulation_thread(self):
        self.btn_run_simulation.config(state="disabled")
        self.progress["value"] = 0
        thread = threading.Thread(target=self.run_simulation)
        thread.start()

    def run_simulation(self):
        self.simulation.run_simulation(update_progress=self.update_progress_bar)
        self.root.after(0, self.plot_data)

    def plot_data(self):
        for widget in self.frame_plots.winfo_children():
            widget.destroy()

        avg_values = self.simulation.calculate_averages()
        fig = Figure(figsize=(10, 6))

        # Create subplots for each average value in avg_values
        ax1 = fig.add_subplot(231)  # This creates a subplot in a 2x3 grid
        ax1.plot(avg_values['avg_crossed_y'])
        ax1.set_title('Average crossed y')
        self.add_save_button(fig, 0, "Average crossed y")

        ax2 = fig.add_subplot(232)
        ax2.hist(self.simulation.all_num_of_steps_to_pass_10, bins=30, alpha=0.75)
        ax2.set_title('Histogram of num of steps to pass 10')
        self.add_save_button(fig, 1, "Histogram_of_num_of_steps_to_pass_10")

        ax3 = fig.add_subplot(233)
        ax3.plot(avg_values['avg_distance_from_y'])
        ax3.set_title('Average distance from y')
        self.add_save_button(fig, 2, "Average distance from y")


        ax4 = fig.add_subplot(234)
        ax4.plot(avg_values['avg_distance_from_x'])
        ax4.set_title('Average distance from x')
        self.add_save_button(fig, 3, "Average distance from x")


        ax5 = fig.add_subplot(235)
        ax5.plot(avg_values['avg_distance_from_start'])
        ax5.set_title('Average distance from start')
        self.add_save_button(fig, 4, "Average distance from start")


        canvas = FigureCanvasTkAgg(fig, master=self.frame_plots)  # Create a canvas to embed the figure
        canvas.draw()
        canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        self.btn_run_simulation.config(state="normal")  # Re-enable the button to allow re-running the simulation

    def add_save_button(self, fig, subplot_index, plot_name):
        save_button = tk.Button(self.frame_plots, text=f"Save Plot {plot_name}",
                                command=lambda: self.save_plot(fig, subplot_index, plot_name))
        save_button.pack()

    def save_plot(self, fig, subplot_index, plot_name):
        file_path = filedialog.asksaveasfilename(defaultextension=".png")
        if file_path:
            # Hide all subplots except the one to save
            for i, ax in enumerate(fig.axes):
                if i != subplot_index:
                    ax.set_visible(False)

            # Save the figure, which now only shows the desired subplot
            fig.savefig(file_path)

            # Show all subplots again
            for ax in fig.axes:
                ax.set_visible(True)

            # Optionally, redraw the figure to update the GUI if needed
            fig.canvas.draw_idle()


if __name__ == "__main__":
    json_config = "config.json"
    simulation = Simulation(json_config)
    gui = SimulationGUI(simulation)
    gui.root.mainloop()
