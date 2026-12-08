from turtle import *
from math import sqrt
from random import randint

sqrt2 = sqrt(2)


def balon(kolor, size):
    forward(100*size/190)
    fillcolor(kolor)
    begin_fill()
    left(90)
    forward(10*size/190)
    right(135)
    forward(10*sqrt2*size/190)
    right(90)
    forward(10*sqrt2*size/190)
    right(135)
    forward(10*size/190)
    end_fill()
    penup()
    right(90)
    forward(10*size/190)
    pendown()
    begin_fill()
    right(90)
    circle(40*size/190)
    end_fill()
    right(90)
    penup()
    forward(110*size/190)
    pendown()
    left(180)
    
def balony(n, size):
    for _ in range(0, n):
        hex_kolor = f"#{randint(0, 0xFFFFFF):06x}"
        balon(hex_kolor, size)
        right(360/n)

speed(0)
right(90)
balony(10, 320)
done()
