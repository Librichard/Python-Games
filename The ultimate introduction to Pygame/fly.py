import pygame

from obstacle import Obstacle


class Fly(Obstacle):
    FLY_ANIMATION_INTERVAL_MS = 200

    def __init__(self):
        fly1_image = pygame.image.load("graphics/fly/fly1.png").convert_alpha()
        fly2_image = pygame.image.load("graphics/fly/fly2.png").convert_alpha()
        super().__init__([fly1_image, fly2_image])
        self.rect.bottomleft = (0, Obstacle.ALTERNATE_BOTTOM)
