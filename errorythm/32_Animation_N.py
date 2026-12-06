import turtle
import time

screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()
t.color("red")
t.pensize(50)
t.speed(3)

t.penup()
t.goto(-100 , -120)
t.pendown()
t.setheading(90)
t.forward(240)

t.goto(-100, 120)
t.goto(100, -120)

t.goto(100,-120)
t.setheading(90)
t.forward(240)

t.hideturtle()
time.sleep(2)
turtle.done()