import pygame
import math

# Initialize Pygame
pygame.init()

# Screen dimensions
screen = pygame.display.set_mode((800, 600))

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Circle and rectangle properties
circle_center = (400, 300)
circle_radius = 50
rect_pos = (300, 200)
rect_width, rect_height = 150, 100

def is_circle_rect_colliding(circle_center, circle_radius, rect_pos, rect_width, rect_height):
    cx, cy = circle_center
    rx, ry = rect_pos
    
    # Find the closest point on the rectangle to the circle
    closest_x = max(rx, min(cx, rx + rect_width))
    closest_y = max(ry, min(cy, ry + rect_height))
    
    # Calculate the distance between the circle's center and this closest point
    distance = math.sqrt((closest_x - cx) ** 2 + (closest_y - cy) ** 2)
    
    # If the distance is less than or equal to the circle's radius, there's a collision
    return distance <= circle_radius

# Main game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # Clear the screen
    screen.fill(WHITE)
    
    # Draw the rectangle and circle
    pygame.draw.rect(screen, RED, (*rect_pos, rect_width, rect_height))
    pygame.draw.circle(screen, BLUE, circle_center, circle_radius)
    
    # Check for collision
    if is_circle_rect_colliding(circle_center, circle_radius, rect_pos, rect_width, rect_height):
        print("Collision detected!")
    
    # Update the display
    pygame.display.flip()

# Quit Pygame
pygame.quit()
