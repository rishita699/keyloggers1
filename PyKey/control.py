#controlling your mouse
#and listening  your mouse
#controlling keyboard
#listening your keyboard(used in keyloggers)


#left to right,top to bottom
#top left (0,0)
from pynput.mouse import Controller
from pynput.keyboard import Controller
from pynput.keyboard import Listener
def controlMouse():
    mouse=Controller()
    mouse.position=(100,200)

# controlMouse()

def controlKeyboard():
    keyboard=Controller()
    keyboard.type("hello this is xyz")
controlKeyboard()


