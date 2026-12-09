import math
import random
import pygame
from pygame import mixer

pygame.init()
screen=pygame.display.set_mode((800,500))
background=pygame.image.load('background.png')
mixer.music.load('background.wav')
mixer.music.play(-1)
pygame.display.set_caption('space invader')
icon=pygame.image.load('ufo.png')
pygame.display.set_icon(icon)

playerimg=pygame.image.load('player.png')
playerx=370
playery=380
playerx_change=0
enemyimg=[]
enemyx=[]
enemyy=[]
enemyx_change=[]
enemyy_change=[]
num_of_enemies=6
for i in range(num_of_enemies):
    enemyimg.append(pygame.image.load('enemy.png'))
    enemyx.append(random.randint(0,736))
    enemyy.append(random.randint(50,150))
    enemyx_change.append(4)
    enemyy_change.append(40)

bulletimg=pygame.image.load('bullet.png')
bulletx=0
bullety=300
bulletx_change=0
bullety_change=10
bullet_state="ready"

score_value=0
font=pygame.font.Font('freesansbold.ttf',32)
textx=10
texty=10

over_font=pygame.font.Font('freesansbold.ttf',64)
def show_score(x, y):
    score=font.render("score:"+ str(score_value),True,(255,255,255))
    screen.blit(score, (x, y))
def game_over_text():
    over_text=over_font.render('GAME OVER',True,(255,255,255))
    screen.blit(over_text, (200,250))
def player(x,y):
    screen.blit(playerimg,(x,y))
def enemy(x,y,i):
    screen.blit(enemyimg[i],(x,y))
def fire_bullet(x,y):
    global bullet_state
    bullet_state='fire'
    screen.blit(bulletimg,(x+16,y+10))
def isCollision(enemyx,enemyy,bulletx,bullety):
    distance=math.sqrt(math.pow(enemyx-bulletx,2)+(math.pow(enemyy-bullety,2)))
    if distance<27:
        return True
    else:
        return False

running= True
while running:
    screen.fill((0,0,0))
    screen.blit(background, (0, 0))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_LEFT:
                playerx_change=-5
            if event.key==pygame.K_RIGHT:
                playerx_change=5
            if event.key==pygame.K_SPACE:
                if bullet_state=='ready':
                    bulletsound=mixer.Sound("laser.wav")
                    bulletsound.play()
                    bulletx=playerx
                    fire_bullet(bulletx,bullety)
            if event.type==pygame.KEYUP:
                if event.type==pygame.K_LEFT or event.key==pygame.K_RIGHT:
                    playerx_change=0
        playerx+=playerx_change
        if playerx <=0:
            playerx=0
        elif playerx >=736:
            playerx=736
        for i in range(num_of_enemies):
            if enemyy[i]>340:
                for j in range(num_of_enemies):
                    enemyy[j]=2000
                game_over_text()
                break
            enemyx[i]+=enemyx_change[i]
            if enemyx[i]<=0:
                enemyx_change[i]=4
                enemyy[i]+=enemyy_change[i]
            elif enemyx[i]>=736:
                enemyx_change[i]=-4
                enemyy[i]+=enemyy_change[i]

            collision=isCollision(enemyx[i],enemyy[i],bulletx,bullety)
            if collision:
                explosionsound=mixer.Sound("explosion.wav")
                explosionsound.play()
                bullety=380
                bullet_state='ready'
                score_value+=1
                enemyx[i]=random.randint(0,736)
                enemyy[i]=random.randint(50,150)
            enemy(enemyx[i], enemyy[i], i)
        if bullety<=0:
            bullety=380
            bullet_state='ready'
        if bullet_state=='fire':
            fire_bullet(bulletx,bullety)
            bullety-=bullety_change

        player(playerx, playery)
        show_score(textx, texty)
        pygame.display.update()