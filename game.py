import pygame
import random
from random import uniform as func

pygame.init()

WIDTH, HEIGHT = 400, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Game")
clock = pygame.time.Clock()

bound = 5
c2s = 30
white = (255, 255, 255)
black = (0, 0, 0)
green = (0, 255, 0)

SCORE = 0
FONT = pygame.font.SysFont('arial', 20) 

radius = 10
x = WIDTH // 2
y = HEIGHT // 2
velocity = 8

vx = velocity * func(-1, 1)
vy = velocity * func(-1, 1)

p_height = 10
p_width = 80
xp = (WIDTH - p_width) // 2
yp = HEIGHT - p_height
vp = 10 

def drawScore(score):
    score_text = FONT.render(f"Your score: {score}", True, white)
    win.blit(score_text, (bound + 10, bound + 5))

def drawWindow():
    win.fill(black)
    
    pygame.draw.rect(win, white, (0, 0, WIDTH, bound))
    pygame.draw.rect(win, white, (0, 0, bound, HEIGHT))
    pygame.draw.rect(win, white, (WIDTH - bound, 0, bound, HEIGHT))

    pygame.draw.circle(win, green, (int(x), int(y)), radius)
    
    pygame.draw.rect(win, white, (xp, yp, p_width, p_height))
    
    drawScore(SCORE)
    
    pygame.display.update()

run = True
while run:
    clock.tick(c2s)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and xp > bound:
        xp -= vp
    if keys[pygame.K_RIGHT] and xp + p_width < WIDTH - bound:
        xp += vp
        
    if (y + vy + radius >= yp) and (xp <= x + vx < xp + p_width):
        vy = -vy
        
        num = 1.5
        vx *= num
        vy *= num
        
        global SCORE
        SCORE += 1
    
    border_d = HEIGHT - bound
    if y + vy + radius > border_d:
        run = False
        
    border_u = bound + radius
    border_l = bound + radius
    border_r = WIDTH - bound - radius
    
    if x + vx < border_l or x + vx > border_r:
        vx = -vx
    if y + vy < border_u:
        vy = -vy

    x += vx
    y += vy

    drawWindow()

pygame.quit()