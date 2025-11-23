from datetime import datetime
import pygame

# Initialize Pygame and set up screen
pygame.font.init()
screen = pygame.display.set_mode((300, 500))
clock = pygame.time.Clock()

# Get the day of the week
today = datetime.today()
day_of_week = today.weekday()
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
weekday = days[day_of_week]

# Fonts
font3 = pygame.font.SysFont("Comic Sans MS", 60)
font2 = pygame.font.SysFont("Comic Sans MS", 15)
font = pygame.font.SysFont("Comic Sans MS", 30)

# Pre-render static text (day of the week and "today is")
text = font.render(weekday, True, (255, 0, 0))
text2 = font2.render("Today is", True, (255, 0, 0))

# Text positions
textRect = text.get_rect()
textRect2 = text2.get_rect()
textRect3 = None  # Placeholder for dynamic time

textRect.center = (300 // 2, 500 // 2)
textRect2.center = (300 // 2, (500 // 2) - 30)

# Main loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Get the current time
    now = datetime.now()
    hour = now.hour
    minute = now.minute

    # Update the rendered time dynamically
    text3 = font3.render(f"{hour:02}:{minute:02}", True, (255, 0, 0))
    textRect3 = text3.get_rect(center=(300 // 2, (500 // 2) - 150))

    # Drawing on screen
    screen.fill((255, 255, 255))  # Clear the screen
    screen.blit(text, textRect)   # Render day of the week
    screen.blit(text2, textRect2)  # Render "today is"
    screen.blit(text3, textRect3)  # Render current time

    pygame.display.flip()  # Update display
    clock.tick(1)  # Limit to 1 FPS for consistent time updates

pygame.quit()
