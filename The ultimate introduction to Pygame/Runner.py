import pygame
import pygame.sprite    as s
from sys import exit
from random import randint

FRAME_RATE  = 60
FONT_SIZE   = 50
GRAVITY     = 1
GROUND_Y    = 300
SCREEN_SIZE = (800, 450)
TEXT_COLOR  = "Black"
WINDOW_TITLE= "Runner"

class Player(s.Sprite):
    ANIMATION_STEP  = 0.1
    IMAGE_SCALE     = 2
    JUMP_START      = -20
    STAND_POSITION  = (400, 200)
    START_X         = 50

    def __init__(self):
        super().__init__()
        self.jump_sound = pygame.mixer.Sound("audio/jump.mp3")
        self.jump_sound.set_volume(0.1)

        walk1_image = pygame.image.load("graphics/player/player_walk_1.png").convert_alpha()
        walk2_image = pygame.image.load("graphics/player/player_walk_2.png").convert_alpha()
        self.jump_image = pygame.image.load("graphics/player/jump.png").convert_alpha()
        self.stand_image = pygame.image.load("graphics/player/player_stand.png").convert_alpha()
        self.stand_image = pygame.transform.rotozoom(self.stand_image, 0, self.IMAGE_SCALE)
        self.stand_rect = self.stand_image.get_rect(center = self.STAND_POSITION)
        self.walk_images = [walk1_image, walk2_image]
        self.animation_index = 0
        self.image = self.walk_images[0]
        self.rect = self.image.get_rect(bottomleft = (self.START_X, GROUND_Y))
        self.clicked = False
        self.speed = self.JUMP_START

    def get_stand_image(self):
        return self.stand_image

    def get_stand_rect(self):
        return self.stand_rect

    def get_image(self):
        return self.image

    def get_rect(self):
        return self.rect

    def is_clicked(self):
        return self.clicked

    def set_clicked(self, clicked):
        self.clicked = clicked

    def reset_speed(self):
        self.speed = self.JUMP_START

    def update_speed(self):
        self.speed += GRAVITY

    def animate(self):
        if self.rect.bottom < GROUND_Y: self.image = self.jump_image
        else:
            self.animation_index += self.ANIMATION_STEP
            if self.animation_index >= len(self.walk_images): self.animation_index = 0
            self.image = self.walk_images[int(self.animation_index)]

    def update(self):   
        self.update_speed()
        self.rect.bottom += self.speed

class Obstacle(s.Sprite):
    ALTERNATE_BOTTOM    = 100
    MAX_X               = 1000
    MIN_X               = 800
    SPEED               = 6
    TIMER_INTERVAL_MS   = 1000

    def __init__(self, images):
        super().__init__()
        self.images = images
        self.animation_index = 0
        self.image = self.images[self.animation_index]
        self.rect = self.image.get_rect()

    def update(self):
        self.rect.right -= self.SPEED
        if self.rect.right < 0: self.kill()

    def get_image(self):
        return self.image

    def animate(self):
        self.animation_index += 1
        if self.animation_index >= len(self.images): self.animation_index = 0
        self.image = self.images[self.animation_index]

class Snail(Obstacle):
    SNAIL_ANIMATION_INTERVAL_MS = 500

    def __init__(self):
        snail1_image = pygame.image.load("graphics/snail/snail1.png").convert_alpha()
        snail2_image = pygame.image.load("graphics/snail/snail2.png").convert_alpha()
        super().__init__([snail1_image, snail2_image])
        self.rect.bottomleft = (0, GROUND_Y)

class Fly(Obstacle):
    FLY_ANIMATION_INTERVAL_MS = 200

    def __init__(self):
        fly1_image = pygame.image.load("graphics/fly/fly1.png").convert_alpha()
        fly2_image = pygame.image.load("graphics/fly/fly2.png").convert_alpha()
        super().__init__([fly1_image, fly2_image])
        self.rect.bottomleft = (0, Obstacle.ALTERNATE_BOTTOM)

class Score(s.Sprite):
    SCORE_POSITION = (400, 50)

    def __init__(self):
        super().__init__()
        self.font = pygame.font.Font(None, FONT_SIZE)
        self.start_time = pygame.time.get_ticks() // 1000
        self.image = self.font.render("Score: 0", False, TEXT_COLOR)
        self.rect = self.image.get_rect(midbottom = self.SCORE_POSITION)

    def get_image(self):
        return self.image

    def get_rect(self):
        return self.rect

    def update(self):
        elapsed_time = pygame.time.get_ticks() // 1000 - self.start_time
        self.image = self.font.render(f"Score: {elapsed_time}", False, TEXT_COLOR)
        self.rect = self.image.get_rect(midbottom = self.SCORE_POSITION)

    def reset(self):
        self.start_time = pygame.time.get_ticks() // 1000
        self.update()

