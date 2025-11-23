import pygame
import sys
import random

pygame.init()

screen = pygame.display.set_mode((500,500))
screen.fill((0,0,0))
clock = pygame.time.Clock() 

class Circle:
    def __init__(self):
        self.x = random.randint (50, 450)
        self.y = random.randint (0, 255)
        self.color_1 = random.randint (0,200)
        self.color_2 = random.randint (0,200)
        self.color_3 = random.randint (0,200)
        self.circle_diameter = random.randint(30,60)
        self.velocity = 0
        self.x_change = 0
        self.jumped = False
        self.grabbed = False
        self.rigid = False
        self.rapid_change = False
        self.prev_touching_grabbed = False

    def jump(self):
        if self.jumped==False:
            self.velocity = random.randint (-80,-25 )
            self.x_change = random.randint(-5, 5)
            self.jumped = True
            self.rigid = False


    def update(self,circles):
        if self.grabbed is not True:
            if self.jumped or not self.jumped:
                for other_circle in circles:
                    if not self is other_circle:
                        if ((self.x - other_circle.x)**2 + (self.y - other_circle.y)**2)**0.5 < self.circle_diameter//2 + other_circle.circle_diameter//2:
                            overlap = (self.circle_diameter//2 + other_circle.circle_diameter//2) - (((self.x - other_circle.x)**2 + (self.y - other_circle.y)**2)**0.5)

                            dx = self.x - other_circle.x
                            dy = self.y - other_circle.y

                            distance = ((dx)**2+(dy)**2)**0.5

                            if distance != 0:
                                dx /= distance
                                dy /= distance

                            else:  
                                dx = random.choice([-1, 1])
                                dy = random.choice([-1, 1])

                            self.x += dx * overlap//2
                            other_circle.x -= dx * overlap//2

                            self.y += dy * overlap//2
                            other_circle.y -= dy * overlap//2


                        min_dist = self.circle_diameter//2 + other_circle.circle_diameter//2
                        dist = ((self.x - other_circle.x)**2 + (self.y - other_circle.y)**2)**0.5
                        overlap = min_dist - dist

                        if dist <= min_dist:
                            if self.jumped == True:
                                if other_circle.rigid:
                                    self.y -= overlap
                                    self.rigid = True
                                    self.jumped = False
                                
            if self.jumped:
                self.velocity += 5
                self.y += self.velocity
                self.x += self.x_change
                self.x_change *= 0.95
                

            if self.y > 450:
                self.y = 450
                self.rigid = True
                self.velocity = 0
                self.x_change *= 0.8
                self.x_change = 0
            
            if self.jumped and self.y == 450:
                self.rigid = False
                
            if self.x > 500:
                self.x = 500
                self.x_change *= -0.5

            if self.x < 0:
                self.x = 0 
                self.x_change *= -0.5


    def in_air(self, circles):
        
        touching_grabbed = False
        prev_touching_grabbed = False

        for other_circle in circles:

            if not self is other_circle:
                distance = ((self.x - other_circle.x)**2 + (self.y - other_circle.y)**2)**0.5
                length = self.circle_diameter//2 + other_circle.circle_diameter//2


                if other_circle.grabbed and distance <= length:
                    touching_grabbed = True
                    prev_touching_grabbed = True
                    self.rigid = False
                    break
                
                
        if not self.rigid:
            if not self.grabbed:
                if not self.jumped:
                     
                    min_dist = self.circle_diameter//2 + other_circle.circle_diameter//2
                    dist = ((self.x - other_circle.x)**2 + (self.y - other_circle.y)**2)**0.5
                    overlap = min_dist - dist
                    

                    if dist <= min_dist or min_dist - dist < 5:
                        if prev_touching_grabbed == True:
                            if other_circle.rigid:
                                self.velocity += 1
                                self. y += self.velocity
                                self.x -= overlap
                                self.rigid = True
                                prev_touching_grabbed = False
                                self.jumped = False
                
                    
                 
            
        if touching_grabbed == True:
                self.rigid = False
                
                dx = self.x - other_circle.x
                dy = self.y - other_circle.y

                distance = ((dx)**2 + (dy)**2)**0.5
                length = self.circle_diameter//2 + other_circle.circle_diameter//2
                overlap = length - distance
                
                dx /= distance
                
                if self.x > other_circle.x and other_circle.grabbed == True:
                    if overlap > 0:
                        self.x += dx * overlap
                
                else: 
                    if overlap > 0:
                        self.x -= dx * overlap

                
        if self.y > 450:
            self.y = 450
            self.velocity = 0
            self.x_change *= 0.8
            self.x_change = 0
            self.jumped = False
            
        

    def draw(self):
           pygame.draw.circle(screen, (self.color_1,self.color_2,self.color_3), (self.x,self.y), self.circle_diameter//2)

num_of_circle = 50



circles = [Circle() for _ in range(num_of_circle)]

grabbed_circle = None

while True:
    mouse_x, mouse_y = pygame.mouse.get_pos()
    screen.fill((0,0,0))
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    
        if event.type == pygame.MOUSEBUTTONDOWN:
            for circle in circles:
                circle.jump()

                if (((mouse_x - circle.x)**2 + (mouse_y - circle.y)**2)**0.5) <= circle.circle_diameter//2:
                    grabbed_circle = circle
                    grabbed_circle.grabbed = True
                    grabbed_circle.velocity = 0
                    break


        if event.type == pygame.MOUSEBUTTONUP:

            if grabbed_circle:
                grabbed_circle.grabbed = False 
                grabbed_circle.jump()
                grabbed_circle = None
        
    if grabbed_circle:
        grabbed_circle.x = mouse_x
        grabbed_circle.y = mouse_y

    for circle in circles:
        circle.in_air(circles)
        circle.update(circles)
        circle.draw()

    pygame.display.flip()
    
    clock.tick(30)