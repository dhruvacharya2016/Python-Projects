# Name spiral lol
import turtle
t = turtle.Pen()
t.speed(0)
turtle.bgcolor("black")
colors = ["red", "orange", "yellow", "blue"]
your_name = turtle.textinput("Enter ur name", "What is ur name")
for x in range(400):
    t.pencolor(colors[x%4])
    t.penup()
    t.forward(x*4)
    t.pendown()
    t.write(your_name, font = ("Arial", int((x + 4)/4), "bold"))
    t.left(90)
