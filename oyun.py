import pygame
import random
import sys

# ================= AYARLAR =================
WIDTH, HEIGHT = 800, 600
FPS = 60

PLAYER_W, PLAYER_H = 60, 60
ENEMY_W, ENEMY_H = 50, 50
BULLET_W, BULLET_H = 5, 15

PLAYER_SPEED = 7
BULLET_SPEED = 10
ENEMY_SPEED = 4

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 50, 50)
BLUE = (50, 150, 255)
YELLOW = (255, 200, 0)

# ================= PYGAME =================
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2D Uçak Oyunu")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 28)

# ================= OYUNCU =================
player = pygame.Rect(WIDTH//2 - PLAYER_W//2, HEIGHT - 80, PLAYER_W, PLAYER_H)

# ================= LİSTELER =================
bullets = []
enemies = []

score = 0
running = True

# ================= DÜŞMAN OLUŞTUR =================
def create_enemy():
    x = random.randint(0, WIDTH - ENEMY_W)
    y = random.randint(-150, -ENEMY_H)
    return pygame.Rect(x, y, ENEMY_W, ENEMY_H)

# ================= OYUN DÖNGÜSÜ =================
while running:
    clock.tick(FPS)
    screen.fill(BLACK)

    # -------- EVENTLER --------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Mouse tıklayınca ateş
        if event.type == pygame.MOUSEBUTTONDOWN:
            bullet = pygame.Rect(
                player.centerx - BULLET_W//2,
                player.top,
                BULLET_W,
                BULLET_H
            )
            bullets.append(bullet)

    # -------- TUŞLAR --------
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0:
        player.x -= PLAYER_SPEED
    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.x += PLAYER_SPEED

    # -------- MERMİLER --------
    for bullet in bullets[:]:
        bullet.y -= BULLET_SPEED
        if bullet.bottom < 0:
            bullets.remove(bullet)

    # -------- DÜŞMANLAR --------
    if len(enemies) < 5:
        enemies.append(create_enemy())

    for enemy in enemies[:]:
        enemy.y += ENEMY_SPEED
        if enemy.top > HEIGHT:
            enemies.remove(enemy)

    # -------- ÇARPIŞMALAR --------
    for enemy in enemies[:]:
        for bullet in bullets[:]:
            if enemy.colliderect(bullet):
                enemies.remove(enemy)
                bullets.remove(bullet)
                score += 1
                break

        if enemy.colliderect(player):
            game_over = font.render("GAME OVER", True, RED)
            score_text = font.render(f"Skor: {score}", True, WHITE)
            screen.blit(game_over, (WIDTH//2 - 90, HEIGHT//2 - 40))
            screen.blit(score_text, (WIDTH//2 - 70, HEIGHT//2))
            pygame.display.update()
            pygame.time.delay(3000)
            running = False

    # -------- ÇİZİM --------
    pygame.draw.rect(screen, BLUE, player)        # uçak
    for bullet in bullets:
        pygame.draw.rect(screen, YELLOW, bullet)  # mermi
    for enemy in enemies:
        pygame.draw.rect(screen, RED, enemy)      # düşman

    score_surface = font.render(f"Skor: {score}", True, WHITE)
    screen.blit(score_surface, (10, 10))

    pygame.display.update()

pygame.quit()
