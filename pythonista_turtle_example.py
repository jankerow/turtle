from turtle import *

Screen().setup(1160, 600)
width = 1080
height = 540

def go():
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
  
go()
done()

