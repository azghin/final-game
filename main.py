import turtle
import random

screen = turtle.Screen()
screen.title("Catch the Star")
screen.bgcolor("navy")
screen.setup(width=600, height=600)
screen.tracer(0)

player = turtle.Turtle()
player.shape("turtle")
player.color("lime")
player.penup()
player.speed(0)

star = turtle.Turtle()
star.shape("circle")
star.color("yellow")
star.penup()
star.speed(0)
star.goto(random.randint(-250, 250), random.randint(-250, 250))

score = 0
score_writer = turtle.Turtle()
score_writer.hideturtle()
score_writer.color("white")
score_writer.penup()
score_writer.goto(0, 260)
score_writer.write("Score: 0", align="center", font=("Arial", 18, "bold"))


def move_up():
    player.setheading(90)
    player.forward(15)


def move_down():
    player.setheading(270)
    player.forward(15)


def move_left():
    player.setheading(180)
    player.forward(15)


def move_right():
    player.setheading(0)
    player.forward(15)


screen.listen()
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")

while True:
    if abs(player.xcor()) > 290:
        player.setx(max(-290, min(290, player.xcor())))
    if abs(player.ycor()) > 290:
        player.sety(max(-290, min(290, player.ycor())))

    if player.distance(star) < 25:
        score += 1
        score_writer.clear()
        score_writer.write(f"Score: {score}", align="center", font=("Arial", 18, "bold"))
        star.goto(random.randint(-250, 250), random.randint(-250, 250))

    screen.update()
