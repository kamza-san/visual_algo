import pygame

from assets.script.object import Object

class Toggle(Object):
    def __init__(self, x, y, si_x, si_y, screen, image, image2, text, color, font):
        super().__init__(x, y, si_x, si_y, screen, image, text, color, font)
        
        self.image1 = self.image

        self.text = text
        self.font = font
        self.color = color
        
        if isinstance(image2, pygame.Surface):
            self.image2 = pygame.transform.scale(image2, (si_x, si_y))
        else:
            surface = pygame.Surface((si_x, si_y))
            surface.fill((image2[0], image2[1], image2[2]))
            self.image2 = surface

        self.ori_image2 = self.image2.copy()

        text_surface = font.render(text, True, color)
        self.image2.blit(text_surface, text_surface.get_rect(center=(si_x // 2, si_y // 2)))
        self.is_on = False

        self.is_pressing = pygame.mouse.get_pressed()[0]

    def update(self):
        mouse_pos = pygame.mouse.get_pos()
        mouse_buttons = pygame.mouse.get_pressed()
        
        if self.rect.collidepoint(mouse_pos):
            if mouse_buttons[0]: 
                if not self.is_pressing:
                    self.is_on = not self.is_on

                    self.image = self.image2
                    
                    self.is_pressing = True
            else:
                self.is_pressing = False
                self.image = self.image2
        else:
            if not mouse_buttons[0]:
                self.is_pressing = False
            if self.is_on:
                self.image = self.image2
            else:
                self.image = self.image1
    def on(self):
        return self.is_on
    def now_text(self):
        return self.text
    def ch_text(self,ch_text):
        self.text = ch_text
        text_surface = self.font.render(self.text, True, self.color)

        self.image1 = self.ori_image.copy()
        self.image1.blit(text_surface, text_surface.get_rect(center=(self.rect.width // 2, self.rect.height // 2)))
        self.image2 = self.ori_image2.copy()
        self.image2.blit(text_surface, text_surface.get_rect(center=(self.rect.width // 2, self.rect.height // 2)))
