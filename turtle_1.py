import turtle

t =  turtle.Turtle()
t.pendown()
for _ in range(3):
    t.right(120)
    t.forward(100)
t.penup()
t.forward(200)
t.pendown()
for i in range(3):
    t.right(120)
    t.forward(100)
    
turtle.done() # type: ignore