import pygame
from enum import Enum
from random import random

pygame.init()
SIZE = WIDTH, HEIGHT = (1290, 720)

screen = pygame.display.set_mode(SIZE)
clock = pygame.time.Clock()
running = True

FPS = 1
WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
BLUE = (0, 0, 240)
RED = (240, 0, 0)
GREEN = (0, 240, 0)
GRAY = (170, 170, 170)


class Direction(Enum):
    RIGHT = 1
    LEFT = 2
    UP = 3
    DOWN = 4

    @staticmethod
    def get_next_position(pos, direction: 'Direction'):
        match direction:
            case Direction.RIGHT: return (pos[0] + 1, pos[1])
            case Direction.LEFT: return (pos[0] - 1, pos[1])
            case Direction.DOWN: return (pos[0], pos[1] + 1)
            case Direction.UP: return (pos[0], pos[1] - 1)


class Fruit:
    COLOR = RED

    def __init__(self, pos):
        print(f"Fruit Position: {pos}")
        self.pos = self.pos_y, self.pos_x = pos


class Snake:
    INITIAL_SIZE = 3

    def __init__(self, color=BLUE):
        self.color = color
        self.cur_dir = Direction.RIGHT
        self.last_move_dir = Direction.RIGHT
        self.size = Snake.INITIAL_SIZE

    def change_dir(self, dir: Direction):
        horizontal_directions = (Direction.LEFT, Direction.RIGHT)
        vertical_directions = (Direction.UP, Direction.DOWN)

        if self.last_move_dir in horizontal_directions and not (dir in horizontal_directions):
            self.cur_dir = dir

        elif self.last_move_dir in vertical_directions and not (dir in vertical_directions):
            self.cur_dir = dir


class Controller:
    def __init__(self, size):
        self.size = self.w, self.h = size
        self.direction_matrix = []
        if self.h % 2 == 0:
            first_line = \
                [Direction.RIGHT for _ in range(self.w - 1)] + [Direction.DOWN]

            self.direction_matrix.append(first_line)
            for i in range(1, self.h - 1):
                if i % 2:
                    line = [Direction.UP] + [Direction.DOWN] + \
                        [Direction.LEFT] * (self.w - 2)

                else:
                    line = [Direction.UP] + [Direction.RIGHT]*(self.w - 2) + [Direction.DOWN] \


                self.direction_matrix.append(line)

            last_line = [Direction.UP] + [Direction.LEFT] * (self.w - 1)
            self.direction_matrix.append(last_line)

        else:
            print("ODD")
            # first_line = [Direction.RIGHT] * (self.w - 1) + [Direction.DOWN]

            # self.direction_matrix.append(first_line)
            # for _ in range(1, self.h - 1):
            #     if _ % 2:
            #         line = [Direction.RIGHT] * \
            #             (self.w - 2) + [Direction.DOWN] + [Direction.UP]
            #     else:
            #         line = [Direction.DOWN] + [Direction.LEFT]*(self.w - 2) \
            #             + [Direction.UP]

            #     self.direction_matrix.append(line)

            #     last_line = [Direction.RIGHT] * (self.w - 1) + [Direction.UP]
            #     self.direction_matrix.append(last_line)

    def move(self, cur_pos):
        # print(
        #     f"Current Position: {cur_pos} Direction: {self.direction_matrix[cur_pos[1]][cur_pos[0]]}")
        return self.direction_matrix[cur_pos[1]][cur_pos[0]]


