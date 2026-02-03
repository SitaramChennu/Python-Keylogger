from pynput.mouse import Listener

def writetofile(x,y):
    data = f"Mouse position: ({x}, {y})\n"
    with open("log.txt","a") as f:
        f.write(data)


with Listener(on_move=writetofile) as l:
    l.join()
