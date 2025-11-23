import pygame
import sys
import time
import random

pygame.init()
font = pygame.font.Font(None, 50)
font2 = pygame.font.Font(None, 35)
screen = pygame.display.set_mode((800,500))
screen.fill((0,0,0))



class Start:

    def __init__(self):
        self.mult_text = font2.render("Multiplication", True, (0, 0, 0))
        self.div_text = font2.render("Division", True, (0, 0, 0))
        self.add_text = font2.render("Addition", True, (0,0,0))
        self.subt_text = font2.render("Subtraction", True, (0,0,0))
        self.text = font.render("Choose your path",True,(255,255,255))

        self.mult_rect = self.mult_text.get_rect(center=(150, 300))
        self.div_rect = self.div_text.get_rect(center=(650,300))
        self.add_rect = self.add_text.get_rect(center=(400,300))
        self.subt_rect = self.subt_text.get_rect(center = (400,400))

        self.mult_box_rect = self.mult_rect.inflate(20, 20)
        self.div_box_rect = self.div_rect.inflate(100, 20)
        self.add_box_rect = self.add_rect.inflate(100,20)
        self.subt_box_rect = self.add_rect.inflate(20,20)


    def resize_boxes(self, mouse_pos):

        if self.mult_rect.collidepoint(mouse_pos):
            self.mult_box_rect = self.mult_rect.inflate(40, 40)
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.mult_rect.collidepoint(mouse_pos):
                    def start():
                        pygame.init()
                        font = pygame.font.Font(None, 50)
                        screen = pygame.display.set_mode((800, 500))
                        screen.fill((0, 0, 0))

                        class Main:
                            x1 = random.randint(11, 99)
                            x2 = random.randint(11, 99)
                            answer = x1 * x2

                        logic = Main()
                        shown_question = (f"what is {logic.x1} x {logic.x2}: ")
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
                                                screen.fill((0, 0, 0))
                                                text4 = font.render("nice", True, (250, 255, 255))
                                                screen.blit(text4, (370, 230))
                                                pygame.display.flip()
                                                time.sleep(2)
                                                start()
                                            else:
                                                screen.fill((0, 0, 0))
                                                text3 = font2.render(f"No, the real answer is {logic.answer}", True,
                                                                     (255, 255, 255))
                                                screen.blit(text3, (220, 220))
                                                pygame.display.flip()
                                                time.sleep(2)
                                                start()
                                        except ValueError:
                                            # Handle the case when the input is not a valid integer
                                            pass
                                    else:
                                        user_input += event.unicode

                            screen.fill((0, 0, 0))
                            text = font.render(shown_question, True, (255, 255, 0))
                            text2 = font.render(user_input, True, (255, 255, 0))
                            screen.blit(text, (100, 220))
                            screen.blit(text2, (370, 220))
                            pygame.display.flip()

                    start()
        else:
            self.mult_box_rect = self.mult_rect.inflate(20, 20)



        if self.div_rect.collidepoint(mouse_pos):
            self.div_box_rect = self.div_rect.inflate(150, 40)
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.div_rect.collidepoint(mouse_pos):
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
                                                screen.fill((0, 0, 0))
                                                text4 = font.render("nice", True, (250, 255, 255))
                                                screen.blit(text4, (370, 230))
                                                pygame.display.flip()
                                                time.sleep(2)
                                                start()
                                            else:
                                                screen.fill((0, 0, 0))
                                                text3 = font2.render(f"No, the real answer is {logic.answer}", True,
                                                                     (255, 255, 255))
                                                screen.blit(text3, (220, 220))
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
        else:
            self.div_box_rect = self.div_rect.inflate(100, 20)



        if self.add_rect.collidepoint(mouse_pos):
            self.add_box_rect = self.add_rect.inflate(150, 40)
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.add_rect.collidepoint(mouse_pos):
                    def start():
                        pygame.init()
                        font = pygame.font.Font(None, 50)
                        screen = pygame.display.set_mode((800, 500))
                        screen.fill((0, 0, 0))

                        class Main:
                            x1 = random.randint(100, 9999)
                            x2 = random.randint(100, 9999)
                            answer = x1 + x2

                        logic = Main()
                        shown_question = (f"what is {logic.x1} + {logic.x2}: ")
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
                                                screen.fill((0, 0, 0))
                                                text4 = font.render("nice", True, (250, 255, 255))
                                                screen.blit(text4, (370, 230))
                                                pygame.display.flip()
                                                time.sleep(2)
                                                start()
                                            else:
                                                screen.fill((0, 0, 0))
                                                text3 = font2.render(f"No, the real answer is {logic.answer}", True,
                                                                     (255, 255, 255))
                                                screen.blit(text3, (220, 220))
                                                pygame.display.flip()
                                                time.sleep(2)
                                                start()
                                        except ValueError:
                                            # Handle the case when the input is not a valid integer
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
        else:
            self.add_box_rect = self.add_rect.inflate(100, 20)



        if self.subt_rect.collidepoint(mouse_pos):
            self.subt_box_rect = self.subt_rect.inflate(150, 40)

            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.subt_rect.collidepoint(mouse_pos):
                    def start():
                        pygame.init()
                        font = pygame.font.Font(None, 50)
                        screen = pygame.display.set_mode((800, 500))
                        screen.fill((0, 0, 0))

                        class Main:
                            x1 = random.randint(1, 9999)
                            x2 = random.randint(1, 9999)
                            answer = x1 - x2

                        logic = Main()
                        shown_question = (f"what is {logic.x1} - {logic.x2}: ")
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
                                                screen.fill((0, 0, 0))
                                                text4 = font.render("nice", True, (250, 255, 255))
                                                screen.blit(text4, (370, 230))
                                                pygame.display.flip()
                                                time.sleep(2)
                                                start()
                                            else:
                                                screen.fill((0, 0, 0))
                                                text3 = font2.render(f"No, the real answer is {logic.answer}", True,
                                                                     (255, 255, 255))
                                                screen.blit(text3, (220, 220))
                                                pygame.display.flip()
                                                time.sleep(2)
                                                start()
                                        except ValueError:
                                            # Handle the case when the input is not a valid integer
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
        else:
            self.subt_box_rect = self.subt_rect.inflate(50, 20)



    def show(self):
        mouse_pos = pygame.mouse.get_pos()
        self.resize_boxes(mouse_pos)
        pygame.draw.rect(screen, (255, 255, 0), self.mult_box_rect)
        pygame.draw.rect(screen, (255, 255, 0), self.div_box_rect)
        pygame.draw.rect(screen, (255, 255, 0), self.add_box_rect)
        pygame.draw.rect(screen, (255, 255, 0), self.subt_box_rect)

        screen.blit(self.mult_text, self.mult_rect)
        screen.blit(self.div_text, self.div_rect)
        screen.blit(self.add_text, self.add_rect)
        screen.blit(self.subt_text, self.subt_rect)
        screen.blit(self.text,(250,100))
        pygame.display.flip()



start = Start()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    screen.fill((0,0,0))

    start.show()


