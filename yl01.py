# Karl-Robert 17.12.2026

import turtle

t = turtle.Turtle()
t.speed(3)

# Võrdkülgne kolmnurk
t.penup()
t.goto(-250, -100)
t.pendown()

t.forward(200)
t.left(120)
t.forward(200)
t.left(120)
t.forward(200)
t.left(60)

# Nime esitähe K kontuur
t.penup()
t.goto(50, -100)
t.setheading(0)
t.pendown()

t.left(90)
t.forward(200)
t.right(90)
t.forward(40)
t.right(90)
t.forward(80)
t.left(135)
t.forward(113)
t.right(45)
t.forward(45)
t.right(135)
t.forward(135)
t.left(90)
t.forward(135)
t.right(135)
t.forward(45)
t.right(45)
t.forward(113)
t.left(135)
t.forward(80)
t.right(90)
t.forward(40)

turtle.done()