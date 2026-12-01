import pygame
import random
from config import SCREEN_WIDTH, SCREEN_HEIGHT, CELL_SIZE

# НОВАЯ ФУНКЦИЯ ИЗ ПРАКТИКИ №4 
def generate_random_food_position():
    max_cols = (SCREEN_WIDTH - CELL_SIZE) // CELL_SIZE
    max_rows = (SCREEN_HEIGHT - CELL_SIZE) // CELL_SIZE
    
    food_x = random.randint(0, max_cols) * CELL_SIZE
    food_y = random.randint(0, max_rows) * CELL_SIZE
    
    return (food_x, food_y)

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game - Practice 3")
        self.running = True

    def init(self):
        # Инициализация (если у тебя тут что-то было, оставь как было)
        pass

    def run(self):
        # --- ИНТЕГРАЦИЯ ИЗ ПРАКТИКИ №4 ---
        # Вызываем генератор при старте игры
        food_pos = generate_random_food_position()
        print(f"Сгенерированы координаты еды: X={food_pos[0]}, Y={food_pos[1]}")
        
        # Опционально: можно сразу нарисовать еду, чтобы проверить визуально
        # (если хочешь проверить, раскомментируй строчку ниже)
        # pygame.draw.rect(self.screen, (255, 0, 0), (*food_pos, CELL_SIZE, CELL_SIZE))
        # ---------------------------------

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            
            # Очистка экрана (черный цвет)
            self.screen.fill((0, 0, 0))
            
            # --- Если раскомментировал отрисовку выше, она должна быть тут, 
            # чтобы не затиралась очисткой экрана ---
            # pygame.draw.rect(self.screen, (255, 0, 0), (*food_pos, CELL_SIZE, CELL_SIZE))
            
            # Обновление экрана
            pygame.display.flip()

        pygame.quit()