import pgzrun 
import random

W=800
H=800

WHITE=(255,255,255)
BLUE=(10,12,24)

ship=Actor('ship')
bug=Actor('bug')

ship.pos=(W//2,H-50)
bullets=[]
enemies=[]

for x in range(10):
    enemies.append(Actor('bug'))
    enemies[-1].x=100+70*x
    enemies[-1].y=-30

score=0
direction=1

def displayScore():
screen.draw.text(str(score),(50,30),fontsize=50,color="red")

def on_key_down(key):
    pass


pgzrun.go()
