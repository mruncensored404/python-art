"""Rainbow turtle spiral — MR Uncensored.

Run:  python turtle_spiral.py
No extra packages needed (turtle + colorsys are in the standard library).
"""
from turtle import *
from colorsys import hsv_to_rgb


def main():
    tracer(30)
    b = "black"
    bgcolor(b)
    h = 0

    for i in range(600):
        h += 0.004
        color(hsv_to_rgb(h, 1, 1), b)
        begin_fill()
        for j in range(5):
            fd(100)
            rt(100)
            fd(100)
            lt(100)
            rt(360 / 5)
        end_fill()
        rt(2)
        hideturtle()
    done()


if __name__ == "__main__":
    main()
