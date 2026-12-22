import pygame
from sys import exit
from random import randint, choice

class Player(pygame.sprite.Sprite) :
    def __init__(self):
        super().__init__()
        player_walk_1 = pygame.image.load("graphics/Player/player_walk_1.png").convert_alpha()
        player_walk_2 = pygame.image.load("graphics/Player/player_walk_2.png").convert_alpha()
        self.player_walk = [player_walk_1, player_walk_2]
        self.player_index = 0
        self.player_jump = pygame.image.load("graphics/Player/jump.png").convert_alpha()

        self.image = self.player_walk[self.player_index]
        self.rect = self.image.get_rect(midbottom = (80,275))
        self.gravity = 0

        self.jump_sound = pygame.mixer.Sound("audio/jump.mp3")
        self.jump_sound.set_volume(0.4)

    def player_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] and self.rect.bottom >= 275 : 
            self.gravity = -20
            self.jump_sound.play()

    def apply_gravity(self):
        self.gravity += 1
        self.rect.y += self.gravity
        if self.rect.bottom > 275 : 
            self.rect.bottom = 275

    def animation_state(self):
        if self.rect.bottom < 275 : 
            self.image = self.player_jump
        else : 
            self.player_index += 0.1
            if self.player_index >= len(self.player_walk) : self.player_index = 0
            self.image = self.player_walk[int(self.player_index)]

    def update(self):
        self.player_input()
        self.apply_gravity()
        self.animation_state()

class Obstacle(pygame.sprite.Sprite) : 
    def __init__(self,type):
        super().__init__()

        if type == "fly":
            fly_1 = pygame.image.load('graphics/Fly/Fly1.png').convert_alpha()
            fly_2 = pygame.image.load('graphics/Fly/Fly2.png').convert_alpha()
            self.frames = [fly_1, fly_2] 
            y_pos = 180
        else : 
            snail_1 = pygame.image.load('graphics/snail/snail1.png').convert_alpha()
            snail_2 = pygame.image.load('graphics/snail/snail2.png').convert_alpha()
            self.frames = [snail_1, snail_2] 
            y_pos = 275

        self.animation_index = 0
        self.image = self.frames[self.animation_index]
        self.rect = self.image.get_rect(midbottom = (randint(900,1100), y_pos))

    def animation_state(self):
        self.animation_index += 0.1
        if self.animation_index >= len(self.frames) : self.animation_index = 0
        self.image = self.frames[int(self.animation_index)]

    def update(self):
        self.animation_state()
        self.rect.x -= 6
        self.destroy()

    def destroy(self):
        if self.rect.x <= -100 : self.kill()


def display_score() : 
    current_time_ms = int((pygame.time.get_ticks() - start_time)/500)
    score_surf = test_font.render(str(current_time_ms), False, (64,64,64))
    score_rect = score_surf.get_rect(center = (width/2,50))
    screen.blit(score_surf, score_rect)

    return current_time_ms
 
def obstacle_movement(obstacle_list) : 
    if obstacle_rect_list: 
        for obstacle_rect in obstacle_list : 
            obstacle_rect.x -= 5

            if obstacle_rect.bottom == 275 : screen.blit(snail_surf,obstacle_rect)
            else : screen.blit(fly_surf,obstacle_rect)
        obstacle_list = [obstacle for obstacle in obstacle_list if obstacle.x > -100]
        return obstacle_list
    else : 
        return []
    
def collisions(player, obstacles) : 
    if obstacles:
        for obstacle_rect in obstacles : 
            if player.colliderect(obstacle_rect) : 
                return False
    return True

def collision_sprite():
    if pygame.sprite.spritecollide(player.sprite, obstacle_group, False):
        obstacle_group.empty()
        return False
    else :
        return True

def player_animation() : 
    global player_surf, player_index

    if player_rect.bottom < 275 : 
        player_surf = player_jump
    else : 
        player_index += 0.1
        if player_index >= len(player_walk) : player_index = 0
        player_surf = player_walk[int(player_index)]
    # play walking animation if the player is on the floor 
    # player jump surface when player is not on the floor


pygame.init() # Starts pygame and initiaes all subparts of the module

# Creating the display surface
width = 800             # Put the dimensions in variables so you can change them
height = 400

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Runner")
clock = pygame.time.Clock()
test_font = pygame.font.Font("font/Pixeltype.ttf",50)
game_active = False
start_time = 0
score = 0
bg_music = pygame.mixer.Sound("audio/music.wav")

bg_music.play(loops = -1)   # -1 means loop forever
bg_music.set_volume(0.5)

# Groups
player = pygame.sprite.GroupSingle()
player.add(Player())

obstacle_group = pygame.sprite.Group()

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

# Colours : 
# - RGB : Red, green blue, how much of each one (0-255) --> as a tuple
# - Hexadeximal : #rrggbb --> as a hash number (00-ff)

# text_surface = test_font.render("Runner", False, (64,64,64))
# text_rect = text_surface.get_rect(center = (width/2, 50))

