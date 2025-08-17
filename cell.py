from point import Point
from line import Line 

class Cell:
    #Optional window attribute is only for unit test purposes.
    #For production purposes, window must always be non None.
    def __init__(self, window=None):
        self.has_left_wall = True 
        self.has_right_wall = True 
        self.has_top_wall = True 
        self.has_bottom_wall = True 
        self.__x1 = -1
        self.__y1 = -1
        self.__x2 = -1
        self.__y2 = -1
        self.__win = window
        self.visited = False

    
    def draw(self, x1, y1, x2, y2):
        self.__x1 = x1 
        self.__y1 = y1 
        self.__x2 = x2 
        self.__y2 = y2 

        top_left_point = Point(self.__x1, self.__y1)
        top_right_point = Point(self.__x2, self.__y1)
        bottom_left_point = Point(self.__x1, self.__y2)
        bottom_right_point = Point(self.__x2, self.__y2)

        left_wall = Line(top_left_point, bottom_left_point)
        if self.has_left_wall and self.__win is not None:
            self.__win.draw_line(left_wall, "black")
        elif not self.has_left_wall and self.__win is not None:
            self.__win.draw_line(left_wall, "white")
        
        right_wall = Line(top_right_point, bottom_right_point)
        if self.has_right_wall and self.__win is not None:
            self.__win.draw_line(right_wall, "black")
        elif not self.has_right_wall and self.__win is not None:
            self.__win.draw_line(right_wall, "white")

        top_wall = Line(top_left_point, top_right_point)
        if self.has_top_wall and self.__win is not None:
            self.__win.draw_line(top_wall, "black")
        elif not self.has_top_wall and self.__win is not None:
            self.__win.draw_line(top_wall, "white")
        
        bottom_wall = Line(bottom_left_point, bottom_right_point)
        if self.has_bottom_wall and self.__win is not None:
            self.__win.draw_line(bottom_wall, "black")
        elif not self.has_bottom_wall and self.__win is not None:
            self.__win.draw_line(bottom_wall, "white")

    
    def draw_move(self, to_cell, undo=False):
        move_line_color = "red"
        if undo:
            move_line_color = "gray"
        
        cell1_mid_x = (self.__x1 + self.__x2) / 2
        cell1_mid_y = (self.__y1 + self.__y2) / 2
        mid1 = Point(cell1_mid_x, cell1_mid_y)

        cell2_mid_x = (to_cell.__x1 + to_cell.__x2) / 2
        cell2_mid_y = (to_cell.__y1 + to_cell.__y2) / 2
        mid2 = Point(cell2_mid_x, cell2_mid_y)

        move_line = Line(mid1, mid2)
        if self.__win is not None:
            self.__win.draw_line(move_line, move_line_color)





        


        
