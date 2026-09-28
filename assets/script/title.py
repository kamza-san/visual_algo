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
    name = Object(0,0,450,100,screen,(85,225,85),"다익스트라에 대해서...",(0,0,0),FONT2)
    sprites.add(name)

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