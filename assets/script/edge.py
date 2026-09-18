import pygame

class Edge(pygame.sprite.Sprite):
    def __init__(self, start_node, end_node, weight, line_color, text_color, font, *groups):
        super().__init__(*groups) 
        
        self.start_node = start_node
        self.end_node = end_node
        self.weight = weight
        self.line_color = line_color
        self.text_color = text_color
        self.font = font
        self.padding = 40

        self._render_image()

    def _render_image(self):
        x1, y1 = self.start_node.rect.center
        x2, y2 = self.end_node.rect.center
        
        min_x, max_x = min(x1, x2), max(x1, x2)
        min_y, max_y = min(y1, y2), max(y1, y2)
        
        width = max_x - min_x + (self.padding * 2)
        height = max_y - min_y + (self.padding * 2)
        
        self.image = pygame.Surface((width, height), pygame.SRCALPHA)
        
        local_x1 = x1 - min_x + self.padding
        local_y1 = y1 - min_y + self.padding
        local_x2 = x2 - min_x + self.padding
        local_y2 = y2 - min_y + self.padding

        pygame.draw.line(self.image, self.line_color, (local_x1, local_y1), (local_x2, local_y2), 3)
        
        mid_x = (local_x1 + local_x2) // 2
        mid_y = (local_y1 + local_y2) // 2
        
        text_surface = self.font.render(str(self.weight), True, self.text_color)
        text_rect = text_surface.get_rect(center=(mid_x, mid_y))
        
        pygame.draw.rect(self.image, (255, 255, 255), text_rect)
        self.image.blit(text_surface, text_rect)
        
        self.rect = self.image.get_rect(topleft=(min_x - self.padding, min_y - self.padding))

    def change_color(self, new_color):
        self.line_color = new_color
        self._render_image()