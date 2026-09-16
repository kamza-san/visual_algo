import pygame

class Edge:
    # 상속을 받지 않으므로 Object에 필요한 자잘한 요소(screen 등)를 뺄 수 있습니다.
    def __init__(self, start_node, end_node, weight, line_color, text_color, font):
        self.start_node = start_node
        self.end_node = end_node
        self.weight = weight
        self.line_color = line_color
        self.text_color = text_color
        self.font = font

    def draw(self, screen):
        # 1. 두 노드의 중심 좌표 가져오기
        start_pos = self.start_node.rect.center
        end_pos = self.end_node.rect.center

        # 2. 선 그리기
        pygame.draw.line(screen, self.line_color, start_pos, end_pos, 3)

        # 3. 선의 중앙 위치 계산
        mid_x = (start_pos[0] + end_pos[0]) // 2
        mid_y = (start_pos[1] + end_pos[1]) // 2

        # 4. 가중치 텍스트만 선 위에 바로 그리기 (Object 없이 직접 렌더링)
        text_surface = self.font.render(str(self.weight), True, self.text_color)
        text_rect = text_surface.get_rect(center=(mid_x, mid_y))
        
        # (선택) 텍스트가 선에 가려 안 보일까 봐 배경에 작은 흰색 사각형을 깔아줍니다
        pygame.draw.rect(screen, (255, 255, 255), text_rect)
        
        screen.blit(text_surface, text_rect)