import pygame

from assets.script.object import Object

class Edge(Object):
    def __init__(self,x,y,si_x,si_y,screen,image,text,color,font):
        super().__init__(x,y,si_x,si_y,screen,image,text,color,font)

    def draw(self, screen):
        super().draw(screen)

    def id(self):
        return self.text