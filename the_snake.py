
import random

import pygame

SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE


UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)


BOARD_BACKGROUND_COLOR = (0, 0, 0)
BORDER_COLOR = (93, 216, 228)
APPLE_COLOR = (255, 0, 0)
SNAKE_COLOR = (0, 255, 0)

SPEED = 3


screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)


pygame.display.set_caption('Змейка')


clock = pygame.time.Clock()


class GameObject():
    """Базовый класс для игровых объектов."""

    def __init__(self, position=(20, 240), body_color=None):
        self.position = position
        self.body_color = body_color
        self.position = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

    def draw(self):
        """Отрисовка объектов на экране."""
        pass


class Snake(GameObject):
    """Класс Snake (наследуется от GameObject):
    хранит сегменты змеи,
    отвечает за движение и изменение направления движения,
    отрисовка змеи на экране
    """

    def __init__(self, start_position=(20, 240), body_color=SNAKE_COLOR):
        super().__init__(position=start_position, body_color=body_color)
        self.length = 1
        self.positions = [start_position]
        self.direction = RIGHT
        self.next_direction = None
        self.last = None

    def move(self):
        """Обновление координат всех сегментов змейки
        и удаление последнего сегмента.
        """
        current_position = self.get_head_position()
        if self.direction == UP:
            new_position = (current_position[0],
                            current_position[1] - GRID_SIZE)
        elif self.direction == DOWN:
            new_position = (current_position[0],
                            current_position[1] + GRID_SIZE)
        elif self.direction == LEFT:
            new_position = (current_position[0] - GRID_SIZE,
                            current_position[1])
        elif self.direction == RIGHT:
            new_position = (current_position[0] + GRID_SIZE,
                            current_position[1])

        self.positions.insert(0, new_position)
        new_length = len(self.positions) - 1

        if new_length > self.length:
            self.last = self.positions[new_length]
            self.positions.pop()

    def reset(self):
        """Возвращает змею в начальное состояние - в центр поля."""
        self.length = 1
        self.positions = [(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]
        self.direction = RIGHT
        self.next_direction = None

    def draw(self):
        """Отрисовка змеи на игровом поле."""
        for position in self.positions[:-1]:
            rect = (pygame.Rect(position, (GRID_SIZE, GRID_SIZE)))
            pygame.draw.rect(screen, self.body_color, rect)
            pygame.draw.rect(screen, BORDER_COLOR, rect, 1)
        head_rect = pygame.Rect(self.positions[0], (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, head_rect)
        pygame.draw.rect(screen, BORDER_COLOR, head_rect, 1)
        if self.last:
            last_rect = pygame.Rect(self.last, (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(screen, BOARD_BACKGROUND_COLOR, last_rect)

    def get_head_position(self):
        """Получает координаты головы змейки."""
        return self.positions[0]

    def update_direction(self):
        """Обновляет текущее направление движения змеи."""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None


class Apple(GameObject):
    """Класс Apple (наследуется от GameObject)."""

    def __init__(self):
        super().__init__(position=(20, 0), body_color=APPLE_COLOR)
        self.body_color = APPLE_COLOR
        self.randomize_position()

    def randomize_position(self):
        """Случайные координаты яблока."""
        pos_x = random.randrange(0, SCREEN_WIDTH, GRID_SIZE)
        pos_y = random.randrange(0, SCREEN_HEIGHT, GRID_SIZE)
        self.position = (pos_x, pos_y)

    def draw(self):
        """Отрисовка яблока на игровом поле."""
        rect = pygame.Rect(self.position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, rect)
        pygame.draw.rect(screen, BORDER_COLOR, rect, 1)


def handle_keys(game_object):
    """Функция обработки действий пользователя:
    выход из игры и нажатие стрелок вверх, вниз, влево, вправо.
    """
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and game_object.direction != DOWN:
                game_object.next_direction = UP
            elif event.key == pygame.K_DOWN and game_object.direction != UP:
                game_object.next_direction = DOWN
            elif event.key == pygame.K_LEFT and game_object.direction != RIGHT:
                game_object.next_direction = LEFT
            elif event.key == pygame.K_RIGHT and game_object.direction != LEFT:
                game_object.next_direction = RIGHT


def main():
    """Функция игры: инициализация игры и объектов, основной игровой цикл."""
    pygame.init()
    apple = Apple()
    snake = Snake((20, 240), SNAKE_COLOR)

    running = True
    while running:
        """Основной игровой цикл: обработка выхода из игры, обновление экрана,
        обработка ввода пользователя, движение змейки, телепортация,
        проверка столкновения с яблоком, проверка столкновения змейки
        с собой, отрисовка.
        """

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        screen.fill(BOARD_BACKGROUND_COLOR)
        clock.tick(SPEED)

        handle_keys(snake)
        snake.update_direction()
        snake.move()

        head_x, head_y = snake.get_head_position()
        new_head_x = head_x % SCREEN_WIDTH
        new_head_y = head_y % SCREEN_HEIGHT
        snake.positions[0] = (new_head_x, new_head_y)

        if snake.get_head_position() == apple.position:
            snake.length += 1
            apple.randomize_position()

        if snake.get_head_position() in snake.positions[1:]:
            snake.reset()
            running = True

        apple.draw()
        snake.draw()
        pygame.display.update()

    pygame.quit()


if __name__ == '__main__':
    main()
