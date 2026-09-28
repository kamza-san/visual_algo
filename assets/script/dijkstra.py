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

def get_edge(edges, u, v):
    if u is None or v is None:
        return None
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
    VISITED_COLOR = (100, 100, 100) 
    GLOW_COLOR = (255, 230, 0)         
    CONFIRMED_COLOR = (130, 130, 130)  
    HIGHLIGHT_COLOR = (0, 255, 255)    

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

    distances = {node: float('inf') for node in nodes}
    distances['A'] = 0
    previous = {node: None for node in nodes}
    
    pq = [(0, 'A')]
    visited = set(['A']) 
    current_node = 'A'

    confirmed_edges = set()
    highlighted_node = None
    highlighted_edge = None
    min_dist_to_show = 0
    current_highlight_color = HIGHLIGHT_COLOR 

    token_pos = list(nodes['A'].rect.center)
    
    state = "WAIT"
    next_state = "UPDATE_DISTANCES"
    wait_start = pygame.time.get_ticks()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        current_time = pygame.time.get_ticks()

        if state == "DONE":
            return result(clock, screen, FPS, FONT, distances, previous)

        elif state == "WAIT":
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
                state = "DONE"

        elif state == "PHASE2_CHANGE_YELLOW":
            current_highlight_color = GLOW_COLOR 
            state = "WAIT"
            next_state = "PHASE2_TELEPORT"
            wait_start = current_time

        elif state == "PHASE2_TELEPORT":
            token_pos = list(nodes[current_node].rect.center)
            visited.add(current_node)
            
            if current_node == 'A':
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

        screen.fill((85, 255, 85)) 
        
        for e in edges:
            color = LINE_COLOR
            if e in confirmed_edges:
                color = CONFIRMED_COLOR
                
            is_candidate = False
            if highlighted_node is not None:
                for n_key in nodes:
                    if n_key not in visited and distances[n_key] != float('inf'):
                        if get_edge(edges, previous[n_key], n_key) == e:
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

        if highlighted_node is not None:
            if current_highlight_color == HIGHLIGHT_COLOR:
                for n_key in nodes:
                    if n_key not in visited and distances[n_key] != float('inf'):
                        target_rect = nodes[n_key].rect
                        pygame.draw.rect(screen, HIGHLIGHT_COLOR, target_rect.inflate(12, 12), 4)
                        info_txt = FONT.render(str(distances[n_key]), True, BLACK, HIGHLIGHT_COLOR)
                        screen.blit(info_txt, (target_rect.centerx - info_txt.get_width() // 2, target_rect.top - 30))
            else:
                target_rect = nodes[highlighted_node].rect
                pygame.draw.rect(screen, GLOW_COLOR, target_rect.inflate(16, 16), 5)
                info_txt = FONT.render(str(min_dist_to_show), True, BLACK, GLOW_COLOR)
                screen.blit(info_txt, (target_rect.centerx - info_txt.get_width() // 2, target_rect.top - 30))

        pygame.draw.circle(screen, GLOW_COLOR, (int(token_pos[0]), int(token_pos[1])), 20)
        pygame.draw.circle(screen, BLACK, (int(token_pos[0]), int(token_pos[1])), 20, 3)

        screen_w, screen_h = screen.get_size()
        map_w = 370 
        map_h = 90
        map_x = screen_w - map_w - 20
        map_y = screen_h - map_h - 20
        
        map_rect = pygame.Rect(map_x, map_y, map_w, map_h)
        pygame.draw.rect(screen, (220, 220, 220), map_rect) 
        
        start_x = map_x + 15
        start_y = map_y + 10
        
        display_nodes = ['B', 'C', 'D', 'E', 'F']
        for idx, n_key in enumerate(display_nodes):
            bx = start_x + (idx * 70)
            pygame.draw.rect(screen, (180, 180, 180), (bx, start_y, 60, 70))
            
            n_txt = FONT.render(n_key, True, BLACK)
            screen.blit(n_txt, (bx + 30 - n_txt.get_width() // 2, start_y + 10))
            
            dist_str = str(distances[n_key]) if distances[n_key] != float('inf') else "inf"
            d_txt = FONT.render(dist_str, True, BLACK)
            screen.blit(d_txt, (bx + 30 - d_txt.get_width() // 2, start_y + 40))

        pygame.display.update()
        clock.tick(FPS)
# --- 결과 화면 함수 ---
def result(clock, screen, FPS, FONT, distances, previous):
    RED = (230, 0, 0)
    BLUE = (0, 100, 180)
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    LINE_COLOR = (0, 120, 200)
    VISITED_COLOR = (100, 100, 100)
    GLOW_COLOR = (255, 230, 0)
    BTN_COLOR = (60, 70, 90)
    BOX_BG_COLOR = (30, 35, 50) 

    nodes = {
        'A': Object(120, 360, 60, 60, screen, RED, "A", WHITE, FONT),
        'B': Object(380, 420, 60, 60, screen, VISITED_COLOR, "B", WHITE, FONT),
        'C': Object(380, 200, 60, 60, screen, VISITED_COLOR, "C", WHITE, FONT),
        'D': Object(780, 220, 60, 60, screen, VISITED_COLOR, "D", WHITE, FONT),
        'E': Object(620,  70, 60, 60, screen, VISITED_COLOR, "E", WHITE, FONT),
        'F': Object(180,  90, 60, 60, screen, VISITED_COLOR, "F", WHITE, FONT)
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
    
    node_group = pygame.sprite.Group(*nodes.values())
    screen_w, screen_h = screen.get_size()
    
    info_box = Object(screen_w // 2 - 150, 20, 300, 40, screen, BOX_BG_COLOR, "", GLOW_COLOR, FONT)

    buttons = []
    btn_width = 120
    btn_height = 50
    display_nodes = ['B', 'C', 'D', 'E', 'F']
    start_x = (screen_w - (5 * btn_width + 4 * 20)) // 2
    
    for idx, n_key in enumerate(display_nodes): 
        bx = start_x + idx * (btn_width + 20)
        by = screen_h - 80
        btn = Button(bx, by, btn_width, btn_height, screen, BTN_COLOR, GLOW_COLOR, f"Node {n_key}", WHITE, FONT)
        
        btn.image2.fill(GLOW_COLOR)
        t_surf = FONT.render(f"Node {n_key}", True, BLACK)
        btn.image2.blit(t_surf, t_surf.get_rect(center=(btn_width // 2, btn_height // 2)))
        buttons.append({"obj": btn, "target_node": n_key})

    exit_btn = Button(screen_w - 150, 20, 130, 40, screen, (180, 50, 50), RED, "To Title", WHITE, FONT)
    selected_target = None
    
    # 전달해주신 배경 객체 선언
    back_ground = Object(0, 0, 960, 540, screen, pygame.image.load("assets/image/result.png"), "", (200, 200, 200), FONT)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        for b in buttons:
            b["obj"].update()
            if b["obj"].click():
                selected_target = b["target_node"]
            
            if b["target_node"] == selected_target:
                b["obj"].image = b["obj"].image2

        exit_btn.update()
        if exit_btn.click():
            return "title"

        for n_key, n_obj in nodes.items():
            if n_key == 'A':
                change_node_color(n_obj, RED)
            else:
                change_node_color(n_obj, VISITED_COLOR)

        path_edges = set()
        
        if selected_target is not None:
            if distances.get(selected_target, float('inf')) == float('inf'):
                info_box.ch_text("Unreachable")
            else:
                curr = selected_target
                while previous[curr] is not None:
                    prev = previous[curr]
                    e = get_edge(edges, prev, curr)
                    if e:
                        path_edges.add(e)
                    change_node_color(nodes[curr], GLOW_COLOR)
                    change_node_color(nodes[prev], GLOW_COLOR)
                    curr = prev
                
                info_box.ch_text(f"Distance: {distances[selected_target]}")

        # --- 화면 렌더링 ---
        # 1. 배경을 가장 먼저 그립니다 (이전 화면을 덮어씌움)
        back_ground.update()
        back_ground.draw(screen)

        if selected_target is not None:
            info_box.draw(screen)

        for e in edges:
            color = GLOW_COLOR if e in path_edges else LINE_COLOR
            thick = 7 if e in path_edges else 3
            
            pygame.draw.line(screen, color, e.start_node.rect.center, e.end_node.rect.center, thick)
            
            mid_x = (e.start_node.rect.centerx + e.end_node.rect.centerx) // 2
            mid_y = (e.start_node.rect.centery + e.end_node.rect.centery) // 2
            
            txt_surf = FONT.render(str(e.weight), True, BLACK)
            txt_rect = txt_surf.get_rect(center=(mid_x, mid_y))
            pygame.draw.rect(screen, WHITE, txt_rect)
            screen.blit(txt_surf, txt_rect)

        node_group.draw(screen)
        
        for b in buttons:
            b["obj"].draw(screen)
            
        exit_btn.draw(screen)

        pygame.display.update()
        clock.tick(FPS)