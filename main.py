
import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 400
CELL_SIZE = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Font
font = pygame.font.SysFont(None, 35)

# Snake
snake = [(100, 100), (80, 100), (60, 100)]
direction = (CELL_SIZE, 0)

# Food
food = (
    random.randrange(0, WIDTH, CELL_SIZE),
    random.randrange(0, HEIGHT, CELL_SIZE)
)

score = 0
game_over = False


def draw_snake():
    for segment in snake:
        pygame.draw.rect(
            screen, GREEN,
            (segment[0], segment[1], CELL_SIZE, CELL_SIZE)
        )


def draw_food():
    pygame.draw.rect(
        screen, RED,
        (food[0], food[1], CELL_SIZE, CELL_SIZE)
    )


def show_score():
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))


def reset_game():
    global snake, direction, food, score, game_over

    snake = [(100, 100), (80, 100), (60, 100)]
    direction = (CELL_SIZE, 0)

    food = (
        random.randrange(0, WIDTH, CELL_SIZE),
        random.randrange(0, HEIGHT, CELL_SIZE)
    )

    score = 0
    game_over = False


# Main game loop
while True:

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:

            if game_over:
                if event.key == pygame.K_SPACE:
                    reset_game()

            else:
                if event.key == pygame.K_UP and direction != (0, CELL_SIZE):
                    direction = (0, -CELL_SIZE)

                elif event.key == pygame.K_DOWN and direction != (0, -CELL_SIZE):
                    direction = (0, CELL_SIZE)

                elif event.key == pygame.K_LEFT and direction != (CELL_SIZE, 0):
                    direction = (-CELL_SIZE, 0)

                elif event.key == pygame.K_RIGHT and direction != (-CELL_SIZE, 0):
                    direction = (CELL_SIZE, 0)

    if not game_over:

        # Move snake
        head_x = snake[0][0] + direction[0]
        head_y = snake[0][1] + direction[1]

        new_head = (head_x, head_y)

        # Check wall collision
        if (
            head_x < 0 or head_x >= WIDTH or
            head_y < 0 or head_y >= HEIGHT
        ):
            game_over = True

        # Check self collision
        elif new_head in snake[:-1]:
            game_over = True

        else:
            snake.insert(0, new_head)

            # Check food collision
            if new_head == food:
                score += 10

                while True:
                    food = (
                        random.randrange(0, WIDTH, CELL_SIZE),
                        random.randrange(0, HEIGHT, CELL_SIZE)
                    )
                    if food not in snake:
                        break
            else:
                snake.pop()

    # Draw everything
    screen.fill(BLACK)

    draw_snake()
    draw_food()
    show_score()

    if game_over:
        message = font.render("GAME OVER! Press SPACE to restart", True, RED)
        screen.blit(message, (65, HEIGHT // 2))

    pygame.display.update()

    clock.tick(10)

