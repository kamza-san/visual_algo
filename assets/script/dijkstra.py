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
    if u_idx is None or v_idx is None:
        return None
    u_text = str(u_idx + 1)
    v_text = str(v_idx + 1)
    for e in edges:
        if (e.start_node.text == u_text and e.end_node.text == v_text) or \
           (e.start_node.text == v_text and e.end_node.text == u_text):
            return e
    return None

# 결과창에서 경로를 문자열로 만들어주는 도우미 함수
def get_path_string(target, previous):
    path = []
    curr = target
    while curr is not None:
        path.append(str(curr + 1)) # 인덱스 0이 노드 1이므로 +1 해줍니다.
        curr = previous[curr]
    path.reverse()
    return " -> ".join(path)

def dijkstra(clock, screen, FPS, FONT):
    RED = (230, 0, 0)
    BLUE = (0, 100, 180)
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    LINE_COLOR = (0, 120, 200)
    VISITED_COLOR = (100, 100, 100) 
    GLOW_COLOR = (255, 230, 0)         
    CONFIRMED_COLOR = (130, 130, 130)  
    HIGHLIGHT_COLOR = (0, 255, 255)    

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

    distances = [float('inf')] * 6
    distances[0] = 0
    previous = [None] * 6
    pq = []
    
    visited = set([0]) 
    current_node = 0

    confirmed_edges = set()
    
    highlighted_node = None
    highlighted_edge = None
    min_dist_to_show = 0
    current_highlight_color = HIGHLIGHT_COLOR 

    token_pos = list(nodes[0].rect.center)
    
    state = "WAIT"
    next_state = "UPDATE_DISTANCES"
    wait_start = pygame.time.get_ticks()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        current_time = pygame.time.get_ticks()

        # --- 상태 머신 로직 ---
        if state == "WAIT":
            if current_time - wait_start >= 1500:
                state = next_state
                wait_start = current_time

        elif state == "UPDATE_DISTANCES":
            for neighbor, weight in graph[current_node].items():
                if neighbor not in visited:
                    new_dist = distances[current_node] + weight
                    if new_dist < distances[neighbor]:
                        distances[neighbor] = new_dist
                        previous[neighbor] = current_node
                        heapq.heappush(pq, (new_dist, neighbor))
            
            state = "WAIT"
            next_state = "PHASE2_FIND_MIN"
            wait_start = current_time

        elif state == "PHASE2_FIND_MIN":
            popped = False
            while pq:
                curr_dist, u = heapq.heappop(pq)
                if u in visited or curr_dist > distances[u]:
                    continue 
                
                current_node = u
                highlighted_node = current_node
                highlighted_edge = get_edge(edges, previous[current_node], current_node)
                min_dist_to_show = curr_dist
                popped = True
                break
                
            if popped:
                current_highlight_color = HIGHLIGHT_COLOR 
                state = "WAIT"
                next_state = "PHASE2_CHANGE_YELLOW"
                wait_start = current_time
            else:
                # 큐가 비었거나 탐색할 노드가 없으면 시뮬레이션 종료
                state = "DONE"

        elif state == "PHASE2_CHANGE_YELLOW":
            current_highlight_color = GLOW_COLOR 
            state = "WAIT"
            next_state = "PHASE2_TELEPORT"
            wait_start = current_time

        elif state == "PHASE2_TELEPORT":
            token_pos = list(nodes[current_node].rect.center)
            visited.add(current_node)
            
            if current_node == 0:
                change_node_color(nodes[current_node], RED)
            else:
                change_node_color(nodes[current_node], VISITED_COLOR)
            
            if highlighted_edge:
                confirmed_edges.add(highlighted_edge)
            
            highlighted_node = None
            highlighted_edge = None
            
            state = "WAIT"
            next_state = "UPDATE_DISTANCES"
            wait_start = current_time


        # --- 화면 그리기 ---
        screen_w, screen_h = screen.get_size()
        
        # 탐색 완료 시: 결과창 화면
        if state == "DONE":
            screen.fill((40, 45, 60)) # 결과창 전용 배경색 (어두운 톤)
            
            title_txt = FONT.render("Dijkstra Algorithm Complete!", True, (255, 230, 0))
            screen.blit(title_txt, (screen_w // 2 - title_txt.get_width() // 2, 80))
            
            start_y = 180
            for i in range(1, 6): # 1번(시작점) 제외하고 2~6번 노드 결과 출력
                if distances[i] == float('inf'):
                    res_str = f"Node 1 -> Node {i+1}  |  Unreachable"
                else:
                    path_str = get_path_string(i, previous)
                    res_str = f"Node 1 -> Node {i+1}  |  Dist: {distances[i]}  |  Path: {path_str}"
                
                res_surf = FONT.render(res_str, True, WHITE)
                screen.blit(res_surf, (screen_w // 2 - res_surf.get_width() // 2, start_y + (i - 1) * 70))
        
        # 탐색 진행 중 시: 시뮬레이션 화면
        else:
            screen.fill((85, 255, 85)) 
            
            # 간선 색상 적용
            for e in edges:
                color = LINE_COLOR
                if e in confirmed_edges:
                    color = CONFIRMED_COLOR
                    
                is_candidate = False
                if highlighted_node is not None:
                    for i in range(6):
                        if i not in visited and distances[i] != float('inf'):
                            if get_edge(edges, previous[i], i) == e:
                                is_candidate = True
                                break
                                
                if is_candidate:
                    if current_highlight_color == GLOW_COLOR and e == highlighted_edge:
                        color = GLOW_COLOR
                    else:
                        color = HIGHLIGHT_COLOR

                e.line_color = color

            sprites.update()
            sprites.draw(screen) 

            # 후보 노드 테두리
            if highlighted_node is not None:
                if current_highlight_color == HIGHLIGHT_COLOR:
                    for i in range(6):
                        if i not in visited and distances[i] != float('inf'):
                            target_rect = nodes[i].rect
                            pygame.draw.rect(screen, HIGHLIGHT_COLOR, target_rect.inflate(12, 12), 4)
                            info_txt = FONT.render(str(distances[i]), True, BLACK, HIGHLIGHT_COLOR)
                            screen.blit(info_txt, (target_rect.centerx - info_txt.get_width() // 2, target_rect.top - 30))
                else:
                    target_rect = nodes[highlighted_node].rect
                    pygame.draw.rect(screen, GLOW_COLOR, target_rect.inflate(16, 16), 5)
                    info_txt = FONT.render(str(min_dist_to_show), True, BLACK, GLOW_COLOR)
                    screen.blit(info_txt, (target_rect.centerx - info_txt.get_width() // 2, target_rect.top - 30))

            pygame.draw.circle(screen, GLOW_COLOR, (int(token_pos[0]), int(token_pos[1])), 20)
            pygame.draw.circle(screen, BLACK, (int(token_pos[0]), int(token_pos[1])), 20, 3)

            # 지도 박스 (오른쪽 아래 고정, 1번 노드 제외하여 5칸만 그림)
            map_w = 370 # 5칸 * 70 + 여백
            map_h = 90
            map_x = screen_w - map_w - 20
            map_y = screen_h - map_h - 20
            
            map_rect = pygame.Rect(map_x, map_y, map_w, map_h)
            pygame.draw.rect(screen, (220, 220, 220), map_rect) 
            
            start_x = map_x + 15
            start_y = map_y + 10
            
            # i를 1부터 5까지 반복 (노드 2 ~ 6)
            for idx, i in enumerate(range(1, 6)):
                bx = start_x + (idx * 70)
                pygame.draw.rect(screen, (180, 180, 180), (bx, start_y, 60, 70))
                
                n_txt = FONT.render(f"{i+1}", True, BLACK)
                screen.blit(n_txt, (bx + 30 - n_txt.get_width() // 2, start_y + 10))
                
                dist_str = str(distances[i]) if distances[i] != float('inf') else "inf"
                d_txt = FONT.render(dist_str, True, BLACK)
                screen.blit(d_txt, (bx + 30 - d_txt.get_width() // 2, start_y + 40))

        pygame.display.update()
        clock.tick(FPS)