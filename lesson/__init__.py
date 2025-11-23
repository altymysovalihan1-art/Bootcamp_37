import turtle
import time
import random

# Простой код змейки на turtle
delay = 0.1

# Настройка экрана
wn = turtle.Screen()
wn.title("Змейка на Turtle")
wn.bgcolor("black")
wn.setup(width=600, height=600)
wn.tracer(0)

# Голова змейки
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("white")
head.penup()
head.goto(0,0)
head.direction = "stop"

# Главный игровой цикл
while True:
    wn.update()
    time.sleep(delay)