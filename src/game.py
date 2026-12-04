import random
from src.config import MIN_NUMBER, MAX_NUMBER, MAX_ATTEMPTS
from src.massages import *

class GuessNumberGame:
    def __init__(self):
        self.secret_number = 0
        self.attempts = 0
    
    def generate_number(self):
#        "Генерация случайного числа"
        self.secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)
    
    def check_guess(self, guess):
#        "Проверка числа пользователя"
        self.attempts += 1
        if guess < self.secret_number:
            return TOO_LOW
        elif guess > self.secret_number:
            return TOO_HIGH
        else:
            return WIN
    
    def start(self):
#        "Основной игровой цикл"
        self.generate_number()
        print(WELCOME)
        
        while self.attempts < MAX_ATTEMPTS:
            try:
                user_input = int(input(INPUT_PROMPT))
            except ValueError:
                print(INVALID_INPUT)
                continue
            
            result = self.check_guess(user_input)
            print(result)
            
            if result == WIN:
                return
import sys
import pygame
from src.config import SCREEN_WIDTH, SCREEN_HEIGHT,CELL_SIZE,FOOD_COLOR, FPS
from src.food import generate_random_food_position

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake - Random Food Generator")
        self.clock = pygame.time.Clock()
        self.running = True

        self.food_pos = generate_random_food_position()
        print(f"Сгенерированные координаты еды:{self.food_pos}")

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self):
        pass

    def render(self):
        self.screen.fill((25, 25, 30))
        pygame.draw.rect(self.screen,FOOD_COLOR,(self.food_pos[0], self.food_pos[1], CELL_SIZE, CELL_SIZE))
        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()