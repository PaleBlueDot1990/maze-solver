import random
from cell import Cell
from time import sleep

class Maze:
    # Window attribute is optional because creating unit tests 
    # with an instantiated window object is tricky. For unit 
    # tests, the window object is set to None so as to test the 
    # functional correctness of the code. For production purposes 
    # window must always be non None.

    # The seed is optional so as to ensure that every time the 
    # maze is created, the walls broken down are random in 
    # nature, hence creating different mazes every time. If 
    # a seed is provided, the same maze will be created every-
    # time with that same seed. The latter can be helpful during 
    # debugging of any issue in the code. 

    def __init__(self, x1, y1, 
                num_rows, num_cols,
                cell_size_x, cell_size_y, 
                win=None, seed=None):
        self.__x1 = x1
        self.__y1 = y1 
        self.__num_rows = num_rows
        self.__num_cols = num_cols
        self.__cell_size_x = cell_size_x
        self.__cell_size_y = cell_size_y
        self.__win = win 
        self.__cells = [[0 for _ in range(num_cols)] for _ in range(num_rows)]
        self.__create_cells()
        self.__break_entrance_and_exit()
        if seed is not None:
            random.seed(seed)
        self.__break_walls_r(0,0)
        self.__reset_cells_visited()

    
    def __create_cells(self):
        for i in range(0, self.__num_rows):
            for j in range(0, self.__num_cols):
                self.__cells[i][j] = Cell(self.__win)
                self.__draw_cell(i, j)
    
    def __draw_cell(self, row, col):
        cell_x1 = self.__x1 + col * self.__cell_size_x
        cell_x2 = self.__x1 + (col + 1) * self.__cell_size_x
        cell_y1 = self.__y1 + row * self.__cell_size_y
        cell_y2 = self.__y1 + (row + 1) * self.__cell_size_y

        self.__cells[row][col].draw(cell_x1, cell_y1, cell_x2, cell_y2)
        self.__animate()
    

    def __animate(self):
        if self.__win is not None:
            self.__win.redraw()
        sleep(0.01)
    

    def __break_entrance_and_exit(self):
        self.__cells[0][0].has_top_wall = False 
        self.__cells[-1][-1].has_bottom_wall = False 
        self.__draw_cell(0,0)
        self.__draw_cell(self.__num_rows-1, self.__num_cols-1)

    
    def __break_walls_r(self, row, col):
        self.__cells[row][col].visited = True 

        directions = {
            "right":  (0, 1,  "has_right_wall",  "has_left_wall"),
            "left":   (0, -1, "has_left_wall",   "has_right_wall"),
            "up":     (-1, 0, "has_top_wall",    "has_bottom_wall"),
            "down":   (1, 0,  "has_bottom_wall", "has_top_wall"),
        }

        while True:
            neighbors = []

            for _, (dr, dc, wall, opp_wall) in directions.items():
                new_r, new_c = row + dr, col + dc
                if (0 <= new_r < self.__num_rows and 
                    0 <= new_c < self.__num_cols and 
                    not self.__cells[new_r][new_c].visited):
                    neighbors.append((new_r, new_c, wall, opp_wall))

            if not neighbors:
                self.__draw_cell(row, col)
                return

            new_r, new_c, wall, opp_wall = random.choice(neighbors)
            setattr(self.__cells[row][col], wall, False)
            setattr(self.__cells[new_r][new_c], opp_wall, False)

            self.__break_walls_r(new_r, new_c)


    def __reset_cells_visited(self):
        for i in range(0, self.__num_rows):
            for j in range(0, self.__num_cols):
                self.__cells[i][j].visited = False 
    

    def solve(self):
        return self.__solve_r(0,0)
    

    def __solve_r(self, row, col):
        self.__animate()
        self.__cells[row][col].visited = True 
        if row == self.__num_rows - 1 and col == self.__num_cols - 1:
            return True 
        
        dirs = [[0,1],[0,-1],[1,0],[-1,0]]

        has_walls = [self.__cells[row][col].has_right_wall, 
                     self.__cells[row][col].has_left_wall,
                     self.__cells[row][col].has_bottom_wall,
                     self.__cells[row][col].has_top_wall]
        
        for i in range(0, 4):
            next_row = row + dirs[i][0]
            next_col = col + dirs[i][1]

            if (0 <= next_row < self.__num_rows and 
                0 <= next_col < self.__num_cols and 
                not has_walls[i] and 
                not self.__cells[next_row][next_col].visited):
                self.__cells[row][col].draw_move(self.__cells[next_row][next_col])
                solved = self.__solve_r(next_row, next_col)
                if solved:
                    return True
                else:
                    self.__cells[row][col].draw_move(self.__cells[next_row][next_col], True) 
        
        return False






            







        

