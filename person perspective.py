import pygame
import sys
import math

pygame.init()

screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
pygame.mouse.set_visible(False)
clock = pygame.time.Clock()
screen_width = screen.get_width()
screen_height = screen.get_height()

#rect_x = 

background_color = (0, 0, 0)
rect_color = (255, 255, 255)
focus_color = (255, 0, 0)

rect_x, rect_y = 500, 500 
rect_length, rect_width = 200, 200
focus_radius = 10

center_x, center_y = screen_width // 2, screen_height // 2

is_forward = True
gravity = 0.5
is_jumping = False
jump_velocity = 0
jump_height = 15
jump_start_y = 0


def distance_check(center_x, center_y, rect_x, rect_y, rect_length, rect_width):
    return rect_x <= center_x <= rect_x + rect_length and rect_y <= center_y <= rect_y + rect_width

while True:
    pygame.mouse.set_visible(False)
    screen.fill(background_color)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    mouse_x, mouse_y = pygame.mouse.get_pos()
    mouse_delta_x = mouse_x - center_x
    mouse_delta_y = mouse_y - center_y

    pygame.mouse.set_pos(center_x, center_y)

    rect_x += mouse_delta_x * 0.3
    rect_y += mouse_delta_y * 0.3

    keys = pygame.key.get_pressed()
 
    if keys[pygame.K_ESCAPE]:
        pygame.quit()
        sys.exit()

    if keys[pygame.K_w]:
        rect_center_x, rect_center_y = rect_x + (rect_length // 2), rect_y + (rect_width // 2)

        rect_distance_mouse_x = center_x - rect_center_x

        if rect_length < 502 and rect_width < 502:
            if rect_distance_mouse_x < 0:
                if distance_check(center_x, center_y, rect_x, rect_y, rect_length, rect_width):
                    rect_length += 1.5
                    rect_width += 1.5
                else:
                    rect_x -= (rect_distance_mouse_x * 0.01)
                    rect_length += 1.5
                    rect_width += 1.5

            else:
                if distance_check(center_x, center_y, rect_x, rect_y, rect_length, rect_width):
                    rect_length += 1.5
                    rect_width += 1.5
                else:
                    rect_x -= (rect_distance_mouse_x * 0.01)
                    rect_length += 1.5
                    rect_width += 1.5


# for the code i need to develop a limiter on how far left or right my thing can go, so for the max can be -85, and  1322, so these are my limits for the x value
# for this code i need to deveope a limit for the y values as well, so for the y value the absolute maximum has to be 

    if keys[pygame.K_s]:
        rect_length = max(100, rect_length - 2.5)
        rect_width = max(100, rect_width - 2.5)

    if keys[pygame.K_a]:
        rect_x += 5

    if keys[pygame.K_d]:
        rect_x -= 5


    if keys[pygame.K_SPACE] and not is_jumping:
        ground_level = rect_y + rect_width
        is_jumping = True
        jump_velocity = jump_height
        jump_start_y = rect_y

    if is_jumping:
        rect_y += jump_velocity
        jump_velocity -= gravity

        if rect_y + rect_width <= ground_level:
            rect_y = ground_level - rect_width
            is_jumping = False
            jump_velocity = 0

    pygame.draw.rect(screen, rect_color, (rect_x, rect_y, rect_length, rect_width))
    pygame.draw.circle(screen, focus_color, (center_x, center_y), focus_radius)
    print(rect_y)

    pygame.display.flip()
    clock.tick(60)
