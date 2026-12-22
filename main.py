import pygame
from sys import exit

pygame.init() # Starts pygame and initiaes all subparts of the module

# Creating the display surface
width = 800             # Put the dimensions in variables so you can change them
height = 400

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Runner")
clock = pygame.time.Clock()
test_font = pygame.font.Font("font/Pixeltype.ttf",50)

# Surfaces : 
# Display surface : The game window - base layer
# (regular) surface : Single images that go on the base layer (characters, objects, text, etc.)
#                       ^ Must be attached to display surface in order to be visible

sky_surface = pygame.image.load("graphics/Sky.png").convert_alpha()
ground_surface = pygame.image.load("graphics/ground.png").convert_alpha()

# Creating text : 
# 1. Create a font (text size and style)
# 2. Write text onto surface
# 3. Blit text surface

text_surface = test_font.render("Runner", False, "Black")
text_rect = text_surface.get_rect(center = (width/2, 50))

snail_surf = pygame.image.load("graphics/snail/snail1.png").convert_alpha()
snail_rect = snail_surf.get_rect(midbottom = (600, 275))

# Rectanges (rects) : 
# - Help w precise positioning of surfaces
# - Help w collisions
# - Surface : image info; Placement via rectangle } Combined into Sprite Class

player_surf = pygame.image.load("graphics/Player/player_walk_1.png").convert_alpha()
player_rect = player_surf.get_rect(midbottom = (80,275))

running = True

while running :
    # Event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT :
            pygame.quit()
            exit()
        # if event.type == pygame.MOUSEMOTION : 
        #     if player_rect.collidepoint(event.pos) : print("Collision")

    screen.blit(sky_surface, (0,0))
    screen.blit(ground_surface, (0,275))
    pygame.draw.rect(screen, "pink", text_rect)
    pygame.draw.rect(screen, "pink", text_rect, 10)
    screen.blit(text_surface, text_rect)

    screen.blit(snail_surf, snail_rect)
    snail_rect.left -= 3.5

    if snail_rect.right <= 0 :
        snail_rect.left = width

    screen.blit(player_surf, player_rect)

    # if player_rect.colliderect(snail_rect) : 


    # Draw all elements and update everything 
        

    pygame.display.update()
    clock.tick(60) # The while loop should not run faster than 60 FPS - setting max frame rate







