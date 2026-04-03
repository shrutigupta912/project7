#-------------------------------------------------------------------------------
# Name:        module1
# Purpose:
#
# Author:      DELL
#
# Created:     03/02/2024
# Copyright:   (c) DELL 2024
# Licence:     <your licence>
#-------------------------------------------------------------------------------
import turtle
t=turtle.Turtle()
t.speed(0)
turtle.bgcolor('black')
for i in range(500):
    t.color('cyan')
    t.circle(i)
    t.left(5)
    turtle.done()
