import turtle
t = turtle.Pen()
turtle.bgcolor("black")
t.speed(0)
sides = int(turtle.numinput("Nomber of side", "How many u want b/w 1-12?", 6, 1, 12))
colors = ["red", "orange", "yellow", "green", "blue", "purple", "pink", "brown", "white", "gray","#beb050","#eef500"]
for x in range(360):
    t.pencolor(colors[x%sides])
    t.forward(x*3/sides + x)
    t.left(360/sides + 1)
    t.width(x*sides/200)
