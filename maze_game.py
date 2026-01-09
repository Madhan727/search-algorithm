import pygame
from collections import deque

# -------- Maze --------
maze = [
    ['S','0','1','0'],
    ['1','0','1','0'],
    ['0','0','0','G']
]

ROWS, COLS = len(maze), len(maze[0])
CELL_SIZE = 100
WIDTH, HEIGHT = COLS * CELL_SIZE, ROWS * CELL_SIZE

# -------- Colors --------
WHITE = (255,255,255)
BLACK = (0,0,0)
GREEN = (0,255,0)
RED = (255,0,0)
BLUE = (0,0,255)
GRAY = (200,200,200)

MOVES = [(0,1),(0,-1),(1,0),(-1,0)]

# -------- BFS --------
def find_pos(symbol):
    for r in range(ROWS):
        for c in range(COLS):
            if maze[r][c] == symbol:
                return (r,c)

def valid(r,c):
    return 0 <= r < ROWS and 0 <= c < COLS and maze[r][c] != '1'

def bfs():
    start = find_pos('S')
    goal = find_pos('G')
    q = deque([(start,[start])])
    visited = set([start])

    while q:
        (r,c), path = q.popleft()
        if (r,c) == goal:
            return path

        for dr,dc in MOVES:
            nr,nc = r+dr, c+dc
            if valid(nr,nc) and (nr,nc) not in visited:
                visited.add((nr,nc))
                q.append(((nr,nc), path+[(nr,nc)]))
    return []

# -------- Game Init --------
pygame.init()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Maze Game - BFS Hint")

player = find_pos('S')
goal = find_pos('G')
hint_path = []

clock = pygame.time.Clock()
running = True
won = False


# -------- Draw Maze --------
def draw():
    screen.fill(WHITE)

    for r in range(ROWS):
        for c in range(COLS):
            rect = pygame.Rect(c*CELL_SIZE, r*CELL_SIZE, CELL_SIZE, CELL_SIZE)

            if maze[r][c] == '1':
                pygame.draw.rect(screen, BLACK, rect)
            else:
                pygame.draw.rect(screen, GRAY, rect, 1)

            if (r,c) == goal:
                pygame.draw.rect(screen, RED, rect)

    # Hint Path
    for r,c in hint_path:
        pygame.draw.rect(screen, BLUE,
            (c*CELL_SIZE+30, r*CELL_SIZE+30, 40, 40))

    # Player
    pygame.draw.circle(
        screen, GREEN,
        (player[1]*CELL_SIZE+50, player[0]*CELL_SIZE+50),
        20
    )

    pygame.display.update()

# -------- Game Loop --------
while running:
    clock.tick(10)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            r,c = player

            if event.key == pygame.K_UP and valid(r-1,c):
                player = (r-1,c)
            if event.key == pygame.K_DOWN and valid(r+1,c):
                player = (r+1,c)
            if event.key == pygame.K_LEFT and valid(r,c-1):
                player = (r,c-1)
            if event.key == pygame.K_RIGHT and valid(r,c+1):
                player = (r,c+1)

            # BFS Hint
            if event.key == pygame.K_h:
                hint_path = bfs()

    if player == goal:
        if not won:
            pygame.display.set_caption("🎉 YOU WIN!")
            pygame.time.delay(2000)
            running = False
            won = True
    
    draw()
   

pygame.quit()
