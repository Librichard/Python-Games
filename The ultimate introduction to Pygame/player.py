import pygame
import pygame.sprite as s

from settings import GRAVITY, GROUND_Y


class Player(s.Sprite):
    ANIMATION_STEP = 0.1
    IMAGE_SCALE = 2
    JUMP_START = -20
    STAND_POSITION = (400, 200)
    START_X = 50

    def __init__(self):
        super().__init__()
        self.jump_sound = pygame.mixer.Sound("audio/jump.mp3")
        self.jump_sound.set_volume(0.1)

        walk1_image = pygame.image.load("graphics/player/player_walk_1.png").convert_alpha()
        walk2_image = pygame.image.load("graphics/player/player_walk_2.png").convert_alpha()
        self.jump_image = pygame.image.load("graphics/player/jump.png").convert_alpha()
        self.stand_image = pygame.image.load("graphics/player/player_stand.png").convert_alpha()
        self.stand_image = pygame.transform.rotozoom(self.stand_image, 0, self.IMAGE_SCALE)
        self.stand_rect = self.stand_image.get_rect(center=self.STAND_POSITION)
        self.walk_images = [walk1_image, walk2_image]
        self.animation_index = 0
        self.image = self.walk_images[0]
        self.rect = self.image.get_rect(bottomleft=(self.START_X, GROUND_Y))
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
        if self.rect.bottom < GROUND_Y:
            self.image = self.jump_image
        else:
            self.animation_index += self.ANIMATION_STEP
            if self.animation_index >= len(self.walk_images):
                self.animation_index = 0
            self.image = self.walk_images[int(self.animation_index)]

    def update(self):
        self.update_speed()
        self.rect.bottom += self.speed
