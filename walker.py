import math
import random


class Walker:
    def __init__(self, json_config):
        """
        Initialize the Walker instance with configuration from a JSON object.

        Parameters:
        json_config (dict): A dictionary containing the configuration for the walker, including
                            walker type, step size, number of steps, and environment details like
                            obstacles, gates, and slower areas.
        """
        self.walker_type = json_config["walker_type"]  # Type of the walker which determines its movement strategy.
        self.biased_walker = None  # For biased walkers, holds the bias probabilities.
        if self.walker_type == 4:  # If the walker is of type 4, initialize its bias values.
            self.biased_walker = json_config["biased_walker"]

        # Movement and environment configuration.
        self.step = json_config["step"]
        self.num_of_steps = json_config["num_of_steps"]
        self.obstacles_and_steps = json_config["obstacles_and_steps"]  # Mapping of obstacles for each step.
        self.gates_and_steps = json_config["gates_and_steps"]  # Mapping of gates for each step.
        self.slower = json_config["slower"]  # Areas where the walker moves slower.
        self.slow_by = json_config["slow_by"]  # Factor by which the walker's speed is reduced.
        self.center_prob = json_config["center_prob"]  # Probability of moving to the center.

        # Walker's initial position and movement history.
        self.x = 0
        self.y = 0
        self.step_num = 0
        self.history = [(self.x, self.y)]
        self.distance_from_start = 0  # Distance from the starting point.
        self.distance_from_x = 0  # Horizontal distance from the starting point.
        self.distance_from_y = 0  # Vertical distance from the starting point.
        self.num_of_steps_to_pass_10 = 0  # Steps taken to move 10 units from the start.
        self.crossed_y = 0  # Counter for crossing the Y-axis.

        self.temp_step = self.step  # Temporary step size, which can be adjusted in slower areas.

    def move(self):
        """
        Execute a single movement step for the walker based on its type and environment.
        """
        temp_x = self.x
        destination_x, destination_y = self.x, self.y
        self.temp_step = self.step  # Reset the temporary step size.
        # print("self.temp_step:", self.temp_step)

        # Apply slow movement if inside a slower area.
        if self.is_inside_slower(self.x, self.y):
            self.temp_step *= self.slow_by

        # Determine the next position based on the walker type.
        if self.walker_type == 1:
            destination_x, destination_y = self.walker_1_move()
        elif self.walker_type == 2:
            destination_x, destination_y = self.walker_2_move()
        elif self.walker_type == 3:
            destination_x, destination_y = self.walker_3_move()
        elif self.walker_type == 4:
            destination_x, destination_y = self.walker_4_move()
        # print(destination_x, destination_y)

        # Check the validity of the move (obstacles, gates).
        check_move = self.check_move(destination_x, destination_y)
        if check_move:
            self.x, self.y = check_move  # Update position if the move is valid.

            # Optionally reset to center based
            if self.center_prob > 0:
                choices = ["start", "continue"]
                # Set the probabilities for returning to the start or continuing.
                probabilities = [self.center_prob, 1 - self.center_prob]
                result = random.choices(choices, probabilities)[0]
                # If the choice is to start at the center, reset the walker's position.

                if result == "start":
                    self.x, self.y = 0, 0

        if (self.x < 0 <= temp_x) or (self.x > 0 >= temp_x):
            self.crossed_y += 1
        self.history.append((self.x, self.y))
        self.distance_from_start = self.euclidean_distance(0, 0, self.x, self.y)
        self.distance_from_x = abs(self.y)
        self.distance_from_y = abs(self.x)
        if self.num_of_steps_to_pass_10 == 0:
            if self.distance_from_start > 10 * self.step:
                self.num_of_steps_to_pass_10 = self.step_num
        self.step_num += 1

    def random_direction(self):
        """
        Determine a new position for the walker moving in a random direction.

        Returns:
        (tuple): A tuple representing the new (x, y) coordinates after the move.
        """
        # Choose a random angle between 0 and 360 degrees
        angle = random.uniform(0, 360)
        # Calculate the movement components based on the angle
        x, y = self.x, self.y
        angle_rad = math.radians(angle)  # Convert angle to radians
        new_x = x + self.temp_step * math.cos(angle_rad)  # Compute new X based on the angle.
        new_y = y + self.temp_step * math.sin(angle_rad)  # Compute new Y based on the angle.
        return new_x, new_y

    def walker_1_move(self):
        return self.random_direction()
    def walker_2_move(self):
        self.temp_step = random.uniform(0.5, 1.5)
        return self.random_direction()

    def walker_3_move(self):
        new_x, new_y = self.x, self.y
        direction = random.choice(["U", "D", "L", "R"])
        if direction == "U":
            new_y = self.y + self.temp_step
        elif direction == "D":
            new_y = self.y - self.temp_step
        elif direction == "L":
            new_x = self.x - self.temp_step
        elif direction == "R":
            new_x = self.x + self.temp_step
        return new_x, new_y

    def walker_4_move(self):
        total_prob = sum(self.biased_walker.values())
        normalized_values = {
            key: value / total_prob
            for key, value in self.biased_walker.items()
        }
        self.biased_walker = normalized_values

        # Randomly select a direction based on the probabilities
        selected_direction = \
            random.choices(list(self.biased_walker.keys()), weights=list(self.biased_walker.values()))[0]

        # Move accordingly
        new_x, new_y = self.x, self.y
        if selected_direction == "U":
            new_y += self.temp_step
        elif selected_direction == "D":
            new_y -= self.temp_step
        elif selected_direction == "L":
            new_x -= self.temp_step
        elif selected_direction == "R":
            new_x += self.temp_step
        elif selected_direction == "C":  # Towards the center
            if self.x != 0 and self.y != 0:
                # Calculate the direction vector towards the center
                dx = 0 - self.x
                dy = 0 - self.y
                # Normalize the vector
                magnitude = math.sqrt(dx ** 2 + dy ** 2)
                if magnitude!=0:
                    dx /= magnitude
                    dy /= magnitude
                # Update the new coordinates
                new_x += self.temp_step * dx
                new_y += self.temp_step * dy

        return new_x, new_y



    def euclidean_distance(self, x1, y1, x2, y2):
        """
                Calculate the Euclidean distance between two points
                in a two-dimensional plane.
                """
        return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

    def is_inside_circle(self, x1, y1, x2, y2, radius):
        """
        Check if a point (x1, y1) is inside a circle
        centered at (x2, y2) with given radius.
        """
        distance = self.euclidean_distance(x1, y1, x2, y2)
        return distance <= radius

    def is_inside_gate(self, x, y):
        for step in self.gates_and_steps.keys():
            try:
                if int(step) <= self.step_num:
                    try:
                        for gate in self.gates_and_steps[step]:
                            x_gate, y_gate, r_gate = gate[0]
                            if self.is_inside_circle(x, y, x_gate, y_gate, r_gate):
                                return gate[1][0], gate[1][1]
                    except:
                        pass
            except:
                pass
        return False

    def is_inside_obstacle(self, x, y):
        for step in self.obstacles_and_steps.keys():
            try:
                if int(step) <= self.step_num:
                    try:
                        for obstacle in self.obstacles_and_steps[step]:
                            obstacle_x, obstacle_y, obstacle_radius = obstacle

                            min_x = obstacle_x - obstacle_radius
                            max_x = obstacle_x + obstacle_radius
                            min_y = obstacle_y - obstacle_radius
                            max_y = obstacle_y + obstacle_radius

                            if min_x <= x <= max_x and min_y <= y <= max_y:
                                return True
                    except:
                        pass
            except:
                pass
        return False

    def is_inside_slower(self, x, y):
        for square in self.slower:
            slow_x, slow_y, slow_radius = square

            min_x = slow_x - slow_radius
            max_x = slow_x + slow_radius
            min_y = slow_y - slow_radius
            max_y = slow_y + slow_radius

            if min_x <= x <= max_x and min_y <= y <= max_y:
                return True
        return False

    def check_move(self, destination_x, destination_y):
        """
                Check if the move to the destination is valid considering obstacles and gates.

                Returns:
                x,y or False: The new position (x, y) if the move is valid, False otherwise.
                """
        # check if obsticle
        if self.is_inside_obstacle(destination_x, destination_y):
            return False
        # we check for obsticle fist because if we have obsticle on gate we co sider it as obsticle.
        # check if gate
        gate_possition = self.is_inside_gate(destination_x, destination_y)
        if gate_possition:
            return gate_possition
        return destination_x, destination_y

