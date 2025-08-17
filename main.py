from window import Window
from maze import Maze

# Todo List-
# 1. Add other solving algorithms, like breadth-first search or A*
# 2. Time the various algorithms and see which ones are the fastest
# 3. Make the visuals prettier, change the colors, etc
# 4. Mess with the animation settings to make it faster/slower. Maybe make backtracking slow and blazing new paths faster?
# 5. Make much larger mazes to solve
# 6. Make it a game where the user chooses directions (order of left, right, top, bottom movement)
# 7. If you made it a game, allow the user to race an algorithm

def main():
    print("Welcome to Maze Solver!")
    win = Window(800, 600)
    maze =  Maze(40, 30, 13, 17, 40, 40, win, 5)
    maze.solve()
    win.wait_for_close()

if __name__ == "__main__":
    main()