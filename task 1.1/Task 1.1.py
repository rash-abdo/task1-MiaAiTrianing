import time

# Function to build a 7-segment style grid for the given gear (digit)
def build_grid(gear):
    # Mapping of digits to their corresponding segments on a 7-segment display
    segments={
        '0': ['A','B','C','D','E','F'],
        '1': ['B','C'],
        '2': ['A','B','G','E','D'],
        '3': ['A','B','C','D','G'],
        '4': ['F','G','B','C'],
        '5': ['A','F','G','C','D'],
        '6': ['A','F','E','D','C','G'],
        '7': ['A','B','C'],
        '8': ['A','B','C','D','E','F','G']
    }

    # Create a 5x4 grid initialized with spaces ' ' to represent the display area
    grid = [[' ' for _ in range(4)] for _ in range(5)]
    
    segment = segments[gear]

    if 'A' in segment:
        for i in range(4):
            grid[0][i] = "#" # Top horizontal segment
    if 'B' in segment:
        for i in [0,1,2]:
            grid[i][3] = "#" # Upper right vertical segment
    if 'C' in segment:
        for i in [2,3,4]:
            grid[i][3] = "#" # Lower right vertical segment
    if 'D' in segment:
        for i in range(4):
            grid[4][i] = "#" # Bottom horizontal segment
    if 'E' in segment:
        for i in [2,3,4]:
            grid[i][0] = "#" # Lower left vertical segment
    if 'F' in segment:
        for i in [0,1,2]:
            grid[i][0] = "#" # Upper left vertical segment
    if 'G' in segment:
        for i in range(4):
            grid[2][i] = "#" # Middle horizontal segment

    return grid

# Function to animate the shifting process by clearing lines and waiting
def animate_shift():
    to_gear = input("what is the next gear, press q to quit: ")
    while not (to_gear.lower() in ['1','2','3','4','5','6','7',"8","0",'q']):
        print("Sorry thats an invalid gear")
        to_gear = input("enter the gear: ")

    # If user wants to quit, simply return and stop animation
    if to_gear.lower() == 'q':
        return
    
    time.sleep(1)
    # Print 5 empty lines to simulate clearing the previous gear display
    for _ in range (5):
        print(''.join([" " for _ in range(4)]))
    time.sleep(1)

    print_grid(to_gear)



# Function to print the 7-segment grid for a given gear
def print_grid(gear):
    grid = build_grid(gear)

    for row in grid:
        print("".join(row))

    animate_shift()



    
gear = input("enter the gear (0-8): ")
while not (gear in ['1','2','3','4','5','6','7',"8","0"]):
    print("Sorry thats an invalid gear")
    gear = input("enter the gear (0-8): ")
print_grid(gear)
