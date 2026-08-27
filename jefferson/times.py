import turtle

flor = turtle.Turtle()
flor.speed(10)
flor.color("red")

for i in range(36):
    flor.circle(100)
    flor.right(10)

flor.penup()
flor.goto(0, -40)
flor.pendown()
flor.color("yellow")
flor.begin_fill()
flor.circle(40)
flor.end_fill()

turtle.done()