"""بازی کوچک جمع‌آوری ستاره."""
import random
import pygame
from settings import WIDTH, HEIGHT, FPS
from player import Player

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("شکار ستاره")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)
    player = Player()
    star = pygame.Rect(random.randint(100, WIDTH-30), random.randint(50, HEIGHT-30), 22, 22)
    score = 0
    running = True

    while running:
        # رویدادهای پنجره و خروج
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        player.update(pygame.key.get_pressed(), screen.get_rect())
        if player.rect.colliderect(star):
            score += 1
            star.topleft = (random.randint(20, WIDTH-30), random.randint(20, HEIGHT-30))

        screen.fill((18, 24, 45))
        pygame.draw.rect(screen, (255, 210, 60), star, border_radius=10)
        player.draw(screen)
        screen.blit(font.render(f"Stars: {score}", True, (255,255,255)), (15, 12))
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()
