"""تعریف بازیکن بازی."""
import pygame

class Player:
    def __init__(self):
        self.rect = pygame.Rect(60, 60, 36, 36)
        self.speed = 5

    def update(self, keys, bounds):
        # حرکت با کلیدهای جهت‌نما
        dx = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * self.speed
        dy = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * self.speed
        self.rect.x += dx
        self.rect.y += dy
        # بازیکن از محدوده صفحه خارج نمی‌شود
        self.rect.clamp_ip(bounds)

    def draw(self, surface):
        pygame.draw.rect(surface, (60, 150, 255), self.rect, border_radius=8)
