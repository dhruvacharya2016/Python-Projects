import turtle
t = turtle.Pen()
turtle.bgcolor("black")
t.speed(0)
sides = 10
colors = ["red", "orange", "yellow", "green", "blue", "purple", "pink", "brown", "white", "gray"]
for x in range(360):
    t.pencolor(colors[x%sides])
    t.forward(x*3/sides + x)
    t.left(360/sides + 1)
    t.width(x*sides/100)
