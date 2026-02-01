import json
from collections import defaultdict
from tqdm import tqdm
from walker import Walker
import numpy as np
import matplotlib.pyplot as plt



class Simulation:
    def __init__(self, json_path):
        with open(json_path, 'r') as file:
            self.json_config = json.load(file)

        self.all_distance_from_start = np.array([])
        self.all_distance_from_x = np.array([])
        self.all_distance_from_y = np.array([])
        self.all_num_of_steps_to_pass_10 = np.array([])
        self.all_crossed_y = np.array([])

    def run_simulation(self, update_progress=None):
        shape = (self.json_config['num_of_iterations'], self.json_config['num_of_steps'])
        self.all_distance_from_start = np.empty(shape)
        self.all_distance_from_x = np.empty(shape)
        self.all_distance_from_y = np.empty(shape)
        self.all_num_of_steps_to_pass_10 = np.empty(self.json_config['num_of_iterations'])
        self.all_crossed_y = np.empty(shape)
        for i in tqdm(range(self.json_config['num_of_iterations']), desc="Running simulation"):
            if update_progress:
                update_progress(i + 1, self.json_config['num_of_iterations'])
            walker = Walker(self.json_config)
            walker_id = i
            for step_num in range(walker.num_of_steps):
                walker.move()
                self.collect_data(walker_id, walker, step_num)
            self.all_num_of_steps_to_pass_10[walker_id] = walker.num_of_steps_to_pass_10

    def collect_data(self, walker_id, walker, step_num):
        # Collect data from the walker for each step

        self.all_distance_from_start[walker_id,step_num] = walker.distance_from_start
        self.all_distance_from_x[walker_id,step_num] = walker.distance_from_x
        self.all_distance_from_y[walker_id,step_num] = walker.distance_from_y
        self.all_crossed_y[walker_id,step_num] = walker.crossed_y

    def calculate_averages(self):
        # Perform the calculations
        avg_values = {
            'avg_crossed_y': np.mean(self.all_crossed_y, axis=0),
            # 'avg_num_of_steps_to_pass_10': np.mean(self.all_num_of_steps_to_pass_10, axis=0),
            'avg_distance_from_y': np.mean(self.all_distance_from_y, axis=0),
            'avg_distance_from_x': np.mean(self.all_distance_from_x, axis=0),
            'avg_distance_from_start': np.mean(self.all_distance_from_start, axis=0)
        }
        return avg_values

