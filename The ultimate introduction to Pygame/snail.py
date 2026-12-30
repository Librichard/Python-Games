import pygame

from obstacle import Obstacle
from settings import GROUND_Y


class Snail(Obstacle):
    SNAIL_ANIMATION_INTERVAL_MS = 500

    def __init__(self):
        snail1_image = pygame.image.load("graphics/snail/snail1.png").convert_alpha()
        snail2_image = pygame.image.load("graphics/snail/snail2.png").convert_alpha()
        super().__init__([snail1_image, snail2_image])
        self.rect.bottomleft = (0, GROUND_Y)
