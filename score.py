from turtle import Turtle

class Score(Turtle):
 def __init__(self):
  super().__init__()
  self.color('cyan')
  self.penup()
  self.hideturtle()
  self.goto(0,250)
  self.write('score',align = 'center' ,font = ('courier' ,40 ,'normal'))
  self.left_score = 0
  self.right_score = 0
  self.update_score()
 def l_point(self):
  self.left_score += 1
  self.update_score()
 def r_point(self):
  self.right_score += 1
  self.update_score()
 def update_score(self):
  self.clear()
  self.goto(-100,230)
  self.write(self.left_score,align = 'center' , font = ('courier',40 , 'normal'))  
  self.goto(100,230)
  self.write(self.right_score,align = 'center' , font = ('courier',40 , 'normal'))