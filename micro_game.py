import os
import sys
import time
import random
import select

# Game setup variables
player_x = 5       # Player starting horizontal position
obstacle_x = random.randint(0, 10) # Obstacle random horizontal position
obstacle_y = 0     # Obstacle starts at the top
score = 0

def draw_screen():
    """This clears the terminal and draws the game frame"""
    os.system('clear')
    print(f"SCORE: {score}")
    print("-" * 12)
    
    # Draw 6 rows of the game map
    for y in range(6):
        row = ""
        for x in range(12):
            if x == player_x and y == 5:
                row += "O"  # Draw Player
            elif x == obstacle_x and y == obstacle_y:
                row += "X"  # Draw Falling Obstacle
            else:
                row += "."  # Draw empty space
        print(row)
    print("-" * 12)
    print("Press 'a' to Left, 'd' to Right, 'q' to Quit")

# Make terminal input reading non-blocking
import tty, termios
fd = sys.stdin.fileno()
old_settings = termios.tcgetattr(fd)
tty.setcbreak(fd)

try:
    while True:
        draw_screen()
        
        # 1. PROCESS INPUT (Check for keyboard press without stopping the game)
        if select.select([sys.stdin], [], [], 0.2)[0]:
            key = sys.stdin.read(1)
            if key == 'a' and player_x > 0:
                player_x -= 1
            elif key == 'd' and player_x < 11:
                player_x += 1
            elif key == 'q':
                break

        # 2. UPDATE GAME LOGIC
        obstacle_y += 1  # Make the obstacle fall down
        
        # If obstacle reaches the bottom row
        if obstacle_y > 5:
            # Check collision
            if obstacle_x == player_x:
                print("\nGAME OVER!")
                break
            else:
                # Player dodged it successfully!
                score += 1
                obstacle_y = 0
                obstacle_x = random.randint(0, 10)

finally:
    # Restore terminal settings back to normal
    termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

