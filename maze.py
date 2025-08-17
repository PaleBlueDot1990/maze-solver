import random
from cell import Cell
from time import sleep

class Maze:
    #Optional window attribute is only for unit test purposes.
    #For production purposes, window must always be non None.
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
        sleep(0.05)
    

    def __break_entrance_and_exit(self):
        self.__cells[0][0].has_top_wall = False 
        self.__cells[-1][-1].has_bottom_wall = False 
        self.__draw_cell(0,0)
        self.__draw_cell(self.__num_rows-1, self.__num_cols-1)

    
    def __break_walls_r(self, row, col):
        self.__cells[row][col].visited = True 
        while True:
            cells_to_move_to = []
            if col+1 < self.__num_cols and not self.__cells[row][col+1].visited:
                cells_to_move_to.append("right_cell")
            if col-1 >= 0 and not self.__cells[row][col-1].visited:
                cells_to_move_to.append("left_cell")
            if row-1 >= 0 and not self.__cells[row-1][col].visited:
                cells_to_move_to.append("top_cell")
            if row+1 < self.__num_rows and not self.__cells[row+1][col].visited:
                cells_to_move_to.append("bottom_cell")
            
            if len(cells_to_move_to) == 0:
                self.__draw_cell(row,col)
                return
            
            rand_idx = random.randint(0, len(cells_to_move_to)-1)
            if cells_to_move_to[rand_idx] == "right_cell":
                self.__cells[row][col].has_right_wall = False 
                self.__break_walls_r(row, col+1)
            elif cells_to_move_to[rand_idx] == "left_cell":
                self.__cells[row][col].has_left_wall = False
                self.__break_walls_r(row, col-1)
            elif cells_to_move_to[rand_idx] == "top_cell":
                self.__cells[row][col].has_top_wall = False 
                self.__break_walls_r(row-1, col)
            elif cells_to_move_to[rand_idx] == "bottom_cell":
                self.__cells[row][col].has_bottom_wall = False
                self.__break_walls_r(row+1, col)
    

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

            if (next_row >= 0 and next_row < self.__num_rows and next_col >= 0 and next_col < self.__num_cols and not has_walls[i] and not self.__cells[next_row][next_col].visited):
                self.__cells[row][col].draw_move(self.__cells[next_row][next_col])
                solved = self.__solve_r(next_row, next_col)
                if solved:
                    return True
                else:
                    self.__cells[row][col].draw_move(self.__cells[next_row][next_col], True) 
        
        return False






            







        

