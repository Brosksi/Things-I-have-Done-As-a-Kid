import turtle
import time
import random
import colorsys

# Initialize turtle
t = turtle.Turtle()
ts = turtle.Screen()
ts.tracer(0)
t.speed(0)

# Get dynamic color using color gradients
def get_dynamic_color(index, total):
    hue = index / total
    rgb = colorsys.hsv_to_rgb(hue, 1.0, 1.0)
    return f'#{int(rgb[0]*255):02x}{int(rgb[1]*255):02x}{int(rgb[2]*255):02x}'

# Count the number of ones in a binary number
def count_ones(num):
    return bin(num).count('1')

# Draw square shape for simplicity
def draw_sq(x, y, clr):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.fillcolor(clr)
    t.begin_fill()
    for _ in range(4):
        t.forward(20)
        t.left(90)
    t.end_fill()
    t.penup()

# Get custom binary pattern or fallback to numeric input
try:
    custom_pattern = input("Enter an 8-bit binary pattern (e.g., 11001100): ")
    pattern = int(custom_pattern, 2)
except ValueError:
    pattern = int(input('Enter a number between 0 and 255: '))

style = int(input('Choose style (0-7): '))

# Loop to display and animate patterns
for cnt in range(100):
    ts.bgcolor(['lightblue', 'lightgreen', 'pink', 'orange'][count_ones(pattern) % 4])

    if style == 0:
        pattern = (pattern << 2) & 0xFF or 0b00000011
    elif style == 1:
        pattern = (pattern >> 2) | ((pattern & 0b11) << 6)
    elif style == 2:
        pattern = pattern ^ 0xFF
    elif style == 3:
        pattern = (pattern | (1 << (cnt % 8))) & 0xFF
    elif style == 4:
        pattern = (pattern << 1) & 0xFF | ((pattern & 0b10000000) >> 7)
    elif style == 5:
        pattern = (pattern >> 1) | ((pattern & 1) << 7)
    elif style == 6:
        pattern = (pattern ^ (1 << (cnt % 8))) & 0xFF
    elif style == 7:
        pattern = random.randint(0, 255)

    t.clear()
    t.goto(-100, 60)
    t.write(f'Pattern: {bin(pattern)[2:].zfill(8)}', font=("Arial", 16, "bold"))

    ts.tracer(0)
    for kk in range(8):
        b = (pattern & (1 << kk)) >> kk
        dynamic_color = get_dynamic_color(kk, 8)
        t.goto(100 - 40 * kk, 40)
        t.write(f'b{kk}')
        if b == 1:
            draw_sq(100 - 40 * kk, 0, dynamic_color)
        else:
            draw_sq(100 - 40 * kk, 0, 'white')

    if pattern == 0b10101010:
        t.goto(0, -60)
        t.write("Special Pattern Detected!", align="center", font=("Arial", 20, "bold"))

    if cnt % 2 == 0:
        ts.update()
        
    if cnt % 10 == 0:
        ts.bgcolor(random.choice(['red', 'blue', 'green', 'purple', 'yellow']))

    ts.update()
    time.sleep(0.5)

    if cnt == 50:
        style = int(input("Choose a new style (0-7): "))

# Additional shifting effect
x = 7 << 5
for _ in range(5):
    x = x >> 1
    for kk in range(8):
        b = (x & (1 << kk)) >> kk
        dynamic_color = get_dynamic_color(kk, 8)
        if b == 1:
            draw_sq(0 - 20 * kk, -40, dynamic_color)
        else:
            draw_sq(0 - 20 * kk, -40, 'white')
    ts.update()
    time.sleep(0.5)

# Close on click
ts.mainloop()