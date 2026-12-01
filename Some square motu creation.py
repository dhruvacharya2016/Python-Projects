import turtle
t = turtle.Pen()
turtle.bgcolor("black")
t.speed(0)
sides = 10
colors = ("red", "orange", "yellow", "green", "blue", "violet", "pink", "lavender", "white", "brown")
for x in range(360):
    t.pencolor(colors[x%sides])
    t.forward(x*3/sides + 1)
    t.left(90)
    t.width(x*sides/100)
