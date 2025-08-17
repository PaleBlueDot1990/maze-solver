from tkinter import Tk, BOTH, Canvas 

class Window:
    def __init__(self, width, height):
        self.root_widget = Tk()
        self.root_widget.title("Maze Solver")
        self.canvas = Canvas(self.root_widget, width=width, height=height, background="white")
        self.canvas.pack()
        self.is_window_running = False 
        self.root_widget.protocol("WM_DELETE_WINDOW", self.close) 
    

    def redraw(self):
        self.root_widget.update()
        self.root_widget.update_idletasks()
    

    def wait_for_close(self):
        self.is_window_running = True 
        while self.is_window_running:
            self.redraw()
    

    def close(self):
        self.is_window_running = False 
        self.root_widget.destroy()
    
    
    def draw_line(self, line, fill_color):
        line.draw(self.canvas, fill_color)
    

             
    

