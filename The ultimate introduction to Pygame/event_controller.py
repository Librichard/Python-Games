import pygame
import pygame.sprite as s

from random     import randint
from sys        import exit
from fly        import Fly
from obstacle   import Obstacle
from settings   import GROUND_Y
from snail      import Snail


class EventController:
    def __init__(self, obstacle_timer, snail_animation_timer, fly_animation_timer):
        self.obstacle_timer = obstacle_timer
        self.snail_animation_timer = snail_animation_timer
        self.fly_animation_timer = fly_animation_timer
        self.space_down = False
        self.game_active = True

    def process(self, events, player_gs, score_gs, obstacle_gr):
        for event in events:
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if s.spritecollideany(player_gs.sprite, obstacle_gr):
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_n:
                        self.game_active = False

                    if event.key == pygame.K_y:
                        player_gs.sprite.get_rect().bottom = GROUND_Y
                        player_gs.sprite.reset_speed()
                        score_gs.sprite.reset()
                        obstacle_gr.empty()
            else:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.space_down = True
                        player_gs.sprite.jump_sound.play()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if player_gs.sprite.get_rect().collidepoint(event.pos):
                        player_gs.sprite.set_clicked(True)
                        player_gs.sprite.jump_sound.play()

                if event.type == self.obstacle_timer:
                    if randint(0, 1):
                        obstacle = Fly()
                        obstacle.rect.bottomleft = (
                            randint(Obstacle.MIN_X, Obstacle.MAX_X),
                            Obstacle.ALTERNATE_BOTTOM,
                        )
                    else:
                        obstacle = Snail()
                        obstacle.rect.bottomleft = (
                            randint(Obstacle.MIN_X, Obstacle.MAX_X),
                            GROUND_Y,
                        )

                    obstacle_gr.add(obstacle)

                if event.type == self.snail_animation_timer:
                    for obstacle in obstacle_gr.sprites():
                        if isinstance(obstacle, Snail):
                            obstacle.animate()

                if event.type == self.fly_animation_timer:
                    for obstacle in obstacle_gr.sprites():
                        if isinstance(obstacle, Fly):
                            obstacle.animate()
