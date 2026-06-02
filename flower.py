from turtle import *
import colorsys
speed(0)
bgcolor('black')
h = 0
for i in range(16):
    for k in range(15):
        c= colorsys.hsv_to_rgb(h,1,1)
        color(c)
        h+= 0.005
        rt(90)
        circle(150- k*6,90)
        lt(90)
        circle(150- k*6, 90)
        lt(180)
    circle(40,24)
