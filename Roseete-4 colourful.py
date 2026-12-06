import turtle
t = turtle.Pen()
t.speed(0)
turtle.bgcolor("brown")
t.width(3)
number_of_circles = int(turtle.numinput("Number of circles", "How many circles"))
for x in range(number_of_circles):
    t.pencolor("red")
    t.circle(100)
    t.pencolor("orange")
    t.circle(50)
    t.pencolor("blue")
    t.circle(25)
    t.left(360/number_of_circles)

