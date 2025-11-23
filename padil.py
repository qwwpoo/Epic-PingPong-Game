from turtle import Turtle


class Ping_pong(Turtle):
  def __init__(self,pos):
   super().__init__()
   self.shape('square')
   self.color('white')
   self.penup()
   self.goto(pos)
   self.shapesize(stretch_wid = 5,stretch_len = 1)
   self.y_move = 10
   self.x_move = 10
   
  def up(self):
   self.goto(self.xcor(),self.ycor() + 50)  
   
  def down(self):
   self.goto(self.xcor(),self.ycor() - 50)  