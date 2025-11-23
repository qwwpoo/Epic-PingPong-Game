from turtle import Screen
from padil import Ping_pong
from boll import Ball
from score import Score
import time

window = Screen()
window.setup(800,600)
window.bgcolor('black')
window.title('welcome in game ping pong')
window.tracer(0)

r_paddle = Ping_pong((350,0))
l_paddle = Ping_pong((-350,0))
boll = Ball()
scor = Score()

window.listen()
window.onkey(r_paddle.up,"Up")
window.onkey(r_paddle.down,"Down")
window.onkey(l_paddle.up,"w")
window.onkey(l_paddle.down,"s")

sleep = 0.1

game_on = True 

while game_on:
 window.update()
 time.sleep(sleep)
 boll.goto(boll.xcor() + boll.x_move , boll.ycor() + boll.y_move)
 if boll.ycor() >= 280 or boll.ycor() <= -280:
  boll.y_move *= -1 
  
 if (boll.xcor() >= 330 and boll.distance(r_paddle) <=50) or (boll.xcor() <= -330 and boll.distance(l_paddle) <= 50):
  boll.x_move*= -1
  sleep *= 0.9
  
 if boll.xcor() > 400:  # تجاوز الحد الأيمن
  boll.goto(0,0)
  boll.x_move *= -1
  sleep = 0.1
  scor.l_point()
  
 if boll.xcor() < -400:  # تجاوز الحد الأيسر
  boll.goto(0,0)
  boll.x_move *= -1
  sleep = 0.1
  scor.r_point()
  
window.exitonclick()