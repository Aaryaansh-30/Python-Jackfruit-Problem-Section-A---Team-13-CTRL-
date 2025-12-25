
from turtle import Screen
from paddle import  Paddle
from ball import  Ball
from scoreboard import ScoreBoard
import time

screen = Screen()
screen.bgcolor("black")
screen.setup(width=800,height=600)
screen.title("Pong")
screen.tracer(0)  #animation gets turned off

r_paddle = Paddle((340,0)) #tuple
l_paddle = Paddle((-340,0))

ball = Ball()
scoreboard = ScoreBoard()

screen.listen()
screen.onkey(r_paddle.go_up, "Up")
screen.onkey(r_paddle.go_down, "Down") #can't use paranthesis for function while using it as  a parameter
screen.onkey(l_paddle.go_up, "w")
screen.onkey(l_paddle.go_down, "s")

game_is_on = True

while game_is_on:
    time.sleep(ball.move_speed)
    screen.update() #screen gets updated here
    ball.move()

     #detect collision with wall
    if ball.xcor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

      #detect collision with paddle
    if ball.distance(r_paddle) < 50 and ball.xcor() > 320 or ball.distance(l_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()

       #detect when r_paddle misses
    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.l_point()

       #detect when l_paddle misses and separate if statements for score
    if ball.xcor() < -380:
        ball.reset_position()
        scoreboard.r_point()