import turtle
t = turtle.Pen()
t.speed(0)
colors = ["orange","blue"]
for x in range(500):
    t.pencolor(colors[x%2])
    t.forward(x)
    t.left(45)
