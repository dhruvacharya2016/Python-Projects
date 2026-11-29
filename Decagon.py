import turtle
t = turtle.Pen()
turtle.bgcolor("black")
t.speed(0)
colors = ["orange","blue","red","pink"]
for x in range(500):
    t.pencolor(colors[x%4])
    t.forward(x)
    t.left(36)
