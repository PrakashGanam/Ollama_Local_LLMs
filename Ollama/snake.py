import importlib
import sys
import random

try:
    pygame = importlib.import_module("pygame")
except ModuleNotFoundError as exc:
    if exc.name == "pygame":
        raise SystemExit("Pygame is required. Install it with: python -m pip install pygame") from exc
    raise

# Game variables
block_size = 20
fps = 10
screen_width = 800
screen_height = 600
background_color = (0, 0, 0)
snake_color = (255, 0, 0)
food_color = (0, 255, 0)

class SnakeGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((screen_width, screen_height))
        pygame.display.set_caption('Snake Game')
        self.clock = pygame.time.Clock()
        self.snake = [(200, 200), (220, 200), (240, 200)]
        self.direction = 'RIGHT'
        self.food = self.generate_food()

    def generate_food(self):
        return (random.randrange(0, screen_width - block_size) // block_size * block_size,
                random.randrange(0, screen_height - block_size) // block_size * block_size)

    def draw_snake(self):
        for pos in self.snake:
            pygame.draw.rect(self.screen, snake_color, (pos[0], pos[1], block_size, block_size))

    def draw_food(self):
        pygame.draw.rect(self.screen, food_color, (self.food[0], self.food[1], block_size, block_size))

    def update_snake(self):
        head = self.snake[-1]
        if self.direction == 'RIGHT':
            new_head = (head[0] + block_size, head[1])
        elif self.direction == 'LEFT':
            new_head = (head[0] - block_size, head[1])
        elif self.direction == 'UP':
            new_head = (head[0], head[1] - block_size)
        elif self.direction == 'DOWN':
            new_head = (head[0], head[1] + block_size)

        self.snake.append(new_head)
        if self.snake[-1] == self.food:
            self.food = self.generate_food()
        else:
            self.snake.pop(0)

    def check_collision(self):
        head = self.snake[-1]
        if (head[0] < 0 or head[0] >= screen_width or
            head[1] < 0 or head[1] >= screen_height or
            head in self.snake[:-1]):
            return True
        return False

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP and self.direction != 'DOWN':
                        self.direction = 'UP'
                    elif event.key == pygame.K_DOWN and self.direction != 'UP':
                        self.direction = 'DOWN'
                    elif event.key == pygame.K_LEFT and self.direction != 'RIGHT':
                        self.direction = 'LEFT'
                    elif event.key == pygame.K_RIGHT and self.direction != 'LEFT':
                        self.direction = 'RIGHT'

            self.screen.fill(background_color)
            self.draw_snake()
            self.draw_food()
            self.update_snake()
            if self.check_collision():
                print("Game Over!")
                break

            pygame.display.update()
            self.clock.tick(fps)

        pygame.quit()

if __name__ == "__main__":
    game = SnakeGame()
    game.run()