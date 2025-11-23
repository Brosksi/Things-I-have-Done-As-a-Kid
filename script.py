import cv2
import pygame
import numpy as np
import sys


pygame.init()


cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Could not open camera.")
else:
    print("Camera is ready.")


screen_width = 1000
screen_height = 1000
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Camera Feed")

while True:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    
    ret, frame = cap.read()
    if not ret:
        print("Failed to capture frame")
        break


    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)


    frame_rgb = np.rot90(frame_rgb)


    frame_surface = pygame.surfarray.make_surface(frame_rgb)


    screen.blit(frame_surface, (0, 0))
    pygame.display.update()


cap.release()
cv2.destroyAllWindows()
