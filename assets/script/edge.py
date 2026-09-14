import pygame

from assets.script.object import Object

class Edge(Object):
    def __init__(self, start_node, end_node, weight, screen, bg_color, text_color, font):
        self.start_node = start_node
        self.end_node = end_node
        self.weight = weight
        self.line_color = bg_color

        self.start_pos = start_node.rect.center
        self.end_pos = end_node.rect.center

        # 2. 텍스트 박스(가중치)가 위치할 중앙 좌표 계산
        mid_x = (self.start_pos[0] + self.end_pos[0]) // 2
        mid_y = (self.start_pos[1] + self.end_pos[1]) // 2

        # 가중치를 표시할 박스의 크기 (적당한 크기로 지정)
        box_width, box_height = 40, 30

        # Object 클래스의 x, y는 좌측 상단 기준이므로 중앙에서 크기의 절반을 빼줌
        x = mid_x - (box_width // 2)
        y = mid_y - (box_height // 2)

        # 3. 부모 클래스(Object) 초기화 (가중치 숫자를 텍스트로 전달)
        super().__init__(x, y, box_width, box_height, screen, bg_color, str(weight), text_color, font)

    def draw(self, screen):
        pygame.draw.line(screen, self.line_color, self.start_node.rect.center, self.end_node.rect.center, 3)
        super().draw(screen)

    def update_position(self):
        self.start_pos = self.start_node.rect.center
        self.end_pos = self.end_node.rect.center
        
        mid_x = (self.start_pos[0] + self.end_pos[0]) // 2
        mid_y = (self.start_pos[1] + self.end_pos[1]) // 2
        
        self.rect.x = mid_x - (self.rect.width // 2)
        self.rect.y = mid_y - (self.rect.height // 2)