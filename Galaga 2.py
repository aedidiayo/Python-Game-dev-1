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
    if key == keys.SPACE:
        bullets.append(Actor('bullet'))
        bullets[-1].y=ship.x
        bullets[-1].y=ship.y-50

def update():
    global score
    global direction
    moveDown=False
    if keyboard.left:
        ship.x-=5
        if ship.x<=0:
            ship.x=0
    elif keyboard.right:
        ship.x+=5
        if ship.x<=W:
            ship.x=W

    #to fire bullets
    for bullet in bullets:
        if bullet.y<=0:
            bullets.remove(bullets)
        else:
            bullet.y-=10
    #check the position of the last enemy
    if len(enemies)>0 and (enemies[0]).x< 20 or enemies [-1].x> W-30:
        moveDown=True
        direction =direction*(-1)

    for enemy in enemies:
        enemy.x +=5*direction
    if moveDown == True:
        enemy.y+=10

    for bullet in bullets:
        if enemy.colliderect(bullet):
            score +=100
            bullets.remove(bullet)
            enemies.remove(enemy)

def draw():
    screen.clear()
    screen.fill((255,0,0))
    for bullet in bullets:
        bullet.draw()
    for enemy in enemies:
        enemy.draw()

        ship.draw()
        displayScore()



    


pgzrun.go()
