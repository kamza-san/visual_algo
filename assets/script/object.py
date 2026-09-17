import pygame

class Object(pygame.sprite.Sprite):
    def __init__(self,x,y,si_x,si_y,screen,image,text,color,font):

        super().__init__()

        self.screen = screen

        self.text = text
        self.font = font
        self.color = color

        if isinstance(image, pygame.Surface):
            self.image = pygame.transform.scale(image,(si_x,si_y))
        else:
            surface = pygame.Surface((si_x, si_y))
            surface.fill((image[0],image[1],image[2]))
            self.image = surface

        self.ori_image = self.image.copy()

        self.rect = self.image.get_rect()

        self.rect.x = x
        self.rect.y = y

        text_surface = font.render(text, True, color)
        self.image.blit(text_surface, text_surface.get_rect(center=(si_x // 2, si_y // 2)))
    def draw(self,screen):
        screen.blit(self.image, self.rect)
    def ch_text(self,ch_text):
        self.text = ch_text
        text_surface = self.font.render(self.text, True, self.color)

        self.image = self.ori_image.copy()
        self.image.blit(text_surface, text_surface.get_rect(center=(self.rect.width // 2, self.rect.height // 2)))
    def ch_image(self,ch_image):
        if isinstance(ch_image, pygame.Surface):
            self.image = pygame.transform.scale(ch_image,(self.rect.width,self.rect.height))
        else:
            surface = pygame.Surface((self.rect.width, self.rect.height))
            surface.fill((ch_image[0],ch_image[1],ch_image[2]))
            self.image = surface
        text_surface = self.font.render(self.text, True, self.color)
        self.image.blit(text_surface, text_surface.get_rect(center=(self.rect.width // 2, self.rect.height // 2)))