#####################
#   GLOBAL SETTINGS #
#####################

pygame.init()
pygame.display.set_caption(WINDOW_TITLE)

OBSTACLE_TIMER = pygame.USEREVENT
pygame.time.set_timer(OBSTACLE_TIMER, Obstacle.TIMER_INTERVAL_MS)

SNAIL_ANIMATION_TIMER = pygame.USEREVENT + 1
pygame.time.set_timer(SNAIL_ANIMATION_TIMER, Snail.SNAIL_ANIMATION_INTERVAL_MS)

FLY_ANIMATION_TIMER = pygame.USEREVENT + 2
pygame.time.set_timer(FLY_ANIMATION_TIMER, Fly.FLY_ANIMATION_INTERVAL_MS)

screen      = pygame.display.set_mode(SCREEN_SIZE)
clock       = pygame.time.Clock()
sky_surf    = pygame.image.load("graphics/Sky.png").convert_alpha()
ground_surf = pygame.image.load("graphics/ground.png").convert_alpha()
player_gs   = s.GroupSingle(Player())
score_gs    = s.GroupSingle(Score())
obstacle_gr = s.Group()
space_down  = False
game_active = True
bg_music    = pygame.mixer.Sound("audio/music.wav")
bg_music.set_volume(0.01)
bg_music.play(loops = -1)

#################
#   FUNCTIONS   #
#################

def display_crash_screen(score_gs, player_gs):
    background_color = (96, 128, 160)
    game_over_text = "Crash Boom Bang! Restart? (y/n)"
    game_over_text_top = 350
    text_surf = pygame.font.Font(None, FONT_SIZE).render(game_over_text, False, TEXT_COLOR)
    text_rect = text_surf.get_rect(center=screen.get_rect().center)
    text_rect.top = game_over_text_top

    screen.fill(background_color)
    score_gs.draw(screen)
    screen.blit(player_gs.sprite.get_stand_image(), player_gs.sprite.get_stand_rect())
    screen.blit(text_surf, text_rect)

def display_active_screen(score_gs, player_gs, obstacle_gr):
    screen.blit(sky_surf, (0, 0))
    screen.blit(ground_surf, (0, GROUND_Y))
    score_gs.draw(screen)
    player_gs.draw(screen)
    obstacle_gr.draw(screen)

#################
#   GAME LOOP   #
#################

while game_active:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if s.spritecollideany(player_gs.sprite, obstacle_gr):
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_n: game_active = False

                if event.key == pygame.K_y: 
                    player_gs.sprite.get_rect().bottom = GROUND_Y
                    player_gs.sprite.reset_speed()
                    score_gs.sprite.reset()
                    obstacle_gr.empty()
        else:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    space_down = True
                    player_gs.sprite.jump_sound.play()


            if event.type == pygame.MOUSEBUTTONDOWN:
                if player_gs.sprite.get_rect().collidepoint(event.pos):
                    player_gs.sprite.set_clicked(True)
                    player_gs.sprite.jump_sound.play()

            if event.type == OBSTACLE_TIMER:
                if randint(0, 1):
                    obstacle = Fly()
                    obstacle.rect.bottomleft = (randint(Obstacle.MIN_X, Obstacle.MAX_X), Obstacle.ALTERNATE_BOTTOM)
                else:
                    obstacle = Snail()
                    obstacle.rect.bottomleft = (randint(Obstacle.MIN_X, Obstacle.MAX_X), GROUND_Y)

                obstacle_gr.add(obstacle)

            if event.type == SNAIL_ANIMATION_TIMER:
                for obstacle in obstacle_gr.sprites():
                    if isinstance(obstacle, Snail): obstacle.animate()

            if event.type == FLY_ANIMATION_TIMER:
                for obstacle in obstacle_gr.sprites():
                    if isinstance(obstacle, Fly): obstacle.animate()

    if s.spritecollideany(player_gs.sprite, obstacle_gr):   display_crash_screen(score_gs, player_gs)
    else:
        obstacle_gr.update()
        score_gs.update()

        if space_down or player_gs.sprite.is_clicked() or player_gs.sprite.get_rect().bottom < GROUND_Y:
            player_gs.update()
            player_gs.sprite.set_clicked(False)
            space_down = False
        else:
            player_gs.sprite.reset_speed()
            player_gs.sprite.get_rect().bottom = GROUND_Y

        player_gs.sprite.animate()
        display_active_screen(score_gs, player_gs, obstacle_gr)
        
    pygame.display.update()    
    clock.tick(FRAME_RATE)

#   here is out of the game loop, so we can quit the game
pygame.quit()
