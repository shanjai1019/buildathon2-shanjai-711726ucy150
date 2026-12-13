import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("SPACE SHOOTER 🚀")

clock = pygame.time.Clock()

# Colors
BLACK = (5, 5, 25)
WHITE = (255, 255, 255)
GREEN = (0, 255, 120)
RED = (255, 60, 60)
YELLOW = (255, 230, 0)
BLUE = (50, 150, 255)

# Fonts
font = pygame.font.SysFont("Arial", 30)
big_font = pygame.font.SysFont("Arial", 60)

# Player
player = pygame.Rect(370, 510, 60, 50)
player_speed = 6

# Bullets
bullets = []
bullet_speed = 9

# Enemies
enemies = []
enemy_speed = 3

# Score and lives
score = 0
lives = 3

# Game states
running = True
game_over = False

# Stars
stars = [
    [random.randint(0, WIDTH),
     random.randint(0, HEIGHT)]
    for _ in range(80)
]

# Enemy timer
enemy_timer = 0


def draw_player():
    pygame.draw.polygon(
        screen,
        GREEN,
        [
            (player.centerx, player.top),
            (player.left, player.bottom),
            (player.centerx, player.bottom - 15),
            (player.right, player.bottom)
        ]
    )


def draw_text(text, font, color, x, y):
    image = font.render(text, True, color)
    screen.blit(image, (x, y))


def reset_game():
    global score, lives, enemies, bullets
    global player, game_over, enemy_timer

    score = 0
    lives = 3
    enemies = []
    bullets = []
    player.centerx = WIDTH // 2
    player.y = 510
    enemy_timer = 0
    game_over = False


# Main game loop
while running:

    clock.tick(60)

    # Background
    screen.fill(BLACK)

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE and not game_over:
                bullet = pygame.Rect(
                    player.centerx - 4,
                    player.top,
                    8,
                    20
                )
                bullets.append(bullet)

            if event.key == pygame.K_r and game_over:
                reset_game()

    # Moving stars
    for star in stars:
        star[1] += 2

        if star[1] > HEIGHT:
            star[1] = 0
            star[0] = random.randint(0, WIDTH)

        pygame.draw.circle(
            screen, WHITE, star, 2
        )

    if not game_over:

        # Player movement
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player.x -= player_speed

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player.x += player_speed

        if keys[pygame.K_UP] or keys[pygame.K_w]:
            player.y -= player_speed

        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            player.y += player_speed

        # Screen boundaries
        player.clamp_ip(screen.get_rect())

        # Create enemies
        enemy_timer += 1

        if enemy_timer >= 40:
            enemy = pygame.Rect(
                random.randint(20, WIDTH - 60),
                -50,
                45,
                40
            )
            enemies.append(enemy)
            enemy_timer = 0

        # Move bullets
        for bullet in bullets[:]:
            bullet.y -= bullet_speed

            if bullet.bottom < 0:
                bullets.remove(bullet)

        # Move enemies
        for enemy in enemies[:]:
            enemy.y += enemy_speed

            if enemy.top > HEIGHT:
                enemies.remove(enemy)
                lives -= 1

            elif enemy.colliderect(player):
                enemies.remove(enemy)
                lives -= 1

        # Bullet and enemy collision
        for bullet in bullets[:]:
            for enemy in enemies[:]:

                if bullet.colliderect(enemy):

                    bullets.remove(bullet)
                    enemies.remove(enemy)
                    score += 10
                    break

        # Game over
        if lives <= 0:
            game_over = True

        # Draw player
        draw_player()

        # Draw bullets
        for bullet in bullets:
            pygame.draw.rect(
                screen, YELLOW, bullet
            )

        # Draw enemies
        for enemy in enemies:
            pygame.draw.rect(
                screen, RED, enemy,
                border_radius=10
            )

            pygame.draw.circle(
                screen, YELLOW,
                (enemy.centerx, enemy.centery),
                5
            )

        # Score board
        draw_text(
            f"SCORE: {score}",
            font, WHITE, 20, 20
        )

        draw_text(
            f"LIVES: {lives}",
            font, GREEN, 650, 20
        )

    else:

        # Game over screen
        draw_text(
            "GAME OVER",
            big_font, RED, 245, 220
        )

        draw_text(
            f"YOUR SCORE: {score}",
            font, WHITE, 290, 310
        )

        draw_text(
            "PRESS R TO RESTART",
            font, YELLOW, 245, 370
        )

    pygame.display.flip()

# Close game
pygame.quit()
sys.exit()
