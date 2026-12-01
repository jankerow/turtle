from turtle import Turtle, TurtleScreen, RawTurtle
from tkinter import Tk, Canvas

window_width = 0
window_height = 0
window_min = 0

def ipad_turtle(width=800, height=666, title="iPad Turtle", y_offset=44):
    global window_width, window_height, window_min
    root = Tk()
    root.title(title)
    root.geometry(f"{width}x{height}+0+{y_offset}")
    canvas = Canvas(root, width=width, height=height)
    canvas.pack(fill="both", expand=True)
    Turtle._pen = RawTurtle(TurtleScreen(canvas))
    window_width = width
    window_height = height
    window_min = min(width, height)
    
ipad_turtle()
