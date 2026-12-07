import os
import sys

# Добавляем корневую папку проекта в пути поиска
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if project_root not in sys.path:
    sys.path.append(project_root)

# Теперь ваши импорты
from game import Game

if __name__ == "__main__":
    # Создаем экземпляр игры и запускаем ее
    game = Game()
    game.run()