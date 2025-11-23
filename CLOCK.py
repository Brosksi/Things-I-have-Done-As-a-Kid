import pygame
import sys
from datetime import datetime
import math

pygame.init()


screen = pygame.display.set_mode((500, 500))
screen.fill((129,128,128))
clock = pygame.time.Clock() 


class CLOCK:

    def __init__(self):
        self.x, self.y = screen.get_width()//2, screen.get_height()//2
        self.clock_col1 = 0
        self.clock_col2 = 0
        self.clock_col3 = 0
        self.angle = 0
        
        self.ini_mouse_x = 0
        self.ini_mouse_y = 0
        
        self.fini_mouse_x = 0
        self.fini_mouse_y = 0
        
        
        self.hour = 0
        self.minutes = 0
        self.seconds = 0
        
        self.clock_color1 = 255
        self.clock_color2 = 255
        self.clock_color3 = 255
    
        
        self.time_font_size = 36
        self.sec_handle_length = 90
        self.min_handle_length = 75
        self.hour_handle_length = 60
        
        self.font = pygame.font.Font(None, self.time_font_size)
        
        self.numbers = {i: self.font.render(str(i), True, (0,0,0)) for i in range (1, 13)}
        
        self.mouse_x = 0 
        self.mouse_y = 0
        
        self.circle_num_ting = 20
        

        
        self.circle_length = 300
        self.circle_height = 300
        
    def specific_time(self, current_time):
        self.hour = current_time.hour % 12
        self.seconds = current_time.second
        self.minutes = current_time.minute
        


        
    def draw(self):
        
        self.angle -= 6 
        
        pygame.draw.ellipse(screen, (self.clock_col1,self.clock_col2,self.clock_col3), (self.x - (self.circle_length+10)//2 ,self.y - (self.circle_height+10)//2, self.circle_length + 10 , self.circle_height+ 10 ))
        pygame.draw.ellipse(screen, (self.clock_color1,self.clock_color2,self.clock_color3), (self.x - (self.circle_length)//2 ,self.y - (self.circle_height)//2, self.circle_length , self.circle_height ))



        for i in range (1,13):
            num_angle = math.radians (-1*(30 * i - 90))
            num_x = self.x + (self.circle_length//2 - self.circle_num_ting)*(math.cos(num_angle))
            num_y = self.y - (self.circle_height//2 - self.circle_num_ting)*(math.sin(num_angle))
            screen.blit(self.numbers[i], self.numbers[i].get_rect(center = (num_x, num_y)))
            
            
        sec_angle = math.radians( 6 * self.seconds - 90)
        min_angle = math.radians( 6 * self.minutes - 90)
        hour_angle = math.radians (30 * self.hour + 0.5 * self.minutes - 90)
        
    
        
        self.draw_line (sec_angle, self.sec_handle_length, (255, 0, 0), 3)
        self.draw_line (min_angle, self.min_handle_length, (0, 0, 255), 6)
        self.draw_line (hour_angle, self.hour_handle_length, (0, 0, 0), 9)
        pygame.draw.ellipse(screen, (0,0,0), (self.x - (self.circle_length//60)//2 ,self.y - (self.circle_height//60)//2, self.circle_length//60, self.circle_height//60))
        
        
    def draw_line (self, angle, length, color, width):
        end_x = self.x + length * math.cos(angle)
        end_y = self.y + length  * math.sin(angle)
        
        pygame.draw.line(screen, color, (self.x, self.y), (end_x, end_y), width )
        
        
        
    def check_zoom(self,event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 4:
                self.circle_length += 4
                self.circle_height += 4
                self.sec_handle_length += 1
                self.min_handle_length += 1
                self.hour_handle_length += 1
                self.time_font_size += 1
                
                self.circle_length = min(self.circle_length, 444)
                self.circle_height = min(self.circle_height, 444)
                self.sec_handle_length = min(self.sec_handle_length, 126)
                self.min_handle_length = min( self.min_handle_length, 111)
                self.hour_handle_length = min( self.hour_handle_length, 96)
                self.time_font_size = min( self.time_font_size, 40)
                self.circle_num_ting = min(self.circle_num_ting, 50)
            
                
                        
                    
                
            elif event.button == 5:  # Scroll Down
                self.circle_length -= 4
                self.circle_height -= 4
                self.sec_handle_length -= 1
                self.min_handle_length  -= 1
                self.hour_handle_length -= 1
                self.time_font_size -= 1
                
    
                
                self.circle_length = max(self.circle_length, 196)
                self.circle_height = max(self.circle_height, 196)
                self.sec_handle_length = max(self.sec_handle_length, 64)
                self.min_handle_length = max( self.min_handle_length, 49)
                self.hour_handle_length = max( self.hour_handle_length, 34)
                self.time_font_size = max( self.time_font_size, 30)
                self.circle_num_ting = max(self.circle_num_ting, 13)
                
        
        
        self.font = pygame.font.Font(None, self.time_font_size)
        self.numbers = {i: self.font.render(str(i), True, (0, 0, 0)) for i in range(1, 13)}
        
        
    
    
        
        
        
        
        
            
        
        
    
tick = CLOCK()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            pygame.quit()
            sys.exit()
            
        tick.check_zoom(event)


    
    current_time = datetime.now().time()
    
    
    tick.draw()
    tick.specific_time(current_time)
    
    clock.tick(240)
    pygame.display.flip()
    screen.fill((128,128,128))

            