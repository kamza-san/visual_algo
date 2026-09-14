import os
import sys
import pygame

from assets.script.object import Object
from assets.script.button import Button

def lesson(clock,screen,FPS,FONT):

    sprites = pygame.sprite.Group()
    back_ground = Object(0,0,960,540,screen,pygame.image.load("assets/image/lesson.png"),"",(200,200,200),FONT)
    sprites.add(back_ground)
    back = Button(750,400,150,60,screen,(200,200,200),(175,175,175),"뒤로 가기",(0,0,0),FONT)
    sprites.add(back)

    while True:  
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        sprites.update()

        if back.click():
            return "title"

        sprites.draw(screen)
        pygame.display.update()
        clock.tick(FPS)