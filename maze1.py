import turtle

wn = turtle.Screen()
wn.title("Maze Game")
wn.bgcolor("black")
wn.setup(width=600, height=600)


start_pos = (-200, -200)

goal_pos = (240, 240)


player = turtle.Turtle()
player.shape("square")
player.color("blue")
player.penup()
player.speed(0)
player.goto(start_pos)  

goal = turtle.Turtle()
goal.shape("circle")
goal.color("yellow")
goal.penup()
goal.goto(goal_pos)


walls =  [
    # ردیف بالا
    (-260, 260), (-240, 260), (-220, 260), (-200, 260), (-180, 260),
    (-160, 260), (-140, 260), (-120, 260),

    # مسیر راست
    (-120, 240), (-120, 220), (-120, 200), (-120, 180), (-120, 160),
    (-120, 140), (-120, 120),

    # مسیر افقی
    (-100, 120), (-80, 120), (-60, 120), (-40, 120),
    (-20, 120), (0, 120), (20, 120), (40, 120),

    # مسیر پایین
    (40, 100), (40, 80), (40, 60), (40, 40),
    (40, 20), (40, 0),

    # پیچ چپ
    (20, 0), (0, 0), (-20, 0), (-40, 0),
    (-60, 0), (-80, 0), (-100, 0), (-120, 0),

    # مسیر پایین
    (-120, -20), (-120, -40), (-120, -60), (-120, -80), (-120, -100),
    (-120, -120), (-120, -140), (-120, -160),

    # مسیر افقی پایین
    (-100, -160), (-80, -160), (-60, -160), (-40, -160),
    (-20, -160), (0, -160), (20, -160), (40, -160), (60, -160),
]


walls = set(walls)

wall_turtles = []

for wall in walls:
    w = turtle.Turtle()
    w.shape("square")
    w.color("white")
    w.penup()
    w.speed(0)
    w.goto(wall)
    wall_turtles.append(w)
    
def show_success():
    msg = turtle.Turtle()
    msg.hideturtle()
    msg.color("lime")
    msg.penup()
    msg.goto(0, 0)
    msg.write("موفق شدی!", align="center", font=("Arial", 28, "bold"))



def check_win():
    if player.distance(goal) < 15:  
       show_success()

def move_up():
    x = round(player.xcor())
    y = round(player.ycor()) + 20

    # جلوگیری از برخورد با دیوار
    if (x, y) not in walls:
        player.goto(x, y)
        check_win()


def move_down():
    x = round(player.xcor())
    y = round(player.ycor()) - 20

    if (x, y) not in walls:
        player.goto(x, y)
        check_win()


def move_left():
    x = round(player.xcor()) - 20
    y = round(player.ycor())

    if (x, y) not in walls:
        player.goto(x, y)
        check_win()


def move_right():
    x = round(player.xcor()) + 20
    y = round(player.ycor())

    if (x, y) not in walls:
        player.goto(x, y)
        check_win()


wn.listen()
wn.onkeypress(move_up, "Up")
wn.onkeypress(move_down, "Down")
wn.onkeypress(move_left, "Left")
wn.onkeypress(move_right, "Right")


wn.mainloop()
