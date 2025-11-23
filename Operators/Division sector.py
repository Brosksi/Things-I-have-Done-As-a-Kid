import pygame
import sys
import random
import time

def start():
    pygame.init()
    font = pygame.font.Font(None, 50)
    screen = pygame.display.set_mode((800, 500))
    screen.fill((0, 0, 0))

    class Division:
        def __init__(self):
            self.num1 = random.randint(1, 9999)
            self.num2 = random.randint(1, 9999)
            while self.num1 % self.num2 != 0:
                self.num1 = random.randint(1, 9999)
                self.num2 = random.randint(1, 9999)
                self.answer = self.num1 // self.num2

    logic = Division()
    shown_question = (f"what is {logic.num1} ÷ {logic.num2}: ")
    user_input = ""

    while True:
        font = pygame.font.Font(None, 50)
        font2 = pygame.font.Font(None, 40)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    user_input = user_input[:-1]
                elif event.key == pygame.K_RETURN:

                    try:
                        user_input = int(user_input)
                        if user_input == logic.answer:
                            screen.fill((0,0,0))
                            text4 = font.render("nice", True,(250, 255, 255))
                            screen.blit( text4, (370,230))
                            pygame.display.flip()
                            time.sleep(2)
                            start()
                        else:
                            screen.fill((0,0,0))
                            text3 = font2.render(f"No, the real answer is {logic.answer}", True, (255, 255, 255))
                            screen.blit(text3, (220,220))
                            pygame.display.flip()
                            time.sleep(2)
                            start()
                    except ValueError:
                        pass
                else:
                    user_input += event.unicode

        screen.fill((0, 0, 0))
        text = font.render(shown_question, True, (255, 255, 0))
        text2 = font.render(user_input, True, (255, 255, 0))
        screen.blit(text, (100, 220))
        screen.blit(text2, (450, 220))
        pygame.display.flip()

start()
