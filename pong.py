import turtle
import winsound
import time

wn = turtle.Screen()
wn.title("Pong by Asad")
wn.bgcolor("black")
wn.setup(width = 800, height = 600)
wn.tracer(0)  ### stops the window from updating automatically which speeds up the game
    
# Score
score_a = 0
score_b = 0

# Paddle A
paddle_a = turtle.Turtle()
paddle_a.speed(0) ### sets the speed of animation to the maximum possible speed
paddle_a.shape("square")
paddle_a.color("white")
paddle_a.shapesize(stretch_wid = 5, stretch_len = 1)
paddle_a.penup() ### we don't want the turtle to draw lines when it moves
paddle_a.goto(-350, 0) ### we set the inital position of the paddle

# Paddle B
paddle_b = turtle.Turtle()
paddle_b.speed(0) ### sets the speed of animation to the maximum possible speed
paddle_b.shape("square")
paddle_b.color("white")
paddle_b.shapesize(stretch_wid = 5, stretch_len = 1)
paddle_b.penup() ### we don't want the turtle to draw lines when it moves
paddle_b.goto(350, 0) ### we set the inital position of the paddle

# Ball
ball = turtle.Turtle()
ball.speed(0)
ball.shape("square")
ball.color("white")
ball.penup()
ball.goto(0, 0)
ball.dx = 0.1
ball.dy = -0.1

# Pen for score
score_pen = turtle.Turtle()
score_pen.speed(0)
score_pen.color("white")
score_pen.penup()
score_pen.hideturtle()
score_pen.goto(0, 260)
score_pen.write("Your left hand: 0  | Your right hand: 0", align = "center", font = ("Arial", 24, "normal"))

# Pen for timer
timer_pen = turtle.Turtle()
timer_pen.speed(0)
timer_pen.color("red")
timer_pen.penup()
timer_pen.hideturtle()

# Pen for time over message
time_over_pen = turtle.Turtle()
time_over_pen.speed(0)
time_over_pen.color("red")
time_over_pen.penup()
time_over_pen.hideturtle()

# Pen for announicng the winner
winner_pen = turtle.Turtle()
winner_pen.speed(0)
winner_pen.color("green")
winner_pen.penup()
winner_pen.hideturtle()

# Pen for instructions
instructions_pen = turtle.Turtle()
instructions_pen.speed(0)
instructions_pen.color("yellow")
instructions_pen.penup()
instructions_pen.hideturtle()


# Function
def paddle_a_up():
    y = paddle_a.ycor() ### returns the y coordinate
    y += 20 ### the paddle goes up
    paddle_a.sety(y)

def paddle_a_down():
    y = paddle_a.ycor() ### returns the y coordinate
    y -= 20 ### the paddle goes up
    paddle_a.sety(y)

def paddle_b_up():
    y = paddle_b.ycor() ### returns the y coordinate
    y += 20 ### the paddle goes up
    paddle_b.sety(y)

def paddle_b_down():
    y = paddle_b.ycor() ### returns the y coordinate
    y -= 20 ### the paddle goes up
    paddle_b.sety(y)


# Keyboard binding
wn.listen()  ### tells the program to listen for keyboard input
wn.onkeypress(paddle_a_up, "w") ### when the we press "w" call the function paddle_a_up()
wn.onkeypress(paddle_a_down, "s")
wn.onkeypress(paddle_b_up, "Up")
wn.onkeypress(paddle_b_down, "Down")

#  This code shows instructions at the beginning (before the game starts)
instructions_pen.goto(0, 60)
instructions_pen.write("""Press "w" (up) & "s" (down) keys to move the left paddle \n \n Press "Up" and "Down" keys to move the right paddle""", align = "center", font = ("Times New Roman", 16, "normal"))
wn.update()
time.sleep(10) ### The instructions will be shown for 10 seconds before the start
instructions_pen.clear()

time_limit = 60
start_time = time.time()
# Main game loop
while True:
    wn.update()

    # Timer
    elapsed_time = time.time() - start_time
    remaining_time = time_limit - elapsed_time
    
    if elapsed_time > time_limit:
        time_over_pen.goto(0, 0)
        time_over_pen.write("Time is over :)", align = "center", font = ("Times New Roman", 24, "normal"))
        if score_a > score_b:
            winner_pen.goto(0, -40)
            winner_pen.write("Your left hand won!", align = "center", font = ("Times New Roman", 24, "normal"))
        elif score_a < score_b:
            winner_pen.goto(0, -40)
            winner_pen.write("Your right hand won!", align = "center", font = ("Times New Roman", 24, "normal"))
        else:
            winner_pen.goto(0, -40)
            winner_pen.write("It's a tie! That was a tough game.", align = "center", font = ("Times New Roman", 24, "normal"))
        wn.update()  ### Updates the window to show the message
        time.sleep(7)  ### Shows the message for 7 seconds
        exit()
    
    else:
        timer_pen.clear()
        timer_pen.goto(0, 200)
        timer_pen.write(f"Remaining time: {remaining_time:.1f}", align = "center", font = ("Arial", 24, "normal"))

    # Move the ball
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    # Border checking
    if ball.ycor() > 290:
        ball.sety(290)
        ball.dy *= -1
        winsound.PlaySound("bounce_wall_sound.wav", winsound.SND_ASYNC)

    if ball.ycor() < -290:
        ball.sety(-290)
        ball.dy *= -1
        winsound.PlaySound("bounce_wall_sound.wav", winsound.SND_ASYNC)

    if ball.xcor() > 390:
        ball.goto(0, 0)
        ball.dx *= -1
        score_a += 1
        score_pen.clear()
        score_pen.write(f"Your left hand: {score_a}  |  Your right hand: {score_b}", align = "center", font = ("Arial", 24, "normal"))

    
    if ball.xcor() < -390:
        ball.goto(0, 0)
        ball.dx *= -1
        score_b += 1
        score_pen.clear()
        score_pen.write(f"Your left hand: {score_a}  |  Your right hand: {score_b}", align = "center", font = ("Arial", 24, "normal")  )



    # Paddle and ball collisions
    if (ball.xcor() > 340 and ball.xcor() < 350) and (ball.ycor() < paddle_b.ycor() + 70 and ball.ycor() > paddle_b.ycor() - 70):
        ball.setx(340)
        ball.dx *= -1
        winsound.PlaySound("bounce_sound.wav", winsound.SND_ASYNC)

    if (ball.xcor() < -340 and ball.xcor() > -350) and (ball.ycor() < paddle_a.ycor() + 70 and ball.ycor() > paddle_a.ycor() - 70):
        ball.setx(-340)
        ball.dx *= -1
        winsound.PlaySound("bounce_sound.wav", winsound.SND_ASYNC)

