import turtle
t = turtle.Pen()
turtle.bgcolor("black")
t.speed(0)
colors = ["red", "orange", "yellow", "green", "blue", "purple", "brown", "pink"]
family = []
name = turtle.textinput("Famuhlee", "Add a member or press enter to quit:")
while name != "":
    family.append(name)
    name = turtle.textinput("Famuhlee", "Add a member or press enter to quit:")
for x in range(100):
    t.pencolor(colors[x%len(family)])
    t.penup()
    t.forward(x*4)
    t.pendown()
    t.write(family[x%len(family)], font = ("Times", int((x + 4)/4), "bold"))
    t.left(360/len(family) + 2)
    
    
