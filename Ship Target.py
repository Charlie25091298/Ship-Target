import pgzrun
import itertools
import random

HEIGHT = 400
WIDTH = 400
TITLE = "Ship Animation"
spaceship = Actor("ship.png")
spaceship.pos = (200,200)
block = Actor("block.png")
block.pos = (50,50)
blockpositions = [(350,50),(350,350),(50,350),(50,50)]
positions = itertools.cycle(blockpositions)
def rotateship() :
    x = random.randint(100,300)
    y = random.randint(100,300)
    spaceship.target = x,y
    targetangle = spaceship.angle_to(spaceship.target)
    animation = animate(spaceship, duration = 1, angle = targetangle, on_finished = moveship)
def moveship() :
    animation = animate(spaceship, duration = 2, pos = spaceship.target, on_finished = rotateship)
def moveblock() :
    animation = animate(block,"bounce_end", duration = 2, pos = next(positions))
def draw() :
    screen.fill("black")
    spaceship.draw()
    block.draw()


moveblock()
rotateship()
def update() :
   pass


clock.schedule_interval(moveblock,3)
pgzrun.go()        