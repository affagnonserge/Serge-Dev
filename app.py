
import turtle
import time
import random

# Configuration de la fenêtre
screen = turtle.Screen()
screen.title("Jeu de course")
screen.bgcolor("black")
screen.setup(width=600, height=700)
screen.tracer(0)

# Les trois voies
lanes = [-150, 0, 150]
lane = 1

# Dessiner la route
road = turtle.Turtle()
road.hideturtle()
road.speed(0)
road.color("white")
road.penup()

for x in [-75, 75]:
    for y in range(-300, 300, 40):
        road.goto(x, y)
        road.pendown()
        road.goto(x, y + 20)
        road.penup()

# Voiture du joueur
player = turtle.Turtle()
player.shape("square")
player.color("blue")
player.shapesize(2, 1)
player.penup()
player.goto(lanes[lane], -230)

# Voitures obstacles
cars = []

for i in range(3):
    car = turtle.Turtle()
    car.shape("square")
    car.color("red")
    car.shapesize(2, 1)
    car.penup()
    car.goto(random.choice(lanes),
             random.randint(100, 500) + i * 150)
    cars.append(car)

# Score
score = 0
speed = 5

pen = turtle.Turtle()
pen.hideturtle()
pen.color("white")
pen.penup()
pen.goto(0, 300)

# Déplacement du joueur
def move(direction):
    global lane
    lane = max(0, min(2, lane + direction))
    player.setx(lanes[lane])

screen.listen()
screen.onkeypress(lambda: move(-1), "Left")
screen.onkeypress(lambda: move(1), "Right")
screen.onkeypress(lambda: move(-1), "a")
screen.onkeypress(lambda: move(1), "d")

# Boucle principale
game_over = False

while not game_over:

    screen.update()
    time.sleep(0.03)

    # Déplacer les obstacles
    for car in cars:
        car.sety(car.ycor() - speed)

        # Collision
        if (abs(car.xcor() - player.xcor()) < 25
                and abs(car.ycor() - player.ycor()) < 35):
            game_over = True
            break

        # Réinitialiser les voitures
        if car.ycor() < -320:
            highest = max(other.ycor() for other in cars)
            car.goto(random.choice(lanes), highest + 150)
            score += 1
            speed += 0.15

    pen.clear()
    pen.write(
        f"Score : {score}",
        align="center",
        font=("Arial", 18, "bold")
    )

# Fin du jeu
pen.goto(0, 0)
pen.write(
    f"GAME OVER - Score : {score}",
    align="center",
    font=("Arial", 18, "bold")
)

screen.update()
screen.mainloop()