class Game:

    SQUARE_SIZE = 30
    SQUARE_COLOR = GRAY
    FPS = 10

    def __init__(self, size, bg_color, screen, useController=False):
        self.size = size
        self.bg_color = bg_color
        self.screen = screen

        self.w, self.h = size[0] // Game.SQUARE_SIZE, size[1] // Game.SQUARE_SIZE
        self.running = True
        self.clock = pygame.time.Clock()

        self.useController = useController

        if useController:
            self.controller = Controller((self.w, self.h))

        self.new_game()

        print(f"Snake Positions: {self.snake_pos}")

        print(
            f"Height {self.h} Width: {self.w}")

    def new_game(self):

        self.snake = Snake()
        snake_head_pos = (self.w // 2, self.h // 2)
        self.snake_pos = [(snake_head_pos[0] - i, snake_head_pos[1])
                          for i in range(self.snake.size)]

        self.matrix = [[0 if not (j, i) in self.snake_pos else 1 for j in range(
            self.w)] for i in range(self.h)]

        fruit_pos = self.spawn_fruit_pos()
        self.fruit = Fruit(fruit_pos)
        self.game_over = False
        self.score = 0

    def spawn_fruit_pos(self):
        idx = (random() * ((self.w * self.h) - self.snake.size)) // 1
        counter = 0
        fruit_pos = None

        for i in range(self.h):
            for j in range(self.w):
                if counter == idx:
                    fruit_pos = (i, j)
                    return fruit_pos
                if self.matrix[i][j] == 0:
                    counter += 1

        return fruit_pos

    def update(self):
        if self.game_over or self.game_over == None:
            return

        head_x, head_y = self.move()

        # print(f"Postitions: {self.snake_pos}")
        tail = self.snake_pos.pop(-1)
        self.matrix[tail[1]][tail[0]] = 0

        if head_x < 0 or head_y < 0 or head_x >= self.w or head_y >= self.h:
            self.game_over = True
            return

        if self.matrix[head_y][head_x]:
            print(
                f"Collusion: {self.matrix[head_y][head_x]} Head: ({head_x}, {head_y})")
            print(self.matrix)
            self.game_over = True
            return
        self.snake_pos.insert(0, (head_x, head_y))
        self.matrix[head_y][head_x] = 1
        self.snake.last_move_dir = self.snake.cur_dir

        if self.fruit.pos == (head_y, head_x):
            fruit_pos = self.spawn_fruit_pos()
            self.fruit = Fruit(fruit_pos)
            self.snake.size += 1
            self.score += 1
            self.snake_pos.append((tail[0], tail[1]))
            self.matrix[tail[1]][tail[0]] = 1

        if self.count_ones() != self.snake.size:
            print(
                f"Count Ones: {self.count_ones()} Snake Size: {self.snake.size}")

    def count_ones(self):
        counter = 0
        for i in range(len(self.matrix)):
            for j in range(len(self.matrix[i])):
                if self.matrix[i][j]:
                    counter += 1
        return counter

    def move(self):
        head = self.snake_pos[0]
        if self.useController:
            dir = self.controller.move(head)
            new_pos_x, new_pos_y = Direction.get_next_position(head, dir)

        else:

            new_pos_x = head[0] + \
                1 if self.snake.cur_dir == Direction.RIGHT else head[0] - \
                1 if self.snake.cur_dir == Direction.LEFT else head[0]

            new_pos_y = head[1] + \
                1 if self.snake.cur_dir == Direction.DOWN else head[1] - \
                1 if self.snake.cur_dir == Direction.UP else head[1]

        return (new_pos_x, new_pos_y)

    def draw(self):
        screen.fill(self.bg_color)

        # Draw Fruit
        pygame.draw.rect(self.screen, Fruit.COLOR, [
                         self.fruit.pos_x * Game.SQUARE_SIZE, self.fruit.pos_y * Game.SQUARE_SIZE, Game.SQUARE_SIZE, Game.SQUARE_SIZE])

        # Draw Snake
        for i in range(len(self.snake_pos)):
            pos = self.snake_pos[i]
            pygame.draw.rect(self.screen, self.snake.color, [
                             pos[0] * Game.SQUARE_SIZE, pos[1] * Game.SQUARE_SIZE, Game.SQUARE_SIZE, Game.SQUARE_SIZE])

        # print(self.snake_pos)

        # Draw borders
        for i in range(self.h):
            for j in range(self.w):
                pygame.draw.rect(self.screen, Game.SQUARE_COLOR, [j*Game.SQUARE_SIZE,
                                 i*Game.SQUARE_SIZE, Game.SQUARE_SIZE, Game.SQUARE_SIZE], 1)

        pygame.display.flip()

    def game_loop(self):

        while (self.running):
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_w or event.key == pygame.K_UP:
                        self.snake.change_dir(Direction.UP)
                    elif event.key == pygame.K_s or event.key == pygame.K_DOWN:
                        self.snake.change_dir(Direction.DOWN)
                    elif event.key == pygame.K_d or event.key == pygame.K_RIGHT:
                        self.snake.change_dir(Direction.RIGHT)
                    elif event.key == pygame.K_a or event.key == pygame.K_LEFT:
                        self.snake.change_dir(Direction.LEFT)

                    elif event.key == pygame.K_r:
                        self.new_game()

            game.update()
            game.draw()

            self.clock.tick(Game.FPS)


if __name__ == "__main__":
    game = Game(SIZE, BLACK, screen)
    game.game_loop()

    pass
