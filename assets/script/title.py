import os
import sys
import pygame

from assets.script.object import Object
from assets.script.button import Button

def title(clock,screen,FPS,FONT,FONT2):

    sprites = pygame.sprite.Group()
    solving = Button(330,150,300,75,screen,(200,200,200),(175,175,175),"시각화 정보 시청",(0,0,0),FONT)
    sprites.add(solving)
    lesson = Button(330,275,300,75,screen,(200,200,200),(175,175,175),"다익스트라 알고리즘이란?",(0,0,0),FONT)
    sprites.add(lesson)
    back = Button(330,400,300,75,screen,(200,200,200),(175,175,175),"나가기",(0,0,0),FONT)
    sprites.add(back)
    name = Object(0,0,300,100,screen,(85,225,85),"정글탐험",(0,0,0),FONT2)
    sprites.add(name)
    name = Object(475,130,600,425,screen,pygame.image.load("assets/image/ricemonkeys.png"),"",(0,0,0),FONT2)
    sprites.add(name)

    pygame.mixer.music.stop()
    pygame.mixer.music.load("assets/sound/title.mp3")
    pygame.mixer.music.play(-1)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        screen.fill((85,255,85))
        sprites.update()

        if solving.click():
            return "dijkstra"
        if lesson.click():
            return "lesson"
        if back.click():
            pygame.quit()
            sys.exit()            

        sprites.draw(screen)
        pygame.display.update()
        clock.tick(FPS)