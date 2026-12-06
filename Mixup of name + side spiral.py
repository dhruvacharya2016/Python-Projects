import turtle
t = turtle.Pen()
t.speed(0)
turtle.bgcolor("black")
colors = ["red", "orange", "yellow", "blue", "green", "sea green", "white", "indigo", "purple", "brown", "gray", "lavender", "silver", "gold"]
sides = int(turtle.numinput("Nummm", "How many sides forom 1-14"))
your_name = turtle.textinput("Enter ur name", "What is ur name")
for x in range(240):
    t.pencolor(colors[x%sides%14])
    t.penup()
    t.forward(x*4)
    t.pendown()
    t.write(your_name, font = ("Arial", int((x * 2 + 4)/4), "bold"))
    t.left(72)
