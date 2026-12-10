import random
import turtle

screen = turtle.Screen()
screen.setup(800, 600)
screen.bgcolor("#FFF5F7")
screen.title("生日快乐！")

pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()


def draw_rect(x, y, width, height, fill_color, border_color=None):
  pen.penup()
  pen.goto(x, y)
  pen.pendown()
  pen.pencolor(border_color or fill_color)
  pen.fillcolor(fill_color)
  pen.begin_fill()
  for _ in range(2):
    pen.forward(width)
    pen.left(90)
    pen.forward(height)
    pen.left(90)
  pen.end_fill()


def draw_star(x, y, size, color):
  pen.penup()
  pen.goto(x, y)
  pen.setheading(0)
  pen.pendown()
  pen.pencolor(color)
  pen.fillcolor(color)
  pen.begin_fill()
  for _ in range(5):
    pen.forward(size)
    pen.right(144)
  pen.end_fill()


# 蛋糕盘与多层蛋糕
draw_rect(-180, -160, 360, 20, "#E0E5EC", "#C5CCD6")
draw_rect(-140, -140, 280, 75, "#F9C5D1", "#E899AC")
draw_rect(-100, -65, 200, 65, "#FDE2E4", "#F4ACB7")
draw_rect(-60, 0, 120, 50, "#FFF1E6", "#DDB892")

# 蜡烛与火焰
candle_positions = [-30, 0, 30]
for cx in candle_positions:
  draw_rect(cx - 5, 50, 10, 35, "#8ECAE6", "#219EBC")
  pen.penup()
  pen.goto(cx, 88)
  pen.setheading(0)
  pen.pendown()
  pen.pencolor("#FF9F1C")
  pen.fillcolor("#FFD166")
  pen.begin_fill()
  pen.circle(6)
  pen.end_fill()

# 随机星星装饰
star_colors = ["#FF6B6B", "#FFD93D", "#6BCB77", "#4D96FF", "#C77DFF"]
for _ in range(18):
  sx = random.randint(-340, 340)
  sy = random.randint(-120, 220)
  if not (-160 <= sx <= 160 and -150 <= sy <= 110):
    draw_star(sx, sy, random.randint(10, 18), random.choice(star_colors))

# 生日祝福文字
pen.penup()
pen.goto(0, 155)
pen.pencolor("#D62828")
pen.write(
    "Happy Birthday!", align="center", font=("Arial", 28, "bold")
)

turtle.done()
  
