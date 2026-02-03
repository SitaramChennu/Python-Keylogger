from pynput.mouse import Controller   #either mouse or keyboard controller only works
#from pynput.keyboard import Controller

def controlMouse():
    mouse = Controller()
    mouse.position = (600,300)



def controlkeyboard():
    keyboard = Controller()
    keyboard.type("i am a key stroker")


#controlkeyboard()   
controlMouse()

