import os
import sys
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "1"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)
os.chdir(BASE_DIR)
import pygame

#다익스트라 알고리즘을 정확하게 알아하지요.

from assets.script.title import title
from assets.script.lesson import lesson
from assets.script.dijkstra import dijkstra


pygame.init()
pygame.display.set_caption('dijkstra')

FPS = 60
MAX_WIDTH = 960
MAX_HEIGHT = 540
FONT = pygame.font.Font("assets/font/font.ttf", int(25))
FONT2 = pygame.font.Font("assets/font/font.ttf", int(50))
 
clock = pygame.time.Clock()
screen = pygame.display.set_mode((MAX_WIDTH,MAX_HEIGHT))

respond = "title"

screen.fill((85,225,85))

while True:
    if respond == "title":
        respond = title(clock,screen,FPS,FONT,FONT2)
    if respond == "lesson":
        respond = lesson(clock,screen,FPS,FONT)
    if respond == "dijkstra":
        respond = dijkstra(clock,screen,FPS,FONT)