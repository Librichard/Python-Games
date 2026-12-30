import pygame.sprite as s


class Obstacle(s.Sprite):
    ALTERNATE_BOTTOM = 100
    MAX_X = 1000
    MIN_X = 800
    SPEED = 6
    TIMER_INTERVAL_MS = 1000

    def __init__(self, images):
        super().__init__()
        self.images = images
        self.animation_index = 0
        self.image = self.images[self.animation_index]
        self.rect = self.image.get_rect()

    def update(self):
        self.rect.right -= self.SPEED
        if self.rect.right < 0:
            self.kill()

    def get_image(self):
        return self.image

    def animate(self):
        self.animation_index += 1
        if self.animation_index >= len(self.images):
            self.animation_index = 0
        self.image = self.images[self.animation_index]
