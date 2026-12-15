# pygame template
import random
import pygame


pygame.init()

WIDTH = 640
HEIGHT = 480
SIZE = (WIDTH, HEIGHT)

screen = pygame.display.set_mode(SIZE)
clock = pygame.time.Clock()

# ---------------------------
# Initialize global variables
bouncer_width =200
circle_x = 200
circle_y = 200
circle_x_v = 4
circle_y_v = 5
bouncer_x = WIDTH//2 - bouncer_width//2
bouncer_v = 0
i = 0


def circle(circle_x ,circle_y):
    pygame.draw.circle(screen, (0, 0, 255), (circle_x, circle_y), 30)

def bouncer(x):
    pygame.draw.rect(screen , (0,0,0) , (x ,440 ,bouncer_width ,20))

def ball_bounce():
    global circle_x
    global circle_y
    global circle_x_v
    global circle_y_v
    global bouncer_x

    if circle_x >= WIDTH-20:
        circle_x_v *= -1
        circle_x = WIDTH -21
    if circle_x <= 20:
        circle_x_v *= -1
        circle_x = 21
    if circle_y -20  <= 0: 
        circle_y_v *= -1

    if circle_y +20 >= 440  and circle_x >= bouncer_x: 
        circle_y_v *= -1
        if circle_x_v > 1:
            circle_x_v = momentum(bouncer_v)
        elif circle_x_v <1:
            circle_x_v = momentum(bouncer_v) *-1    

    circle_y_v += 0.1
    circle_x += circle_x_v
    circle_y += circle_y_v


def momentum(v):
    global circle_x_v

    if v == 0:
        return circle_x_v 
    else:
        if (circle_x_v * v * 0.3) <= 15 or (circle_x_v * v * -0.3) >= 15:
            return circle_x_v * v * 0.3
        else:
            return 15
    


    



# ---------------------------

running = True
while running:
    # EVENT HANDLING
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    key_pressed = pygame.key.get_pressed()
    
    # GAME STATE UPDATES
    if key_pressed[pygame.K_d]:
        bouncer_v += 0.6
    if key_pressed[pygame.K_a]:
        bouncer_v -= 0.6
    bouncer_v *= 0.95
    bouncer_x += bouncer_v

    if bouncer_x <= 0:
        bouncer_v *= -1
    elif bouncer_x >= WIDTH - bouncer_width:
        bouncer_v *= -1

    
    # All game math and comparisons happen here

     # DRAWING
    screen.fill((255, 255, 255))  # always the first drawing command

    bouncer(bouncer_x)
    circle(circle_x, circle_y)
    ball_bounce()
    

    # Must be the last two lines
    # of the game loop
    pygame.display.flip()
    clock.tick(30)
    #---------------------------


pygame.quit()