import pygame
import pygame.sprite    as s

from sys        import exit
from random     import randint
from fly        import Fly
from obstacle   import Obstacle
from player     import Player
from score      import Score
from snail      import Snail
from settings   import FONT_SIZE, GROUND_Y, TEXT_COLOR

FRAME_RATE  = 60
SCREEN_SIZE = (800, 450)
WINDOW_TITLE= "Runner"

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