snail_frame_1 = pygame.image.load("graphics/snail/snail1.png").convert_alpha()
snail_frame_2 = pygame.image.load("graphics/snail/snail2.png").convert_alpha()
snail_frames = [snail_frame_1, snail_frame_2]
snail_frame_index = 0
snail_surf = snail_frames[snail_frame_index]

snail_rect = snail_surf.get_rect(midbottom = (600, 275))

# Rectanges (rects) : 
# - Help w precise positioning of surfaces
# - Help w collisions
# - Surface : image info; Placement via rectangle } Combined into Sprite Class

fly_frame_1 = pygame.image.load("graphics/Fly/Fly1.png").convert_alpha()
fly_frame_2 = pygame.image.load("graphics/Fly/Fly2.png").convert_alpha()
fly_frames = [fly_frame_1, fly_frame_2]
fly_frame_index = 0
fly_surf = fly_frames[fly_frame_index]

obstacle_rect_list = []

# Sprite class - class that contains a surface and a rectangle

player_walk_1 = pygame.image.load("graphics/Player/player_walk_1.png").convert_alpha()
player_walk_2 = pygame.image.load("graphics/Player/player_walk_2.png").convert_alpha()
player_walk = [player_walk_1, player_walk_2]
player_index = 0
player_jump = pygame.image.load("graphics/Player/jump.png").convert_alpha()

player_surf = player_walk[player_index]
player_rect = player_surf.get_rect(midbottom = (80,275))
player_gravity = 0

player_stand = pygame.image.load("graphics/Player/player_stand.png").convert_alpha()
player_stand = pygame.transform.scale_by(player_stand, 1.5)
player_stand_rect = player_stand.get_rect(center = (width/2, height/2))

title_text_surf = test_font.render("Snail Jumper", False, "white")
title_text_surf = pygame.transform.scale_by(title_text_surf, 1.5)
title_text_rect = title_text_surf.get_rect(center = (width/2, 75))

intro_text_surf = test_font.render("Press Space to Start", False, "white")
intro_text_rect = intro_text_surf.get_rect(center = (width/2, height-75))

# Player character : 
# 1. Keyboard input --> pygame.key or event loop
# 2. Jump + gravity --> gravity is exponential - longer you fall, faster you fall
# 3. Creating a floor

# Timers : 
# We create a customer user event that is triggered in certain time intervals

# Timers
obstacle_timer = pygame.USEREVENT + 1
pygame.time.set_timer(obstacle_timer, 1500)

snail_animation_timer = pygame.USEREVENT + 2
pygame.time.set_timer(snail_animation_timer, 500)

fly_animation_timer = pygame.USEREVENT + 2
pygame.time.set_timer(fly_animation_timer, 200)

running = True

while running :
    # Event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT :
            pygame.quit()
            exit()
        if game_active :
            if event.type == pygame.MOUSEBUTTONDOWN and player_rect.bottom >= 275 : 
                if player_rect.collidepoint(event.pos) : 
                    player_gravity = -20

            if event.type == pygame.KEYDOWN : 
                if event.key == pygame.K_SPACE and player_rect.bottom >= 275:
                    player_gravity = -20
        else : 
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE :  
                snail_rect.left = 800
                start_time = pygame.time.get_ticks()
                game_active = True

        if game_active :
            if event.type == obstacle_timer: 
                obstacle_group.add(Obstacle(choice(['fly','snail','snail','snail'])))

            if event.type == snail_animation_timer: 
                if snail_frame_index == 1 : snail_frame_index = 0
                else : snail_frame_index = 1
                snail_surf = snail_frames[snail_frame_index]

            if event.type == fly_animation_timer: 
                if fly_frame_index == 1 : fly_frame_index = 0
                else : fly_frame_index = 1
                fly_surf = fly_frames[fly_frame_index]



    if game_active : 
        screen.blit(sky_surface, (0,0))
        screen.blit(ground_surface, (0,275))
        # pygame.draw.rect(screen, '#c0e8ec', text_rect)
        # pygame.draw.rect(screen, '#c0e8ec', text_rect, 10)
        # screen.blit(text_surface, text_rect)
        score = display_score()

        # screen.blit(snail_surf, snail_rect)
        # snail_rect.left -= 5

        # if snail_rect.right <= 0 :
        #     snail_rect.left = width

        # Player
        player.draw(screen)
        player.update()

        obstacle_group.draw(screen)
        obstacle_group.update()


        # Collisions
        game_active = collision_sprite()
        # game_active = collisions(player_rect, obstacle_rect_list)

    else : 
        screen.fill("#758CBF")
        screen.blit(title_text_surf, title_text_rect)
        screen.blit(player_stand, player_stand_rect)
        obstacle_rect_list.clear()
        player_rect.midbottom = (80,275)
        player_gravity = 0

        final_score_surf = test_font.render(f'Your score: {score}', False, "white")
        final_score_rect = final_score_surf.get_rect(center = (width/2, height-75))

        if score == 0 : 
            screen.blit(intro_text_surf, intro_text_rect)
        else :  
            screen.blit(final_score_surf, final_score_rect)
    # Drawing all elements and update everything 
        

    pygame.display.update()
    clock.tick(60) # The while loop should not run faster than 60 FPS - setting max frame rate







