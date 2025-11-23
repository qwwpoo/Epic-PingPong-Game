from turtle import Turtle 

class Ball(Turtle):
 def __init__(self):
  super().__init__()
  self.color('lime')
  self.shape('circle')
  self.penup()
  self.y_move = 10
  self.x_move = 10