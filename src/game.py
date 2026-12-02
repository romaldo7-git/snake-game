import pygame
import random
from config import SCREEN_WIDTH, SCREEN_HEIGHT, CELL_SIZE

def generate_random_food_position():
    # Вычисляем максимальное количество ячеек по горизонтали и вертикали
    max_cols = (SCREEN_WIDTH - CELL_SIZE) // CELL_SIZE
    max_rows = (SCREEN_HEIGHT - CELL_SIZE) // CELL_SIZE
    
    # Генерируем случайный индекс ячейки и переводим в пиксели
    food_x = random.randint(0, max_cols) * CELL_SIZE
    food_y = random.randint(0, max_rows) * CELL_SIZE
    
    return (food_x, food_y)

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.running = True

    def run(self):
        # ВЫЗОВ ГЕНЕРАТОРА ДЛЯ ПРОВЕРКИ (из домашки)
        food_pos = generate_random_food_position()
        print(f"Сгенерированы координаты еды: X={food_pos[0]}, Y={food_pos[1]}")

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            
            self.screen.fill((0, 0, 0))
            pygame.display.flip()

        pygame.quit()