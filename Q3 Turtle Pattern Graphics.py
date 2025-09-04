#!/usr/bin/env python
# coding: utf-8

# ### HIT137 - Q3: Turtle Pattern Graphics

# In[ ]:


import turtle
import random

def koch_curve(t, order, size):
    """Draw a Koch curve (triangle style)."""
    if order == 0:
        t.forward(size)
    else:
        size /= 3.0
        koch_curve(t, order-1, size)
        t.left(60)
        koch_curve(t, order-1, size)
        t.right(120)
        koch_curve(t, order-1, size)
        t.left(60)
        koch_curve(t, order-1, size)

# Setup turtle
t = turtle.Turtle()
t.speed(0)
turtle.bgcolor("lightblue")

# Move to start position
t.penup()
t.goto(-200, 100)
t.pendown()

# Draw 3 sides of the fractal island
for i in range(3):
    # random colors for each side
    t.color(random.choice(["darkgreen", "brown", "black"]))
    koch_curve(t, 4, 400)   # order=4, size=400
    t.right(120)

t.hideturtle()
turtle.done()

