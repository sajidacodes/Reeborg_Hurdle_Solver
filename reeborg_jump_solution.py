# This code solves a Reeborg's World maze by defining custom functions turn_right() and jump().
# The jump() function allows Reeborg to navigate hurdles in the maze efficiently.

def turn_right():
    turn_left()
    turn_left()
    turn_left()
    
def jump():
    move()
    turn_left()
    move()
    turn_right()
    move()
    turn_right()
    move()
    turn_left()
for i in range(6):
    jump()



