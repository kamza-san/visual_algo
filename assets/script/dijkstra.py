import os
import sys
import pygame

from assets.script.object import Object
from assets.script.button import Button
from assets.script.edge import Edge

def dijkstra(clock,screen,FPS,FONT):

    RED = (230, 0, 0)
    BLUE = (0, 100, 180)
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    LINE_COLOR = (0, 120, 200)

    sprites = pygame.sprite.Group()

    nodes = {
        'A': Object(120, 360, 60, 60, screen, RED, "A", WHITE, FONT),
        'B': Object(380, 420, 60, 60, screen, BLUE, "B", WHITE, FONT),
        'C': Object(380, 200, 60, 60, screen, BLUE, "C", WHITE, FONT),
        'D': Object(780, 220, 60, 60, screen, BLUE, "D", WHITE, FONT),
        'E': Object(620,  70, 60, 60, screen, BLUE, "E", WHITE, FONT),
        'F': Object(180,  90, 60, 60, screen, BLUE, "F", WHITE, FONT)
    }

    edges = [
        Edge(nodes['A'], nodes['B'], 7, LINE_COLOR, BLACK, FONT),
        Edge(nodes['A'], nodes['C'], 9, LINE_COLOR, BLACK, FONT),
        Edge(nodes['A'], nodes['F'], 14, LINE_COLOR, BLACK, FONT),
        Edge(nodes['B'], nodes['C'], 10, LINE_COLOR, BLACK, FONT),
        Edge(nodes['B'], nodes['D'], 15, LINE_COLOR, BLACK, FONT),
        Edge(nodes['C'], nodes['D'], 11, LINE_COLOR, BLACK, FONT),
        Edge(nodes['C'], nodes['F'], 2, LINE_COLOR, BLACK, FONT),
        Edge(nodes['D'], nodes['E'], 6, LINE_COLOR, BLACK, FONT),
        Edge(nodes['E'], nodes['F'], 9, LINE_COLOR, BLACK, FONT)
    ]

    sprites.add(*edges)
    sprites.add(*nodes.values())

    graph = {
        'A': {'B': 7, 'C': 9, 'F': 14},
        'B': {'A': 7, 'C': 10, 'D': 15},
        'C': {'A': 9, 'B': 10, 'D': 11, 'F': 2},
        'D': {'B': 15, 'C': 11, 'E': 6},
        'E': {'D': 6, 'F': 9},
        'F': {'A': 14, 'C': 2, 'E': 9}
    }
    phase = 0
    current = 'A'
    visited = {'A':False, 'B':False, 'C':False, 'D':False, 'E':False, 'F':False}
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