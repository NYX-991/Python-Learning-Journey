import random
from turtle import Turtle, Screen
import turtle

timmy_the_turtle = Turtle()
turtle.colormode(255)

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    color = (r, g, b)
    return color

# timmy_the_turtle.shape("turtle")
# timmy_the_turtle.color("red")

# Q1. Draw a square

timmy_the_turtle.forward(100)
timmy_the_turtle.right(90)
timmy_the_turtle.forward(100)
timmy_the_turtle.right(90)
timmy_the_turtle.forward(100)
timmy_the_turtle.right(90)
timmy_the_turtle.forward(100)

for _ in range(4):
    timmy_the_turtle.forward(100)
    timmy_the_turtle.right(90)

# Q2. Draw a dashed line

for _ in range(15):
    timmy_the_turtle.forward(10)
    timmy_the_turtle.penup()
    timmy_the_turtle.forward(10)
    timmy_the_turtle.pendown()

# Q3. Draw different shapes

colors = ["CornflowerBlue", "DarkOrchid", "IndianRed", "DeepSkyBlue", "LightSeaGreen", "wheat", "SlateGray", "SeaGreen"]
def draw_shape(num_sides):
    angle = 360 / num_sides
    for _ in range(num_sides):
        timmy_the_turtle.forward(100)
        timmy_the_turtle.right(angle)
        
for shape_side_n in range(3, 11):
    draw_shape(shape_side_n)
    timmy_the_turtle.color(random.choice(colors))


# Q4. Draw a random walk

directions = [0, 90, 180, 270]
timmy_the_turtle.pensize(15)
timmy_the_turtle.speed("fastest")

for _ in range(200):
    timmy_the_turtle.color(color())
    timmy_the_turtle.forward(30)
    timmy_the_turtle.setheading(random.choice(directions))



# Q5. Draw a spirograph

timmy_the_turtle.speed("fastest")
def draw_spirograph(size_of_gap):
    for _ in range(int(360 / size_of_gap)):
        timmy_the_turtle.color(random_color())
        timmy_the_turtle.circle(100)
        timmy_the_turtle.setheading(timmy_the_turtle.heading() + size_of_gap)
    
draw_spirograph(5)

screen = Screen()
screen.exitonclick()