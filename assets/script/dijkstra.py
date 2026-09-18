import os
import sys
import pygame
import math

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

def change_node_color(node_obj, new_bg_color):
    node_obj.image.fill(new_bg_color)
    txt_surf = node_obj.font.render(node_obj.text, True, node_obj.color)
    node_obj.image.blit(txt_surf, txt_surf.get_rect(center=(node_obj.rect.width // 2, node_obj.rect.height // 2)))

def get_edge(edges, u, v):
    for e in edges:
        if (e.start_node.text == u and e.end_node.text == v) or \
           (e.start_node.text == v and e.end_node.text == u):
            return e
    return None

def dijkstra(clock, screen, FPS, FONT):
    RED = (230, 0, 0)
    BLUE = (0, 100, 180)
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    LINE_COLOR = (0, 120, 200)
    VISITED_COLOR = (100, 100, 100) # 방문한 노드 색상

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

    # 알고리즘 데이터 초기화
    distances = {n: float('inf') for n in nodes}
    distances['A'] = 0
    previous = {n: None for n in nodes}
    visited = set()
    current_node = 'A'
    confirmed_edges = set()

    state = "WAIT"
    next_state = "UPDATE_TABLE"
    wait_start = pygame.time.get_ticks()
    
    token_pos = list(nodes['A'].rect.center)
    target_pos = [0, 0]
    next_node = None
    table_y = -200 
    
    # 상황을 설명해줄 텍스트
    status_text = "다익스트라 알고리즘을 시작합니다. 시작점: A"

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        current_time = pygame.time.get_ticks()

        # 1. 상태 머신 (알고리즘 진행 흐름)
        if state == "WAIT":
            if current_time - wait_start >= 1500: # 1.5초 대기
                state = next_state
                wait_start = current_time

        elif state == "UPDATE_TABLE":
            status_text = f"현재 노드({current_node})에서 갈 수 있는 미방문 이웃들의 거리를 계산합니다."
            for neighbor, weight in graph[current_node].items():
                if neighbor not in visited:
                    new_dist = distances[current_node] + weight
                    if new_dist < distances[neighbor]:
                        distances[neighbor] = new_dist
                        previous[neighbor] = current_node
            state = "TABLE_ANIM"
            
        elif state == "TABLE_ANIM":
            if table_y < 20: table_y += 10 
            else:
                state = "WAIT"
                next_state = "HIGHLIGHT_RED"
                wait_start = current_time

        elif state == "HIGHLIGHT_RED":
            status_text = f"방문하지 않은 이웃으로 가는 길(빨간선)을 확인합니다."
            for neighbor in graph[current_node]:
                if neighbor not in visited:
                    e = get_edge(edges, current_node, neighbor)
                    if e and e not in confirmed_edges: e.change_color(RED)
            state = "WAIT"
            next_state = "HIGHLIGHT_YELLOW"
            wait_start = current_time

        elif state == "HIGHLIGHT_YELLOW":
            visited.add(current_node)
            change_node_color(nodes[current_node], VISITED_COLOR) # 현재 노드 방문 완료 (회색)
            
            # 다음 목표 찾기 (가장 짧은 거리)
            min_dist = float('inf')
            next_node = None
            for n in nodes:
                if n not in visited and distances[n] < min_dist:
                    min_dist = distances[n]
                    next_node = n
            
            if next_node:
                status_text = f"전체 미방문 노드 중 가장 가까운 '{next_node}'(으)로 경로(노란선)를 확정합니다."
                p_node = previous[next_node]
                e = get_edge(edges, p_node, next_node)
                if e: 
                    confirmed_edges.add(e)
                    e.change_color((255, 200, 0))
                
                token_pos = list(nodes[p_node].rect.center)
                target_pos = list(nodes[next_node].rect.center)
                
                state = "WAIT"
                next_state = "MOVE_TOKEN"
            else:
                status_text = "모든 노드 탐색 완료! 최단 경로가 완성되었습니다."
                state = "DONE"
            wait_start = current_time

        elif state == "MOVE_TOKEN":
            dx = target_pos[0] - token_pos[0]
            dy = target_pos[1] - token_pos[1]
            dist = math.hypot(dx, dy)
            
            if dist > 5:
                token_pos[0] += (dx / dist) * 5
                token_pos[1] += (dy / dist) * 5
            else:
                token_pos = list(target_pos)
                current_node = next_node
                table_y = -200
                
                # 확인용 빨간선들 원래대로 복구
                for e in edges:
                    if e not in confirmed_edges: e.change_color(LINE_COLOR) 
                
                state = "WAIT"
                next_state = "UPDATE_TABLE"
                wait_start = current_time

        # 2. 화면 그리기
        screen.fill((85, 255, 85))
        sprites.update()
        sprites.draw(screen)

        # 상태 설명 자막 (화면 하단)
        txt_surface = FONT.render(status_text, True, BLACK)
        txt_bg = pygame.Rect(0, 500, 960, 40)
        pygame.draw.rect(screen, WHITE, txt_bg)
        screen.blit(txt_surface, (480 - txt_surface.get_width()//2, 510))

        # 거리 상황판 (화면 상단)
        if table_y > -200:
            map_rect = pygame.Rect(80, table_y, 800, 150)
            pygame.draw.rect(screen, (30, 40, 60), map_rect)
            pygame.draw.rect(screen, (218, 165, 32), map_rect, 5) 
            
            title_txt = FONT.render("최단 거리 상황판", True, (255, 215, 0))
            screen.blit(title_txt, (map_rect.centerx - title_txt.get_width() // 2, table_y + 15))
            
            start_x, start_y = 100, table_y + 60
            for i, n in enumerate(['A', 'B', 'C', 'D', 'E', 'F']):
                bx = start_x + (i * 120)
                pygame.draw.rect(screen, (50, 60, 80), (bx, start_y, 110, 70))
                pygame.draw.rect(screen, (100, 110, 130), (bx, start_y, 110, 70), 2)
                
                n_txt = FONT.render(n, True, (200, 200, 200))
                screen.blit(n_txt, (bx + 55 - n_txt.get_width() // 2, start_y + 10))
                
                dist_str = str(distances[n]) if distances[n] != float('inf') else ""
                d_txt = FONT.render(dist_str, True, WHITE)
                screen.blit(d_txt, (bx + 55 - d_txt.get_width() // 2, start_y + 40))

        # 토큰(말) 그리기
        if state != "DONE":
            pygame.draw.circle(screen, (255, 200, 0), (int(token_pos[0]), int(token_pos[1])), 20)
            pygame.draw.circle(screen, BLACK, (int(token_pos[0]), int(token_pos[1])), 20, 3)

        pygame.display.update()
        clock.tick(FPS)