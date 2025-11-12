import cv2
import numpy as np
from recognizer import Recognizer
from solver import Solver
import os

def main():
    # Load the image
    image_path = "sudoku-solver/tests-grille/grille_test2.jpg"
    # Check if the image path exists
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"The specified path does not exist: {image_path}")
    image = cv2.imread(image_path)

    # Initialize the recognizer and extract the grid
    recognizer = Recognizer(image_path)
    grid = recognizer.extract_grid()

    if grid is None:
        print("Could not recognize a Sudoku grid from the image.")
        return

    # Initialize the solver and solve the Sudoku
    solver = Solver(grid)
    if solver.solve():
        print("Solved Sudoku:")
        print(np.array(grid))
    else:
        print("No solution exists for the given Sudoku.")

if __name__ == "__main__":
    main()