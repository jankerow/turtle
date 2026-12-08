from turtle import *

def ćwierćślimak(a):
    start = pos()
    initialheading = heading()
    for b in range(6, 0, -1):
        for _ in range(0, 2):
            forward(a*b)
            right(90)
    penup()
    setpos(start)
    setheading(initialheading)
    pendown()
            

def ślimak(a = 600):
    for _ in range(0, 4):
        ćwierćślimak(a/12)
        right(90)


def ślimaki(a = 600):
    for b in range(-1, 2):
        for c in range(-1, 2):
            penup()
            setpos(b*a/3, c*a/3)
            pendown()
            ślimak(a/3.25)
            

speed(0)
ślimaki()
done()
