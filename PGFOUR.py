import pgzrun
import random
WIDTH = 830
HEIGHT = 530
flower = Actor('star')
flower.x = random.randint(0, 650)
flower.y = random.randint(200, 340)
spaceship = Actor('spaceship')
spaceship.x = 0
xfriction = 5
spaceship.y = 0
score = 0
def draw():
    screen.blit('night sky',(0, 0))
    flower.draw()
    spaceship.draw()
def update():
    global xfriction
    if keyboard.down:
        spaceship.y += 5
    if keyboard.up:
        spaceship.y -= 5
    if keyboard.left:
        spaceship.x -= 5
    if keyboard.right:
        spaceship.x += 5

    if flower.colliderect(spaceship):
        flower.x = random.randint(0, 650)
        flower.y = random.randint(200, 340)
    if spaceship.x <= 0:
        spaceship.x = spaceship.x
pgzrun.go()