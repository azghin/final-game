import random
import turtle

GAME_SECONDS = 30
PLAYER_STEP = 18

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
star.color("gold")
star.penup()
star.speed(0)

hud = turtle.Turtle()
hud.hideturtle()
hud.color("white")
hud.penup()
hud.goto(0, 260)

message = turtle.Turtle()
message.hideturtle()
message.color("white")
message.penup()

score = 0
time_left = GAME_SECONDS
game_active = True


def update_hud():
    hud.clear()
    hud.write(
        f"Score: {score}   Time: {time_left}",
        align="center",
        font=("Arial", 18, "bold"),
    )


def move_star():
    # Keep the new target away from the player so each catch takes some effort.
    while True:
        x = random.randint(-250, 250)
        y = random.randint(-230, 230)
        if player.distance(x, y) >= 100:
            star.goto(x, y)
            return


def move_player(heading):
    if not game_active:
        return
    player.setheading(heading)
    player.forward(PLAYER_STEP)
    player.setx(max(-280, min(280, player.xcor())))
    player.sety(max(-280, min(280, player.ycor())))


def move_up():
    move_player(90)


def move_down():
    move_player(270)


def move_left():
    move_player(180)


def move_right():
    move_player(0)


def finish_game():
    global game_active
    game_active = False
    star.hideturtle()
    message.goto(0, 20)
    message.write(
        f"Time's up! Final score: {score}\nPress Space to play again",
        align="center",
        font=("Arial", 18, "bold"),
    )


def countdown():
    global time_left
    if not game_active:
        return
    time_left -= 1
    update_hud()
    if time_left <= 0:
        finish_game()
    else:
        screen.ontimer(countdown, 1000)


def restart():
    global score, time_left, game_active
    if game_active:
        return
    score = 0
    time_left = GAME_SECONDS
    game_active = True
    player.goto(0, 0)
    message.clear()
    star.showturtle()
    move_star()
    update_hud()
    screen.ontimer(countdown, 1000)


def game_loop():
    global score
    if game_active and player.distance(star) < 25:
        score += 1
        update_hud()
        move_star()
    screen.update()
    screen.ontimer(game_loop, 16)


screen.listen()
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.onkey(restart, "space")

move_star()
update_hud()
screen.ontimer(countdown, 1000)
game_loop()
screen.mainloop()
