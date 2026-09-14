import pygame

from assets.script.object import Object

class Node(Object):
    def __init__(self,x,y,size,screen,image,text,color,font):
        super().__init__(x,y,size,size,screen,image,text,color,font)
        
        self.id = text
        self.edges = []

    def add_edge(self, edge):
        self.edges.append(edge)
    def return_edge(self):
        return self.edges