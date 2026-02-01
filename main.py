from Config_gui import ConfigGUI
import tkinter as tk
import argparse

HELP = ("SHALOM! Welcome to the Random Walker Simulation. "
        "\nAt first, Choose the type of walker you'd like."
        "\nBiased walker - a walker with different probabilities for each direction (up, right, down, left, origin). Choose probabilty (number bigger/equal to 0) and the program will normalize them."
        "\nNext, choose amount of iterations for the runner to go. It must be an int bigger than 0"
        "\nChoose the size of the steps. Can be a float/int , but has to be bigger than 0."
        "\nSLOWING - speed changing areas. All this areas will have the same speed change (faster for numbers bigger than 1, slower for numbers between 0 and 1"
        "\nAdd Slower - slower area are circles, choose coordinates for tha center of it, and the radius. You may pick several areas but all will have the same speed - the one that appears when you tap FINISH."
        "\nGet Back to Center - probability that the walker will restart and go back to the origin."
        "\nObstacles - red squares, the walker won't be able to enter."
        "\nGates - blue empty circles. Once the walker enters the circle - it exits and portals to the out destinations."
        "\nIMPORTANT: if you chose gates and obstacles on the same place - the program prioritize the obstacle."
        "\nobstacles and gates will be shown(and relevant) at the beginning of the desired move.")
def main():
    # Set up argument parser
    parser = argparse.ArgumentParser(description=HELP)
    args = parser.parse_args()  # Parses the command-line arguments

    root = tk.Tk()
    root.title("Configurator")
    app = ConfigGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()