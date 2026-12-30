import pygame
import pygame.sprite as s

from settings import FONT_SIZE, TEXT_COLOR


class Score(s.Sprite):
    SCORE_POSITION = (400, 50)

    def __init__(self):
        super().__init__()
        self.font = pygame.font.Font(None, FONT_SIZE)
        self.start_time = pygame.time.get_ticks() // 1000
        self.image = self.font.render("Score: 0", False, TEXT_COLOR)
        self.rect = self.image.get_rect(midbottom=self.SCORE_POSITION)

    def get_image(self):
        return self.image

    def get_rect(self):
        return self.rect

    def update(self):
        elapsed_time = pygame.time.get_ticks() // 1000 - self.start_time
        self.image = self.font.render(f"Score: {elapsed_time}", False, TEXT_COLOR)
        self.rect = self.image.get_rect(midbottom=self.SCORE_POSITION)

    def reset(self):
        self.start_time = pygame.time.get_ticks() // 1000
        self.update()
