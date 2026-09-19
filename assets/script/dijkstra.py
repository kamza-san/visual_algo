import sys
import math
import heapq
import pygame

from assets.script.object import Object
from assets.script.button import Button
from assets.script.edge import Edge

def change_node_color(node_obj, new_bg_color):
    node_obj.image.fill(new_bg_color)
    txt_surf = node_obj.font.render(node_obj.text, True, node_obj.color)
    node_obj.image.blit(txt_surf, txt_surf.get_rect(center=(node_obj.rect.width // 2, node_obj.rect.height // 2)))

def get_edge(edges, u_idx, v_idx):
    u_text = str(u_idx + 1)
    v_text = str(v_idx + 1)
    for e in edges:
        if (e.start_node.text == u_text and e.end_node.text == v_text) or \
           (e.start_node.text == v_text and e.end_node.text == u_text):
            return e
    return None

def dijkstra(clock, screen, FPS, FONT):
    RED = (230, 0, 0)
    BLUE = (0, 100, 180)
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    LINE_COLOR = (0, 120, 200)
    VISITED_COLOR = (100, 100, 100) 

    sprites = pygame.sprite.Group()

    nodes = [
        Object(120, 360, 60, 60, screen, RED, "1", WHITE, FONT),
        Object(380, 420, 60, 60, screen, BLUE, "2", WHITE, FONT),
        Object(380, 200, 60, 60, screen, BLUE, "3", WHITE, FONT),
        Object(780, 220, 60, 60, screen, BLUE, "4", WHITE, FONT),
        Object(620,  70, 60, 60, screen, BLUE, "5", WHITE, FONT),
        Object(180,  90, 60, 60, screen, BLUE, "6", WHITE, FONT)
    ]
    
    edges = [
        Edge(nodes[0], nodes[1], 7, LINE_COLOR, BLACK, FONT),
        Edge(nodes[0], nodes[2], 9, LINE_COLOR, BLACK, FONT),
        Edge(nodes[0], nodes[5], 14, LINE_COLOR, BLACK, FONT),
        Edge(nodes[1], nodes[2], 10, LINE_COLOR, BLACK, FONT),
        Edge(nodes[1], nodes[3], 15, LINE_COLOR, BLACK, FONT),
        Edge(nodes[2], nodes[3], 11, LINE_COLOR, BLACK, FONT),
        Edge(nodes[2], nodes[5], 2, LINE_COLOR, BLACK, FONT),
        Edge(nodes[3], nodes[4], 6, LINE_COLOR, BLACK, FONT),
        Edge(nodes[4], nodes[5], 9, LINE_COLOR, BLACK, FONT)
    ]

    sprites.add(*edges)
    sprites.add(*nodes)

    graph = [
        {1: 7, 2: 9, 5: 14},         
        {0: 7, 2: 10, 3: 15},        
        {0: 9, 1: 10, 3: 11, 5: 2},  
        {1: 15, 2: 11, 4: 6},        
        {3: 6, 5: 9},                
        {0: 14, 2: 2, 4: 9}          
    ]

    # --- 우선순위 큐 & 상태 초기화 ---
    distances = [float('inf')] * 6
    distances[0] = 0
    previous = [None] * 6
    
    pq = []
    heapq.heappush(pq, (0, 0))
    
    # 색상을 결정할 동적 상태 변수들
    visited = set()
    evaluating_edges = set()

    state = "POP_QUEUE"
    next_state = ""
    wait_start = pygame.time.get_ticks()
    
    current_node = 0
    token_pos = list(nodes[0].rect.center)
    target_pos = list(nodes[0].rect.center)
    
    table_y = -350 

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        current_time = pygame.time.get_ticks()

        # --- 1. 상태 머신(로직) ---
        if state == "WAIT":
            if current_time - wait_start >= 1000: 
                state = next_state
                wait_start = current_time

        elif state == "POP_QUEUE":
            evaluating_edges.clear() # 큐에서 새로 뽑기 전에 탐색 중이던 빨간 간선 초기화
            popped = False
            while pq:
                curr_dist, u = heapq.heappop(pq)
                if curr_dist > distances[u]:
                    continue 
                    
                current_node = u
                popped = True
                visited.add(u) # 방문 확정
                
                p_node = previous[u]
                if p_node is not None:
                    token_pos = list(nodes[p_node].rect.center)
                else:
                    token_pos = list(nodes[u].rect.center)
                
                target_pos = list(nodes[u].rect.center)
                state = "WAIT"
                next_state = "MOVE_TOKEN"
                wait_start = current_time
                break
                
            if not popped:
                state = "DONE"

        elif state == "MOVE_TOKEN":
            dx = target_pos[0] - token_pos[0]
            dy = target_pos[1] - token_pos[1]
            dist = math.hypot(dx, dy)
            
            if dist > 5:
                token_pos[0] += (dx / dist) * 5
                token_pos[1] += (dy / dist) * 5
            else:
                token_pos = list(target_pos)
                change_node_color(nodes[current_node], VISITED_COLOR)
                
                # 목적지 도착 시, 다음 탐색할 이웃 간선들을 빨간색(Evaluating)으로 예약
                for neighbor, weight in graph[current_node].items():
                    if neighbor not in visited:
                        e = get_edge(edges, current_node, neighbor)
                        if e: evaluating_edges.add(e)

                state = "WAIT"
                next_state = "ANIM_TABLE_DOWN"
                wait_start = current_time

        elif state == "ANIM_TABLE_DOWN":
            if table_y < 120:
                table_y += 15 
            else:
                state = "WAIT"
                next_state = "UPDATE_DISTANCES"
                wait_start = current_time

        elif state == "UPDATE_DISTANCES":
            # 실제 우선순위 큐(PQ) 거리 갱신
            for neighbor, weight in graph[current_node].items():
                if neighbor not in visited:
                    new_dist = distances[current_node] + weight
                    if new_dist < distances[neighbor]:
                        distances[neighbor] = new_dist
                        previous[neighbor] = current_node
                        heapq.heappush(pq, (new_dist, neighbor))
            
            state = "WAIT"
            next_state = "ANIM_TABLE_UP"
            wait_start = current_time

        elif state == "ANIM_TABLE_UP":
            if table_y > -350:
                table_y -= 15 
            else:
                state = "WAIT"
                next_state = "POP_QUEUE"
                wait_start = current_time


        # --- 2. 매 프레임 간선 색상 실시간 연산 ---
        for e in edges:
            e.change_color(LINE_COLOR) # 1) 일단 전부 기본색(파랑)으로 칠함

        # 확정된 최단 경로 (방문 완료된 간선) -> 어두운 금색/주황색 계열로 표시
        for v in visited:
            if previous[v] is not None:
                e = get_edge(edges, previous[v], v)
                if e: e.change_color((200, 150, 0))

        # 2) 큐(PQ)에 들어가 있는 간선 -> 노란색으로 빛나게 칠하기
        pq_nodes = set(item[1] for item in pq)
        for v in pq_nodes:
            if v not in visited and previous[v] is not None:
                e = get_edge(edges, previous[v], v)
                if e: e.change_color((255, 255, 0))

        # 3) 현재 체크 중인 간선 -> 큐 색깔을 덮고 제일 눈에 띄게 빨간색으로 칠하기
        for e in evaluating_edges:
            e.change_color(RED)


        # --- 3. 화면 그리기 (순서가 매우 중요함) ---
        screen.fill((85, 255, 85)) # 전체 배경
        
        # 3-1. 노드와 간선 먼저 그리기
        sprites.update()
        sprites.draw(screen)

        # 3-2. 공(토큰) 그리기 (노드/간선 위, 지도 아래)
        if state != "DONE":
            pygame.draw.circle(screen, (255, 200, 0), (int(token_pos[0]), int(token_pos[1])), 20)
            pygame.draw.circle(screen, BLACK, (int(token_pos[0]), int(token_pos[1])), 20, 3)

        # 3-3. 회색 지도 상황판 그리기 (맨 나중에 그려서 공을 완벽히 덮음)
        if table_y > -350:
            map_rect = pygame.Rect(40, table_y, 880, 260)
            pygame.draw.rect(screen, (160, 160, 160), map_rect)    # 심플한 회색 판
            pygame.draw.rect(screen, (100, 100, 100), map_rect, 5) # 어두운 회색 테두리
            
            title_txt = FONT.render(f"Distance Map (PQ: {len(pq)})", True, BLACK)
            screen.blit(title_txt, (map_rect.centerx - title_txt.get_width() // 2, table_y + 20))
            
            start_x = 40 + (880 - (6 * 130 - 10)) // 2 
            start_y = table_y + 80
            for i in range(6):
                bx = start_x + (i * 130)
                pygame.draw.rect(screen, (200, 200, 200), (bx, start_y, 120, 140)) # 밝은 회색 박스
                pygame.draw.rect(screen, (100, 100, 100), (bx, start_y, 120, 140), 2)
                
                n_txt = FONT.render(f"Node {i+1}", True, BLACK)
                screen.blit(n_txt, (bx + 60 - n_txt.get_width() // 2, start_y + 20))
                
                dist_str = str(distances[i]) if distances[i] != float('inf') else ""
                d_txt = FONT.render(dist_str, True, BLACK)
                screen.blit(d_txt, (bx + 60 - d_txt.get_width() // 2, start_y + 70))

        pygame.display.update()
        clock.tick(FPS)