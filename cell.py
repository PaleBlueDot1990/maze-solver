from point import Point
from line import Line 

class Cell:
    # Window attribute is optional because creating unit tests 
    # with an instantiated window object is tricky. For unit 
    # tests, the window object is set to None so as to test the 
    # functional correctness of the code. For production purposes 
    # window must always be non None.
    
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

        top_left = Point(self.__x1, self.__y1)
        top_right = Point(self.__x2, self.__y1)
        bottom_left = Point(self.__x1, self.__y2)
        bottom_right = Point(self.__x2, self.__y2)

        walls = [
            (Line(top_left, bottom_left), self.has_left_wall),
            (Line(top_right, bottom_right), self.has_right_wall),
            (Line(top_left, top_right), self.has_top_wall),
            (Line(bottom_left, bottom_right), self.has_bottom_wall),
        ]

        if self.__win is not None:
            for wall, has_wall in walls:
                color = "black" if has_wall else "white"
                self.__win.draw_line(wall, color)


    
    def draw_move(self, to_cell, undo=False):
        move_line_color = "green"
        if undo:
            move_line_color = "red"
        
        cell1_mid_x = (self.__x1 + self.__x2) / 2
        cell1_mid_y = (self.__y1 + self.__y2) / 2
        mid1 = Point(cell1_mid_x, cell1_mid_y)

        cell2_mid_x = (to_cell.__x1 + to_cell.__x2) / 2
        cell2_mid_y = (to_cell.__y1 + to_cell.__y2) / 2
        mid2 = Point(cell2_mid_x, cell2_mid_y)

        move_line = Line(mid1, mid2)
        if self.__win is not None:
            self.__win.draw_line(move_line, move_line_color)





        


        
