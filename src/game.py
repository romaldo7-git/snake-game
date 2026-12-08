# src/game.py - папка нашего проекта
import pygame
import sys

from src.config import SCREEN_WIDTH, SCREEN_HEIGHT, CELL_SIZE, SNAKE_SPEED
from src.snake import Snake
from src.food import generate_random_food_position


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Змейка")
        self.clock = pygame.time.Clock()

        # Инициализация объектов игрового процесса
        self.snake = Snake()
        self.food_pos = generate_random_food_position()
        self.score = 0
        self.font = pygame.font.SysFont("Arial", 24)

    def run(self):
        running = True
        while running:
            # 1. Обработка событий ввода
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key in [pygame.K_UP, pygame.K_w]:
                        self.snake.change_direction([0, -CELL_SIZE])
                    elif event.key in [pygame.K_DOWN, pygame.K_s]:
                        self.snake.change_direction([0, CELL_SIZE])
                    elif event.key in [pygame.K_LEFT, pygame.K_a]:
                        self.snake.change_direction([-CELL_SIZE, 0])
                    elif event.key in [pygame.K_RIGHT, pygame.K_d]:
                        self.snake.change_direction([CELL_SIZE, 0])

            # 2. Логика движения и поедания еды
            # Проверяем, совпадает ли следующая координата головы с едой
            next_head_x = self.snake.body[0][0] + self.snake.direction[0]
            next_head_y = self.snake.body[0][1] + self.snake.direction[1]

            grow_snake = False
            if [next_head_x, next_head_y] == list(self.food_pos):
                grow_snake = True
                self.score += 1
                self.food_pos = generate_random_food_position()
                # Проверка, чтобы еда не заспавнилась внутри тела змейки
                while list(self.food_pos) in self.snake.body:
                    self.food_pos = generate_random_food_position()

            self.snake.move(grow=grow_snake)

            # 3. Проверка условий проигрыша (коллизии)
            if self.snake.check_collision(SCREEN_WIDTH, SCREEN_HEIGHT):
                print(f"Игра окончена! Вы набрали {self.score} очков.")
                running = False

            # 4. Отрисовка графических элементов
            self.screen.fill((0, 0, 0))  # Черный фон

            # Отрисовка еды (Красный квадрат)
            pygame.draw.rect(
                self.screen,
                (255, 0, 0),
                pygame.Rect(self.food_pos[0], self.food_pos[1], CELL_SIZE, CELL_SIZE)
            )

            # Отрисовка змейки
            self.snake.draw(self.screen)

            # Отрисовка счета очков
            score_surface = self.font.render(f"Очки: {self.score}", True, (255, 255, 255))
            self.screen.blit(score_surface, (10, 10))

            pygame.display.flip()
            self.clock.tick(SNAKE_SPEED)

        pygame.quit()
        sys.exit()