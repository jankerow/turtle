from turtle import *
import ipad_turtle

min = ipad_turtle.window_min-4
width = ipad_turtle.window_width-4
height = ipad_turtle.window_height-4

penup()
home()
forward(width/2)
left(90)
pendown()
circle(width/2)
penup()
home()
right(90)
forward(height/2)
left(90)
pendown()
circle(height/2)
