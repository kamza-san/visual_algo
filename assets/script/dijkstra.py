import os
import sys
import pygame

from assets.script.object import Object
from assets.script.button import Button

def dijkstra(clock,screen,FPS,FONT):

    sprites = pygame.sprite.Group()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        screen.fill((85,255,85))
        sprites.update()

        sprites.draw(screen)
        pygame.display.update()
        clock.tick(FPS)